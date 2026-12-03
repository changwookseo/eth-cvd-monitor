"""Exploratory P0–P5 comparison using unchanged S07-8-1 labels and frozen logits."""
from collections import Counter, defaultdict
import csv
from datetime import date
import gzip
from hashlib import sha256
from importlib.util import spec_from_file_location, module_from_spec
from io import BytesIO, StringIO
import json
from pathlib import Path
import subprocess
from zipfile import ZipFile

import numpy as np
from scipy.special import expit

HERE = Path(__file__).resolve().parent
SHOCK = HERE.parents[1]
ROOT = HERE.parents[3]
BASE = "f137da6ca5565d522df7562eb3780a805be9e2da"
HORIZONS = (5,15,60,240)
TARGETS = ("low_holds","recovery","low_and_recovery")
BLOCKS = {
    "P0": (), "P1": ("RB","RS"), "P2": ("buy_change","sell_reduction_contribution"),
    "P3": ("decline_run",), "P4": ("RB","RS","buy_change","sell_reduction_contribution"),
    "P5": ("RB","RS","buy_change","sell_reduction_contribution","decline_run"),
}


def load_local(path):
    spec = spec_from_file_location(path.parent.name,path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pair_inputs(bars, stop, horizon, spot, trajectory, attribution):
    start = min(stop-2*horizon, stop-horizon-spot.VOL_MIN-1-trajectory.LOOKBACK)
    required = range(start,stop)
    if any(minute not in bars for minute in required):
        return None
    assert not bars or max(bars) < stop
    window = [spot.metrics(bars,end-horizon,end,bars[end-horizon-1][3])
              for end in range(stop-trajectory.LOOKBACK,stop+1)]
    if any(row["C"] is None for row in window):
        return None
    # Original S07-8-3 B rule on each horizon's standardized downside shock.
    downside = [-row["C"] for row in window]
    run = trajectory.trailing_run(np.diff(downside),-1)
    previous = attribution.total(bars,stop-2*horizon,stop-horizon)
    current = {key:window[-1][key] for key in ("buy_eth","sell_eth")}
    f = attribution.combine(previous,current)
    if any(f[key] is None for key in ("RB","RS")):
        return None
    for ratio, change, current_key in (("RB","buy_change","recent_buy"),("RS","sell_volume_change","recent_sell")):
        np.testing.assert_allclose(f[change],f[current_key]*(1-1/f[ratio]),rtol=1e-9,atol=1e-8)
    return start,window[-1],f | {"decline_run":run}


def bootstrap(weeks, seed):
    keys = sorted(set(weeks))
    if len(keys)<5:
        return []
    indexes = [np.array([i for i,item in enumerate(weeks) if item==key]) for key in keys]
    draws = np.random.default_rng(seed).integers(len(keys),size=(10000,len(keys)))
    return [np.concatenate([indexes[i] for i in draw]) for draw in draws]


def ci(values, samples):
    return np.quantile([np.mean(values[index]) for index in samples],[.025,.975]).tolist() if samples else None


def measure(p, y, reference, draws):
    hit = (p>=.5)==y
    ref_hit = (reference>=.5)==y
    error = (p-y)**2
    delta = error-(reference-y)**2
    return {"n":len(y),"observed_rate":float(y.mean()),"predicted_positive_rate":float(np.mean(p>=.5)),
        "observed_rate_ci95":ci(y,draws),
        "accuracy":float(hit.mean()),"accuracy_ci95":ci(hit,draws),"brier":float(error.mean()),
        "brier_ci95":ci(error,draws),"brier_delta_P0":float(delta.mean()),"brier_delta_P0_ci95":ci(delta,draws),
        "accuracy_delta_P0_ci95":ci(hit.astype(int)-ref_hit,draws),
        "errors_increased":int(np.sum(ref_hit & ~hit)),"errors_reduced":int(np.sum(~ref_hit & hit))}


def main():
    sources={}
    def read(path,commit=BASE):
        if isinstance(path,Path):
            path=path.relative_to(ROOT).as_posix()
        raw=subprocess.check_output(["git","show",f"{commit}:{path}"],cwd=ROOT)
        sources[path]={"commit":commit,"sha256":sha256(raw).hexdigest()}
        return raw

    def local(path):
        raw=read(path)
        assert raw==path.read_bytes()
        return raw

    def dump(name,obj,compress=False):
        data=(json.dumps(obj,allow_nan=False,ensure_ascii=False,indent=None if compress else 2)+"\n").encode()
        (HERE/name).write_bytes(gzip.compress(data,mtime=0) if compress else data)

    for n in range(1,6):
        for file in ("analyze.py","CHECKPOINT.json"):
            local(SHOCK/f"s07_8_{n}"/file)
    for stage in ("b09_1","b09_1_1","b09_1_2"):
        local(SHOCK/"behavioral"/stage/"REPORT.md")
    local(SHOCK/"behavioral/b06/B07_PROTOCOL.md")
    local(SHOCK/"research_archive/MASTER_RESEARCH_INDEX.md")
    trajectory=load_local(SHOCK/"s07_8_3/analyze.py")
    spot,prior=trajectory.spot,trajectory.prior
    attribution_path=SHOCK/"behavioral/b09_1_2/calculate.py"
    local(attribution_path)
    attribution=load_local(attribution_path)
    manifest=json.loads(local(SHOCK/"s07_8_1/sources.json"))
    frozen=json.loads(local(SHOCK/"s07_8_1/results.json"))["horizons"]
    candles={}
    for source in manifest["archives"]:
        raw=read("research/esi3_macro/"+source["path"],manifest["baseline_commit"])
        assert sha256(raw).hexdigest()==source["sha256"]
        with ZipFile(BytesIO(raw)) as archive:
            [member]=archive.namelist()
            day=member.removeprefix("ETHUSDT-1m-").removesuffix(".csv")
            assert day not in candles and day<"2026-12-02"
            records=[spot.normalize(row) for row in csv.reader(StringIO(archive.read(member).decode("utf-8-sig")))]
            assert len(dict(records))==len(records)==1440
            candles[day]=dict(records)
    assert len(candles)==82
    archive=local(SHOCK/"s07_8_1/samples.jsonl.gz")
    original=defaultdict(list)
    for line in gzip.decompress(archive).splitlines():
        row=json.loads(line)
        if row["horizon_min"] in HORIZONS:
            original[row["horizon_min"]].append(row)
    output,results,exclusions={}, {}, {}
    for h in HORIZONS:
        packed=[]
        removed=Counter()
        previous_end=None
        for row in original[h]:
            assert row["day"]<"2026-12-03"
            if not row["eligible"]:
                removed["original_price_defense_filter"]+=1
                continue
            stop=spot.open_minute(row["asof"])
            end=spot.open_minute(row["maturity"])
            dependency=min(stop-2*h,stop-h-spot.VOL_MIN-1-trajectory.LOOKBACK)
            if previous_end is not None and dependency<previous_end:
                removed["overlapping_extended_dependency"]+=1
                continue
            candidate=candles[row["day"]]
            past={i:candidate[i] for i in range(dependency,stop) if i in candidate}
            evidence=pair_inputs(past,stop,h,spot,trajectory,attribution)
            if evidence is None:
                removed["incomplete_prefix_or_undefined_ratio"]+=1
                continue
            start,current,features=evidence
            assert end-stop==h and start==dependency
            for key in ("buy_eth","sell_eth","C","A","imbalance","sigma","prior_return"):
                assert current[key]==row[key], (h,key,row["asof"])
            assert row["low_and_recovery"]==int(row["low_holds"] and row["recovery"])
            packed.append({"asof":row["asof"],"history_start":spot.utc(start),"maturity":row["maturity"],
                "day":row["day"],"split":row["split"],"price_inputs":current,"flow_features":features,
                "outcomes":{key:row[key] for key in TARGETS}|{"new_low":1-row["low_holds"]},
                "probabilities":{},"original":row})
            previous_end=end
        exclusions[str(h)]={"source_rows":len(original[h]),"removed":dict(removed)}
        assert len(packed)+sum(removed.values())==len(original[h])
        train,test=([r for r in packed if r["split"]==name] for name in ("train","test"))
        assert max(r["maturity"] for r in train) < min(r["history_start"] for r in test)
        weeks=[date.fromisoformat(r["day"]).isocalendar()[:2] for r in test]
        draws=bootstrap(weeks,13000+h)
        table={"train_n":len(train),"test_n":len(test),"test_weeks":len(set(weeks)),"outcomes":{}}
        for target in TARGETS:
            y=np.array([r["outcomes"][target] for r in test])
            y_train=np.array([r["outcomes"][target] for r in train])
            reference_train=prior.frozen_logits([r["original"] for r in train],frozen[str(h)],target)
            reference_test=prior.frozen_logits([r["original"] for r in test],frozen[str(h)],target)
            models={}
            for name,columns in BLOCKS.items():
                if columns:
                    x=np.array([[r["flow_features"][k] for k in columns] for r in train])
                    z=np.array([[r["flow_features"][k] for k in columns] for r in test])
                    center,scale=x.mean(0),x.std(0)
                    keep=scale>0
                    coef=prior.fit_offset((x[:,keep]-center[keep])/scale[keep],reference_train,y_train)
                    p=expit(reference_test+(z[:,keep]-center[keep])/scale[keep] @ coef)
                    fitted={"columns":[c for c,k in zip(columns,keep) if k],"coef":coef.tolist(),
                            "means":center[keep].tolist(),"scales":scale[keep].tolist()}
                else:
                    p=expit(reference_test)
                    fitted=None
                models[name]=measure(p,y,expit(reference_test),draws)|{"offset":fitted}
                for r,value in zip(test,p,strict=True):
                    r["probabilities"].setdefault(target,{})[name]=float(value)
                if target=="low_holds":
                    table["outcomes"].setdefault("new_low",{})[name]=models[name] | {
                        "observed_rate":1-models[name]["observed_rate"],
                        "predicted_positive_rate":1-models[name]["predicted_positive_rate"],
                        "observed_rate_ci95":[1-v for v in reversed(models[name]["observed_rate_ci95"])] if draws else None,
                        "offset":None,"derived_from":"complement_of_low_holds_same_threshold_ties"}
                    for r,value in zip(test,p,strict=True):
                        r["probabilities"].setdefault("new_low",{})[name]=float(1-value)
            table["outcomes"][target]=models
        for item in packed:
            del item["original"]
        results[str(h)]=table
        output[str(h)]=packed

    live=json.loads(local(SHOCK/"s07_8_1/live_observation.json"))
    raw=local(SHOCK/"s07_8_1/live_ohlcv_raw.json")
    assert sha256(raw).hexdigest()==live["sha256"]
    observed=dict(spot.normalize(row) for row in json.loads(raw))
    trough=spot.open_minute(live["trough_at"])
    separate={}
    for h in HORIZONS:
        missing=[spot.utc(i) for i in range(trough,trough+h) if i not in observed]
        if missing:
            separate[str(h)]={"status":"unobserved_post_trough_minutes","missing_minutes":len(missing)}
            continue
        original_window=live["snapshots"][str(h)]
        after=range(trough,trough+h)
        hold=min(observed[i][2] for i in after)>=original_window["low"]
        rebound=observed[trough+h-1][3]>original_window["price_end"]
        separate[str(h)]={"status":"observation_only","low_holds":hold,"new_low":not hold,
                          "recovery":rebound,"low_and_recovery":hold and rebound,"ends_at":spot.utc(trough+h)}
    dump("DEC03_OBSERVATION.json",{"selected_trough":live["trough_at"],"first_observed_at":live["request"]["observed_at"],
                                  "no_fit_or_selection":True,"outcomes":separate})
    dump("PAIRED_ROWS.json.gz",output,True)
    dump("RESULTS.json",results)
    dump("EXCLUSIONS.json",exclusions)
    dump("SOURCE_MANIFEST.json",sources)
    print("PASS verified original P0 logits, completed-only rows, source label alignment, ratios/contributions identity")
    print("PASS common chronological sample by horizon:",[(h,r["train_n"],r["test_n"]) for h,r in results.items()])
    print("PASS 82 source dates; 98 unavailable not imputed; December 3 separate, zero independent cohorts")


if __name__=="__main__":
    main()
