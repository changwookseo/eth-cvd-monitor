"""Audit the fair A–E comparison and compute only the descriptive matched panel available."""
from collections import defaultdict
from pathlib import Path
import json
from random import Random
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "06_outcomes"))
from run import rate  # Direct script execution loads stage 06 under the name 'run'.
from collect import load, write

SPLIT = "2026-09-01T00:00:00+00:00"


def disjoint(existing, a, b):
    return not any(a < end and start < b for start, end in existing)


def paired_interval(differences):
    if len(differences) < 8:
        return None
    rng = Random(20261202)
    n = len(differences)
    draws = sorted(sum(rng.choices(differences, k=n)) / n for _ in range(1999))
    return [draws[49], draws[1949]]


def main():
    pairs = load(HERE.parent / "06_outcomes/outcomes.json")
    selected = defaultdict(list)
    used = defaultdict(list)
    rejected = defaultdict(int)
    state_mismatch = defaultdict(int)
    for row in pairs:
        if row["scope"] != "core" or not row["control"]:
            continue
        a, b = row["event"], row["control"]
        if a["directional_continuation"] is None or b["directional_continuation"] is None:
            continue
        assert b["cutoff"] < a["cutoff"]
        key = a["horizon_days"]
        if a["original_observed_direction"] != b["original_observed_direction"]:
            state_mismatch[key] += 1
            continue
        sides = [(a["cutoff"], a["outcome_end"]), (b["cutoff"], b["outcome_end"])]
        if not disjoint([sides[0]], *sides[1]) or not all(disjoint(used[key], *side) for side in sides):
            rejected[key] += 1
            continue
        used[key].extend(sides)
        # No fitting is performed. A training-period row whose results cross the split is excluded there.
        partition = ("late_exploratory" if a["cutoff"] >= SPLIT and b["cutoff"] >= SPLIT else
                     "early_exploratory" if max(a["outcome_end"], b["outcome_end"]) <= SPLIT else "straddles_split")
        selected[key].append(row | {"partition": partition, "matching_estimand": "observed_state_continuation_not_forecast_success"})
    summary = {}
    for h in (1, 3, 7):
        rows = selected[h]
        groups = defaultdict(list)
        for row in rows:
            direction = str(row["event"]["original_observed_direction"])
            group = row["reset_group"]
            groups[(direction, "all")].append(row)
            groups[(direction, str(group))].append(row)
        differences = [int(r["event"]["directional_continuation"]) - int(r["control"]["directional_continuation"]) for r in rows]
        summary[str(h)] = {
            "pair_n": len(rows), "overlap_rejections": rejected[h], "reset_state_mismatch_rejections": state_mismatch[h],
            "paired_difference_ci95_descriptive": paired_interval(differences),
            "event": rate([r["event"]["directional_continuation"] for r in rows]),
            "control": rate([r["control"]["directional_continuation"] for r in rows]),
            "paired_difference_descriptive": sum(differences) / len(differences) if differences else None,
            "groups": [{"observed_direction": x, "reaction": m,
                        "event": rate([r["event"]["directional_continuation"] for r in same]),
                        "control": rate([r["control"]["directional_continuation"] for r in same])}
                       for (x, m), same in sorted(groups.items())],
            "partition_counts": {part: sum(r["partition"] == part for r in rows)
                                 for part in ("early_exploratory", "late_exploratory", "straddles_split")},
        }
    report = {
        "same_target_same_origin_a_to_h_rows": 0, "exact_original_direction_forecasts": 0,
        "forecast_P_Y_given_X": None, "forecast_P_Y_given_X_M": None, "forecast_improvement": None,
        "brier": None, "log_loss": None, "early_signal_error_reduction": None, "correct_signal_loss": None,
        "research_groups_A_to_E": dict.fromkeys("ABCDE", "not_estimable_no_matched_original_forecast_panel"),
        "same_cutoff_updated_eth_only_comparator": "blocked_original_forecast_output_missing",
        "split": SPLIT, "independently_validated_forecast_rows": 0, "descriptive_matched_reset_panel": summary,
    }
    write(HERE / "matched_rows.json", {str(h): rs for h, rs in selected.items()})
    write(HERE / "summary.json", report)
    print(json.dumps(report))


if __name__ == "__main__":
    main()
