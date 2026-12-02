"""User-approved limited reconstruction. Archived model results remain historical."""
import math

from recovered_execution_model import imbalance


def reaction_inputs(close, spot, futures, atr, direction, space):
    """Use dimensionless flow alignment and per-session ATR price response."""
    i = len(close) - 1
    vector = {key: space[key] for key in ("support", "resistance", "position", "width")}
    for name, rows in (("spot", spot), ("future", futures)):
        for window in (3, 7, 15):
            flow = imbalance(rows, i, window)
            if i < window or atr <= 0 or not math.isfinite(flow):
                continue
            move = (close[i] - close[i - window]) / (atr * window)
            flow_sign = (flow > 0) - (flow < 0)
            vector[f"{name}{window}_reaction"] = move * flow_sign
            vector[f"{name}{window}_alignment"] = direction * flow
        recent = imbalance(rows, i, 7)
        previous = imbalance(rows, i - 7, 7)
        if math.isfinite(recent) and math.isfinite(previous):
            vector[f"{name}Change"] = 100 * direction * (recent - previous)
    return vector


def error_correction(spot_match, pairs, rules):
    """Combine known hits by union and propagate unresolved operands."""
    stages = {name: rules[name] for name in ("tangent", "reaction")}
    stages["pairs"] = pairs
    matched = [name for name, result in stages.items() if result["hits"]]
    unknown = [name for name, result in stages.items() if result["unknown"]]
    if spot_match is True:
        matched.insert(0, "spot")
    elif spot_match is None:
        unknown.insert(0, "spot")
    return {
        "status": "filtered" if matched else "indeterminate" if unknown else "retained",
        "matched_stages": matched,
        "unknown_stages": unknown,
        "provenance": "LIMITED_RECONSTRUCTION",
    }


def breakout_candidate(event):
    """Use the saved close-position categories and zero acceleration boundary."""
    position = event["close_position"]
    acceleration = event["futures_acceleration"]
    if acceleration is None or position == "boundary":
        return "indeterminate"
    if position == "outside" and acceleration > 0:
        return "breakout_candidate"
    if position == "inside" and acceleration <= 0:
        return "defense_candidate"
    return "indeterminate"


def final_decision(direction, state, flow, signal, correction, reactions, confirmed_reversal):
    """Conservative precedence over contemporaneous observed evidence."""
    matching = [event["breakout_assessment"] for event in reactions if event["direction"] == direction]
    conflict = bool(direction and any(value == "nonaligned" for value in flow.values()))
    both_aligned = all(value == "aligned" for value in flow.values())
    if confirmed_reversal:
        label, reason = "observed_reversal", "confirmed_atr_direction_change"
    elif signal and correction["status"] == "retained":
        label, reason = "reversal_candidate", "retained_ewma_candidate"
    elif signal and correction["status"] == "indeterminate":
        label, reason = "indeterminate", "incomplete_signal_filter"
    elif direction and state == "strengthening" and both_aligned and "defense_candidate" not in matching:
        label, reason = "continuation_candidate", "strengthening_and_aligned_flow"
    elif direction and both_aligned and "breakout_candidate" in matching and "defense_candidate" not in matching:
        label, reason = "continuation_candidate", "directional_breakout_and_aligned_flow"
    elif direction and state == "slowing" and "defense_candidate" in matching and "breakout_candidate" not in matching:
        label, reason = "sideways_candidate", "slowing_and_defense"
    else:
        label, reason = "indeterminate", "insufficient_or_conflicting_evidence"
    return {
        "decision": label,
        "reason": reason,
        "observed_direction": direction or None,
        "candidate_direction": signal["direction"] if label == "reversal_candidate" else direction if label == "continuation_candidate" else None,
        "flow_conflict": conflict,
        "provenance": "LIMITED_RECONSTRUCTION",
    }
