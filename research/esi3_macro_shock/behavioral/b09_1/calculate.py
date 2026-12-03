"""Apply frozen B06 observation definitions without fitting or predicting."""
import csv
from datetime import datetime, timedelta
import gzip
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
import json
from math import isfinite
from pathlib import Path
from statistics import mean, median
import subprocess

HERE = Path(__file__).resolve().parent
SHOCK = HERE.parents[1]
ROOT = HERE.parents[3]
BASE = "267c98792a751e9d3cd4743c2c6ac60c457207cf"
ETH = "9deaef973d87af681583e34d2e9b275cde42c33d"
START_EXCLUDED = datetime.fromisoformat("2026-12-02T15:00:00+00:00")
END_EXCLUDED = datetime.fromisoformat("2026-12-04T00:00:00+00:00")
DAY = timedelta(days=1)


def stamp(text):
    value = datetime.fromisoformat(text)
    if value.utcoffset() is None:
        raise ValueError("missing timezone")
    return value


def write(name, obj):
    (HERE / name).write_text(json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=2) + "\n")


def original(path, commit, receipts):
    data = subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=ROOT)
    receipts[path] = {"commit": commit, "sha256": sha256(data).hexdigest()}
    return data


def local_original(path, receipts, commit=BASE):
    data = original(path.relative_to(ROOT).as_posix(), commit, receipts)
    assert data == path.read_bytes(), path
    return data


def module(path, receipts):
    local_original(path, receipts)
    spec = spec_from_file_location(path.parent.name, path)
    loaded = module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


def daily_bars(raw):
    bars = []
    for row in csv.DictReader(StringIO(raw.decode())):
        end = stamp(row["close_available_not_before_utc"])
        assert end - stamp(row["open_utc"]) == DAY
        high, low, close, buy, sell = (float(row[k]) for k in ("high", "low", "close", "buy_eth", "sell_eth"))
        assert all(map(isfinite,(high, low, close, buy, sell))) and 0 < low <= close <= high and min(buy,sell) >= 0
        if bars:
            assert end - bars[-1]["end"] == DAY
        bars.append({"end":end,"high":high,"low":low,"close":close,"buy":buy,"sell":sell})
    return bars


def a_reference(window, cutoff):
    assert len(window) == 30 and window[-1]["end"] <= cutoff
    peak = max(range(30), key=lambda i: (window[i]["high"], i))
    high = window[peak]["high"]
    close = window[-1]["close"]
    return peak, {"peak":high,"peak_bar_closed_at":window[peak]["end"].isoformat(),"close":close,
                  "drawdown_fraction":1-close/high,"hours_since_peak_bar_close":(cutoff-window[peak]["end"]).total_seconds()/3600}


def b_rsi(values, fgi=None):
    current = values[-1]
    prior = values[-2] if len(values) > 1 else None
    prior_streak = next((i for i,x in enumerate(reversed(values)) if x >= 30),len(values))
    return {"rsi14":current,"rsi_change":current-prior if prior is not None else None,
            "oversold_run":prior_streak,"exit_oversold":prior < 30 <= current if prior is not None else None,
            "fgi_change":fgi}


def c_rebound(window, peak):
    runs = []
    running = False
    for i in range(peak+1,len(window)):
        up = window[i]["close"] > window[i-1]["close"]
        if up and not running:
            runs.append(i)
        running = up
    low = min((b["low"] for b in window[peak+1:]), default=None)
    high = window[peak]["high"]
    ratio = (window[-1]["close"]-low)/(high-low) if low is not None and high != low else None
    k = runs[-1] if runs else None
    flow = None
    if k is not None and k >= 3 and k+2 < len(window):
        net = [b["buy"]-b["sell"] for b in window]
        flow = mean(net[k:k+3])-mean(net[k-3:k])
    return {"rebound_count":len(runs),"rebound_active":running,"recovery_fraction":ratio,"post_peak_low":low,
            "last_rebound_started_on_bar_close":window[k]["end"].isoformat() if k is not None else None,
            "spot_flow_delta_eth_per_bar":flow}


def available(record, cutoff):
    if record is None or cutoff is None:
        return False
    required = ("effective_at", "first_seen_at", "source_sha256")
    if any(not record.get(key) for key in required):
        return False
    return stamp(record["effective_at"]) <= stamp(record["first_seen_at"]) <= cutoff


def d_trend(original_state=None, cutoff=None):
    fields = ("trend_age", "slope", "acceleration", "market_state")
    values = {field: original_state.get(field) if available(original_state, cutoff) else None for field in fields}
    return values | {"t1_duplicate_fields":list(fields)}


def e_diffusion(articles=None, flow=None, cutoff=None, start=None):
    count = None
    if articles is not None and cutoff is not None and start is not None:
        distinct_stories, independent_publishers = set(), set()
        for row in sorted(articles, key=lambda record: record.get("effective_at","")):
            if not available(row,cutoff) or stamp(row["effective_at"]) < start:
                continue
            if not row.get("canonical_story_id") or not row.get("independent_publisher_id"):
                continue
            story = row["canonical_story_id"]
            if story not in distinct_stories:
                distinct_stories.add(story)
                independent_publishers.add(row["independent_publisher_id"])
        count = len(independent_publishers)
    return {"deduplicated_source_count_asof":count,
            "flow_acceleration":flow.get("flow_acceleration") if available(flow,cutoff) else None,
            "t1_duplicate_fields":["flow_acceleration"]}


def f_defense(sell_eth=None, net_sell_eth=None, downside_shock=None, price_impact=None,
              residual=None, residual_change=None, buy_rate_change=None, easing_minutes=None):
    return {"sell_eth":sell_eth,"buy_eth":None if sell_eth is None or net_sell_eth is None else sell_eth-net_sell_eth,
            "net_sell_eth":net_sell_eth,"downside_shock":downside_shock,"price_impact_pct_per_1000_eth":price_impact,
            "residual":residual,"residual_change":residual_change,"buy_rate_change_eth_per_min":buy_rate_change,
            "easing_minutes":easing_minutes,"t1_duplicate_fields":["downside_shock","price_impact_pct_per_1000_eth","residual"]}


def g_alert(c, f):
    return {"rebound_count":c.get("rebound_count"),"residual":f.get("residual"),
            "alert":None,"reason":"no fitted B06 risk model or matched mature canonical labels"}


def main():
    receipts = {}
    db = json.loads(local_original(SHOCK/"behavioral/b08/DATABASE.json", receipts))
    assert set(db["hypotheses"]) == {f"BH{i:02}" for i in range(1,17)} and len(db["formulas"]) == 6
    for name in ("b06/OBSERVATIONS.md","b06/B07_PROTOCOL.md"):
        local_original(SHOCK/"behavioral"/name,receipts)
    for key in ("TIME","SPACE","SLOPE","FLOW","STATE","SHOCK","ERROR"):
        ref = db["functions"][key]
        assert sha256(original(ref["path"],ref["commit"],receipts)).hexdigest() == ref["sha256"]
    rsi_ref = db["functions"]["RSI"]
    source = original(rsi_ref["path"],rsi_ref["commit"],receipts)
    assert sha256(source).hexdigest() == rsi_ref["sha256"]
    namespace = {}
    exec(compile(source,rsi_ref["path"],"exec"),namespace)
    rsi = namespace["rsi"]

    prefix = "research/esi3/data/"
    audit_raw = original(prefix+"completed_daily_audit.json",ETH,receipts)
    audit = json.loads(audit_raw)
    observed = stamp(audit["checked_utc"])
    raw = original(prefix+"binance_spot_daily.csv",ETH,receipts)
    assert audit["status"] == "VERIFIED" and audit["files"]["binance_spot_daily.csv"]["sha256"] == sha256(raw).hexdigest()
    (HERE/"INPUT_DAILY.csv.gz").write_bytes(gzip.compress(raw,mtime=0))
    snapshot = json.loads(original(prefix+"spot_live_latest.json",ETH,receipts))
    bars = daily_bars(raw)
    assert len({bar["end"] for bar in bars}) == len(bars) and bars[-1]["end"] <= observed
    assert (bars[-1]["end"]-DAY).date().isoformat() == audit["latest_closed_day_utc"]
    closes = [bar["close"] for bar in bars]
    rsi_series = [rsi(closes[:j+1],14) for j in range(14,len(bars))]
    results = []
    for i in range(len(bars)-180,len(bars)):
        cut = bars[i]["end"]
        window = bars[i-29:i+1]
        if window[0]["end"]-DAY < END_EXCLUDED and cut > START_EXCLUDED:
            continue
        peak,a = a_reference(window,cut)
        c = c_rebound(window,peak)
        results.append({"bar_cutoff":cut.isoformat(),"dataset_confirmed_at":observed.isoformat(),
                        "point_in_time_status":"historical_vintage_unverified","A":a,
                        "B":b_rsi(rsi_series[:i-13]),"C":c,"D":d_trend(),"E":e_diffusion(),
                        "F":f_defense(),"G":g_alert(c,{})})
    assert results and results[-1]["bar_cutoff"] == bars[-2]["end"].isoformat()
    write("HISTORICAL_DAILY.json",results)

    live = json.loads(local_original(SHOCK/"s07_8_1/live_observation.json",receipts))
    live_raw = local_original(SHOCK/"s07_8_1/live_ohlcv_raw.json",receipts)
    assert sha256(live_raw).hexdigest() == live["sha256"]
    spot = module(SHOCK/"s07_8_1/analyze.py",receipts)
    previous = module(SHOCK/"s07_8_2/analyze.py",receipts)
    decay = module(SHOCK/"s07_8_3/analyze.py",receipts)
    frozen = json.loads(local_original(SHOCK/"s07_8_1/results.json",receipts))["horizons"]["15"]
    minute = dict(spot.normalize(row) for row in json.loads(live_raw))
    assert len(minute) == len(json.loads(live_raw))
    t = spot.open_minute(live["request"]["requested_cutoff"])
    assert max(minute) < t and stamp(spot.utc(t)) <= stamp(live["request"]["observed_at"])
    paths = decay.paths_at(minute,t)
    assert paths
    trajectory = decay.trajectory(paths,15,frozen)
    latest,older = paths[15][-1],spot.metrics(minute,t-30,t-15,minute[t-31][3])
    residual = float(previous.reconstruct_x([latest],frozen)[0,-1]) if latest["A"] is not None and latest["imbalance"] >= spot.IMBALANCE_MIN else None
    obs_f = f_defense(latest["sell_eth"],latest["net_sell_eth"],latest["downside_shock"],latest["A"],
        residual,trajectory["price_resilience_residual_change"],(latest["buy_eth"]-older["buy_eth"])/15,
        trajectory["decline_run"])
    historical_inputs = json.loads(local_original(SHOCK/"s07_8_5/precut_inputs.json",receipts))
    historical_f = []
    for row in historical_inputs:
        clock = stamp(row["asof"])
        assert clock < START_EXCLUDED
        x = row["features"]
        historical_f.append({"asof":row["asof"],"point_in_time_status":"reused_archival_research",
            "F":f_defense(x["sell_eth"],x["net_sell_eth"],x["downside_shock"],
            x["percent_decline_per_1000_eth"],x["residual"],x["price_resilience_residual_change"],
            easing_minutes=x["decline_run"])})
    assert len({r["asof"] for r in historical_f}) == len(historical_f)
    write("HISTORICAL_F.json",historical_f)
    peak, a = a_reference(bars[-30:],observed)
    c = c_rebound(bars[-30:],peak)
    write("OBSERVATION_DEC03.json",{"scope":"observation_only","daily_verified_at":observed.isoformat(),
        "daily_bar_cutoff":bars[-1]["end"].isoformat(),"A":a,"B":b_rsi(rsi_series),"C":c,"D":d_trend(),
        "E":e_diffusion(),"F_at_captured_minute_cutoff":obs_f,"F_cutoff":spot.utc(t),
        "F_first_observed_at":live["request"]["observed_at"],"latest_spot_5m":snapshot["binance"],
        "latest_spot_5m_checked_at":snapshot["checked_utc"],"G":g_alert(c,{}),
        "not_a_same_cutoff_join":True})
    write("SOURCE_MANIFEST.json",receipts)
    write("SUMMARY.json",{"historical_daily_rows":len(results),"historical_F_rows":len(historical_f),
        "historical_C_flow_rows":sum(row["C"]["spot_flow_delta_eth_per_bar"] is not None for row in results),
        "historical_F_residual_changes":sum(row["F"]["residual_change"] is not None for row in historical_f),
        "historical_F_median_shock":median(row["F"]["downside_shock"] for row in historical_f),
        "historic_last":results[-1],"independent_pairs":0,"model_fits":0})
    print(f"PASS original hashes, {len(results)} historical daily rows and {len(historical_f)} reused historical F rows")
    print("PASS archived minute metrics with original functions, distinct timestamps and separate December 3 observation")
    print("No performance estimated. D/E/G market result absent where matching inputs are missing.")


if __name__ == "__main__":
    main()
