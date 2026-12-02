"""Point-in-time entrypoint for existing ESI3 feature functions; no new formulas."""
import argparse,json
from pathlib import Path
from stage3_features import load,features
from esi3_recovered_parts import pair_rule_matches
from esi3_limited_reconstruction import reaction_inputs
from stage3_extended import inputs,extend
from esi3_rule_adapter import run as evaluate_rules
from recovered_execution_model import imbalance,tangent,num
from recovered_feature_bridge import features as spatial_bridge
import math
def existing_vectors(s,f,d, *, reconstruct_reaction=False):
    i=len(s)-1
    h=[num(r,"high") for r in s];l=[num(r,"low") for r in s];c=[num(r,"close") for r in s]
    tr=[max(h[j]-l[j],abs(h[j]-c[j-1]),abs(l[j]-c[j-1])) if j else h[j]-l[j] for j in range(len(c))]
    atr=sum(tr[i-14:i])/14
    sp=[imbalance(s,j,3) for j in range(len(s))]
    fu=[imbalance(f,j,3) for j in range(len(f))]
    v={}
    for k,a in {"p":[100*math.log(x) for x in c],"s":[100*x for x in sp],"f":[100*x for x in fu]}.items():
        for w in (3,5,7):
            b,acc=tangent(a,i,w);prior,_=tangent(a,i-1,w)
            for name,val in (("slope",b),("acc",acc),("delta",b-prior)):
                v[f"{k}{w}_{name}"]=d*val if math.isfinite(val) else None
    space=spatial_bridge(h,l,c,atr,sp,fu,i,d)
    v.update({k:space[k] for k in ("support","resistance","width","position","spotLead","futureLead")})
    reaction={k:space[k] for k in ("support","resistance","width","position")}
    if reconstruct_reaction:
        reaction = reaction_inputs(c, s, f, atr, d, space)
    return v,reaction

ROOT=Path(__file__).parent
def run(date, *, reconstruct=False):
    s,_=load("binance_spot_daily.csv");f,_=load("binance_futures_daily.csv")
    s=[r for r in s if r["open_utc"][:10]<=date]
    f=[r for r in f if r["open_utc"][:10]<=date]
    if not s or s[-1]["open_utc"][:10]!=date:raise ValueError("Date unavailable")
    oi,fund,_=inputs()
    rows=list(extend(features(s,f),oi,fund))
    # Only identically named existing inputs are passed; no proxy substitutions.
    pair_rules = json.loads((ROOT / "STAGE3_FILTER_REPLAY_20261201.json").read_text())["rules"]
    rule_result={}
    pair_diagnostics = {}
    for d in (-1,1):
        v,reaction=existing_vectors(s,f,d,reconstruct_reaction=reconstruct)
        a=rows[-1].get('oi_eth');b=rows[-4].get('oi_eth')
        reaction['oi3']=100*(a/b-1) if a is not None and b is not None and b>0 else None
        rule_result[str(d)]=evaluate_rules(v,reaction)
        pair_diagnostics[str(d)] = pair_rule_matches(s, f, rows, d, pair_rules, v if reconstruct else None)
    # Both directions are diagnostics, not a selected EWMA signal.
    return {"date":date,"available_utc":rows[-1]["available_utc"],
            "existing_features":rows[-1],
            "rule_result":rule_result,
            "part3_pair_diagnostics":pair_diagnostics,
            "status":"PROVISIONAL_TANGENT_SPACE_CONNECTED",
            "final_prediction":None,
            "blocker":"Canonical PART2-6 rule input adapters and probability execution not connected"}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--date",required=True);a=p.parse_args()
    result=run(a.date)
    out=ROOT/("ESI3_ASOF_"+a.date+".json")
    out.write_text(json.dumps(result,indent=2,allow_nan=False))
    print(json.dumps(result,indent=2,allow_nan=False))
