"""R4 descriptive event study and non-predictive macro lag tests."""
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import json
from math import isfinite, log, sqrt
from pathlib import Path
import statistics as st
import sys

from scipy import stats

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "live_r3"))
from build import market_close, spot_minutes, read

DAY, MINUTE = timedelta(days=1), timedelta(minutes=1)
H = (1, 3, 7, 10, 30)
STARTS = {180:"2026-06-05",365:"2025-12-02",730:"2024-12-02"}
END = datetime.fromisoformat("2026-12-02T00:00:00+00:00")
M07 = ROOT / "m07_event_validation"


def dt(value):
    return datetime.fromisoformat(value)


def write(name, data):
    (HERE / name).write_text(json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2)+"\n")


def change(end, start):
    return (end/start-1)*100 if end is not None and start is not None and start > 0 else None


def sign(value):
    return (value > 0) - (value < 0) if value is not None else None


def describe(values, *, test_sign=True):
    x = [v for v in values if v is not None]
    n = len(x)
    mean = st.mean(x) if n else None
    variance = st.variance(x) if n >= 2 else None
    if n >= 5:
        margin = float(stats.t.ppf(.975, n-1))*sqrt(variance/n)
        interval = [mean-margin,mean+margin]
    else:
        interval = None
    up, down = sum(v>0 for v in x), sum(v<0 for v in x)
    return {"n":n,"mean":mean,"median":st.median(x) if n else None,"variance":variance,
            "mean_ci95_t_descriptive":interval,"up":up,"down":down,"zero":n-up-down,
            "two_sided_sign_p":float(stats.binomtest(up,up+down).pvalue) if test_sign and up+down >= 5 else None}


def event_rows():
    slices = read(M07/"02_lead/baseline_slices.json")
    state = {row["date"]:row for row in slices["state"]}
    daily = market_close()
    for row in slices["spot"]:
        daily[dt(row["close_available_not_before_utc"])] = float(row["close"])
    registry = {r["id"]:r for r in read(M07/"01_events/events.json")}
    registry.update({r["id"]:r for r in read(ROOT/"live_r3/event_registry.json")})
    r3 = read(ROOT/"live_r3/market_reactions.json")
    recorded = {}
    for row in r3:
        recorded[row["id"]] = row | {"control_at":None,"control_5m_return":None}
    for row in read(M07/"04_shock/shock.json"):
        event = registry.get(row["id"])
        if not event or not event.get("actual_release_at"):
            continue
        # Use the original anchor only when it matches independently documented release time.
        if dt(row["event_at"]) != dt(event["actual_release_at"]):
            continue
        window = row["windows"]["5"]
        ctrl = (row.get("controls") or {}).get("5") or {}
        if row["id"] not in recorded:
            recorded[row["id"]] = {"id":row["id"],"scope":"M07_core", "release":row["event_at"],
                                   "pre":window["base_price"],"plus_5m":window["end_price"]}
        recorded[row["id"]].update(control_at=row.get("control_at"),control_5m_return=ctrl.get("move_percent"))
    result = []
    for ident, row in sorted(recorded.items(),key=lambda item:(item[1]["release"],item[0])):
        at = dt(row["release"])
        reset = at.replace(hour=0,minute=0,second=0,microsecond=0)+DAY
        release = registry[ident]
        pre, post, reset_price = row["pre"], row["plus_5m"], daily.get(reset)
        initial = change(post,pre)
        minutes, source = spot_minutes(at.date().isoformat())
        path = [minutes.get(at+i*MINUTE) for i in range(-2,int((reset-at)/MINUTE))]
        path_complete = bool(path) and all(p is not None and p > 0 for p in path)
        reversal, duration, volatility, peak = None,None,None,None
        if path_complete and pre is not None and initial is not None:
            volatility=100*sqrt(sum(log(y/x)**2 for x,y in zip(path,path[1:])))
            peak=max(abs(change(price,pre)) for price in path)
            if sign(initial):
                direction=sign(initial)
                for index, price in enumerate(path[6:],start=5):
                    if sign(change(price,pre)) != direction:
                        reversal=index
                        break
                duration = reversal if reversal is not None else int((reset-at)/MINUTE)
        future={str(n):change(daily.get(reset+n*DAY),reset_price) if reset+n*DAY<=END else None for n in H}
        result.append({"id":ident,"family":release["family"],"scope":row["scope"],"at":at.isoformat(),
             "market_state_prior_close":state.get(str(at.date()-DAY)),
             "pre_price":pre,"plus_5m_price":post,"reset_price":reset_price,"reset_at":reset.isoformat(),
             "reaction_5m_pct":initial,"reaction_reset_pct":change(reset_price,pre),
             "direction_5m":sign(initial),"direction_to_reset":sign(change(reset_price,pre)),
             "realized_vol_pct_to_reset":volatility,"max_abs_move_pct_to_reset":peak,
             "first_nonmatching_sign_minute_after_release":reversal,
             "observed_direction_duration_min":duration,"duration_right_censored":duration is not None and reversal is None,
             "reset_forward_returns_pct":future,
             "reset_forward_direction":{key:sign(value) for key,value in future.items()},"control_at":row.get("control_at"),
             "control_5m_return":row.get("control_5m_return"),"market_minutes_source":source,
             "verified_surprise_available":release.get("expected") is not None and release.get("actual") is not None})
    return result,daily


def partition(rows, start):
    return [r for r in rows if start<=r["at"][:10] and dt(r["at"])<END]


def one_per_day(rows):
    result={}
    for r in rows:
        if r["reaction_5m_pct"] is not None:
            result.setdefault(r["at"][:10],r)
    return list(result.values())


def nonoverlap(rows,n):
    selected,last=[],None
    for row in rows:
        t=dt(row["reset_at"])
        value=row["reset_forward_returns_pct"][str(n)]
        if value is not None and (last is None or t>=last):
            selected.append((row["id"],value))
            last=t+n*DAY
    return selected


def event_stats(rows):
    unique=one_per_day(rows)
    windows={"5m":describe(r["reaction_5m_pct"] for r in unique),
             "reset":describe(r["reaction_reset_pct"] for r in unique)}
    for n in H:
        selected=nonoverlap(unique,n)
        windows[f"{n}d"]=describe(value for _,value in selected)|{"event_ids":[key for key,_ in selected]}
    state_values = defaultdict(list)
    for row in unique:
        name = (row["market_state_prior_close"] or {}).get("state")
        if name:
            state_values[name].append(row["reaction_5m_pct"])
    comparison = None
    slow, strong = state_values["slowing"], state_values["strengthening"]
    if len(slow) >= 5 and len(strong) >= 5:
        result = stats.mannwhitneyu(slow,strong,alternative="two-sided")
        comparison = {"slowing_n":len(slow),"strengthening_n":len(strong),
                      "median_delta_pct":st.median(slow)-st.median(strong),
                      "u":float(result.statistic),"raw_p":float(result.pvalue)}
    kept, controls = [], set()
    dayset={r["at"][:10] for r in rows}
    for r in unique:
        ctrl = r["control_at"]
        if ctrl and ctrl[:10] not in dayset and ctrl[:10] not in controls and r["control_5m_return"] is not None:
            kept.append((r["id"],r["reaction_5m_pct"]-r["control_5m_return"]))
            controls.add(ctrl[:10])
    return {"all_events":len(rows),"deduplicated_5m_days":len(unique),"windows":windows,
            "five_minute_matched_control_differences":describe(value for _,value in kept)|
               {"event_ids":[k for k,_ in kept]},
            "prior_state_slowing_vs_strengthening":comparison,
            "realized_volatility":describe((r["realized_vol_pct_to_reset"] for r in unique),test_sign=False),
            "absolute_peak_move":describe((r["max_abs_move_pct_to_reset"] for r in unique),test_sign=False),
            "observed_uncensored_reversal_minutes":describe((r["first_nonmatching_sign_minute_after_release"] for r in unique),test_sign=False),
            "duration_right_censored":sum(r["duration_right_censored"] for r in unique),
            "families":{family:describe(r["reaction_5m_pct"] for r in unique if r["family"]==family)
                        for family in sorted({r["family"] for r in unique})},
            "prior_state_5m":{label:describe(r["reaction_5m_pct"] for r in unique
                                       if (r["market_state_prior_close"] or {}).get("state","unknown")==label)
                        for label in sorted({(r["market_state_prior_close"] or {}).get("state","unknown") for r in unique})}}


def holm(pairs):
    ordered = sorted(pairs, key=lambda pair: pair[0])
    previous = 0.0
    for i, (value, cell) in enumerate(ordered):
        previous = max(previous,min(1.0,value*(len(ordered)-i)))
        cell["holm_p"] = previous


def macro_lag(daily):
    names = ("DGS10","DEXJPUS","DCOILWTICO","DCOILBRENTEU")
    weeks = read(ROOT/"live_r3/weekly_asof_vintages.json")
    old={dt(r["earliest_conservative_cutoff"]):r["data"] for r in weeks}
    m03=read(ROOT/"m03_quantification/a_daily.json")
    records = defaultdict(list)
    for t, fields in sorted(old.items()):
        lower=old.get(t-7*DAY,{})
        for name in names:
            now,before=fields.get(name),lower.get(name)
            if now and before and before["observation"]<now["observation"] and before["value"]>0:
                value=(now["value"]-before["value"])*100 if name=="DGS10" else change(now["value"],before["value"])
                assert dt(now["observation"]).date()<t.date()
                records[name].append((t,value,"R3_weekly_asof_vintage",now["observation"]))
    for row in m03:
        t=dt(row["cutoff"])
        # Match the R3 Tuesday cutoff cadence without repeating M03 computation.
        if t.weekday()!=1:
            continue
        for name in names:
            field=row["market"].get(name,{}).get("7",{})
            if field.get("value") is not None:
                records[name].append((t,field["value"],"M03_frozen_7d",None))
    result,pairs,p_tests={},[],[]
    for period,start in STARTS.items():
        result[str(period)]={}
        for name, candidates in records.items():
            result[str(period)][name]={}
            for lag in (0,1,3,7):
                xy,last=[],None
                for t,value,source,observation in sorted(candidates):
                    trade=t+lag*DAY
                    end=trade+DAY
                    if t.date().isoformat()<start or end>END or (last and t-7*DAY<last):
                        continue
                    y=change(daily.get(end),daily.get(trade))
                    if y is None:
                        continue
                    assert trade>=t
                    last=end
                    xy.append((value,y))
                    pairs.append({"window_days":period,"series":name,"lag_days":lag,"cutoff":t.isoformat(),
                                  "entry":trade.isoformat(),"end":end.isoformat(),"macro":value,"eth_pct":y,
                                  "source":source,"macro_observation":observation})
                entry={"n":len(xy)}
                for label, fn in (("signed",lambda n:n),("absolute",abs)):
                    stat={"rho":None,"asymptotic_p":None}
                    if len(xy)>=8:
                        a,b=map(list,zip(*xy))
                        a,b=list(map(fn,a)),list(map(fn,b))
                        if len(set(a))>1 and len(set(b))>1:
                            rho,p=stats.spearmanr(a,b)
                            stat={"rho":float(rho),"asymptotic_p":float(p)}
                            p_tests.append((float(p),stat))
                    entry[label]=stat
                result[str(period)][name][str(lag)]=entry
    holm(p_tests)
    return result,pairs,len(p_tests)


def combined(rows):
    replays=read(ROOT/"live_r3/replay_results.json")
    prior=read(ROOT/"m06_adoption/decision.json")
    metric_names=("direction_accuracy","target_touch_brier","target_touch_log_loss",
                  "target_price_error","no_transition_10d","premature_reversal_error")
    return {
        "control":"Unchanged original ETH 3.0 results where verified; MACRO limited replay tracked as separate cohort",
        "same_time_replay_samples":[{k:row[k] for k in ("day","asof","status","sha256","qualified_original")} for row in replays],
        "same_time_replay_before_qualified_release_count":sum(
            any(dt(r["asof"])<=dt(e["at"])<dt(r["asof"])+DAY for e in rows) for r in replays),
        "independent_published_forecast_pairs":0,
        "comparison":{key:{"n":0,"eth3_only":None,"macro_combined":None,"delta":None,
                            "reason":"No independent paired original forecast and qualified macro prediction with identical label"}
                      for key in metric_names},
        "historical_AH_availability":read(ROOT/"m04_lag/summary.json")["a_to_h"],
        "prior_M04":prior["preserved_m04_comparison"],
        "prior_M05":read(ROOT/"M05_CHECKPOINT.json")["status"],
        "prior_M06":prior["status"],
        "calibrations_refit":False,"probability_and_target_adjustment":False}


def main():
    rows,daily=event_rows()
    panels={str(period):event_stats(partition(rows,start)) for period,start in STARTS.items()}
    tests=[]
    for panel in panels.values():
        for cell in (*panel["windows"].values(),panel["five_minute_matched_control_differences"],
                     *panel["families"].values(),*panel["prior_state_5m"].values()):
            if cell["two_sided_sign_p"] is not None:
                tests.append((cell["two_sided_sign_p"],cell))
        if panel["prior_state_slowing_vs_strengthening"] is not None:
            cell=panel["prior_state_slowing_vs_strengthening"]
            tests.append((cell["raw_p"],cell))
    holm(tests)
    lags,pairs,n=macro_lag(daily)
    b=combined(rows)
    write("event_rows.json",rows)
    write("macro_lag_pairs.json",pairs)
    write("R4A_RESULTS.json",{"windows":panels,"macro_lag":lags,"event_and_state_tests":len(tests),
                              "lag_tests":n,"qualified_event_surprise_rows":sum(r["verified_surprise_available"] for r in rows),
                              "verdict":"descriptive associations; event causal identification unavailable"})
    write("R4B_RESULTS.json",b)
    print(json.dumps({"rows":len(rows),"windows":{
        k:{"counts":{h:n["n"] for h,n in v["windows"].items()},"paired_controls":v["five_minute_matched_control_differences"]["n"]}
        for k,v in panels.items()}, "macro_lag_pairs":len(pairs), "sign_tests":len(tests),"macro_tests":n,
        "R4B_independent_pairs":b["independent_published_forecast_pairs"]},indent=2))


if __name__=="__main__":
    main()
