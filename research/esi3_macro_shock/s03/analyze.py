"""Phase-specific observed impact candidates on the frozen S02 evidence."""
from collections import defaultdict
from datetime import datetime, timedelta
import gzip
from hashlib import sha256
import json
from math import isfinite, log, sqrt, tanh
from pathlib import Path
import statistics as st

from scipy.stats import t as t_dist

HERE=Path(__file__).resolve().parent
S02=HERE.parent/"s02"
MIN=timedelta(minutes=1)
WINDOWS={180:"2026-06-05",365:"2025-12-02",730:"2024-12-02"}
HORIZONS=(5,15,60,240,1440)
HOLDOUT=datetime.fromisoformat("2026-06-05T00:00:00+00:00")


def dt(text):
    return datetime.fromisoformat(text)


def write(name,value):
    (HERE/name).write_text(json.dumps(value,indent=2,ensure_ascii=False,allow_nan=False)+"\n")


def summarize(values):
    vals=[v for v in values if v is not None]
    n=len(vals)
    mean=st.mean(vals) if n else None
    variance=st.variance(vals) if n>1 else None
    margin=float(t_dist.ppf(.975,n-1))*sqrt(variance/n) if n>=5 else None
    return {"n":n,"missing":len(values)-n,"mean":mean,"median":st.median(vals) if n else None,
            "sample_variance":variance,"mean_ci95_t_descriptive":[mean-margin,mean+margin] if margin is not None else None}


def direction(x):
    return (x>0)-(x<0) if x is not None else None


def ratio(bars):
    if not bars or any(r is None for r in bars):
        return None
    volume=sum(row[1] for row in bars)
    return sum(2*row[2]-row[1] for row in bars)/volume if volume>0 else None


def calculate(event, path):
    anchor=dt(event["actual_release_at"])
    pre=dt(event["join"]["pre_cutoff_utc"])
    minute={dt(r[0]):r[1:] for r in path["rows"]}
    assert len(minute)==len(path["rows"]) and pre<anchor
    previous=[minute.get(pre-i*MIN,(None,None))[0] for i in reversed(range(60))]
    assert all(pre-i*MIN<anchor for i in range(60))
    if all(previous):
        prices=[row[0] for row in previous]
        s=st.stdev(100*log(b/a) for a,b in zip(prices,prices[1:]))
    else:
        s=None
    base=event["pre_market"]["price"]
    initial=event["intraday"]["5"]["price"]
    initial=100*log(initial/base) if initial is not None else None
    rows=[]
    for h in HORIZONS:
        target=event["intraday"][str(h)]
        end=dt(target["end"])
        assert end==anchor+h*MIN
        price=target["price"]
        a=100*log(price/base) if price is not None else None
        b=a/(s*sqrt(h+1)) if a is not None and s and s>0 else None
        bars=[minute.get(anchor+i*MIN,(None,None)) for i in range(1,h+1)]
        spot,future=(ratio([bar[j] for bar in bars]) for j in (0,1))
        oi,old=target["oi"],event["pre_market"]["oi"]
        if oi and old:
            assert dt(old["observed_at"])<anchor<=dt(oi["observed_at"])<end
        oi_delta=100*log(oi["oi_eth"]/old["oi_eth"]) if (
            oi and old and oi["oi_eth"]>0 and old["oi_eth"]>0) else None
        peak,amplification,reversal=None,None,None
        complete=all(bar[0] for bar in bars)
        if complete:
            values=[100*log(bar[0][0]/base) for bar in bars]
            peak=max(values,key=abs)
            initial_sign=direction(initial)
            if initial_sign:
                amplification=max(initial_sign*v for v in values)/abs(initial)
                reversal=next((i for i,v in enumerate(values[5:],start=6) if direction(v)==-initial_sign),None)
        split="verification" if anchor>=HOLDOUT else "training" if end<HOLDOUT else "purged"
        rows.append({"event_id":event["event_id"],"family":event["family"],"at":anchor.isoformat(),
                     "event_cluster":event["cluster_utc_day"],"pre":pre.isoformat(),"end":end.isoformat(),
                     "horizon_min":h,"partition":split,"pre_normalization_last_bar":pre.isoformat(),
                     "pre_sigma_pct":s,"pre_returns_n":59 if s is not None else 0,
                     "s02_simple_return_pct":target["return_pct"],"initial_5m_signed":initial,
                     "A_signed":a,"B_signed":b,"C_signed":None,"market_inputs":[spot,future,oi_delta],
                     "A":abs(a) if a is not None else None,"B":abs(b) if b is not None else None,"C":None,
                     "direction":direction(a),"full_post_path":complete,
                     "max_path_signed":peak,"initial_direction_amplification_ratio":amplification,
                     "first_opposite_minute":reversal,"surprise":None})
    return rows


def dedup(rows):
    last,clusters,selected=None,set(),[]
    for row in sorted(rows,key=lambda r:(r["end"],r["event_id"])):
        start=dt(row["pre"])-59*MIN
        if (last is not None and start<last) or row["event_cluster"] in clusters:
            continue
        selected.append(row)
        last=dt(row["end"])
        clusters.add(row["event_cluster"])
    return selected


def fit(rows):
    complete=[r for r in rows if r["partition"]=="training" and r["B_signed"] is not None
              and all(v is not None for v in r["market_inputs"])]
    pool=dedup(complete)
    if len(pool)<12:
        return {"state":"insufficient_complete_training","train_n":len(pool)}
    x=[r["B_signed"] for r in pool]
    if st.variance(x)==0:
        return {"state":"zero_price_variance","train_n":len(pool)}
    params=[]
    for vector in zip(*(r["market_inputs"] for r in pool)):
        slope,intercept=st.linear_regression(x,vector)
        residual=[y-(intercept+slope*z) for z,y in zip(x,vector)]
        sd=st.stdev(residual)
        if sd<=0 or not isfinite(sd):
            return {"state":"zero_residual_scale","train_n":len(pool)}
        params.append({"intercept":intercept,"slope":slope,"sd":sd})
    return {"state":"training_frozen","train_n":len(pool),"max_training_end":max(r["end"] for r in pool),
            "training_ids":[r["event_id"] for r in pool],"params":params}


def apply(row, fit_result):
    b=row["B_signed"]
    if fit_result["state"]!="training_frozen" or b is None or None in row["market_inputs"]:
        return
    if row["partition"]=="purged":
        return
    z=[(y-params["intercept"]-params["slope"]*b)/params["sd"]
       for y,params in zip(row["market_inputs"],fit_result["params"])]
    block=(direction(b)*(z[0]+z[1])/2+z[2])/2
    score=b*(1+.25*tanh(block))
    row.update(C_signed=score,C=abs(score),C_market_block=block)


def evaluate(rows):
    result={}
    for panel,begin in WINDOWS.items():
        result[str(panel)]={}
        for h in HORIZONS:
            kept=dedup([r for r in rows if r["horizon_min"]==h and r["at"][:10]>=begin and r["partition"]!="purged"])
            levels={"all":kept}
            levels.update({part:[r for r in kept if r["partition"]==part] for part in ("training","verification")})
            record={}
            for label,subset in levels.items():
                common=[r for r in subset if None not in (r["A"],r["B"],r["C"])]
                record[label]={"rows":len(subset),"ids":[r["event_id"] for r in subset],
                    "candidates":{key:summarize([r[key] for r in subset]) for key in ("A","B","C")},
                    "common_sample":{key:summarize([r[key] for r in common]) for key in ("A","B","C")},
                    "directions":{str(x):sum(r["direction"]==x for r in subset) for x in (-1,0,1)},
                    "path_complete":sum(r["full_post_path"] for r in subset),
                    "path_reversals":sum(r["first_opposite_minute"] is not None for r in subset),
                    "peak":summarize([abs(r["max_path_signed"]) if r["max_path_signed"] is not None else None for r in subset]),
                    "amplification":summarize([r["initial_direction_amplification_ratio"] for r in subset]),
                    "families":{name:{key:summarize([r[key] for r in subset if r["family"]==name])
                                  for key in ("A","B","C")} for name in ("FOMC_statement","CPI","PCE","employment","BOJ")}}
            result[str(panel)][str(h)]=record
    return result


def main():
    evidence=json.loads((S02/"evidence_panel.json").read_bytes())
    with gzip.open(S02/"minute_paths.jsonl.gz","rt") as stream:
        paths={item["event_id"]:item for item in map(json.loads,stream)}
    assert len(paths)==len(evidence)==84
    rows=[row for event in evidence for row in calculate(event,paths[event["event_id"]])]
    params={str(h):fit([r for r in rows if r["horizon_min"]==h]) for h in HORIZONS}
    for row in rows:
        apply(row,params[str(row["horizon_min"])])
        assert direction(row["C_signed"])==row["direction"] or row["C_signed"] is None
        assert row["surprise"] is None
        assert dt(row["pre_normalization_last_bar"])<dt(row["at"])
    results=evaluate(rows)
    holdout=results["180"]["5"]["verification"]
    assert holdout["rows"]>0
    share=holdout["candidates"]["B"]["n"]/holdout["rows"]
    selection={"candidate_for_S04":"B" if share>=.90 else "A","verification_5m_B_coverage":share,
               "benchmark":"A","C_role":"sensitivity_only","operational_adoption":False}
    write("event_candidate_rows.json",rows)
    write("training_parameters.json",params)
    write("S03_RESULTS.json",{"windows":results,"selection":selection})
    print(json.dumps({"rows":len(rows),"split":{p:sum(r["partition"]==p for r in rows) for p in (
        "training","verification","purged")},"fit_counts":{h:v["train_n"] for h,v in params.items()},
        "selection":selection},ensure_ascii=False))


if __name__=="__main__":
    main()
