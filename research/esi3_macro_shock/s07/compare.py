"""S07 pair admission and separate exploratory comparison."""
from collections import Counter
import csv
from datetime import timedelta
from hashlib import sha256
import io
import json
from math import log
from pathlib import Path
import statistics as st
import subprocess
import sys
import tarfile

from scipy.stats import binomtest

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent
MACRO=HERE.parents[1]/"esi3_macro"
sys.path.insert(0,str(PARENT/"s06"))
from bridge import Shock, prepare, dt
from explore import at_prefix

MODELS="ABCDEFG"
HORIZONS=(1,7,30)
WINDOWS={180:"2026-06-05",365:"2025-12-02",730:"2024-12-02"}
DAY=timedelta(days=1)


def read(path):
    return json.loads(path.read_bytes())


def write(name,payload):
    (HERE/name).write_text(json.dumps(payload,ensure_ascii=False,indent=2,allow_nan=False)+"\n")


def audit_ledger(commit):
    root="research/esi3_macro/prospective/ledger/receipts"
    archive=subprocess.check_output(["git","archive",commit,root])
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        rows=[json.load(tar.extractfile(member)) for member in tar if member.isfile()]
    return {"commit":commit,"counts":dict(Counter(row["kind"] for row in rows)),
            "verified_originals":sum(row["kind"]=="forecast" and
                                     row["meta"].get("provenance")=="original" for row in rows),
            "verified_event_releases":sum(row["kind"]=="event" and bool(row["meta"].get("release_at")) for row in rows)}


def score_receipt(model, spot):
    part=model["part6"]
    origin=dt(model["available_utc"])
    atr=model["part4_observed"]["prior_atr14"]
    scores=[]
    for horizon in HORIZONS:
        rows=[spot.get(origin+i*DAY) for i in range(1,horizon+1)]
        for side in ("support","resistance"):
            level=part["targets"].get(side)
            if None in rows or level is None:
                continue
            # Original archived PART6 touch rule, with prior ATR margin.
            label=int(min(float(r["low"]) for r in rows)<=level+.25*atr if side=="support"
                      else max(float(r["high"]) for r in rows)>=level-.25*atr)
            for group in ("ABCD","EFGH"):
                for name,item in zip(group,part["probabilities"][group][str(horizon)][side],strict=True):
                    p=item["p"]
                    if p is not None and 0<p<1:
                        scores.append({"model":name,"horizon_days":horizon,"side":side,
                              "maturity":(origin+horizon*DAY).isoformat(),"p":p,"actual":label,
                              "brier":(p-label)**2,"log_loss":-log(p if label else 1-p)})
    return scores


def comparison(replays):
    panel={r["event_id"]:r for r in read(PARENT/"s02/evidence_panel.json")}
    s03={(r["event_id"],r["horizon_min"]):r for r in read(PARENT/"s03/event_candidate_rows.json")}
    s04=read(PARENT/"s04/event_paths.json")
    s05=[r for r in read(PARENT/"s05/landmark_evidence.json") if r["mode"]=="B_fixed"]
    scores,rows,excluded=[],[],[]
    raw_spot=subprocess.check_output(["git","show",f"{replays['pin']}:research/esi3/data/binance_spot_daily.csv"])
    spot={dt(r["close_available_not_before_utc"]):r for r in csv.DictReader(io.StringIO(raw_spot.decode()))}
    for item in replays["rows"]:
        if item["exit_code"]:
            continue
        ident=item["id"]
        event=panel[ident]
        raw=(HERE/item["replay_path"]).read_bytes()
        assert sha256(raw).hexdigest()==item["sha256"]
        model=json.loads(raw)
        probabilities=model["part6"]["probabilities"]
        missing=[f"{group}/{h}/{side}" for group in ("ABCD","EFGH") for h in HORIZONS
                 for side in ("support","resistance")
                 if len(probabilities.get(group,{}).get(str(h),{}).get(side,[]))!=4]
        if missing:
            excluded.append({"event":ident,"reason":"incomplete A–H receipt for S06 bridge","missing":missing})
            continue
        final=model["final_prediction"]
        baseline=final.get("candidate_direction") if final["decision"] in (
            "continuation_candidate","reversal_candidate") else None
        # Score once at the daily origin and keep the vector shared by every variant.
        scores.extend({"event":ident,"probability_origin":model["available_utc"],**r} for r in score_receipt(model,spot))
        for before,after in ((15,60),(60,240)):
            phase,target=event["intraday"][str(before)],event["intraday"][str(after)]
            cutoff=dt(phase["end"])
            assert dt(model["available_utc"])<=dt(event["actual_release_at"])<cutoff<dt(target["end"])
            current=next(r for r in s05 if r["event_id"]==ident and r["landmark"]==before)
            d,c,train=at_prefix(s04,s05,cutoff,after,before,ident)
            z=s03[ident,5]["B_signed"]
            direction=baseline or final.get("observed_direction")
            shock=Shock(ident,event["actual_release_at"],None,phase["end"],phase["end"],target["end"],
                        item["sha256"],z,d,c,absorption_observed=current["state_at_input"]=="absorption",
                        prior_conflict=bool(direction and z*direction<0),evidence_tier="historical_completion_proxy")
            result=prepare(raw,"limited_reconstruction",phase["end"],shock)
            assert result["eth3"]==prepare(raw,"limited_reconstruction",phase["end"],None)["eth3"]
            truth=None
            if phase["price"] is not None and target["price"] is not None:
                truth=(target["price"]>phase["price"])-(target["price"]<phase["price"])
            eligible=baseline in (-1,1) and truth in (-1,1)
            baseline_correct=baseline==truth if eligible else None
            for name,variant in result["variants"].items():
                # No variant injects a new directional prediction. Delay is an abstention.
                withheld=variant["status"] in ("delay_review","verified_trend_invalidation_context")
                direction_out=None if withheld else baseline
                correct=(direction_out==truth) if eligible else None
                variant.update({"output_direction":direction_out,"correct_with_abstention_as_failure":correct,
                    "correct_to_wrong":baseline_correct is True and direction_out == -truth if eligible else False,
                    "correct_to_failure":baseline_correct is True and correct is False,
                    "wrong_to_correct":baseline_correct is False and correct is True,
                    "correct_to_abstention":baseline_correct is True and withheld,
                    "trend_state_accuracy":None,"trend_state_reason":"no comparable verified state truth"})
            rows.append({"event":ident,"cluster":event["cluster_utc_day"],"landmark_min":before,
                "cutoff":phase["end"],"matures_at":target["end"],"direction_truth":truth,
                "eligible_direction_truth":eligible,"baseline_direction":baseline,"baseline_correct":baseline_correct,
                "provenance":"limited_reconstruction_research_and_prior_selection_reused",
                "target_touch_baseline_shared":True,"train_prefix_counts":train,"variants":result["variants"],
                "baseline_sha256":result["eth3"]["sha256"],"no_transition_10d":None,"early_error":None})
    return rows,scores,excluded


def summarize(rows):
    output={}
    # Two landmarks are shown separately, and no event contributes two independent points.
    for landmark in (15,60):
        group=[r for r in rows if r["landmark_min"]==landmark and r["eligible_direction_truth"]]
        assert len(group)==len({r["cluster"] for r in group})
        for left,right in zip(group,group[1:]):
            assert dt(left["matures_at"])<dt(right["cutoff"])
        for name in MODELS:
            v=[row["variants"][name] for row in group]
            ok=sum(row["correct_with_abstention_as_failure"] for row in v)
            ci=binomtest(ok,len(v)).proportion_ci() if v else None
            output.setdefault(str(landmark),{})[name]={
                "n":len(v),"correct":ok,"accuracy":ok/len(v) if v else None,
                "exploratory_exact_ci95":[ci.low,ci.high] if ci else None,
                "abstentions":sum(row["output_direction"] is None for row in v),
                "accuracy_when_issued":ok/sum(row["output_direction"] is not None for row in v)
                    if any(row["output_direction"] is not None for row in v) else None,
                **{flag:sum(row[flag] for row in v) for flag in
                    ("correct_to_wrong","wrong_to_correct","correct_to_abstention","correct_to_failure")}}
    return output


def main(commit):
    manifest=read(HERE/"replay_manifest.json")
    evidence=read(PARENT/"s02/evidence_panel.json")
    audit=audit_ledger(commit)
    assert audit["verified_originals"]==0, "New original records require separate full pairing audit"
    rows,touches,excluded=comparison(manifest)
    fidelity={}
    for item in manifest["rows"]:
        reference=MACRO/"live_r3"/f"replay-{item['origin']}.json"
        if reference.exists() and not item["exit_code"]:
            old,new=read(reference),read(HERE/item["replay_path"])
            fields={"final_prediction":old["final_prediction"]==new["final_prediction"],
                    **{key:old["part6"][key]==new["part6"][key]
                       for key in ("targets","probabilities")}}
            fidelity[item["id"]]=fields
    result={
       "independent":{"gate":"NOT_PROVEN","eligible_new_independent_pairs":0,"missing_rate":None,
         "operating_ledger":audit,"frozen_event_counts":{str(n):sum(r["actual_release_at"][:10]>=d for r in evidence)
              for n,d in WINDOWS.items()},
         "reason":"All archived events are prior research or lack contemporaneous original prediction; no eligible denominator for the admission missing rate."},
       "replay_fidelity_against_saved_r3":fidelity,"direction":summarize(rows),"bridge_exclusions":excluded,
       "context_counts":{n:dict(Counter(r["variants"][n]["status"] for r in rows)) for n in MODELS},
       "touch_all_variants_identical":True,
       "G_alert_rows":sum(bool(r["variants"]["G"]["alert"]) for r in rows),
       "touch_exploratory":{"cell_n":len(touches),"origins":len({r["event"] for r in touches}),
           "brier":st.mean(r["brier"] for r in touches) if touches else None,
           "logloss":st.mean(r["log_loss"] for r in touches) if touches else None,
           "delta_each_variant":0 if touches else None,"effect_claimed":False},
       "trend_state_accuracy":None,"target_price_error":None,
       "paired_independent_ci_and_holm":None,"s08_started":False,"operations_modified":False}
    write("S07_RESULTS.json",result)
    write("case_rows_s08.json",rows)
    write("touch_cells.json",touches)
    print(json.dumps({"replays":sum(r["exit_code"]==0 for r in manifest["rows"]),"landmarks":len(rows),
           "eligible_direction_by_landmark":{h:v["A"]["n"] for h,v in result["direction"].items()},
           "touch":result["touch_exploratory"],"independent":result["independent"]},ensure_ascii=False))


if __name__=="__main__":
    main(sys.argv[1])
