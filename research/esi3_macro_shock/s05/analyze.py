"""S05 landmark comparisons of later shock retention."""
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import gzip
import json
from math import log, sqrt
from pathlib import Path
import statistics as st

import numpy as np

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent
CUT=datetime.fromisoformat("2026-06-05T00:00:00+00:00")
MIN=timedelta(minutes=1)
H=((15,60),(60,240))
NAMES="ABCDEFG"
MODES=("B_fixed","B_variable")


def read(path):
    return json.loads(path.read_bytes())


def write(name,data):
    (HERE/name).write_text(json.dumps(data,indent=2,allow_nan=False,ensure_ascii=False)+"\n")


def dt(s):
    return datetime.fromisoformat(s)


def market_state(path):
    if not path:
        return "missing"
    current=path[-1]
    if current<0:
        return "reversal"
    if current==0:
        return "baseline"
    if current>.5 and any(0<x<=.5 for x in path[:-1]):
        return "re_expansion"
    if current>1:
        return "expansion"
    return "retained" if current>.5 else "absorption"


def path_until(prices, anchor, limit, base, initial, mode):
    values=[]
    for h in range(5,limit+1):
        p=prices.get(anchor+h*MIN)
        if p is None:
            return []
        ret=100*log(p/base)/initial
        values.append(ret if mode=="B_fixed" else ret*sqrt(6/(h+1)))
    return values


def features(raw,current,direction):
    spot, future, oi = current["market_inputs"]
    return ({"C":[raw],"D":[direction*spot],"E":[direction*future,oi],
             "F":[raw,direction*(spot+future)/2,oi],"G":[raw,direction*(spot+future)/2,oi]}
            if None not in (spot,future,oi) else None)


def event_rows():
    panel={r["event_id"]:r for r in read(PARENT/"s02/evidence_panel.json")}
    data=defaultdict(dict)
    for row in read(PARENT/"s03/event_candidate_rows.json"):
        data[row["event_id"]][row["horizon_min"]]=row
    with gzip.open(PARENT/"s02/minute_paths.jsonl.gz","rt") as stream:
        paths={r["event_id"]:r for r in map(json.loads,stream)}
    rows=[]
    for ident,event in sorted(data.items(),key=lambda pair:pair[1][5]["at"]):
        at=dt(event[5]["at"])
        initial=event[5]["A_signed"]
        if not initial:
            continue
        sign=1 if initial>0 else -1
        path=paths[ident]
        prices={dt(r[0]):r[1][0] if r[1] else None for r in path["rows"]}
        base=panel[ident]["pre_market"]["price"]
        for landmark,maturity in H:
            current,target=event[landmark],event[maturity]
            t1,t2=dt(current["end"]),dt(target["end"])
            assert t1==at+landmark*MIN<t2==at+maturity*MIN
            phase=panel[ident]["intraday"][str(landmark)]
            if phase.get("oi"):
                assert at<=dt(phase["oi"]["observed_at"])<t1
            market=current["market_inputs"]
            initial_market=event[5]["market_inputs"]
            alignment=("conflict" if market[0]*market[1]<0 else "same_sign" if market[0]*market[1]>0
                       else "zero_present") if market[0] is not None and market[1] is not None else "missing"
            partition="holdout" if at>=CUT else "training" if t2<CUT else "purged"
            for mode in MODES:
                first=path_until(prices,at,landmark,base,initial,mode)
                endpoint=path_until(prices,at,maturity,base,initial,mode)
                x=first[-1] if first else None
                y=endpoint[-1] if endpoint else None
                recovery={name:sign*(now-old)<0 if None not in (now,old) else None
                          for name,now,old in zip(("spot","futures"),market[:2],initial_market[:2])}
                values=features(x,current,sign) if x is not None else None
                rows.append({"event_id":ident,"at":at.isoformat(),"family":current["family"],"mode":mode,
                  "input_until":t1.isoformat(),"outcome_at":t2.isoformat(),"landmark":landmark,
                  "maturity":maturity,"partition":partition,"signed_initial_direction":sign,
                  "state_at_input":market_state(first),"observed_state_later":market_state(endpoint),
                  "price_recovering":abs(x)<1 if x is not None else None,
                  "flow_recovering":recovery,"flow_coherence":alignment,"x":values,"y":y,
                  "first_window_start":(dt(current["pre"])-59*MIN).isoformat()})
    return rows


def common(rows):
    selected,cluster,last=[],set(),None
    for row in sorted(rows,key=lambda r:(r["outcome_at"],r["event_id"])):
        day=row["at"][:10]
        if row["x"] is None or row["y"] is None or day in cluster or (
            last and row["first_window_start"]<last):
            continue
        selected.append(row)
        last=row["outcome_at"]
        cluster.add(day)
    return selected


def fit(name,train,offset):
    if len(train)<12:
        raise ValueError("insufficient complete training")
    mat=np.array([r["x"][name] for r in train])
    y=np.array([r["y"]-offset for r in train])
    mean=mat.mean(axis=0)
    std=mat.std(axis=0,ddof=1)
    denom=np.where(std>0,std,1.0)
    x=(mat-mean)/denom
    center=0.0 if name=="G" else y.mean()
    beta=np.linalg.solve(x.T@x+np.eye(x.shape[1]),x.T@(y-center))
    return {"mean":mean.tolist(),"stdev":std.tolist(),"centering_scale":denom.tolist(),
            "intercept":float(center),"beta":beta.tolist(),"offset":offset}


def predict(row,name,param,baseline):
    if name=="A":
        return 1.0
    if name=="B":
        return baseline
    x=(np.array(row["x"][name])-param["mean"])/param["centering_scale"]
    return float(param["offset"]+param["intercept"]+x@np.array(param["beta"]))


def paired_scores(rows):
    compare={}
    for name in NAMES:
        by_id=defaultdict(list)
        base=defaultdict(list)
        for row in rows:
            by_id[row["event_id"]].append(abs(row["errors"][name]))
            base[row["event_id"]].append(abs(row["errors"]["A"]))
        mae=[st.mean(values) for values in by_id.values()]
        differences=np.array([st.mean(v)-st.mean(base[k]) for k,v in by_id.items()])
        ci=None
        if len(mae)>=5:
            rng=np.random.default_rng(505)
            draws=rng.choice(differences,size=(5000,len(differences)),replace=True).mean(axis=1)
            ci=np.quantile(draws,[.025,.975]).tolist()
        compare[name]={"events":len(mae),"endpoint_rows":len(rows),
            "MAE":st.mean(mae) if mae else None,
            "RMSE":sqrt(st.mean(st.mean(e*e for e in values) for values in by_id.values())) if mae else None,
            "paired_delta_vs_A":float(differences.mean()) if mae else None,"paired_delta_ci95":ci}
    return compare


def recovery_summary(rows):
    result={}
    for sign in (-1,1):
        group=[r for r in rows if r["signed_initial_direction"]==sign]
        result[str(sign)]={}
        for key in ("spot","futures"):
            pair=[(r["price_recovering"],r["flow_recovering"][key]) for r in group
                  if None not in (r["price_recovering"],r["flow_recovering"][key])]
            result[str(sign)][key]={"n":len(pair),"agreement":sum(a==b for a,b in pair),
                   "both_recovering":sum(a and b for a,b in pair)}
        result[str(sign)]["flow"] = dict(Counter(r["flow_coherence"] for r in group))
        result[str(sign)]["input_states"] = dict(Counter(r["state_at_input"] for r in group))
    return result


def main():
    rows=event_rows()
    saved=read(PARENT/"s04/model_parameters.json")
    params, predictions, comparisons={},[],{}
    for mode in MODES:
        mode_pred=[]
        params[mode]={}
        for landmark,maturity in H:
            group=[r for r in rows if r["mode"]==mode and r["landmark"]==landmark]
            train=common([r for r in group if r["partition"]=="training"])
            test=common([r for r in group if r["partition"]=="holdout"])
            assert max(dt(r["outcome_at"]) for r in train)<CUT<=min(dt(r["input_until"]) for r in test)
            base=saved[mode]["candidates"]["D_nonlinear"]["knots"][str(maturity)]
            param={name:fit(name,train,base if name=="G" else 0) for name in "CDEFG"}
            params[mode][str(landmark)]={"train_ids":[row["event_id"] for row in train],
                     "max_train_outcome":max(row["outcome_at"] for row in train),"market_models":param,"B":base}
            for row in test:
                values={name:predict(row,name,param.get(name),base) for name in NAMES}
                mode_pred.append(row|{"predictions":values,"errors":{name:row["y"]-v for name,v in values.items()}})
        predictions.extend(mode_pred)
        comparisons[mode]={"pooled":paired_scores(mode_pred),
                "by_landmark":{str(t):paired_scores([r for r in mode_pred if r["landmark"]==t]) for t,_ in H},
                "market_recovery_all":{str(t):recovery_summary([r for r in rows if r["mode"]==mode and r["landmark"]==t])
                                       for t,_ in H},
                "market_recovery_holdout":{str(t):recovery_summary([r for r in mode_pred if r["landmark"]==t]) for t,_ in H}}
    primary=comparisons["B_fixed"]["pooled"]
    chosen=min(NAMES,key=lambda n:primary[n]["MAE"])
    write("landmark_evidence.json",rows)
    write("holdout_predictions.json",predictions)
    write("parameters.json",params)
    write("S05_RESULTS.json",{"comparison":comparisons,"s06_research_candidate":chosen,
                             "operational_adoption":False,"independent_macro_signal":False})
    print(json.dumps({"rows":len(rows),"validation_rows":len(predictions),"primary":primary,"selected":chosen}))


if __name__=="__main__":
    main()
