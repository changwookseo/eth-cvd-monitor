"""Join archived USD-M observations to the frozen S07-8-1 spot windows."""
from bisect import bisect_left
from collections import Counter, defaultdict
import csv
from datetime import UTC, date, datetime, timedelta
import gzip
from hashlib import sha256
import io
import json
from math import isfinite, log
from pathlib import Path
import subprocess
from zipfile import ZipFile

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "s07_8_1"
ROOT = HERE.parents[2]
ARCHIVE = HERE.parents[1] / "esi3_macro/m07_event_validation/02_lead/raw"
BASE = "624f7978b900eedd1f667fd92a0f6e44cfd3805d"
ESI3 = "519ec3aadc3aa40c81cd29151245de8f49c09241"
OUTCOMES = ("low_holds", "recovery", "low_and_recovery")
ADDITIONS = {"B": ("oi_pct",), "C": ("futures_cvd_eth",), "D": ("executed_liquidation_eth",),
             "E": ("oi_pct", "futures_cvd_eth"), "F": ("oi_pct", "futures_cvd_eth", "executed_liquidation_eth")}
DRAWS = 12000
MULTIPLICITY = 2 * len(ADDITIONS) * len(OUTCOMES)
MINUTE = timedelta(minutes=1)


def read(path):
    return json.loads(path.read_bytes())


def digest(raw):
    return sha256(raw).hexdigest()


def write(name, data):
    (HERE / name).write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")


def stamp(value):
    result = datetime.fromisoformat(value)
    if result.utcoffset() != timedelta(0):
        raise ValueError("expected UTC timestamp")
    return result


def git_show(commit, path):
    return subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=ROOT)


def prior_inputs():
    paths = ("analyze.py", "samples.jsonl.gz", "results.json", "CHECKPOINT.json", "sources.json",
             "live_observation.json", "live_ohlcv_raw.json", "live_request.json")
    manifest = {}
    for name in paths:
        path = PRIOR / name
        blob = git_show(BASE, str(path.relative_to(ROOT)))
        assert blob == path.read_bytes(), f"changed S07-8-1 input: {path}"
        manifest[name] = digest(blob)
    return manifest


def records(kind, needed, metadata, errors):
    accepted, bad_keys = {}, set()
    for day in sorted(needed):
        path = ARCHIVE / kind / f"{day}.zip"
        if not path.is_file():
            continue
        content = path.read_bytes()
        counts = Counter()
        name = f"ETHUSDT-{'1m' if kind=='futures' else 'metrics'}-{day}"
        with ZipFile(io.BytesIO(content)) as archive:
            (member,) = archive.namelist()
            if member != name + ".csv":
                raise ValueError(f"unexpected member: {member}")
            reader = csv.reader(io.StringIO(archive.read(member).decode("utf-8-sig")))
            for index, row in enumerate(reader, 1):
                if index == 1 and (row[0] in ("open_time", "create_time")):
                    continue
                try:
                    if kind == "futures":
                        first, last = int(row[0]), int(row[6])
                        if first % 60000 or last != first + 59999:
                            raise ValueError("misaligned completed futures bar")
                        clock = datetime.fromtimestamp(first / 1000, UTC)
                        total, buy = float(row[5]), float(row[9])
                        if not all(map(isfinite, (total,buy))) or not 0 <= buy <= total:
                            raise ValueError("invalid futures volume")
                        value = (total,buy)
                    else:
                        if row[1] != "ETHUSDT":
                            raise ValueError("unexpected symbol")
                        clock = datetime.strptime(row[0], "%Y-%m-%d %H:%M:%S").replace(tzinfo=UTC)
                        value = float(row[2])
                        if clock.minute % 5 or clock.second or not isfinite(value) or value <= 0:
                            raise ValueError("misaligned or invalid ETH OI")
                    if clock.date() != day:
                        raise ValueError("row outside archive date")
                    if clock in accepted:
                        if accepted[clock] != value:
                            bad_keys.add(clock)
                            counts["conflicting_duplicate"] += 1
                            errors.append({"file":str(path.relative_to(ROOT)), "line":index,
                                           "reason":"conflicting duplicate", "clock":clock.isoformat()})
                        else:
                            counts["identical_duplicate"] += 1
                    else:
                        accepted[clock] = value
                        counts["added"] += 1
                except (ValueError, IndexError) as error:
                    counts["invalid"] += 1
                    errors.append({"file":str(path.relative_to(ROOT)), "line":index, "reason":str(error)})
        group = "klines/ETHUSDT/1m" if kind == "futures" else "metrics/ETHUSDT"
        metadata.append({"path":str(path.relative_to(ROOT)),"sha256":digest(content),"counts":dict(counts),
                         "url":f"https://data.binance.vision/data/futures/um/daily/{group}/{name}.zip"})
    # Retain a conflicting observation's clock so as-of joining cannot fall back through it.
    for clock in bad_keys:
        accepted[clock] = None
    return accepted


def inventory(metadata):
    funding = defaultdict(set)
    liquidation_sources = {}
    names = ("binance_funding_monthly_events.csv", "binance_funding_recent_events.csv",
             "public_liquidation_daily.csv", "tardis_free_liquidation_daily.csv",
             "tardis_free_liquidation_manifest.json", "public_liquidation_audit.json",
             "liquidation_archive_inventory.json")
    for name in names:
        path = f"research/esi3/data/{name}"
        raw = git_show(ESI3,path)
        metadata.append({"path":path, "sha256":digest(raw), "commit":ESI3,
                         "url":f"https://github.com/changwookseo/eth-cvd-monitor/blob/{ESI3}/{path}"})
        if name.startswith("binance_funding"):
            for row in csv.DictReader(io.StringIO(raw.decode())):
                value = float(row["funding_rate"])
                if not isfinite(value):
                    raise ValueError("nonfinite funding")
                funding[stamp(row["observed_utc"])].add(value)
        elif name.endswith(".csv"):
            dates = {r["date"] for r in csv.DictReader(io.StringIO(raw.decode()))}
            dates = sorted(d for d in dates if "2026-06-05" <= d <= "2026-12-01")
            liquidation_sources[name] = {"date_count":len(dates), "dates":dates,
                                         "eligible_complete_execution_windows":0}
        else:
            audit = json.loads(raw)
            liquidation_sources[name] = {k:audit[k] for k in
              ("status","source","observed_days","coverage_note","note","sources")
              if k in audit and (k != "sources" or name == "liquidation_archive_inventory.json")}
    return {t:next(iter(v)) if len(v)==1 else None for t,v in funding.items()}, liquidation_sources


def previous(series, times, cutoff, max_age):
    i = bisect_left(times, cutoff) - 1
    if i < 0:
        return None
    t = times[i]
    if cutoff - t > max_age or series[t] is None:
        return None
    return t, series[t]


def attach(row, futures, oi, oi_times, funding, funding_times, median):
    start,end,maturity = (stamp(row[k]) for k in ("start","asof","maturity"))
    h = row["horizon_min"]
    assert end - start == maturity - end == h * MINUTE
    bars = [futures.get(start + i * MINUTE) for i in range(h)]
    if all(b is not None for b in bars):
        total = sum(b[0] for b in bars)
        buy = sum(b[1] for b in bars)
        cvd = 2 * buy - total
    else:
        total, buy, cvd = None, None, None
    before,after = (previous(oi,oi_times,t,5*MINUTE) for t in (start,end))
    valid_oi = before and after and after[0] - before[0] == end - start
    change = 100 * (after[1]/before[1]-1) if valid_oi else None
    funded = previous(funding,funding_times,end,timedelta(hours=8))
    loaded = {
      "futures_cvd_eth":cvd,"futures_buy_eth":buy,"futures_sell_eth":None if total is None else total-buy,
      "futures_complete_minutes":sum(b is not None for b in bars),
      "oi_pct":change,"oi_start_asof":None if before is None else before[0].isoformat(),
      "oi_end_asof":None if after is None else after[0].isoformat(),
      "oi_start_eth":None if before is None else before[1],"oi_end_eth":None if after is None else after[1],
      "oi_common_lag_min":(end-after[0])/MINUTE if valid_oi else None,
      "funding_rate":None if funded is None else funded[1],
      "funding_asof":None if funded is None else funded[0].isoformat(),"executed_liquidation_eth":None}
    # Existing train residual is reconstructed from its frozen coefficients below.
    residual = reconstruct_x([row],median)[0,-1]
    if "residual" in row:
        assert abs(row["residual"] - residual) < 1e-10
    down_with_futures_sell = cvd is not None and row["return_pct"] < 0 and cvd < 0
    loaded["research_tags"] = {
      "possible_new_short_pressure": None if change is None or cvd is None else bool(down_with_futures_sell and change > 0),
      "possible_long_liquidation_or_position_reduction": None if change is None or cvd is None else bool(down_with_futures_sell and change < 0),
      "possible_spot_sell_absorption": bool(residual > median["training_residual_median"])}
    return row | loaded


def reconstruct_x(rows, frozen):
    x = np.array([[r["imbalance"],log(r["net_sell_eth"]),log(r["total_eth"]),log(r["sigma"]),r["prior_return"]]
                  for r in rows])
    x = np.clip(x,*frozen["training_clip_x"])
    z = np.clip([r["C"] for r in rows],*frozen["training_clip_z"])
    residual = z - np.c_[np.ones(len(x)),x] @ frozen["residual_coefficients"]
    return np.c_[x,residual]


def frozen_logits(rows, frozen, outcome):
    model = frozen["outcomes"][outcome]["fitted_logistic"][1]
    x = (reconstruct_x(rows,frozen)-model["mean"])/model["scale"]
    logits = x @ model["coefficients"] + model["intercept"]
    for item,p in zip(rows,expit(logits),strict=True):
        if item["split"] == "test":
            assert abs(item["predictions"][outcome]["enhanced"]-p) < 1e-11
    return logits


def fit_offset(x, original, y):
    # Center additions on the matched training subset. No intercept or refit of A.
    def objective(weights):
        logits = original + x @ weights
        loss = np.logaddexp(0,logits)-y*logits
        return loss.sum()+.5*(weights @ weights), x.T @ (expit(logits)-y)+weights
    result = minimize(objective,np.zeros(x.shape[1]),jac=True,method="BFGS",tol=1e-8)
    if not result.success and np.max(np.abs(result.jac)) > 1e-5:
        raise RuntimeError(result.message)
    return result.x


def score_pair(train,test,frozen,outcome,fields):
    y, actual = (np.array([r[outcome] for r in group]) for group in (train,test))
    eta_train,eta_test = (frozen_logits(group,frozen,outcome) for group in (train,test))
    x,xval = (np.array([[r[k] for k in fields] for r in group]) for group in (train,test))
    bounds = np.quantile(x,[.01,.99],axis=0)
    x,xval = (np.clip(data,*bounds) for data in (x,xval))
    center, scale = x.mean(axis=0), x.std(axis=0)
    scale[scale == 0] = 1
    w = fit_offset((x-center)/scale, eta_train, y)
    p0,p1 = expit(eta_test),expit(eta_test + ((xval-center)/scale) @ w)
    b0,b1 = ((p-actual)**2 for p in (p0,p1))
    l0,l1 = (-np.log(np.clip(np.where(actual,p,1-p),1e-12,1)) for p in (p0,p1))
    selected = [p>=.5 for p in (p0,p1)]
    report = {
      "observed_rate":float(actual.mean()),"mean_probability":[float(p.mean()) for p in (p0,p1)],
      "positive_prediction_n":[int(mask.sum()) for mask in selected],
      "observed_rate_among_positive_predictions":[float(actual[mask].mean()) if mask.any() else None
                                                  for mask in selected],
      "brier":[float(b.mean()) for b in (b0,b1)],"log_loss":[float(l.mean()) for l in (l0,l1)],
      "brier_delta":float((b1-b0).mean()),"brier_delta_ci95":None,
      "brier_delta_ci_familywise95":None,"logloss_delta_ci95":None,
      "fit":{"clip":bounds.tolist(),"center":center.tolist(),"scale":scale.tolist(),"weights":w.tolist()}}
    return report,p0,p1


def compare(rows, frozen, fields, horizon):
    common = [r for r in rows if all(r[k] is not None for k in fields)]
    train,test = ([r for r in common if r["split"] == split] for split in ("train","test"))
    report = {"fields":list(fields),"train":len(train),"test":len(test)}
    if not train or not test:
        return report | {"status":"missing_matched_inputs","outcomes":None}, []
    assert max(r["maturity"] for r in train) < min(r["warmup_start"] for r in test)
    weeks = [date.fromisoformat(r["day"]).isocalendar()[:2] for r in test]
    blocks = [np.flatnonzero([value==week for value in weeks]) for week in sorted(set(weeks))]
    rng = np.random.default_rng(20261203+horizon)
    weights = rng.multinomial(len(blocks),np.full(len(blocks),1/len(blocks)),size=DRAWS)
    draws_size = weights @ np.array([len(block) for block in blocks])

    def boot(values, alpha):
        weekly_sums = np.array([values[block].sum() for block in blocks])
        return np.quantile((weights @ weekly_sums)/draws_size,[alpha/2,1-alpha/2]).tolist()

    predictions,outcomes = {},{}
    for outcome in OUTCOMES:
        metrics,p0,p1 = score_pair(train,test,frozen,outcome,fields)
        y = np.array([row[outcome] for row in test])
        brier_d = (p1-y)**2-(p0-y)**2
        log_d = np.log(np.clip(np.where(y,p0,1-p0),1e-12,1))-np.log(np.clip(np.where(y,p1,1-p1),1e-12,1))
        if len(blocks) >= 5:
            metrics.update({"brier_delta_ci95":boot(brier_d,.05),
                            "brier_delta_ci_familywise95":boot(brier_d,.05/MULTIPLICITY),
                            "logloss_delta_ci95":boot(log_d,.05)})
        outcomes[outcome] = metrics
        for row,a,p in zip(test,p0,p1,strict=True):
            predictions.setdefault(row["start"],{"start":row["start"], "asof":row["asof"], "maturity":row["maturity"], "outcomes":{}})["outcomes"][outcome] = {
                "actual":row[outcome],"A":float(a),"candidate":float(p)}
    return report|{"status":"exploratory","test_weeks":len(blocks),"outcomes":outcomes}, list(predictions.values())


def main():
    hashes = prior_inputs()
    frozen = read(PRIOR / "results.json")["horizons"]
    with gzip.open(PRIOR/"samples.jsonl.gz","rt") as source:
        prior = [row for line in source if (row:=json.loads(line))["horizon_min"] in (5,15) and row["eligible"]]
    assert len(prior)==len({(r["horizon_min"],r["asof"]) for r in prior})
    assert all("2026-06-05" <= r["day"] < "2026-12-02" for r in prior)
    for horizon in (5,15):
        ordered = sorted((r for r in prior if r["horizon_min"]==horizon),key=lambda r:r["asof"])
        assert all(a["maturity"] <= b["warmup_start"] for a,b in zip(ordered,ordered[1:]))
    needed = {date.fromisoformat(r["day"]) for r in prior}
    metadata,errors = [],[]
    futures = records("futures",needed,metadata,errors)
    oi = records("oi",needed,metadata,errors)
    funding,liq = inventory(metadata)
    oi_times, funding_times = sorted(oi), sorted(funding)
    output,predictions,rows,forward = {},{},{},[]
    for horizon in (5,15):
        h = str(horizon)
        rows[h] = [attach(r,futures,oi,oi_times,funding,funding_times,frozen[h])
                   for r in prior if r["horizon_min"]==horizon]
        for outcome in OUTCOMES:
            frozen_logits(rows[h],frozen[h],outcome)
        evidence = {}
        for split in ("train","test"):
            subset = [r for r in rows[h] if r["split"]==split]
            evidence[split] = {"total":len(subset), **{field:sum(r[field] is not None for r in subset)
                           for field in ("futures_cvd_eth","oi_pct","funding_rate","executed_liquidation_eth")},
                           "oi_and_futures":sum(r["oi_pct"] is not None and r["futures_cvd_eth"] is not None for r in subset),
                           "oi_lag_minutes":dict(Counter(str(r["oi_common_lag_min"]) for r in subset if r["oi_pct"] is not None)),
                           "tags":dict(Counter(k for r in subset for k,v in r["research_tags"].items() if v))}
        comparisons = {}
        for candidate,fields in ADDITIONS.items():
            result,pred = compare(rows[h],frozen[h],fields,horizon)
            comparisons[candidate],predictions[f"{h}/{candidate}"] = result,pred
            joint = (result["outcomes"] or {}).get("low_and_recovery",{})
            band = joint.get("brier_delta_ci_familywise95")
            if band and band[1]<0:
                forward.append({"model":candidate,"horizon_min":horizon})
        common = [r for r in rows[h] if r["oi_pct"] is not None and r["futures_cvd_eth"] is not None]
        sensitivity = {"E":comparisons["E"]}
        for candidate in "BC":
            if len(common)==len(rows[h]):
                outcome,pred = comparisons[candidate],predictions[f"{h}/{candidate}"]
            else:
                outcome,pred = compare(common,frozen[h],ADDITIONS[candidate],horizon)
            sensitivity[candidate] = outcome
            predictions[f"{h}/common/{candidate}"] = pred
        output[h] = {"availability":evidence,"comparisons_vs_frozen_A":comparisons,
                     "common_OI_CVD_sensitivity":sensitivity,
                     "A_full_holdout":{k:{"brier":frozen[h]["outcomes"][k]["brier"][1],
                     "log_loss":frozen[h]["outcomes"][k]["log_loss"][1]} for k in OUTCOMES}}
    live = read(PRIOR/"live_observation.json")
    write("source_manifest.json",{"frozen_s07_8_1_commit":BASE,"frozen_sha256":hashes,
                                 "original_derivative_commit":ESI3,"sources":metadata,"liquidation_audits":liq})
    write("input_errors.json",errors)
    write("matched_predictions.json",predictions)
    (HERE/"linked_samples.json.gz").write_bytes(gzip.compress(json.dumps(rows,allow_nan=False).encode(),mtime=0))
    write("results.json",{"horizons":output,"family_size":MULTIPLICITY,"bootstrap_draws":DRAWS,
                         "forward_qualified":forward,"adopted":[],"dec03_excluded":True,
                         "dec03_drawdown_pct":live["drawdown_pct"],"dec03_source_sha256":live["sha256"]})
    print(f"PASS frozen inputs & A probabilities | input issues={len(errors)} | additions forwarded={forward}")
    for h,result in output.items():
        print(h,result["availability"])
        print({m: (c["train"],c["test"]) for m,c in result["comparisons_vs_frozen_A"].items()})


if __name__ == "__main__":
    main()
