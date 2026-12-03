"""Describe the frozen 60 easing cases; never fit or select an operational rule."""
from collections import Counter
from datetime import date
import gzip
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SHOCK = HERE.parent
BASE = "58bfbdc0ee067966dfa18bda7f6227250b2e0180"
DRAWS = 5000
FEATURES = {
    "imbalance":"current 15m net sell ETH / total spot ETH",
    "sell_eth":"current 15m aggressive spot sell ETH",
    "net_sell_eth":"current 15m aggressive sell minus aggressive buy ETH",
    "downside_shock":"negative standardized 15m log return",
    "decline_run":"consecutive one-minute decreases in the 15m rolling downside shock",
    "aggressive_sell_volume_change_eth":"current minus five minutes earlier rolling aggressive sell ETH",
    "net_sell_change_eth":"current minus five minutes earlier rolling net sell ETH",
    "imbalance_change":"current minus five minutes earlier rolling spot sell imbalance",
    "return_pct":"current 15m spot return in percent",
    "percent_decline_per_1000_eth":"S07-8-1 A impact ratio, percent decline per 1,000 net sell ETH",
    "residual":"S07-8-1 current price resilience residual",
    "price_resilience_residual_change":"current minus five minutes earlier resilience residual",
}


def load_module():
    spec = importlib.util.spec_from_file_location("shock84", SHOCK/"s07_8_4/analyze.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


s4 = load_module()
prior = s4.prior


def verify_sources():
    manifest = s4.preserve_inputs()
    records = {}
    names = ("easing_cases.json","matched_samples.json.gz","analyze.py","results.json",
             "predictions.json","source_manifest.json","CHECKPOINT.json")
    for name in names:
        path = SHOCK/"s07_8_4"/name
        raw = prior.git_show(BASE,str(path.relative_to(prior.ROOT)))
        assert raw==path.read_bytes(), f"S07-8-4 source changed: {name}"
        records[name] = prior.digest(raw)
    manifest["S07-8-4"] = {"commit":BASE,"sha256":records}
    return manifest


def paths_from_gzip(path):
    with gzip.open(path,"rt") as source:
        return json.load(source)


def classify_inputs(row, pressure_cut, shock_cut):
    """Use a whitelist of saved feature values whose underlying bars end by cutoff."""
    path = row["paths"]["15"]
    assert len(path)==6 and path[-1]["closed_at"]==row["asof"]
    assert all(a["closed_at"]<b["closed_at"] for a,b in zip(path,path[1:]))
    assert row["day"]<"2026-12-02" and row["asof"]<row["maturity"]
    shock = path[-1]["downside_shock"]
    assert shock==-row["C"]
    if row["instant_slope"]>0:
        state = "shock_expanding"
    elif row["decline_run"]>=2:
        state = "sustained_easing"
    elif row["decline_run"]==1:
        state = "easing"
    else:
        state = "unchanged"
    residual_change = row["price_resilience_residual_change"]
    recently_expanded = any(b["downside_shock"]>a["downside_shock"] for a,b in zip(path,path[1:]))
    fear = (row["imbalance"]>=pressure_cut and shock>=shock_cut
            and row["net_sell_change_eth"]>0 and recently_expanded)
    accumulation = (None if residual_change is None else
                    bool(row["matched_pressure"] and residual_change>0 and row["decline_run"]>=2))
    values = {k:row[k] for k in FEATURES if k not in ("downside_shock","percent_decline_per_1000_eth")}
    values.update(downside_shock=shock,percent_decline_per_1000_eth=row["A"])
    return {"asof":row["asof"],"precut_state":state,"features":values,
            "raw_sell_volume_decreased":row["aggressive_sell_volume_change_eth"]<0,
            "net_sell_pressure_decreased":row["net_sell_change_eth"]<0,
            "pressure_matched_per_s07_8_3":row["matched_pressure"],
            "fear_selling_pattern":bool(fear),"low_price_accumulation_pattern":accumulation}


def perturb_outcomes(row, pressure_cut, shock_cut):
    altered = row | {k:None for k in ("low_holds","recovery","low_and_recovery","future_close","future_low",
                                      "predictions","market_state")}
    assert classify_inputs(altered,pressure_cut,shock_cut)==classify_inputs(row,pressure_cut,shock_cut)


def outcome_for(case, row):
    held = int(case["result"]=="low_held")
    assert (case["asof"],case["maturity"],case["decline_run"])==(row["asof"],row["maturity"],row["decline_run"])
    assert case["result"] in ("low_held","lower_low_after_cutoff")
    assert held==row["low_holds"]==int(case["future_low"]>=case["low"])
    assert case["low"]==row["low"] and case["future_low"]==row["future_low"]
    assert case["recovery"]==row["recovery"]==int(row["future_close"]>row["price_end"])
    return {"asof":case["asof"],"maturity":case["maturity"],
            "low_outcome":"defended" if held else "defense_failed",
            "recovery":bool(case["recovery"]),"precut_lower_low":case["precut_lower_low"],
            "low":case["low"],"future_low":case["future_low"],
            "future_end_return_pct":100*(row["future_close"]/row["price_end"]-1)}


def block_intervals(inputs,outcomes):
    weeks = [date.fromisoformat(r["asof"][:10]).isocalendar()[:2] for r in inputs]
    blocks = [np.flatnonzero([w==week for w in weeks]) for week in sorted(set(weeks))]
    rng = np.random.default_rng(78515)
    samples = [np.concatenate([blocks[i] for i in rng.integers(len(blocks),size=len(blocks))])
               for _ in range(DRAWS)]
    hold = np.array([r["low_outcome"]=="defended" for r in outcomes])
    statistics = {}
    for feature in FEATURES:
        values = np.array([np.nan if r["features"][feature] is None else r["features"][feature] for r in inputs])

        def groups(idx):
            idx = idx[np.isfinite(values[idx])]
            return values[idx[hold[idx]]],values[idx[~hold[idx]]]

        a,b = groups(np.arange(len(inputs)))
        medians = [float(np.median(v)) if len(v) else None for v in (a,b)]
        draws = []
        for sample in samples:
            defended,failed = groups(sample)
            if min(len(defended),len(failed))>=3:
                draws.append(float(np.median(defended)-np.median(failed)))
        statistics[feature] = {"n":[len(a),len(b)],"missing":[int(hold.sum())-len(a),int((~hold).sum())-len(b)],
            "median":medians,"delta_defended_minus_failed":medians[0]-medians[1] if None not in medians else None,
            "week_block_ci95":np.quantile(draws,[.025,.975]).tolist() if len(blocks)>=5 and len(draws)>=.9*DRAWS else None,
            "eligible_bootstrap_draws":len(draws)}
    return statistics,len(blocks)


def main():
    manifest = verify_sources()
    s3_rows = [r for r in paths_from_gzip(SHOCK/"s07_8_3/linked_samples.json.gz") if r["horizon_min"]==15]
    training = [r for r in s3_rows if r["split"]=="train"]
    heldout = {r["asof"]:r for r in s3_rows if r["split"]=="test"}
    matched = {r["asof"]:r for r in paths_from_gzip(SHOCK/"s07_8_4/matched_samples.json.gz")
               if r["split"]=="test" and r["support_distance_atr"] is not None}
    assert heldout.keys()==matched.keys() and len(heldout)==103
    cases = prior.read(SHOCK/"s07_8_4/easing_cases.json")
    assert len(cases)==len({r["asof"] for r in cases})==60
    assert {r["asof"] for r in heldout.values() if r["decline_run"]>0}=={r["asof"] for r in cases}
    pressure_cut,shock_cut = [float(np.quantile(v,.75)) for v in
                            ([r["imbalance"] for r in training],[-r["C"] for r in training])]
    inputs = {key:classify_inputs(row,pressure_cut,shock_cut) for key,row in heldout.items()}
    for row in heldout.values():
        perturb_outcomes(row,pressure_cut,shock_cut)
    pre,outcomes = [],[]
    for case in cases:
        r = heldout[case["asof"]]
        pre.append(inputs[case["asof"]])
        outcomes.append(outcome_for(case,r))
    counts = Counter(r["low_outcome"] for r in outcomes)
    assert counts=={"defended":28,"defense_failed":32}
    stats,weeks = block_intervals(pre,outcomes)
    patterns = {}
    for outcome in counts:
        subset = [(i,o) for i,o in zip(pre,outcomes,strict=True) if o["low_outcome"]==outcome]
        patterns[outcome] = {"n":len(subset),"recovered":sum(o["recovery"] for _,o in subset),
            "precut_lower_low":sum(o["precut_lower_low"] for _,o in subset),
            "sustained_easing":sum(i["precut_state"]=="sustained_easing" for i,_ in subset),
            **{field:sum(i[field] is True for i,_ in subset) for field in
               ("raw_sell_volume_decreased","net_sell_pressure_decreased","fear_selling_pattern",
                "low_price_accumulation_pattern","pressure_matched_per_s07_8_3")},
            "accumulation_pattern_unavailable":sum(i["low_price_accumulation_pattern"] is None for i,_ in subset)}
    results = {"cohort":dict(counts),"bootstrap_weeks":weeks,"bootstrap_draws":DRAWS,
               "heldout_reused":True,"independent_pairs":0,"fit_performed":False,
               "precut_distribution_103":dict(Counter(r["precut_state"] for r in inputs.values())),
               "patterns_60":patterns,
               "pattern_counts_103":{field:sum(r[field] is True for r in inputs.values())
                                     for field in ("fear_selling_pattern","low_price_accumulation_pattern")},
               "training_pattern_quantiles":{"sample_n":len(training),"imbalance_q75":pressure_cut,"shock_q75":shock_cut},
               "features":stats,"feature_definitions":FEATURES,"new_classifier":None,
               "operational_adoption":[],"baseline_retained":["A","15m B"],"dec03_excluded":True}
    for name,payload in {"results.json":results,"precut_inputs.json":pre,"matured_labels.json":outcomes,
                         "market_states_103.json":list(inputs.values()),"source_manifest.json":manifest}.items():
        (HERE/name).write_text(json.dumps(payload,indent=2,allow_nan=False)+"\n")
    print(f"PASS exact frozen case join, inputs invariant to outcome removal (n={len(inputs)}), December 3 excluded")
    print("No duplicate join keys or inconsistent result labels.")
    print(f"case_count={counts}, bootstrap_weeks={weeks}, patterns={patterns}")


if __name__=="__main__":
    main()
