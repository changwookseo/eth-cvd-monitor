"""Evaluate the archived daily support distance against fixed 15-minute A/B."""
from bisect import bisect_right
from collections import Counter
import csv
from datetime import date, timedelta
import gzip
import importlib.util
import io
import json
from math import isclose
from pathlib import Path

import numpy as np
from scipy.special import expit

HERE = Path(__file__).resolve().parent
SHOCK = HERE.parent
S3 = "244cfea4a80e188299467458658f34ac32c1662d"
CANONICAL = "518d25da5813fc66b7fec70def22da58f7aeaed7"
TARGET_COMMIT = "4d338ed2f1e9c88612a20b82ac97ac12920433ca"
ESI3_PATH = "research/esi3/"
TARGETS = "PART6_1_TARGET_LEVELS_20261201.json"
CANDIDATES = {"C":"A","D":"A","E":"B","F":"B","G":"B"}
BLOCKED = {"D","F","G"}
FAMILY = len(CANDIDATES)*2*3


def import_source(path):
    spec = importlib.util.spec_from_file_location("shock83",path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


s3 = import_source(SHOCK/"s07_8_3/analyze.py")
prior = s3.prior
spot = s3.spot


def preserve_inputs():
    lineage = s3.frozen_sources()
    files = ("analyze.py","CHECKPOINT.json","REPORT.md","results.json","linked_samples.json.gz",
             "predictions.json","source_manifest.json")
    hashes = {}
    for name in files:
        path = SHOCK/"s07_8_3"/name
        raw = prior.git_show(S3,str(path.relative_to(prior.ROOT)))
        assert path.read_bytes()==raw
        hashes[name] = prior.digest(raw)
    lineage["S07-8-3"] = {"commit":S3,"sha256":hashes}
    return lineage


def canonical_sources():
    archive = {}
    names = ("ETH_ESI_3_CANONICAL.md","SPACE_FUNCTION_RESUME_CHECKPOINT.md",
             "SPATIAL_PIVOT_REPLAY.json","PART4_5_SPACE_20261201.json",
             "PART5_1_SPACE_DERIVATIVE_JOIN_20261201.json",TARGETS,"esi3_recovered_parts.py",
             "PART5_2_3_TOUCH_BREAK_LINK_20261201.json","PART6_2_TARGET_TOUCH_20261201.json")
    for name in names:
        archive[name] = prior.git_show(CANONICAL,ESI3_PATH+name)
    assert archive[TARGETS]==prior.git_show(TARGET_COMMIT,ESI3_PATH+TARGETS)
    daily = prior.git_show(prior.ESI3,ESI3_PATH+"data/binance_spot_daily.csv")
    files = {name:{"commit":CANONICAL,"path":ESI3_PATH+name,"sha256":prior.digest(raw)}
             for name,raw in archive.items()}
    files["daily"] = {"commit":prior.ESI3,"path":ESI3_PATH+"data/binance_spot_daily.csv",
                      "sha256":prior.digest(daily)}
    return json.loads(archive[TARGETS]),list(csv.DictReader(io.StringIO(daily.decode()))),files


def daily_levels(source, daily):
    index = {r["open_utc"][:10]:i for i,r in enumerate(daily)}
    close,low,high = ([float(r[k]) for r in daily] for k in ("close","low","high"))
    tr = [high[i]-low[i] if i==0 else max(high[i]-low[i],abs(high[i]-close[i-1]),abs(low[i]-close[i-1]))
          for i in range(len(daily))]
    ordered = []
    for row in source["rows"]:
        if row["date"] not in index:
            continue
        i = index[row["date"]]
        assert close[i]==row["close"] and isclose(sum(tr[i-14:i])/14,row["atr"],abs_tol=1e-10)
        support = row["down"][0] if row["down"] else None
        confirmed = []
        if support:
            assert support["level"]<row["close"]
            assert isclose((row["close"]-support["level"])/row["atr"],support["atr"],abs_tol=1e-12)
            for pivot in support["pivots"]:
                j = index[pivot["date"]]
                side = low if pivot["type"]=="low" else high
                segment = side[j-5:j+6]
                assert 0<i-j<=180 and j+5<i
                assert support["level"]==side[j]==(min(segment) if side is low else max(segment))
                confirmed.append({"date":pivot["date"],"type":pivot["type"],
                                  "confirmed_at":daily[j+5]["close_available_not_before_utc"]})
        ordered.append({
            "daily_origin":row["date"],"available_at":daily[i]["close_available_not_before_utc"],
            "daily_close":row["close"],"prior_atr14":row["atr"],"pivots":confirmed,
            "support_present_in_prior_nearest":None if support is None else support["level"] in row["priorNearest"],
            "support_level":None if support is None else support["level"],
            "support_distance_atr":None if support is None else support["atr"],
        })
    ordered.sort(key=lambda row:row["available_at"])
    assert len(ordered)==len({r["available_at"] for r in ordered})
    return ordered


def connect(rows, daily, bars):
    caps = [r["available_at"] for r in daily]
    result = []
    for row in rows:
        slot = bisect_right(caps,row["asof"])-1
        level = daily[slot] if slot>=0 and caps[slot][:10]==row["day"] else None
        if level:
            assert level["available_at"]<=row["asof"]
            assert all(p["confirmed_at"]<level["available_at"] for p in level["pivots"])
        cutoff = spot.open_minute(row["asof"])
        candles = bars[date.fromisoformat(row["day"])]
        early_low = min(candles[t][2] for t in range(cutoff-10,cutoff-5))
        late_low = min(candles[t][2] for t in range(cutoff-5,cutoff))
        assert row["future_low"] is not None and int(row["future_low"]>=row["low"])==row["low_holds"]
        result.append(row | {"original_daily_support":level,
          "support_distance_atr":level["support_distance_atr"] if level else None,
          "prior_5m_low":early_low,"last_5m_low":late_low,
          "precut_lower_low":late_low<early_low,"retest":None})
    return result


def base_logits(rows,frozen,b_fit,outcome):
    a = prior.frozen_logits(rows,frozen,outcome)
    x = np.array([r["decline_run"] for r in rows])
    x = (np.clip(x,b_fit["clip"][0][0],b_fit["clip"][1][0])-b_fit["center"][0])/b_fit["scale"][0]
    return {"A":a,"B":a+x*b_fit["coefficients"][0]}


def baseline_summary(probabilities,y):
    brier,loss,wrong = s3.metrics(probabilities,y)
    return {"brier":float(brier.mean()),"logloss":float(loss.mean()),"errors":int(wrong.sum())}


def compare(train,test,frozen,saved,responses):
    assert max(r["maturity"] for r in train)<=min(r["extended_input_start"] for r in test)
    test_weeks,interval = s3.bootstrap(test,15)
    xt,xv = (np.array([[r["support_distance_atr"]] for r in group]) for group in (train,test))
    bounds = np.quantile(xt,[.01,.99],axis=0)
    xt,xv = (np.clip(x,*bounds) for x in (xt,xv))
    mu,scale = xt.mean(),xt.std()
    if scale==0:
        scale = 1.
    xt,xv = (x-mu for x in (xt,xv))
    xt,xv = xt/scale,xv/scale
    stats,predictions = {},[]
    for outcome in s3.OUTCOMES:
        b_fit = saved[outcome]["B"]["fit"]
        eta0,eta1 = (base_logits(r,frozen,b_fit,outcome) for r in (train,test))
        expected = np.array([[responses[r["asof"],outcome][k] for k in ("A","B")] for r in test])
        assert np.allclose(np.c_[expit(eta1["A"]),expit(eta1["B"])],expected,rtol=0,atol=1e-12)
        y0,y1 = (np.array([r[outcome] for r in group]) for group in (train,test))
        probs = {k:expit(eta) for k,eta in eta1.items()}
        table = {k:baseline_summary(p,y1) for k,p in probs.items()}
        for model,base in CANDIDATES.items():
            if model in BLOCKED:
                table[model] = {"status":"unscored","reason":"original repeat-low test unavailable"}
                continue
            w = prior.fit_offset(xt,eta0[base],y0)
            p = probs[model] = expit(eta1[base]+xv@w)
            losses,logloss,wrong = s3.metrics(p,y1)
            table[model] = baseline_summary(p,y1) | {
                "fit":{"base":base,"weights":w.tolist(),"clip":bounds.tolist(),"center":float(mu),"scale":float(scale)},
                "paired":{}}
            for against in ("A","B"):
                bl,blog,bwrong = s3.metrics(probs[against],y1)
                d = losses-bl
                table[model]["paired"][against] = {
                    "brier_delta":float(d.mean()),"ci95":interval(d,.05),
                    "familywise_ci95":interval(d,.05/FAMILY),
                    "logloss_delta":float((logloss-blog).mean()),
                    "correct_to_wrong":int((~bwrong & wrong).sum()),
                    "wrong_to_correct":int((bwrong & ~wrong).sum())}
        stats[outcome] = table | {"actual_rate":float(y1.mean())}
        for i,row in enumerate(test):
            predictions.append({"asof":row["asof"],"maturity":row["maturity"],"outcome":outcome,
                                "actual":int(y1[i]),**{k:float(p[i]) for k,p in probs.items()}})
    return {"scores":stats,"test_weeks":test_weeks},predictions


def study_cases(rows):
    cases = []
    for r in rows:
        if r["decline_run"]>0:
            cases.append({"asof":r["asof"],"maturity":r["maturity"],"decline_run":r["decline_run"],
                          "precut_lower_low":r["precut_lower_low"],"prior_5m_low":r["prior_5m_low"],
                          "last_5m_low":r["last_5m_low"],"low":r["low"],"future_low":r["future_low"],
                          "result":"low_held" if r["low_holds"] else "lower_low_after_cutoff",
                          "recovery":r["recovery"]})
    counts = Counter((r["precut_lower_low"],r["result"]) for r in cases)
    return cases,{f"precut_lower_low={k},{outcome}":n for (k,outcome),n in sorted(counts.items())}


def main():
    lineage = preserve_inputs()
    targets,daily,provenance = canonical_sources()
    levels = daily_levels(targets,daily)
    with gzip.open(SHOCK/"s07_8_3/linked_samples.json.gz","rt") as file:
        rows = [r for r in json.load(file) if r["horizon_min"]==15]
    assert len({r["asof"] for r in rows})==len(rows)
    ordered = sorted(rows,key=lambda r:r["asof"])
    assert all(a["maturity"]<=b["extended_input_start"] for a,b in zip(ordered,ordered[1:]))
    assert all("2026-06-05"<=r["day"]<"2026-12-02" for r in rows)
    bars,archives,issues = spot.archive_data()
    frozen_raw = prior.read(SHOCK/"s07_8_1/sources.json")["archives"]
    assert {x["path"]:x["sha256"] for x in archives}=={x["path"]:x["sha256"] for x in frozen_raw}
    linked = connect(rows,levels,bars)
    train,test = ([r for r in linked if r["split"]==role and r["support_distance_atr"] is not None]
                  for role in ("train","test"))
    frozen = prior.read(SHOCK/"s07_8_1/results.json")["horizons"]["15"]
    saved = prior.read(SHOCK/"s07_8_3/results.json")["horizons"]["15"]["scores"]
    responses = {(r["asof"],r["outcome"]):r for r in prior.read(SHOCK/"s07_8_3/predictions.json")
                 if r["horizon_min"]==15}
    result,predictions = compare(train,test,frozen,saved,responses)
    cases,counts = study_cases(test)
    joint = result["scores"]["low_and_recovery"]
    advance = [candidate for candidate in ("C","E") if all(
        joint[candidate]["paired"][base]["familywise_ci95"] is not None
        and joint[candidate]["paired"][base]["familywise_ci95"][1]<0 for base in ("A","B"))]
    assert all(r["original_daily_support"]["support_present_in_prior_nearest"] for r in train+test)
    result.update({"selected_support_matches_prior_nearest":len(train)+len(test),"train":len(train),"test":len(test),"daily_origins_test":len({r["original_daily_support"]["daily_origin"] for r in test}),
                   "missing_support":sum(r["support_distance_atr"] is None for r in linked),"missing_retest":len(linked),
                   "space_reference_agreement":targets["comparison"],"heldout_reused":True,
                   "family_size":FAMILY,"easing_case_counts":counts,"forward":advance,
                   "reference_retained":["A","B"],"dec03_excluded":True,"adopted":[]})
    for name,data in {
        "results.json":result,"predictions.json":predictions,"easing_cases.json":cases,"input_errors.json":issues,
        "source_manifest.json":{"lineage":lineage,"canonical_sources":provenance,"spot_archives":archives,
          "support_originating_commit":TARGET_COMMIT,"retest_status":"No equivalent executable repeated-low rule found",
          "live_snapshot":"../s07_8_1/live_observation.json"},
    }.items():
        (HERE/name).write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
    included = ("asof","maturity","split","low","future_low","low_holds","recovery","low_and_recovery","decline_run",
                "original_daily_support","support_distance_atr","precut_lower_low","prior_5m_low","last_5m_low","retest")
    (HERE/"matched_samples.json.gz").write_bytes(gzip.compress(
        json.dumps([{k:r[k] for k in included} for r in linked],allow_nan=False).encode(),mtime=0))
    print(f"PASS frozen A/B, raw SHA, daily target confirmations, cutoff and heldout | train={len(train)} test={len(test)}")
    print("easing:",counts)
    print("forward:",advance)


if __name__ == "__main__":
    main()
