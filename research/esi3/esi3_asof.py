"""Point-in-time entrypoint for existing ESI3 feature functions; no new formulas."""
import argparse,json
from pathlib import Path
from stage3_features import load,features
from stage3_extended import inputs,extend
from recovered_reaction_rule_runner import combined_evaluate
ROOT=Path(__file__).parent
def run(date):
    s,_=load("binance_spot_daily.csv");f,_=load("binance_futures_daily.csv")
    s=[r for r in s if r["open_utc"][:10]<=date]
    f=[r for r in f if r["open_utc"][:10]<=date]
    if not s or s[-1]["open_utc"][:10]!=date:raise ValueError("Date unavailable")
    oi,fund,_=inputs()
    rows=list(extend(features(s,f),oi,fund))
    return {"date":date,"available_utc":rows[-1]["available_utc"],
            "existing_features":rows[-1],
            "rule_entrypoint":combined_evaluate.__module__+".combined_evaluate",
            "status":"FEATURES_CONNECTED_ONLY",
            "final_prediction":None,
            "blocker":"Canonical PART2-6 rule input adapters and probability execution not connected"}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--date",required=True);a=p.parse_args()
    result=run(a.date)
    out=ROOT/("ESI3_ASOF_"+a.date+".json")
    out.write_text(json.dumps(result,indent=2,allow_nan=False))
    print(json.dumps(result,indent=2,allow_nan=False))
