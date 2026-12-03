"""Apply research overlays to the two stored, time-indexed restricted replay examples."""
from collections import Counter
import importlib.util
from pathlib import Path
import json

from bridge import Shock, prepare, dt, sha256

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent
MACRO=HERE.parents[1]/"esi3_macro"


def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def read(path):
    return json.loads(path.read_bytes())


def at_prefix(time, recovery, cutoff, target, landmark, ident):
    # Reuse original estimators only on earlier observations, allowing no S04/S05
    # model chosen or fitted after a replay date to supply retrospective coefficients.
    path_model=module("s04prefix",PARENT/"s04/analyze.py")
    row_model=module("s05prefix",PARENT/"s05/analyze.py")
    time_train=[]
    for event in time:
        row=event["retention_modes"]["B_fixed"]
        if all(row[str(h)]["retention"] is not None for h in path_model.H):
            end=row["240"]["end"]
            if dt(end)<cutoff:
                time_train.append({"id":event["id"],"at":event["at"],"pre":event["pre"],
                  "retention":{h:row[str(h)]["retention"] for h in path_model.H}})
    time_train=path_model.disjoint_rows(time_train,240)
    trend=path_model.fit(time_train)["D_nonlinear"] if len(time_train)>=12 else None
    market_train=row_model.common([r for r in recovery if r["landmark"]==landmark
                                     and dt(r["outcome_at"])<cutoff])
    model=row_model.fit("C",market_train,0) if len(market_train)>=12 else None
    return (trend["knots"][str(target)] if trend else None,
            row_model.predict(current_row,"C",model,0) if model and (current_row:=next(
                (r for r in recovery if r["event_id"]==ident and dt(r["input_until"])==cutoff and r["x"] is not None),None)) else None,
            {"D_train_count":len(time_train),"C_train_count":len(market_train)})


def main():
    path=PARENT/"s02/evidence_panel.json"
    panel=read(path)
    s03={(r["event_id"],r["horizon_min"]):r for r in read(PARENT/"s03/event_candidate_rows.json")}
    s04=read(PARENT/"s04/event_paths.json")
    s05=[r for r in read(PARENT/"s05/landmark_evidence.json") if r["mode"]=="B_fixed"]
    results=[]
    for event in panel:
        join=event["join"]
        if not join["restricted_replay_sha256"]:
            continue
        raw=(MACRO/f"live_r3/replay-{join['eth3_origin_day']}.json").read_bytes()
        source=sha256(raw).hexdigest()
        assert source==join["restricted_replay_sha256"]
        model=json.loads(raw)
        assert model["available_utc"]==join["eth3_origin_cutoff"] and dt(model["available_utc"])<dt(join["release_utc"])
        for landmark,target in ((15,60),(60,240)):
            phase=event["intraday"][str(landmark)]
            cutoff=dt(phase["end"])
            future=event["intraday"][str(target)]
            current=next(r for r in s05 if r["event_id"]==event["event_id"] and r["landmark"]==landmark)
            # Prefix fit is restricted even within the exploratory series.
            t,r,coverage=at_prefix(s04,s05,cutoff,target,landmark,event["event_id"])
            z=s03[event["event_id"],5]["B_signed"]
            direction=model["final_prediction"].get("candidate_direction") or model["final_prediction"]["observed_direction"]
            shock=Shock(event["event_id"],join["release_utc"],None,phase["end"],
                        phase["end"],future["end"],sha256(path.read_bytes()).hexdigest(),
                        z,t,r,absorption_observed=current["state_at_input"]=="absorption",
                        prior_conflict=bool(direction and z*direction<0),evidence_tier="historical_completion_proxy")
            comparison=prepare(raw,"limited_reconstruction",phase["end"],shock)
            price,later=phase["price"],future["price"]
            realized=(later>price)-(later<price) if price is not None and later is not None else None
            # A report of observed direction is distinct from a direction forecast.
            d=model["final_prediction"].get("candidate_direction")
            forecast_direction=d if model["final_prediction"]["decision"] in ("continuation_candidate","reversal_candidate") else None
            for label,value in comparison["variants"].items():
                value["baseline_forecast_direction"] = forecast_direction
                value["sandbox_direction_if_unblocked"] = (forecast_direction if
                    value["status"] in ("unchanged_baseline","continuation_context","resume_baseline_context") else None)
                candidate=value["sandbox_direction_if_unblocked"]
                value["exploratory_sign_match"] = candidate==realized if candidate and realized else None
            results.append({"event":event["event_id"],"label":"historical_limited_reconstruction_exploratory_only",
                "publication_proxy":"exchange completion proxy; historical first-seen evidence unavailable",
                "landmark_min":landmark,"outcome_cutoff":future["end"],"realized_next_interval_direction":realized,
                "training_prefix":coverage,"comparison":comparison})
    (HERE/"exploratory_rows.json").write_text(json.dumps(results,indent=2,ensure_ascii=False,allow_nan=False)+"\n")
    print(json.dumps({"rows":len(results),"events":len({r["event"] for r in results}),"independent_pairs":0,
         "models":{k:dict(Counter(r["comparison"]["variants"][k]["status"] for r in results)) for k in "ABCDEFG"},
         "prefix_counts":[r["training_prefix"] for r in results]},ensure_ascii=False))


if __name__=="__main__":
    main()
