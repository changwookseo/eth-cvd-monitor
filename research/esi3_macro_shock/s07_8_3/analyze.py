"""Compare shock trajectories at fixed S07-8-1 forecast cutoffs."""
from collections import Counter
from datetime import date
import gzip
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.special import expit

HERE = Path(__file__).resolve().parent
SHOCK = HERE.parent
BASE2 = "c794aceaa3205a3d568420521d52daa73cd6fd8d"
HORIZONS = (5, 15)
LOOKBACK = 5
DRAWS = 12000
MODELS = {
    "B": ("decline_run",),
    "C": ("decline_rate",),
    "D": ("instant_slope",),
    "E": ("both_horizons_easing",),
    "F": ("expansion_from_turn",),
}
OUTCOMES = ("low_holds", "recovery", "low_and_recovery")
FAMILY = len(HORIZONS) * len(MODELS) * len(OUTCOMES)


def load_prior(stage):
    path = SHOCK / stage / "analyze.py"
    spec = importlib.util.spec_from_file_location(stage, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


spot = load_prior("s07_8_1")
prior = load_prior("s07_8_2")


def frozen_sources():
    earlier = prior.prior_inputs()
    paths = ("analyze.py", "results.json", "CHECKPOINT.json", "source_manifest.json", "REPORT.md")
    later = {}
    for name in paths:
        path = SHOCK / "s07_8_2" / name
        raw = prior.git_show(BASE2, str(path.relative_to(prior.ROOT)))
        assert raw == path.read_bytes(), f"changed prior input {name}"
        later[name] = prior.digest(raw)
    state = prior.read(SHOCK / "s07_8_2/CHECKPOINT.json")
    assert state["qualified_for_next_stage"] == []
    assert state["unscored_due_to_liquidation_coverage"] == ["D", "F"]
    return {"S07-8-1": {"commit":prior.BASE,"sha256":earlier},
            "S07-8-2": {"commit":BASE2,"sha256":later}}


def paths_at(bars, cutoff):
    paths = {}
    for horizon in HORIZONS:
        path = []
        for stop in range(cutoff-LOOKBACK, cutoff+1):
            start = stop-horizon
            # Only completed minute bars, plus the original pre-window volatility.
            assert stop <= cutoff
            required = range(start-spot.VOL_MIN-1, stop)
            if any(minute not in bars for minute in required):
                return None
            item = spot.metrics(bars,start,stop,bars[start-1][3])
            if item["C"] is None or item["imbalance"] is None:
                return None
            path.append(item | {"closed_at":spot.utc(stop),"downside_shock":-item["C"]})
        paths[horizon] = path
    return paths


def trailing_run(values, direction):
    length = 0
    for value in reversed(values):
        if direction*value <= 0:
            break
        length += 1
    return length


def trajectory(paths, horizon, frozen):
    path = paths[horizon]
    levels = np.array([p["downside_shock"] for p in path])
    differences = np.diff(levels)
    decline = trailing_run(differences,-1)
    rise = trailing_run(differences,1)
    preceding_decline = trailing_run(differences[:-rise],-1) if rise else 0
    expansion = rise > 0 and preceding_decline >= 2
    turn_index = len(levels)-1-rise if expansion else None
    earlier,current = path[0],path[-1]
    raw_sell_change = current["sell_eth"]-earlier["sell_eth"]
    net_change = current["net_sell_eth"]-earlier["net_sell_eth"]
    # The original residual is valid only where the original sell/imbalance filters hold.
    use_residual = all(p["A"] is not None and p["imbalance"] >= spot.IMBALANCE_MIN for p in (earlier,current))
    residual_change = None
    if use_residual:
        resid = prior.reconstruct_x([earlier,current],frozen)[:,-1]
        residual_change = float(resid[1]-resid[0])
    stable_pressure = use_residual and (
        .9 <= current["net_sell_eth"]/earlier["net_sell_eth"] <= 1.1
        and abs(current["imbalance"]-earlier["imbalance"]) <= .02)
    absorption = bool(stable_pressure and residual_change>0 and decline>=2)
    if expansion:
        status = "reexpansion_observed"
    elif absorption:
        status = "persistent_absorption_candidate"
    elif decline == 1:
        status = "one_minute_easing"
    elif decline >= 2:
        status = "sustained_easing_other_or_unqualified_pressure"
    else:
        status = "other"
    return {
        "decline_run":decline,"decline_rate":float((levels[0]-levels[-1])/LOOKBACK),
        "instant_slope":float(differences[-1]),
        "both_horizons_easing":int(all(p[-1]["downside_shock"]<p[0]["downside_shock"] for p in paths.values())),
        "expansion_from_turn":float(levels[-1]-levels[turn_index]) if expansion else 0.,
        "expansion_first_observed_at":path[turn_index+1]["closed_at"] if expansion else None,
        "expansion_active":bool(expansion),"market_state":status,
        "aggressive_sell_volume_change_eth":raw_sell_change,"net_sell_change_eth":net_change,
        "imbalance_change":current["imbalance"]-earlier["imbalance"],
        "matched_pressure":bool(stable_pressure),"price_resilience_residual_change":residual_change,
    }


def build_samples(bars, saved, horizon, frozen):
    kept, exclusions = [], Counter()
    last_maturity = None
    for row in saved:
        cutoff = spot.open_minute(row["asof"])
        maturity = spot.open_minute(row["maturity"])
        start = cutoff-LOOKBACK-max(HORIZONS)-spot.VOL_MIN-1
        if last_maturity is not None and start < last_maturity:
            exclusions["overlapping_full_input_and_outcome"] += 1
            continue
        daily = bars[date.fromisoformat(row["day"])]
        # Pass only the feature's admissible minute keys, never the target bars.
        input_prefix = {m:daily[m] for m in range(start,cutoff) if m in daily}
        paths = paths_at(input_prefix,cutoff)
        if paths is None:
            exclusions["missing_extended_warmup_or_undefined_denominator"] += 1
            continue
        original = paths[horizon][-1]
        assert all(original[key]==row[key] for key in ("A","B","C","sell_eth","buy_eth"))
        assert start <= cutoff < maturity and maturity-cutoff == horizon
        features = trajectory(paths,horizon,frozen)
        observed_at = features["expansion_first_observed_at"]
        if observed_at is not None:
            activation = spot.open_minute(observed_at)
            assert activation<=cutoff
            onset_paths = paths_at(daily,activation)
            assert trajectory(onset_paths,horizon,frozen)["expansion_first_observed_at"]==observed_at
            before_paths = paths_at(daily,activation-1)
            if before_paths is not None:
                assert trajectory(before_paths,horizon,frozen)["expansion_first_observed_at"]!=observed_at
        kept.append(row | features | {"extended_input_start":spot.utc(start),"paths":paths})
        last_maturity = maturity
    assert len(kept)+sum(exclusions.values())==len(saved)
    return kept,dict(exclusions)


def calibrate(train,test,outcome,frozen,model):
    fields = MODELS[model]
    y = np.array([r[outcome] for r in train])
    train_logits = prior.frozen_logits(train,frozen,outcome)
    test_logits = prior.frozen_logits(test,frozen,outcome)
    x,v = (np.array([[r[key] for key in fields] for r in group]) for group in (train,test))
    active_train = np.array([r["expansion_active"] if model=="F" else True for r in train])
    active_test = np.array([r["expansion_active"] if model=="F" else True for r in test])
    metadata = {"active_train":int(active_train.sum()),"active_test":int(active_test.sum())}
    if active_train.sum()<10 or np.unique(y[active_train]).size<2:
        return None,metadata | {"reason":"insufficient active training outcomes"}
    x,y,train_logits = x[active_train],y[active_train],train_logits[active_train]
    bounds = np.quantile(x,[.01,.99],axis=0)
    x,v = np.clip(x,*bounds),np.clip(v,*bounds)
    center,scale = x.mean(axis=0),x.std(axis=0)
    # For gated F, a nonzero intercept is active only after an observed expansion.
    scale[scale==0] = 1
    x,v = (x-center)/scale,(v-center)/scale
    if model=="F":
        x,v = np.c_[np.ones(len(x)),x],np.c_[np.ones(len(v)),v]
    weights = prior.fit_offset(x,train_logits,y)
    result = test_logits.copy()
    result[active_test] += v[active_test] @ weights
    probabilities = expit(result)
    assert np.array_equal(probabilities[~active_test],expit(test_logits[~active_test]))
    return probabilities,metadata | {"coefficients":weights.tolist(),"clip":bounds.tolist(),
                                       "center":center.tolist(),"scale":scale.tolist()}


def bootstrap(test,horizon):
    weeks = [date.fromisoformat(r["day"]).isocalendar()[:2] for r in test]
    blocks = [np.flatnonzero([value==week for value in weeks]) for week in sorted(set(weeks))]
    if len(blocks)<5:
        return len(blocks),lambda values,alpha: None
    rng = np.random.default_rng(78300+horizon)
    counts = rng.multinomial(len(blocks),np.full(len(blocks),1/len(blocks)),size=DRAWS)
    denominators = counts @ np.array([len(block) for block in blocks])

    def interval(values,alpha):
        totals = counts @ np.array([values[block].sum() for block in blocks])
        return np.quantile(totals/denominators,[alpha/2,1-alpha/2]).tolist()

    return len(blocks),interval


def metrics(probabilities,y):
    brier = (probabilities-y)**2
    loss = -np.log(np.clip(np.where(y,probabilities,1-probabilities),1e-12,1))
    error = (probabilities>=.5)!=y
    return brier,loss,error


def compare(train,test,horizon,frozen):
    assert max(r["maturity"] for r in train)<=min(r["extended_input_start"] for r in test)
    weeks,interval = bootstrap(test,horizon)
    result,predictions = {},[]
    for outcome in OUTCOMES:
        y = np.array([r[outcome] for r in test])
        a = expit(prior.frozen_logits(test,frozen,outcome))
        loss0, log0, errors0 = metrics(a,y)
        table = {"A":{"brier":float(loss0.mean()),"logloss":float(log0.mean()),
                      "errors":int(errors0.sum()),"observed_rate":float(y.mean())}}
        predicted = {}
        for model in MODELS:
            p,fit = calibrate(train,test,outcome,frozen,model)
            if p is None:
                table[model] = {"status":"unscored","fit":fit}
                continue
            loss,logloss,errors = metrics(p,y)
            delta = loss-loss0
            table[model] = {
              "brier":float(loss.mean()),"delta":float(delta.mean()),"ci95":interval(delta,.05),
              "familywise_ci95":interval(delta,.05/FAMILY),"logloss":float(logloss.mean()),
              "logloss_delta_ci95":interval(logloss-log0,.05),
              "errors":int(errors.sum()),"correct_to_wrong":int((~errors0 & errors).sum()),
              "wrong_to_correct":int((errors0 & ~errors).sum()),"fit":fit}
            predicted[model] = p.tolist()
        for i,row in enumerate(test):
            predictions.append({"horizon_min":horizon,"asof":row["asof"],"maturity":row["maturity"],
                                "outcome":outcome,"actual":int(y[i]),"A":float(a[i]),
                                **{model:values[i] for model,values in predicted.items()}})
        result[outcome] = table
    return result,predictions,weeks


def summarize_states(test):
    groups = {}
    for state in sorted({row["market_state"] for row in test}):
        rows = [r for r in test if r["market_state"]==state]
        groups[state] = {
            "n":len(rows),
            "raw_aggressive_sell_volume_decreased":sum(r["aggressive_sell_volume_change_eth"]<0 for r in rows),
            "net_pressure_decreased":sum(r["net_sell_change_eth"]<0 for r in rows),
            "matched_pressure":sum(r["matched_pressure"] for r in rows),
            "residual_increased":sum(r["price_resilience_residual_change"] is not None
                                     and r["price_resilience_residual_change"]>0 for r in rows),
            "outcome_rates":{k:sum(r[k] for r in rows)/len(rows) for k in OUTCOMES}}
    return groups


def main():
    lineage = frozen_sources()
    bars,inventory,errors = spot.archive_data()
    archived = prior.read(SHOCK/"s07_8_1/sources.json")
    assert {x["path"]:x["sha256"] for x in inventory} == {x["path"]:x["sha256"] for x in archived["archives"]}
    frozen = prior.read(SHOCK/"s07_8_1/results.json")["horizons"]
    with gzip.open(SHOCK/"s07_8_1/samples.jsonl.gz","rt") as source:
        raw = [r for line in source if (r:=json.loads(line))["horizon_min"] in HORIZONS and r["eligible"]]
    assert all("2026-06-05"<=r["day"]<"2026-12-02" for r in raw)
    assert len(raw)==len({(r["horizon_min"],r["asof"]) for r in raw})
    by_horizon,samples,predictions,forward = {},[],[],[]
    for horizon in HORIZONS:
        h = str(horizon)
        saved = sorted((r for r in raw if r["horizon_min"]==horizon),key=lambda r:r["asof"])
        rows,exclusions = build_samples(bars,saved,horizon,frozen[h])
        train,test = ([r for r in rows if r["split"]==split] for split in ("train","test"))
        scores,preds,weeks = compare(train,test,horizon,frozen[h])
        by_horizon[h] = {"train":len(train),"test":len(test),"test_weeks":weeks,
                         "excluded":exclusions,"market_states":summarize_states(test),"scores":scores}
        for model in MODELS:
            band = scores["low_and_recovery"][model].get("familywise_ci95")
            if band and band[1]<0:
                forward.append({"horizon_min":horizon,"model":model})
        samples.extend(rows)
        predictions.extend(preds)
    live = prior.read(SHOCK/"s07_8_1/live_observation.json")
    for path,obj in {
        "source_manifest.json":{"lineage":lineage,"archives":inventory,
                                "live_snapshot":{"path":"../s07_8_1/live_observation.json","sha256":live["sha256"]}},
        "input_errors.json":errors,
        "results.json":{"horizons":by_horizon,"family_size":FAMILY,"bootstrap_draws":DRAWS,
                        "qualified_for_next_stage":forward,"adopted":[],
                        "heldout_reused":True,"new_independent_benchmark":False,"dec03_excluded":True},
        "predictions.json":predictions,
    }.items():
        (HERE/path).write_text(json.dumps(obj,indent=2,allow_nan=False)+"\n")
    (HERE/"linked_samples.json.gz").write_bytes(gzip.compress(json.dumps(samples,allow_nan=False).encode(),mtime=0))
    print("PASS frozen priors, original A outputs, completed clocks, nonoverlap, F fallback, December 3 excluded")
    for h,r in by_horizon.items():
        print(h,r["train"],r["test"],r["excluded"],r["market_states"])
    print("forward =",forward)


if __name__ == "__main__":
    main()
