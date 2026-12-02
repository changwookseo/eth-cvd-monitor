from collections import Counter
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "04_shock"))
from shock import calendar_reset, classify, window
from market import Evidence, MIN, dt
from collect import load, write

THRESHOLDS = (.05, .10, .20)


def main():
    evidence = Evidence()
    shocks = load(HERE.parent / "04_shock/shock.json")
    rows = []
    for item in shocks:
        at = dt(item["event_at"])
        until = calendar_reset(at)
        end = window(evidence, at, until - MIN)
        first = item["windows"]["5"]
        a, total = first["move_percent"], end["move_percent"]
        assert first["base_boundary"] == end["base_boundary"]
        results = {str(t): classify(a, total, t) for t in THRESHOLDS}
        compare = None
        if item["controls"]:
            control = dt(item["control_at"])
            cutoff = calendar_reset(control)
            base = item["controls"]["5"]["move_percent"]
            benchmark = window(evidence, control, cutoff - MIN)
            compare = {"reset_at": cutoff.isoformat(), "metrics": benchmark,
                       "classification": classify(base, benchmark["move_percent"], .10)}
        rows.append({"id": item["id"], "family": item["family"], "scope": item["scope"], "event_at": item["event_at"],
                     "reset_at": until.isoformat(), "first_5m_percent": a, "through_reset": end,
                     "threshold_scenarios": results, "control": compare})
    report = {"rows": len(rows), "unique_reset_days": len({r["reset_at"] for r in rows}),
              "groups_by_threshold": {str(t): dict(Counter(r["threshold_scenarios"][str(t)]["group"] for r in rows))
                                      for t in THRESHOLDS},
              "core_groups_at_0_1": dict(Counter(r["threshold_scenarios"]["0.1"]["group"] for r in rows if r["scope"] == "core")),
              "control_rows": sum(r["control"] is not None for r in rows)}
    write(HERE / "reset.json", rows)
    write(HERE / "summary.json", report)
    print(json.dumps(report))


if __name__ == "__main__":
    main()
