"""Evaluate fixed M05 gates on the archived exploratory cohort."""
from collections import Counter
from datetime import datetime, timedelta
from hashlib import sha256
import json
from math import ceil, isfinite
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
HEAD = "74af01e0418e852917db397c5b20cc188eb7b516"
INPUTS = {
    "checkpoint": "M04_CHECKPOINT.json",
    "summary": "m04_lag/summary.json",
    "cohort": "m04_lag/e_exploratory_rows.json",
    "states": "m04_lag/state_asof_join.json",
    "changes": "m03_quantification/a_daily.json",
    "protocol": "m05_conditional/protocol.json",
}
DAY = timedelta(days=1)
VARIANTS = ("baseline", "A", "B", "C", "D", "E", "F")


def date_time(value):
    d = datetime.fromisoformat(value)
    assert d.utcoffset() == timedelta(0)
    return d


def read_inputs():
    manifest, data = {}, {}
    for key, relative in INPUTS.items():
        raw = (ROOT / relative).read_bytes()
        manifest[key] = {"path": relative, "size": len(raw), "sha256": sha256(raw).hexdigest()}
        data[key] = json.loads(raw)
    return data, manifest


def nearest_rank(values, q):
    assert values and 0 < q <= 1
    return sorted(values)[ceil(len(values) * q) - 1]


def sign(x):
    if not isfinite(x):
        raise ValueError("non-finite observation")
    return (x > 0) - (x < 0)


def run_history(changes):
    """Track same-sign runs over distinct verified observation endpoints."""
    by_cutoff = {}
    finished = []
    seen = set()
    run_sign = length = 0
    previous_end = None
    previous_cutoff = None
    for row in changes:
        cutoff = date_time(row["cutoff"])
        assert previous_cutoff is None or previous_cutoff < cutoff
        previous_cutoff = cutoff
        cell = row["market"]["DGS10"]["1"]
        if cell["state"] != "computed":
            continue
        endpoint = cell["end_observation"]
        bp = cell["value"]
        assert datetime.fromisoformat(endpoint).date() < cutoff.date()
        direction = sign(bp)
        if endpoint in seen:
            by_cutoff[row["cutoff"]] = {"end_observation": endpoint, "bp": bp, "run": None, "fresh": False}
            continue
        assert previous_end is None or previous_end < endpoint
        if direction != run_sign:
            if length:
                finished.append({"known_complete_at": row["cutoff"], "sign": run_sign, "length": length,
                                 "last_observation": previous_end})
            length = 0
        length = length + 1 if direction else 0
        run_sign = direction
        seen.add(endpoint)
        previous_end = endpoint
        by_cutoff[row["cutoff"]] = {"end_observation": endpoint, "bp": bp, "run": length, "fresh": True}
    return by_cutoff, finished


def flags(bp, run, market, effect, strength_min, persistence_min):
    return {
        "baseline": False,
        "A": True,
        "B": abs(bp) >= strength_min,
        "C": run is not None and run >= persistence_min,
        "D": market in (-1, 1) and market == effect,
        "E": market in (-1, 1) and effect == -market,
        "F": True,
    }


def assemble(inputs):
    protocol = inputs["protocol"]
    frozen = inputs["summary"]["exploratory_e"]
    assert frozen == inputs["checkpoint"]["E"]["exploratory"]
    assert inputs["summary"]["a_to_h"] == inputs["checkpoint"]["E"]["a_to_h"]
    cohort = inputs["cohort"]
    train = [r for r in cohort if r["partition"] == "training"]
    test = [r for r in cohort if r["partition"] == "validation"]
    purged = [r for r in cohort if r["partition"] == "purged"]
    assert (len(train), len(test), len(purged)) == (frozen["train_n"], frozen["validation_n"], frozen["purged_n"])
    assert len(cohort) == len({r["day"] for r in cohort})
    assert all(a["exit"] <= b["entry"] for a, b in zip(cohort, cohort[1:]))
    for row in cohort:
        assert row["macro_cutoff"] <= row["signal"] < row["entry"] < row["exit"]
        assert row["target_y"] == int(row["original_return_percent"] > 0)
    assert max(r["exit"] for r in train) < frozen["train_labels_mature_before"]
    assert frozen["train_labels_mature_before"] < frozen["validation_start"] <= min(r["signal"] for r in test)
    stream, completed = run_history(inputs["changes"])
    calibration_end = max(r["macro_cutoff"] for r in train)
    calibration_strength = [item for row in train if (item := stream[row["macro_cutoff"]])["fresh"]]
    assert len(calibration_strength) == len({item["end_observation"] for item in calibration_strength})
    assert all(stream[row["macro_cutoff"]]["bp"] == row["macro_dgs10_bp_1d"] for row in cohort)
    strength_min = nearest_rank([abs(r["bp"]) for r in calibration_strength], protocol["strength_quantile"])
    past_runs = [item for item in completed if item["known_complete_at"] <= calibration_end]
    persistence_min = max(protocol["persistence_minimum_run"],
                          nearest_rank([r["length"] for r in past_runs], protocol["persistence_quantile"]))
    beta = frozen["augmented_coefficients"][-1]
    scale = frozen["macro_training_sd"]
    assert scale > 0
    calibration = {
        "last_training_macro_cutoff": calibration_end,
        "strength_threshold_abs_bp": strength_min,
        "strength_training_n": len(calibration_strength),
        "strength_training_rows": calibration_strength,
        "persistence_threshold_distinct_observations": persistence_min,
        "persistence_training_n_completed_runs": len(past_runs),
        "persistence_training_completed_runs": past_runs,
        "frozen_training_macro_coefficient": beta,
        "frozen_training_scale_bp": scale,
    }
    output = []
    for row in test:
        cutoff = date_time(row["macro_cutoff"])
        feature = stream[row["macro_cutoff"]]
        source = inputs["states"].get((cutoff - DAY).date().isoformat())
        if source is not None:
            assert date_time(source["earliest_close_boundary"]) < cutoff
        market = source["dir"] if source else None
        # Marginal logit direction versus a physical 0 bp move. No imposed ETH sign.
        signed_effect = beta * feature["bp"] / scale
        direction = sign(signed_effect)
        if not feature["fresh"]:
            direction = 0
        used = flags(feature["bp"], feature["run"], market, direction, strength_min, persistence_min)
        base = row["exploratory_baseline_p"]
        aug = row["exploratory_augmented_p"]
        assert 0 < base < 1 and 0 < aug < 1
        candidates = {}
        for name in VARIANTS:
            adjusts = name in ("A", "B", "C", "D") and used[name]
            probability = aug if adjusts else base
            brier, log_loss = losses(probability, row["target_y"])
            candidates[name] = {"active": used[name], "probability": probability,
                                "probability_overlay_enabled": adjusts,
                                "brier": float(brier), "log_loss": float(log_loss)}
        observed = sign(row["original_return_percent"])
        output.append(row | {"macro": feature, "macro_logit_effect_vs_zero_bp": signed_effect,
                             "macro_eth_direction": direction, "prior_market_direction": market,
                             "prior_market_state": source, "market_adverse_move": (
                                 observed == -market if market in (-1, 1) else None),
                             "realized_return_direction": observed,
                             "interpretation": "higher_ETH_log_odds" if direction == 1 else
                             "lower_ETH_log_odds" if direction == -1 else "neutral_or_no_fresh_observation",
                             "candidates": candidates})
    return calibration, output


def losses(p, y):
    p = np.clip(p, 1e-15, 1 - 1e-15)
    return (p - y) ** 2, -np.where(y == 1, np.log(p), np.log1p(-p))


def draws(rows, protocol, block):
    first = datetime.fromisoformat(rows[0]["day"]).date()
    dates = [(datetime.fromisoformat(row["day"]).date() - first).days for row in rows]
    n = dates[-1] + 1
    assert n >= 3 * block
    rng = np.random.default_rng(protocol["bootstrap_seed"])
    reps = protocol["bootstrap_repetitions"]
    starts = rng.integers(0, n - block + 1, size=(reps, ceil(n / block)))
    days = (starts[..., None] + np.arange(block)).reshape(reps, -1)[:, :n]
    index = np.full(n, -1)
    index[dates] = np.arange(len(rows))
    return index[days]


def reselection(values, ix):
    selected = values[ix]
    return np.where(ix >= 0, selected, np.nan)


def estimate(values, ix):
    bootstrap = reselection(values, ix)
    counts = np.isfinite(bootstrap).sum(axis=1)
    boot_means = np.divide(np.nansum(bootstrap, axis=1), counts,
                           out=np.full(len(counts), np.nan), where=counts > 0)
    return boot_means[np.isfinite(boot_means)]


def interval(values):
    if not len(values):
        return None
    return np.quantile(values, [.025, .975]).tolist()


def holm(tests):
    ordered = sorted(tests, key=lambda term: term["p_bootstrap_approx"])
    running = 0.0
    for i, metric in enumerate(ordered):
        running = max(running, min(1.0, (len(ordered) - i) * metric["p_bootstrap_approx"]))
        metric["holm_p"] = running


def score(inputs, rows):
    protocol = inputs["protocol"]
    y = np.array([r["target_y"] for r in rows])
    blocks = {size: draws(rows, protocol, size) for size in protocol["bootstrap_calendar_days"]}
    p0 = np.array([r["candidates"]["baseline"]["probability"] for r in rows])
    base = losses(p0, y)
    out, tests = {}, []
    primary_block = protocol["bootstrap_calendar_days"][0]
    for name in VARIANTS:
        p = np.array([r["candidates"][name]["probability"] for r in rows])
        activation = np.array([r["candidates"][name]["active"] for r in rows], dtype=float)
        overlay_n = sum(r["candidates"][name]["probability_overlay_enabled"] for r in rows)
        result = {"n": len(rows), "active_n": int(activation.sum()), "probability_overlay_n": overlay_n,
                  "actual_probability_change_n": int(np.count_nonzero(p != p0)),
                  "active_frequency": float(activation.mean()),
                  "active_ci95_by_block_days": {str(size): interval(estimate(activation, ix))
                                               for size, ix in blocks.items()}}
        for metric, data, baseline in zip(("brier", "log_loss"), losses(p, y), base, strict=True):
            delta = data - baseline
            saved = {"value": float(data.mean()), "delta_vs_baseline": float(delta.mean()),
                     "ci95_by_block_days": {}, "delta_ci95_by_block_days": {}}
            for size, ix in blocks.items():
                saved["ci95_by_block_days"][str(size)] = interval(estimate(data, ix))
                boot = estimate(delta, ix)
                saved["delta_ci95_by_block_days"][str(size)] = interval(boot)
                if size == primary_block and name in "ABCD":
                    observed = delta.mean()
                    saved["p_bootstrap_approx"] = float(
                        (1 + np.count_nonzero(np.abs(boot - observed) >= abs(observed))) / (len(boot) + 1))
                    tests.append(saved)
            result[metric] = saved
        out[name] = result
    assert len(tests) == 8
    holm(tests)
    return out


def warning_diagnostics(rows, protocol):
    adverse = np.array([float(r["market_adverse_move"]) if r["market_adverse_move"] is not None else np.nan for r in rows])
    warning = np.array([r["candidates"]["E"]["active"] for r in rows])
    usable = np.isfinite(adverse)
    diff_ci = {}
    for block in protocol["bootstrap_calendar_days"]:
        ix = draws(rows, protocol, block)
        all_a, all_b = (reselection(np.where(mask, adverse, np.nan), ix) for mask in (warning, ~warning))
        keep = np.isfinite(all_a).any(axis=1) & np.isfinite(all_b).any(axis=1)
        diff_ci[str(block)] = interval(np.nanmean(all_a[keep], axis=1) - np.nanmean(all_b[keep], axis=1)) if keep.any() else None
    return {"alert_n_with_direction": int((warning & usable).sum()),
            "other_n_with_direction": int((~warning & usable).sum()),
            "alert_adverse_count": int(np.nansum(adverse[warning])),
            "other_adverse_count": int(np.nansum(adverse[~warning])),
            "adverse_frequency_difference_ci95_by_block_days": diff_ci}


def write(path, data):
    (HERE / path).write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def main():
    inputs, manifest = read_inputs()
    parameters, rows = assemble(inputs)
    kept = inputs["summary"]["exploratory_e"]
    metrics = score(inputs, rows)
    assert abs(metrics["baseline"]["brier"]["value"] - kept["baseline_brier"]) < 1e-12
    assert abs(metrics["A"]["brier"]["value"] - kept["augmented_brier"]) < 1e-12
    assert abs(metrics["baseline"]["log_loss"]["value"] - kept["baseline_log_loss"]) < 1e-12
    assert abs(metrics["A"]["log_loss"]["value"] - kept["augmented_log_loss"]) < 1e-12
    for name in "ABCD":
        assert not any(term["delta_vs_baseline"] < 0 and term["holm_p"] < .05
                       for term in (metrics[name]["brier"], metrics[name]["log_loss"]))
    warning = warning_diagnostics(rows, inputs["protocol"])
    interpretation = Counter(row["interpretation"] for row in rows)
    assert inputs["summary"]["a_to_h"]["trainable_and_validatable_same_target_origin_count"] == 0
    result = {
        "status": "exploratory_reused_m04_validation", "new_out_of_sample_n": 0,
        "cohort": {"train": kept["train_n"], "validation": kept["validation_n"], "purged": kept["purged_n"]},
        "m04_always_on_comparison_preserved": {k: kept[k] for k in ("baseline_brier", "augmented_brier", "delta_brier_ci95")},
        "a_to_h": inputs["summary"]["a_to_h"],
        "results": metrics, "warning_only_diagnostics": warning,
        "interpretation_only_directions": dict(interpretation),
        "decision": {name: ("reject_price_and_probability_candidate" if name in "ABCD"
                            else "retain_as_unvalidated_research_annotation_only") for name in "ABCDEF"},
        "decision_basis": "No fresh holdout or verified matched A–H panel. Check paired losses and adjusted inference on reused validation.",
    }
    write("input_manifest.json", {"m04_commit": HEAD, "files": manifest})
    write("calibration.json", parameters)
    write("comparison_rows.json", rows)
    write("results.json", result)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
