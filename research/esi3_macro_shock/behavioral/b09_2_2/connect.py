"""Connect one preserved official minute capture to frozen observation functions."""
import argparse
from hashlib import sha256
import json
from math import isclose
from pathlib import Path

from capture import HERE, SHOCK, MINUTES, load

BASE="2e0207c543b8cf1062911625472db66e71608382"
ETH="a28354bad3d4762bea3d9ba4477f61fb18541ec9"
MACRO="9b872e5bcf1f1add511d18bdc9c494a9195d9c50"


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--capture",type=Path,required=True)
    p.add_argument("--read-only-observation",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    b=SHOCK/"behavioral"
    check=load(b/"b09_2_1/check.py")
    git=check.OBSERVER.git
    refs={}
    def pin(commit,path,local=False):
        name=path.relative_to(check.ROOT).as_posix() if isinstance(path,Path) else path
        raw=git("show",f"{commit}:{name}")
        refs[name]={"commit":commit,"sha256":sha256(raw).hexdigest()}
        if local:
            assert raw==path.read_bytes()
        return raw

    for path in (b/"b09_2/observe.py",b/"b09_2_1/check.py",b/"b09_1_2/calculate.py",
                 b/"b06/B07_PROTOCOL.md",SHOCK/"s07_8_3/analyze.py",SHOCK/"s07_8_1/analyze.py",SHOCK/"s07_8_2/analyze.py"):
        pin(BASE,path,True)
    pin(ETH,".github/workflows/eth-oi-live.yml")
    pin(ETH,"research/esi3/collect_completed_daily.py")
    pin(ETH,"research/esi3/ETH_ESI_3_0_REPORT_CALL_RULES.md")
    pin(MACRO,"research/esi3_macro/prospective/automation/hosting/M07_UPSTREAM_ROOT_CAUSE_20261203.md")
    trajectory=load(SHOCK/"s07_8_3/analyze.py")
    frozen=json.loads(pin(BASE,SHOCK/"s07_8_1/results.json",True))["horizons"]
    attribution=load(b/"b09_1_2/calculate.py")
    receipt=json.loads((args.capture/"receipt.json").read_bytes())
    raw=(args.capture/"response.json").read_bytes()
    asof=check.OBSERVER.parse(receipt["observed_at"])
    if not check.OBSERVER.parse(receipt["requested_cutoff"])<=check.OBSERVER.parse(receipt["requested_at"])<=asof:
        raise ValueError("invalid request / completion clocks")
    if receipt["expected_rows"]!=MINUTES or receipt["requests_attempted"]!=1:
        raise ValueError("unexpected capture contract")
    bars,cut,seen=check.minute_series(raw,{"request":receipt|{"kst_session_start_utc":receipt["window_start"]},
        "n":receipt["expected_rows"],"sha256":receipt["sha256"]},asof,trajectory.spot)
    forecast=json.loads(args.read_only_observation.read_bytes())
    assert check.OBSERVER.parse(forecast["asof"])<=seen
    defensive={}
    spot_flow={}
    prior_eligible={}
    joins={}
    for width in (5,15,60,240):
        key=str(width)
        defensive[key]=check.observed_defense(bars,cut,trajectory.spot,trajectory.prior,frozen,width)
        old=attribution.total(bars,cut-2*width,cut-width)
        new=attribution.total(bars,cut-width,cut)
        spot_flow[key]=attribution.combine(old,new)
        prior_eligible[key]=None
        if defensive[key]["value"] is None:
            earliest=min(bars)+width+trajectory.spot.VOL_MIN+1
            for previous_cutoff in range(cut-1,earliest-1,-1):
                candidate=check.observed_defense(bars,previous_cutoff,trajectory.spot,trajectory.prior,frozen,width)
                if candidate["value"] is not None:
                    prior_eligible[key]={"cutoff":trajectory.spot.utc(previous_cutoff),**candidate}
                    break
        other=forecast["intraday"]["spot"][key]
        if forecast["cutoff"]==receipt["requested_cutoff"] and other["current"] and other["reference"]:
            for current_label,record in (("current",new),("reference",old)):
                for side in ("buy_eth","sell_eth"):
                    assert isclose(record[side],other[current_label][side],abs_tol=1e-6,rel_tol=0)
            joins[key]="same_cutoff_buy_and_sell_match_existing_5m"
        else:
            joins[key]="unmatched_or_incomplete_existing_5m"
    paths=trajectory.paths_at(bars,cut)
    if paths is None:
        p3={"value":None,"reason":"undefined_original_volatility_or_imbalance"}
    else:
        detail=trajectory.trajectory(paths,15,frozen["15"])
        p3={"value":detail["decline_run"],"unit":"minutes","required_contiguous_minutes":81,"operational_probability":None,
            "pending_independent_validation":True}
    assert int(asof.timestamp())>=cut*60
    assert forecast["ledger_intake"]["canonical_admitted"]==0 and forecast["ledger_intake"]["outcomes_admitted"]==0
    out={"stage":"B09-2-2","observation_only":True,"B07":"NOT_PROVEN","cutoff":receipt["requested_cutoff"],
        "first_observed_at":seen.isoformat(),"request_count":receipt["requests_attempted"],"minute_count":len(bars),
        "capture_sha256":receipt["sha256"],"spot_flow_from_direct_1m":spot_flow,"spot_price_defense":defensive,
        "historical_last_pressure_eligible_within_capture":prior_eligible,"P3_observation_input":p3,"existing_collector_join":joins,
        "futures_source_cutoff":forecast["cutoff"],
        "futures_current_flow":{k:{f:v[f] for f in ("current","reference","I_pct","relative_and_contributions")}
                                for k,v in forecast["intraday"]["futures"].items()},
        "daily_audit":{m:{k:v[k] for k in ("cutoff","verified_at","wanted_cutoff_verified")}
                       for m,v in forecast["daily"].items()},
        "ledger_intake":forecast["ledger_intake"],"sources":refs}
    args.output.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(f"PASS {len(bars)} original completed minute rows, same-source window and hash")
    print(f"PASS original price functions and P3 input; collector join: {joins}")
    print("PASS no operational probability or canonical receipt generated")


if __name__=="__main__":
    main()
