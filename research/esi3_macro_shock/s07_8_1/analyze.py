"""Link archived ETHUSDT candles, evaluate sell-pressure resilience, and audit live data."""
from collections import Counter, defaultdict
import csv
from datetime import UTC, date, datetime, timedelta
import gzip
from hashlib import sha256
import io
import json
from math import isfinite, log, sqrt
from pathlib import Path
from statistics import stdev
from zipfile import ZipFile

import numpy as np
from scipy.stats import spearmanr
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

HERE = Path(__file__).resolve().parent
MACRO = HERE.parents[1] / "esi3_macro"
START, END, SPLIT = date(2026, 6, 5), date(2026, 12, 2), date(2026, 10, 9)
HORIZONS = (5, 15, 30, 60, 240)
VOL_MIN, SELL_MIN, IMBALANCE_MIN = 60, 25, .01
BOOTSTRAPS = 2000
SOURCE_BASE = "0523b68213f0cba710f99aaa3dba196185ce3d66"


def digest(data):
    return sha256(data).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def write(name, obj):
    (HERE / name).write_text(json.dumps(obj, indent=2, allow_nan=False) + "\n")


def utc(minute):
    return datetime.fromtimestamp(minute * 60, UTC).isoformat()


def open_minute(clock):
    return int(datetime.fromisoformat(clock).timestamp()) // 60


def normalize(row):
    opened, closed = int(row[0]), int(row[6])
    units = 10**6 if opened >= 10**14 else 1000
    minute, remainder = divmod(opened, 60 * units)
    if remainder or closed != opened + 60 * units - 1:
        raise ValueError("unaligned OHLCV interval")
    op, high, low, close, total, buy = map(float, [*row[1:6], row[9]])
    if not all(map(isfinite, (op, high, low, close, total, buy))) or not (
        0 < low <= min(op, close) <= max(op, close) <= high and 0 <= buy <= total
    ):
        raise ValueError("invalid OHLCV or taker base volume")
    return minute, (op, high, low, close, total, buy)


def archive_data():
    groups = defaultdict(list)
    for root, pattern in (("m07_event_validation/02_lead/raw/spot", "*.zip"), ("live_r3/raw", "spot-*.zip")):
        for path in sorted((MACRO / root).glob(pattern)):
            day = date.fromisoformat(path.stem[-10:])
            if START <= day < END:
                groups[day].append(path)
    source_meta, days, problems = [], {}, []
    for day, files in sorted(groups.items()):
        seen, conflict = {}, set()
        for path in files:
            raw = path.read_bytes()
            counts = Counter()
            with ZipFile(io.BytesIO(raw)) as archive:
                if len(archive.namelist()) != 1:
                    raise ValueError(f"unexpected ZIP layout: {path}")
                member = archive.namelist()[0]
                if member != f"ETHUSDT-1m-{day}.csv":
                    raise ValueError(f"unexpected spot series: {member}")
                reader = csv.reader(io.StringIO(archive.read(member).decode("utf-8-sig")))
                for line, row in enumerate(reader, 1):
                    try:
                        minute, fields = normalize(row)
                        if datetime.fromtimestamp(minute * 60, UTC).date() != day:
                            raise ValueError("minute outside archive date")
                        if minute in seen:
                            status = "identical_duplicate" if seen[minute] == fields else "conflicting_duplicate"
                            if status == "conflicting_duplicate":
                                conflict.add(minute)
                        else:
                            status = "added"
                            seen[minute] = fields
                        counts[status] += 1
                    except (ValueError, IndexError) as exc:
                        problems.append({"file":str(path.relative_to(MACRO)), "line":line, "reason":str(exc)})
                        counts["invalid_row"] += 1
            source_meta.append({"path":str(path.relative_to(MACRO)), "sha256":digest(raw),
                                "official_zip":"https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1m/"
                                               + member.replace(".csv", ".zip"), "rows":dict(counts)})
        for minute in sorted(conflict):
            del seen[minute]
            problems.append({"day":str(day), "minute":utc(minute), "reason":"conflicting_duplicate_excluded"})
        days[day] = seen
    return days, source_meta, problems


def metrics(bars, start, stop, prior):
    window = [bars[m] for m in range(start, stop)]
    previous = [bars[m][3] for m in range(start - VOL_MIN - 1, start)]
    assert prior == previous[-1]
    end = window[-1][3]
    log_return = log(end / prior)
    sigma = stdev(log(b / a) for a, b in zip(previous, previous[1:])) * sqrt(stop - start)
    total, buy = (sum(bar[i] for bar in window) for i in (4, 5))
    sell = total - buy
    net = sell - buy
    imbalance = net / total if total > 0 else None
    pct = 100 * (end / prior - 1)
    return {"price_start":prior, "price_end":end, "low":min(bar[2] for bar in window),
            "buy_eth":buy, "sell_eth":sell, "total_eth":total, "net_sell_eth":net,
            "imbalance":imbalance, "return_pct":pct, "sigma":sigma,
            "A":-1000 * pct / net if net >= SELL_MIN else None,
            "B":pct if imbalance is not None else None,
            "C":log_return / sigma if sigma > 1e-8 else None,
            "prior_return":log(prior / previous[0])}


def windows(days, horizon):
    rows, rejected = [], Counter()
    for day, bars in sorted(days.items()):
        midnight = int(datetime.combine(day, datetime.min.time(), UTC).timestamp()) // 60
        width = VOL_MIN + 1 + 2 * horizon
        for first in range(midnight, midnight + 1440 - width + 1, width):
            start, stop = first + VOL_MIN + 1, first + VOL_MIN + 1 + horizon
            maturity = stop + horizon
            if any(m not in bars for m in range(first, maturity)):
                rejected["missing_minute"] += 1
                continue
            row = metrics(bars, start, stop, bars[start - 1][3])
            later_low = min(bars[m][2] for m in range(stop, maturity))
            later_close = bars[maturity - 1][3]
            if rows:
                assert open_minute(rows[-1]["maturity"]) <= first
            row.update({"day":str(day), "warmup_start":utc(first), "horizon_min":horizon, "start":utc(start), "asof":utc(stop),
                        "maturity":utc(maturity), "split":"train" if day < SPLIT else "test",
                        "future_low":later_low, "future_close":later_close,
                        "low_holds":int(later_low >= row["low"]),
                        "recovery":int(later_close > row["price_end"]),
                        "low_and_recovery":int(later_low >= row["low"] and later_close > row["price_end"])})
            eligibility = row["A"] is not None and row["C"] is not None and row["imbalance"] >= IMBALANCE_MIN
            row["eligible"] = eligibility
            if not eligibility:
                rejected["analysis_filter"] += 1
            rows.append(row)
    return rows, dict(rejected)


def limits(a, b):
    return np.quantile(a, .01, axis=0), np.quantile(b, .99, axis=0)


def association(rows, horizon):
    train, test = ([r for r in rows if r["eligible"] and r["split"] == split] for split in ("train", "test"))
    if train and test:
        assert max(r["maturity"] for r in train) < min(r["warmup_start"] for r in test)
    if len(train) < 20 or not test:
        return {"train":len(train), "test":len(test), "reason":"insufficient sample"}
    def design(r):
        return [r["imbalance"], log(r["net_sell_eth"]), log(r["total_eth"]), log(r["sigma"]), r["prior_return"]]
    xt, xv = (np.array([design(r) for r in group]) for group in (train, test))
    lower, upper = limits(xt, xt)
    xt, xv = (np.clip(x, lower, upper) for x in (xt, xv))
    raw_z = np.array([row["C"] for row in train])
    zlo, zhi = limits(raw_z, raw_z)
    # Comparable pressure: fit current standardized price response conditional on pressure and controls.
    def residual(x, group, coeff):
        return np.clip([row["C"] for row in group], zlo, zhi) - np.c_[np.ones(len(x)), x] @ coeff
    coeff = np.linalg.lstsq(np.c_[np.ones(len(xt)), xt], np.clip(raw_z, zlo, zhi), rcond=None)[0]
    rt, rv = residual(xt, train, coeff), residual(xv, test, coeff)
    median = float(np.median(rt))
    pressure_cut = np.quantile([r["imbalance"] for r in train], [.25, .5, .75])
    condition = np.digitize([r["imbalance"] for r in test], pressure_cut)
    group_high = rv > median
    week_key = [date.fromisoformat(r["day"]).isocalendar()[:2] for r in test]
    blocks = [np.flatnonzero([key == w for key in week_key]) for w in sorted(set(week_key))]
    rng = np.random.default_rng(23900 + horizon)
    resamples = [np.concatenate([blocks[i] for i in rng.integers(len(blocks), size=len(blocks))])
                 for _ in range(BOOTSTRAPS)] if len(blocks) >= 5 else []

    def ci(vals, alpha=.05):
        valid = [x for x in vals if x is not None]
        return np.quantile(valid, [alpha / 2, 1 - alpha / 2]).tolist() if len(valid) >= BOOTSTRAPS * .9 else None

    def safe_rho(a,b):
        return float(spearmanr(a,b).statistic) if np.ptp(a)>0 and np.ptp(b)>0 else None

    def matched_gap(index, labels):
        cells, weights = [], []
        for bucket in range(4):
            subset = index[condition[index] == bucket]
            hi, lo = subset[group_high[subset]], subset[~group_high[subset]]
            if min(len(hi), len(lo)) >= 3:
                cells.append(labels[hi].mean() - labels[lo].mean())
                weights.append(len(subset))
        return float(np.average(cells, weights=weights)) if weights else None

    indexes = np.arange(len(test))
    alternatives = {}
    for outcome in ("low_holds", "recovery", "low_and_recovery"):
        y, v = (np.array([r[outcome] for r in group]) for group in (train, test))
        gap = matched_gap(indexes, v)
        draws = [matched_gap(ix, v) for ix in resamples]
        gap_ci = ci(draws)
        scores = {"train_positive":int(sum(y)), "test_positive":int(sum(v)), "matched_gap":gap,
                  "matched_gap_ci95":gap_ci,
                  "matched_gap_ci99_across_five_horizons":ci(draws, .01), "predictions":None}
        if len(set(y)) == 2:
            preds, fitted = [], []
            for x1, x2 in ((xt, xv), (np.c_[xt, rt], np.c_[xv, rv])):
                estimator = make_pipeline(StandardScaler(), LogisticRegression())
                estimator.fit(x1, y)
                preds.append(estimator.predict_proba(x2)[:,1])
                scale, model = estimator.steps[0][1], estimator.steps[1][1]
                fitted.append({"mean":scale.mean_.tolist(), "scale":scale.scale_.tolist(),
                               "intercept":float(model.intercept_[0]), "coefficients":model.coef_[0].tolist()})
            p0, p1 = preds
            brier = [(p-v)**2 for p in preds]
            loss = [-np.log(np.clip(np.where(v, p, 1-p), 1e-12, 1)) for p in preds]
            delta = brier[1] - brier[0]
            scores.update({"fitted_logistic":[*fitted], "brier":list(map(np.mean,brier)), "log_loss":list(map(np.mean,loss)),
                           "brier_delta_ci95":ci([delta[ix].mean() for ix in resamples]),
                           "log_loss_delta_ci95":ci([(loss[1]-loss[0])[ix].mean() for ix in resamples])})
            for r, base, enhanced in zip(test, p0, p1, strict=True):
                r.setdefault("predictions", {})[outcome] = {"baseline":base, "enhanced":enhanced}
            del scores["predictions"]
        alternatives[outcome] = scores
    for row, value, high, bucket in zip(test, rv, group_high, condition, strict=True):
        row.update({"residual":float(value), "high_resilience":bool(high), "pressure_bucket":int(bucket)})
    x = np.array([r["imbalance"] for r in test])
    corr = {}
    for key in ("B","C"):
        response = np.array([r[key] for r in test])
        corr[key] = {"rho":safe_rho(x,response),
                     "ci95":ci([safe_rho(x[ix],response[ix]) for ix in resamples])}
    impacts = np.array([r["A"] for r in test])
    return {"train":len(train), "test":len(test), "test_weeks":len(blocks),
            "A_test_median_ci95":ci([float(np.median(impacts[ix])) for ix in resamples]),
            "correlations":corr,
            "residual_coefficients":coeff.tolist(), "training_clip_x":[lower.tolist(),upper.tolist()],
            "training_clip_z":[zlo,zhi], "training_residual_median":median,
            "training_pressure_quartiles":pressure_cut.tolist(), "outcomes":alternatives,
            "A_train_median":float(np.median([r["A"] for r in train])),
            "A_test_median":float(np.median([r["A"] for r in test]))}


def live_report():
    request = read(HERE / "live_request.json")
    raw_path = HERE / "live_ohlcv_raw.json"
    if not raw_path.exists():
        return {"request":request,"status":"not_observed"}
    raw = raw_path.read_bytes()
    rows = [normalize(r) for r in json.loads(raw)]
    bars = dict(rows)
    expected = list(range(open_minute(request["kst_session_start_utc"]), open_minute(request["requested_cutoff"])))
    assert [m for m,_ in rows] == expected and len(rows) == len(bars)
    peak = (rows[0][1][3], rows[0][0] + 1)
    worst = (0, *peak, *peak)
    for m, (_, _, _, close, _, _) in rows:
        decline = 100 * (close / peak[0] - 1)
        if decline < worst[0]:
            worst = (decline, *peak, close, m + 1)
        if close > peak[0]:
            peak = (close, m + 1)
    drop, peak_price, peak_min, low_price, end_min = worst
    snapshots = {}
    for h in HORIZONS:
        start = end_min - h
        if all(m in bars for m in range(start - VOL_MIN - 1,end_min)):
            snapshots[str(h)] = {"start":utc(start), "asof":utc(end_min),
                                 **metrics(bars,start,end_min,bars[start-1][3])}
    return {"request":request, "status":"observed_excluded_from_historical_fit", "sha256":digest(raw),
            "n":len(rows), "selection":"largest close-to-close drawdown within captured KST day (ex post)",
            "drawdown_pct":drop,"peak_close":peak_price, "peak_at":utc(peak_min),
            "trough_close":low_price, "trough_at":utc(end_min),"snapshots":snapshots}


def main():
    days, sources, errors = archive_data()
    write("sources.json", {"baseline_commit":SOURCE_BASE, "archives":sources,
                           "missing_dates":[str(START + timedelta(days=i)) for i in range((END-START).days)
                                            if START+timedelta(days=i) not in days],
                           "dates_with_partial_minutes":{str(d):len(v) for d,v in days.items() if len(v)!=1440}})
    write("input_errors.json", errors)
    historical = {}
    samples = []
    for h in HORIZONS:
        rows, rejected = windows(days,h)
        historical[str(h)] = {"complete":len(rows),"excluded":rejected,**association(rows,h)}
        samples.extend(rows)
    (HERE/"samples.jsonl.gz").write_bytes(gzip.compress(
        "".join(json.dumps(r,allow_nan=False)+"\n" for r in samples).encode(),mtime=0))
    write("live_observation.json", live_report())
    write("results.json", {"historical_days":len(days), "window_days":(END-START).days,
                           "unique_minutes":sum(map(len,days.values())), "split":str(SPLIT),
                           "horizons":historical, "canonical_benchmark_pairs":0,
                           "adopt":False, "status":"EXPLORATORY_ONLY"})
    print(f"archive_days={len(days)} unique_minutes={sum(map(len,days.values()))} input_errors={len(errors)}")
    print("historical_windows=" + str({h:(s["complete"],s["train"],s["test"]) for h,s in historical.items()}))
    print(f"live_completed_1m={live_report().get('n',0)}; all raw clocks and complete windows checked")


if __name__ == "__main__":
    main()
