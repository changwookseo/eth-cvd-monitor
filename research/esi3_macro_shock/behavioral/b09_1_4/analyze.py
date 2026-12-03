"""Condition frozen P0/P3 scores on flow states and audit observed transitions."""
from collections import Counter
import csv
from datetime import date, datetime, timedelta, timezone
import gzip
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
import subprocess
from statistics import median
from zipfile import ZipFile

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SHOCK = HERE.parents[1].relative_to(ROOT).as_posix()
BASE = "d2d72079b3bcc10d331d5bda0d50c96dfb12610c"
STATES = ("buy_led","sell_easing","mixed_improvement","deterioration","unchanged")
TARGETS = ("low_holds","new_low","recovery","low_and_recovery")
DAY = timedelta(days=1)
MINUTE = timedelta(minutes=1)
EXCLUDED_START = datetime.fromisoformat("2026-12-02T15:00:00+00:00")


def timestamp(value):
    result = datetime.fromisoformat(value)
    assert result.utcoffset() is not None
    return result


def week(value):
    return timestamp(value).date().isocalendar()[:2]


def intervals(values, weeks, seed):
    """Percentile intervals using whole ISO weeks; each column is a metric."""
    values = np.asarray(values, dtype=float)
    keys = sorted(set(weeks))
    if len(keys) < 5:
        return None
    sizes = np.array([weeks.count(key) for key in keys])
    totals = np.array([values[[w==key for w in weeks]].sum(0) for key in keys])
    weights = np.random.default_rng(seed).multinomial(len(keys), [1/len(keys)]*len(keys), size=10000)
    draws = (weights @ totals)/(weights @ sizes)[:,None]
    return np.quantile(draws,[.025,.975],axis=0).T.tolist()


def conditional_metrics(rows):
    if not rows:
        return {"n":0,"status":"no_common_rows","outcomes":None}
    summary = {}
    weeks = [week(r["asof"]) for r in rows]
    for target in TARGETS:
        y = np.array([row["outcomes"][target] for row in rows])
        scores = {"observed_count":int(y.sum()),"observed_rate":float(y.mean()),"models":{}}
        probs = {name:np.array([row["probabilities"][target][name] for row in rows]) for name in ("P0","P3")}
        correctness = {name:((p>.5 if target=="new_low" else p>=.5)==y) for name,p in probs.items()}
        brier = {name:(p-y)**2 for name,p in probs.items()}
        differences = brier["P3"]-brier["P0"]
        accuracy_diff = correctness["P3"].astype(int)-correctness["P0"].astype(int)
        estimates = intervals(np.column_stack((y,correctness["P0"],brier["P0"],correctness["P3"],
                                                brier["P3"],differences,accuracy_diff)), weeks, 914)
        bounds = estimates if estimates is not None else [None]*7
        scores["observed_rate_ci95"] = bounds[0]
        for name,i in (("P0",1),("P3",3)):
            scores["models"][name] = {"accuracy":float(correctness[name].mean()),"accuracy_ci95":bounds[i],
                "brier":float(brier[name].mean()),"brier_ci95":bounds[i+1]}
        scores["P3_minus_P0"] = {"brier":float(differences.mean()),"brier_ci95":bounds[5],
            "accuracy":float(accuracy_diff.mean()),"accuracy_ci95":bounds[6],
            "errors_reduced":int(np.sum(accuracy_diff==1)),"errors_increased":int(np.sum(accuracy_diff==-1))}
        summary[target] = scores
    return {"n":len(rows),"weeks":len(set(weeks)),"status":"reused_exploratory",
            "interval_status":"available" if len(set(weeks))>=5 else "fewer_than_five_iso_weeks",
            "outcomes":summary}


def transitions(rows, step, lows, bar_step, start_key, clock_key):
    """First buy-led state after each observed sell-easing episode, with censoring."""
    result = []
    for i,row in enumerate(rows):
        if row["state"]!="sell_easing":
            continue
        start = timestamp(row[clock_key])
        previous = rows[i-1] if i else None
        adjacent = previous is not None and start-timestamp(previous[clock_key])==step and previous["state"] is not None
        if adjacent and previous["state"]=="sell_easing":
            continue
        reference_start = timestamp(start_key(row))
        baseline = [lows.get(t) for t in timeline(reference_start,start,bar_step)]
        assert baseline and all(x is not None for x in baseline)
        floor = min(baseline)
        first_low, terminal_low = None, None
        last = start
        end = None
        reason = "right_edge"
        for later in rows[i+1:]:
            current = timestamp(later[clock_key])
            if current-last!=step or later["state"] is None:
                reason = "missing_grid"
                break
            marks = [(t+bar_step,lows.get(t)) for t in timeline(last,current,bar_step)]
            if any(low is None for _,low in marks):
                reason = "missing_bar"
                break
            for closed,low in marks:
                if low<floor:
                    if later["state"]=="buy_led" and closed==current:
                        terminal_low=closed
                    elif first_low is None:
                        first_low=closed
            last=current
            if later["state"]=="buy_led":
                end=current
                reason="transition"
                break
        result.append({"origin":start.isoformat(),"reference_low":floor,
            "origin_left_censored":not adjacent, "followed_until":last.isoformat(),
            "transition_at":end.isoformat() if end else None,"status":reason,
            "elapsed_minutes":int((end-start).total_seconds()/60) if end else None,
            "first_new_low_strictly_before_transition":first_low.isoformat() if first_low else None,
            "new_low_on_transition_closing_bar":terminal_low is not None})
    observed = [r for r in result if r["transition_at"] is not None and not r["origin_left_censored"]]
    new_low = sum(r["first_new_low_strictly_before_transition"] is not None for r in observed)
    return result, {"episodes":len(result),"left_censored_origins":sum(r["origin_left_censored"] for r in result),
        "right_censored_no_transition":sum(r["transition_at"] is None for r in result),
        "observed_transitions_known_origin":len(observed),
        "median_elapsed_minutes":median(r["elapsed_minutes"] for r in observed) if observed else None,
        "new_low_before_transition_count":new_low, "new_low_before_transition_rate":new_low/len(observed) if observed else None,
        "new_low_on_transition_closing_bar":sum(r["new_low_on_transition_closing_bar"] for r in observed),
        "strict_new_low_and_transition_ci95":(intervals([[r["first_new_low_strictly_before_transition"] is not None] for r in observed],
            [week(r["origin"]) for r in observed],915) or [None])[0]}


def timeline(start, end, step):
    for i in range((end-start)//step):
        yield start+i*step


def daily_returns(rows, bars):
    by_cutoff = {timestamp(r["cutoff"]):r["state"] for r in rows}
    output=[]
    for row in rows:
        t=timestamp(row["cutoff"])
        for horizon in (1,3,7,15):
            after=t+horizon*DAY
            steps=[by_cutoff.get(t+i*DAY) for i in range(1,horizon+1)]
            complete=all(day in bars for day in timeline(t-DAY,after,DAY)) and after<=EXCLUDED_START
            base=bars[t-DAY]["close"]
            output.append({"cutoff":row["cutoff"],"state":row["state"],"horizon_days":horizon,
                "maturity":after.isoformat(),"return_pct":100*(bars[after-DAY]["close"]/base-1) if complete else None,
                "return_missing": None if complete else "outside_observation_exclusion_or_missing_bar",
                "state_at_maturity":steps[-1],"persistent_through_maturity":
                all(state==row["state"] for state in steps) if None not in steps else None})
    return output


def daily_summary(rows):
    result={}
    for horizon in (1,3,7,15):
        result[str(horizon)]={}
        for state in STATES:
            members=[r for r in rows if r["state"]==state and r["horizon_days"]==horizon]
            priced=[r for r in members if r["return_pct"] is not None]
            persisted=[r for r in members if r["persistent_through_maturity"] is not None]
            values=[r["return_pct"] for r in priced]
            bounds=intervals([[v] for v in values],[week(r["cutoff"]) for r in priced],916)
            pbounds=intervals([[r["persistent_through_maturity"]] for r in persisted],
                              [week(r["cutoff"]) for r in persisted],917)
            result[str(horizon)][state]={"origins":len(members),"priced_n":len(priced),"persistence_n":len(persisted),
                "mean_return_pct":float(np.mean(values)) if values else None,"mean_return_ci95":bounds[0] if bounds else None,
                "median_return_pct":median(values) if values else None,
                "persistence_rate":float(np.mean([r["persistent_through_maturity"] for r in persisted])) if persisted else None,
                "persistence_ci95":pbounds[0] if pbounds else None}
    return result


def main():
    sources={}
    def read(path, commit=BASE, local=True):
        data=subprocess.check_output(["git","show",f"{commit}:{path}"],cwd=ROOT)
        sources[path]={"commit":commit,"sha256":sha256(data).hexdigest()}
        if local:
            assert (ROOT/path).read_bytes()==data
        return data
    def source(relative):
        return read(f"{SHOCK}/{relative}")
    def output(name,obj,compressed=False):
        raw=(json.dumps(obj,ensure_ascii=False,allow_nan=False,indent=None if compressed else 2)+"\n").encode()
        (HERE/name).write_bytes(gzip.compress(raw,mtime=0) if compressed else raw)

    for n in range(1,6):
        source(f"s07_8_{n}/CHECKPOINT.json")
    for rel in ("research_archive/MASTER_RESEARCH_INDEX.md","research_archive/RESEARCH_COLLABORATION_PROTOCOL.md",
                "behavioral/b06/B07_PROTOCOL.md","behavioral/b09_1_3/REPORT.md"):
        source(rel)
    prior="behavioral/b09_1_3/"
    data=json.loads(gzip.decompress(source(prior+"PAIRED_ROWS.json.gz")))
    previous=json.loads(source(prior+"RESULTS.json"))
    filtered,score={},{}

    for width,rows in data.items():
        chosen=[]
        for r in rows:
            if r["split"]!="test":
                continue
            assert timestamp(r["maturity"])<EXCLUDED_START
            f=r["flow_features"]
            assert r["outcomes"]["new_low"]==1-r["outcomes"]["low_holds"]
            assert np.isclose(f["RB"],f["recent_buy"]/f["baseline_buy"]) and np.isclose(f["RS"],f["recent_sell"]/f["baseline_sell"])
            assert np.isclose(f["net_change"],f["buy_change"]+f["sell_reduction_contribution"])
            expected=("unchanged" if abs(f["net_change"])<=1e-9 else "deterioration" if f["net_change"]<0 else
                      "mixed_improvement" if f["buy_change"]>0 and f["sell_reduction_contribution"]>0 else
                      "buy_led" if f["buy_change"]>0 else "sell_easing")
            assert f["state"]==expected
            chosen.append({key:r[key] for key in ("asof","maturity","outcomes","flow_features")} |
                {"probabilities":{k:{name:p[name] for name in ("P0","P3")} for k,p in r["probabilities"].items()}})
        assert len(chosen)==previous[width]["test_n"]
        for target in TARGETS:
            for name in ("P0","P3"):
                score_all=np.mean([(r["probabilities"][target][name]-r["outcomes"][target])**2 for r in chosen])
                assert np.isclose(score_all,previous[width]["outcomes"][target][name]["brier"],rtol=0,atol=1e-12)
        filtered[width]=chosen
        score[width]={state:conditional_metrics([r for r in chosen if r["flow_features"]["state"]==state]) for state in STATES}
        assert sum(row["n"] for row in score[width].values())==len(chosen)
    output("MINUTE_MODEL_ROWS.json.gz",filtered,True)
    output("CONDITIONAL_SCORES.json",score)

    prior2="behavioral/b09_1_2/"
    minute_data=json.loads(gzip.decompress(source(prior2+"MINUTE_DECOMPOSITION.json.gz")))
    original_refs=json.loads(source(prior2+"SOURCE_MANIFEST.json"))
    minute_transitions,minute_meta={},{}
    for market in ("spot","futures"):
        lows={}
        paths={p:ref for p,ref in original_refs.items() if f"/raw/{market}/" in p and p.endswith(".zip")}
        assert len(paths)==82
        for path,ref in paths.items():
            raw=read(path,ref["commit"],False)
            assert sha256(raw).hexdigest()==ref["sha256"]
            with ZipFile(BytesIO(raw)) as archive:
                [member]=archive.namelist()
                for row in csv.reader(StringIO(archive.read(member).decode("utf-8-sig"))):
                    if row[0]=="open_time":
                        continue
                    units=10**6 if int(row[0])>=10**14 else 1000
                    assert int(row[0])%(units*60)==0 and int(row[6])==int(row[0])+units*60-1
                    t=datetime.fromtimestamp(int(row[0])/units,timezone.utc)
                    assert t not in lows and t+MINUTE<=EXCLUDED_START
                    lows[t]=float(row[3])
        assert len(lows)==82*1440
        minute_transitions[market],minute_meta[market]={},{}
        for width,rows in minute_data[market].items():
            detail,summary=transitions(rows,2*int(width)*MINUTE,lows,MINUTE,lambda r:r["evaluation_start"],"asof")
            minute_transitions[market][width],minute_meta[market][width]=detail,summary
    output("MINUTE_TRANSITIONS.json.gz",minute_transitions,True)

    daily_input=json.loads(gzip.decompress(source(prior2+"DAILY_DECOMPOSITION.json.gz")))
    daily_rows,daily_meta={},{}
    for market,data in daily_input.items():
        raw=gzip.decompress(source(f"behavioral/b09_1_1/INPUT_{market.upper()}.csv.gz"))
        bars={timestamp(r["open_utc"]):{"close":float(r["close"]),"low":float(r["low"])}
              for r in csv.DictReader(StringIO(raw.decode()))}
        daily_rows[market],daily_meta[market]={},{}
        for n in (1,3,7,15):
            for m in (30,90,180):
                grid=[r for r in data if (r["eval_days"],r["ref_days"])==(n,m)]
                assert len(grid)==180 and all(timestamp(b["cutoff"])-timestamp(a["cutoff"])==DAY for a,b in zip(grid,grid[1:]))
                paths=daily_returns(grid,bars)
                events,summary=transitions(grid,DAY,{key:bar["low"] for key,bar in bars.items()},DAY,
                    lambda r:(timestamp(r["cutoff"])-n*DAY).isoformat(),"cutoff")
                key=f"{n}d/{m}d"
                daily_rows[market][key]={"outcomes":paths,"transitions":events}
                daily_meta[market][key]={"outcomes":daily_summary(paths),"transition_summary":summary}
    output("DAILY_ROWS.json.gz",daily_rows,True)
    output("DAILY_SUMMARY.json",daily_meta)
    output("MINUTE_TRANSITION_SUMMARY.json",minute_meta)
    output("DEC03_OBSERVATION.json",{"use":"observation_only","original_outcomes":json.loads(source(prior+"DEC03_OBSERVATION.json")),
        "original_flow":json.loads(source(prior2+"DEC03_OBSERVATION.json")),"combined_fit_or_selection":False})
    output("SOURCE_MANIFEST.json",sources)
    print("PASS frozen P0/P3 predictions and pooled Brier identity; all common evaluation rows assigned")
    print("PASS 82 spot/futures dates, original market archives and 180 daily endpoints; right-censoring and December 3 isolation")


if __name__=="__main__":
    main()
