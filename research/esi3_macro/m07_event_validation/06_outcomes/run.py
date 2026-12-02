"""Measure descriptive continuation and literal level touch, separate from forecast scoring."""
from datetime import timedelta
import json
from math import sqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "04_shock"))
from shock import change, sign
from market import Evidence, dt, DAY
from collect import load, write

HORIZONS = (1, 3, 7)


def rate(y):
    n = len(y)
    if not n:
        return {"n": 0, "success": 0, "rate": None, "wilson95_descriptive": None}
    k, z = sum(y), 1.959963984540054
    p = k / n
    center = (p + z*z/(2*n)) / (1+z*z/n)
    half = z * sqrt(p*(1-p)/n+z*z/(4*n*n)) / (1+z*z/n)
    return {"n": n, "success": k, "rate": p, "wilson95_descriptive": [max(0, center-half), min(1, center+half)]}


def outcomes(evidence, reset, horizon):
    state = evidence.daily_asof(reset)
    end = reset + horizon * DAY
    prior = evidence.prices.get(reset)
    end_price = evidence.prices.get(end)
    ret = change(float(end_price["close"]), float(prior["close"])) if prior and end_price else None
    direction = (state["observed_state"] or {}).get("dir")
    target_row = state["original_target_levels"]
    levels = {key: (target_row[key][0]["level"] if target_row and target_row[key] else None)
              for key in ("up", "down")}
    observed = [evidence.prices.get(reset + step * DAY) for step in range(1, horizon+1)]
    up = any(float(item["high"]) >= levels["up"] for item in observed) if levels["up"] and all(observed) else None
    down = any(float(item["low"]) <= levels["down"] for item in observed) if levels["down"] and all(observed) else None
    future_direction = evidence.state.get(str(end.date() - DAY), {}).get("dir")
    return {"horizon_days": horizon, "cutoff": reset.isoformat(), "outcome_end": end.isoformat(),
            "return_percent": ret, "original_observed_direction": direction,
            "directional_continuation": sign(ret) == direction if ret is not None and direction in (-1, 1) else None,
            "archived_state_flip_at_endpoint": future_direction == -direction
            if direction in (-1, 1) and future_direction in (-1, 1) else None,
            "original_closest_levels": levels, "literal_up_touch": up, "literal_down_touch": down,
            "original_forecast_correct": None, "original_signal_transition_error": None,
            "original_a_to_h_probability": None}


def main():
    evidence = Evidence()
    prior = load(HERE.parent / "05_reset/reset.json")
    unique = {}
    for item in prior:
        # Keep one scheduled origin per reset, choosing the earliest documented anchor.
        unique.setdefault(item["reset_at"], item)
    rows = []
    for reset, item in sorted(unique.items()):
        t = dt(reset)
        control = dt(item["control"]["reset_at"]) if item["control"] else None
        group = item["threshold_scenarios"]["0.1"]["group"]
        for horizon in HORIZONS:
            rows.append({"id": item["id"], "scope": item["scope"], "reset_group": group,
                         "event": outcomes(evidence, t, horizon),
                         "control": outcomes(evidence, control, horizon) if control else None})
    summary = {}
    for scope in ("core", "fomc_extended"):
        summary[scope] = {}
        for horizon in HORIZONS:
            # Prevent overlapping event outcomes within this scope and horizon.
            selected, last = [], ""
            for r in rows:
                m = r["event"]
                if r["scope"] == scope and m["horizon_days"] == horizon and m["cutoff"] >= last and m["return_percent"] is not None:
                    selected.append(r)
                    last = m["outcome_end"]
            summary[scope][str(horizon)] = {
                "disjoint_event_windows": len(selected),
                "selected_origins": [r["event"]["cutoff"] for r in selected],
                **{key: rate([r["event"][key] for r in selected if r["event"][key] is not None])
                   for key in ("directional_continuation", "archived_state_flip_at_endpoint", "literal_up_touch", "literal_down_touch")},
            }
    report = {"unique_event_days": len(unique), "outcomes_by_scope": summary, "historical_selected_forecast_n": 0,
              "early_transition_filter_errors": None, "transition_absence_within_10d_errors": None,
              "a_to_h_1_7_30_rowwise_matched_n": 0, "paired_a_to_h_score_available": False}
    write(HERE / "outcomes.json", rows)
    write(HERE / "summary.json", report)
    print(json.dumps(report))


if __name__ == "__main__":
    main()
