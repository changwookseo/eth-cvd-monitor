"""S04 observed path fitting. No production integration or causal attribution."""
from collections import defaultdict
from datetime import datetime, timedelta
import gzip
import json
from math import log, sqrt
from pathlib import Path
import statistics as st

import numpy as np

HERE=Path(__file__).resolve().parent
S02=HERE.parent/"s02"
S03=HERE.parent/"s03"
CUT=datetime.fromisoformat("2026-06-05T00:00:00+00:00")
MIN=timedelta(minutes=1)
H=(15,60,240)
MODES=("B_variable","B_fixed","A_raw","C_sensitivity")
MODELS=("A_constant","B_linear","C_exponential","D_nonlinear")
STARTS={180:"2026-06-05",365:"2025-12-02",730:"2024-12-02"}
B_GRID=np.linspace(0,.1,4001)
L_GRID=np.linspace(0,1,4001)


def read(path):
    return json.loads(path.read_bytes())


def dt(text):
    return datetime.fromisoformat(text)


def write(name,value):
    (HERE/name).write_text(json.dumps(value,indent=2,allow_nan=False,ensure_ascii=False)+"\n")


def signed_path(event, raw, mode):
    anchor=dt(event[5]["at"])
    sigma=event[5]["pre_sigma_pct"]
    closes={dt(row[0]):row[1][0] if row[1] is not None else None for row in raw["rows"]}
    base=closes[dt(event[5]["pre"])]
    values=[]
    for minute in range(1,1441):
        end=anchor+minute*MIN
        if closes.get(end) is None:
            break
        price=100*log(closes[end]/base)
        values.append(price/(sigma*sqrt(minute+1)) if mode=="B_variable" else price/(sigma*sqrt(6)))
    return values


def kinetics(values):
    if len(values)<5 or values[4]==0:
        return {"state":"missing_or_zero_initial","observed_until_min":len(values)}
    initial=values[4]
    retention=[(i,v/initial) for i,v in enumerate(values[4:],start=5)]
    peak,peak_ratio=max(retention,key=lambda item:abs(item[1]))
    half=next((i for i,x in retention if abs(x)<=.5),None)
    recover=next((i for i,x in retention if x<=0),None)
    rebound=next((i for i,x in retention if half is not None and i>half and x>.5),None)
    return {"state":"observed","initial":initial,"peak_signed":values[peak-1],"peak_minute":peak,
            "initial_direction_amplified":max(x for i,x in retention)>1,
            "half_elapsed_after_initial_min":(half if half is not None else len(values))-5,
            "half_reached":half is not None,"direction_recovered_or_reversed_min":recover,
            "re_expanded_after_half_min":rebound,"observed_until_min":len(values)}


def km(rows):
    items=[r for r in rows if r["state"]=="observed"]
    counts=defaultdict(lambda:[0,0])
    for row in items:
        counts[row["half_elapsed_after_initial_min"]][0 if row["half_reached"] else 1]+=1
    at_risk=len(items)
    survival=1
    median=None
    curve=[]
    for elapsed,(observed,censored) in sorted(counts.items()):
        survival*=1-observed/at_risk
        if median is None and survival<=.5:
            median=elapsed
        curve.append({"elapsed":elapsed,"at_risk":at_risk,"reached":observed,"censored":censored,"survival":survival})
        at_risk-=observed+censored
    return {"events":len(items),"reached":sum(r["half_reached"] for r in items),
            "right_censored":sum(not r["half_reached"] for r in items),"km_median_minutes":median,
            "amplified":sum(r["initial_direction_amplified"] for r in items),
            "recovered_or_reversed":sum(r["direction_recovered_or_reversed_min"] is not None for r in items),
            "re_expanded":sum(r["re_expanded_after_half_min"] is not None for r in items),
            "peak_minute_median":st.median(r["peak_minute"] for r in items) if items else None,
            "survival_path":curve}


def signal(row,mode):
    if mode=="B_variable":
        return row["B_signed"]
    if mode=="B_fixed":
        return row["A_signed"]/(row["pre_sigma_pct"]*sqrt(6)) if (
            row["A_signed"] is not None and row["pre_sigma_pct"]) else None
    return row["A_signed" if mode=="A_raw" else "C_signed"]


def disjoint_rows(rows,horizon):
    selected,cluster,last=[],set(),None
    for event in sorted(rows,key=lambda r:r["at"]):
        cutoff=dt(event["at"])
        left=dt(event["pre"])-59*MIN
        end=cutoff+horizon*MIN
        key=cutoff.date()
        if key in cluster or (last and left<last):
            continue
        selected.append(event)
        cluster.add(key)
        last=end
    return selected


def fit(train):
    actual=np.array([[r["retention"][h] for h in H] for r in train])
    stencils=(np.maximum(0,1-B_GRID[:,None]*(np.array(H)-5)),
              np.exp(-L_GRID[:,None]*(np.array(H)-5)))
    best=[int(np.argmin(np.mean(np.abs(grid[:,None,:]-actual[None,:,:]),axis=(1,2)))) for grid in stencils]
    return {"A_constant":{},"B_linear":{"beta_per_min":float(B_GRID[best[0]])},
            "C_exponential":{"lambda_per_min":float(L_GRID[best[1]]),
              "model_half_life_min":log(2)/float(L_GRID[best[1]]) if L_GRID[best[1]] else None},
            "D_nonlinear":{"knots":{str(h):float(np.median(actual[:,i])) for i,h in enumerate(H)}|{"5":1.0}}}


def predict(name, params,h):
    if name=="A_constant":
        return 1.0
    if name=="B_linear":
        return max(0,1-params["beta_per_min"]*(h-5))
    if name=="C_exponential":
        return float(np.exp(-params["lambda_per_min"]*(h-5)))
    return params["knots"].get(str(h))


def scores(models,rows,horizons):
    output={}
    detail=[]
    for name,values in models.items():
        event_mae=[]
        errors=defaultdict(list)
        for row in rows:
            points=[]
            for h in horizons:
                expected=predict(name,values,h)
                if expected is None:
                    continue
                actual=row["retention"][h]
                error=actual-expected
                errors[h].append(error)
                points.append(abs(error))
                detail.append({"id":row["id"],"mode":row["mode"],"horizon":h,
                               "function":name,"actual":actual,"fitted_curve":expected,"error":error})
            if points:
                event_mae.append(st.mean(points))
        mean=st.mean(event_mae) if event_mae else None
        output[name]={"n":len(event_mae),"event_equal_mae":mean,"horizons":{
            str(h):{"n":len(err),"mae":st.mean(map(abs,err)),"rmse":sqrt(st.mean(x*x for x in err))}
            for h,err in errors.items()}}
        if name=="A_constant":
            baseline=event_mae
        if len(event_mae)==len(baseline) and event_mae:
            delta=np.array(event_mae)-np.array(baseline)
            rng=np.random.default_rng(463)
            if len(delta)>=5:
                sampled=rng.choice(delta,size=(5000,len(delta)),replace=True).mean(axis=1)
                output[name]["paired_delta_ci95"]=np.quantile(sampled,[.025,.975]).tolist()
            output[name]["paired_delta_vs_A"]=float(delta.mean())
    return output,detail


def main():
    candidates=read(S03/"event_candidate_rows.json")
    events=defaultdict(dict)
    for row in candidates:
        assert row["horizon_min"] not in events[row["event_id"]]
        events[row["event_id"]][row["horizon_min"]]=row
    with gzip.open(S02/"minute_paths.jsonl.gz","rt") as stream:
        raw={row["event_id"]:row for row in map(json.loads,stream)}
    assert len(events)==len(raw)==84
    all_rows,retention_rows=[],[]
    for ident,event in events.items():
        five=event[5]
        row={"id":ident,"family":five["family"],"at":five["at"],"pre":five["pre"],"retention_modes":{}}
        for mode in MODES:
            initial=signal(five,mode)
            trajectory={}
            for h,cell in event.items():
                x=signal(cell,mode)
                trajectory[h]={"value":x,"end":cell["end"],"retention":x/initial
                               if initial and x is not None else None}
            row["retention_modes"][mode]=trajectory
            def qualify(h):
                return trajectory[h]["retention"] is not None
            for group,horizons in (("common_4h",H),("observed_24h",(1440,))):
                end=dt(row["at"])+max(horizons)*MIN
                if end<CUT or dt(row["at"])>=CUT:
                    if all(qualify(h) for h in horizons):
                        retention_rows.append({"id":ident,"at":row["at"],"pre":row["pre"],"mode":mode,
                         "sample":group,"partition":"training" if end<CUT else "holdout",
                         "end":end.isoformat(),"retention":{h:trajectory[h]["retention"] for h in horizons}})
        row["path_metrics"]={mode:kinetics(signed_path(event,raw[ident],mode)) for mode in ("B_fixed","B_variable")}
        for step in event:
            a=row["retention_modes"]["A_raw"][step]["retention"]
            b=row["retention_modes"]["B_fixed"][step]["retention"]
            assert (a is b is None) or abs(a-b)<1e-10
        all_rows.append(row)
    artifacts,params,detail={},{},[]
    for mode in MODES:
        mode_rows=[r for r in retention_rows if r["mode"]==mode]
        train=disjoint_rows([r for r in mode_rows if r["sample"]=="common_4h" and r["partition"]=="training"],240)
        assert train and max(dt(r["end"]) for r in train)<CUT
        fitted=fit(train)
        params[mode]={"training_ids":[r["id"] for r in train],"max_training_end":max(r["end"] for r in train),
                      "candidates":fitted}
        artifacts[mode]={}
        for size,start in STARTS.items():
            keep=[r for r in mode_rows if r["partition"]=="holdout" and r["at"][:10]>=start]
            verification=disjoint_rows([r for r in keep if r["sample"]=="common_4h"],240)
            long=disjoint_rows([r for r in keep if r["sample"]=="observed_24h"],1440)
            fit_score, rows=scores(fitted,verification,H)
            extra, long_rows=scores(fitted,long,(1440,))
            detail.extend({"panel":size,**row} for row in rows+long_rows)
            artifacts[mode][str(size)]={"holdout_4h":fit_score,"24h_extrapolation":extra,
                 "holdout_ids":[r["id"] for r in verification],"holdout_24h_ids":[r["id"] for r in long]}
    # Panels are nested, so use one predeclared holdout to avoid treating the same data as replications.
    selected=min(MODELS,key=lambda model:artifacts["B_fixed"]["180"]["holdout_4h"][model]["event_equal_mae"])
    descriptives={}
    for size,start in STARTS.items():
        rows=[r for r in all_rows if r["at"][:10]>=start]
        # Separate event-level summaries and conservative timing subset. Survival is descriptive.
        independent=disjoint_rows(rows,1440)
        descriptives[str(size)]={"event_rows":len(rows),"nonoverlap_path_events":len(independent),"modes":{}}
        for mode in ("B_fixed","B_variable"):
            descriptives[str(size)]["modes"][mode]={"all":km([r["path_metrics"][mode] for r in independent]),
                  "family":{family:km([r["path_metrics"][mode] for r in independent if r["family"]==family])
                     for family in ("FOMC_statement","CPI","PCE","employment","BOJ")}}
    write("event_paths.json",all_rows)
    write("model_parameters.json",params)
    write("paired_errors.json",detail)
    write("S04_RESULTS.json",{"comparison":artifacts,"descriptive_paths":descriptives,
                "selected_S05_research_candidate":selected,"causal_effect_proven":False,"operational_adoption":False})
    print(json.dumps({"event_rows":len(all_rows),"selection":selected,"paired_errors":len(detail),
          "training_counts":{k:len(v["training_ids"]) for k,v in params.items()},
          "holdout_counts":{k:len(v["180"]["holdout_ids"]) for k,v in artifacts.items()},
          "fixed_holdout":artifacts["B_fixed"]["180"]["holdout_4h"]},ensure_ascii=False))


if __name__=="__main__":
    main()
