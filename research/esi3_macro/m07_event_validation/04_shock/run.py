from collections import Counter
from datetime import timedelta
import json
from pathlib import Path

from shock import change, window
from market import Evidence, MIN, dt, last_close
from collect import load, write

HERE = Path(__file__).resolve().parent
HORIZONS = (5, 15, 30, 60, 120)


def main():
    evidence = Evidence()
    rows = []
    supplement = load(HERE.parent / "01_events/supplement.json")["events_added"]
    events = sorted(evidence.events + supplement, key=lambda row: (row["day"], row["event_anchor_at"] or "", row["id"]))
    for item in events:
        if item["kind"] != "scheduled" or not item["event_anchor_at"]:
            continue
        at = dt(item["event_anchor_at"])
        control = evidence.control_time(item)
        windows = {str(h): window(evidence, at, at + timedelta(minutes=h)) for h in HORIZONS}
        control_windows = {str(h): window(evidence, control, control + timedelta(minutes=h))
                           for h in HORIZONS} if control else None
        rows.append({"id": item["id"], "family": item["family"], "scope": item["scope"], "event_at": at.isoformat(),
                     "control_at": control.isoformat() if control else None, "windows": windows, "controls": control_windows})
    pairs = []
    dates = {row["event_at"][:10] for row in rows if row["family"] == "FOMC_press_conference"}
    for day in sorted(dates):
        statement = next(r for r in rows if r["id"] == f"FOMC-{day}")
        press = next(r for r in rows if r["id"] == f"FOMC-PC-{day}")
        a, b = statement["windows"]["5"]["move_percent"], press["windows"]["5"]["move_percent"]
        at = dt(press["event_at"])
        before = change(last_close("spot", at - MIN), last_close("spot", at - 6 * MIN))
        pairs.append({"day": day, "scope": statement["scope"], "statement_5m_pct": a, "press_5m_pct": b,
                      "press_pre_5m_pct": before,
                      "press_before_after_flip": before * b < 0 if before is not None and b is not None else None,
                      "opposite_sign": a * b < 0 if a is not None and b is not None else None})
    summary = {"scheduled_event_rows": len(rows), "distinct_days": len({r["event_at"][:10] for r in rows}),
               "press_statement_pairs": len(pairs),
               "press_before_after_sign_flip_count": sum(p["press_before_after_flip"] is True for p in pairs),
               "press_statement_sign_flip_count": sum(p["opposite_sign"] is True for p in pairs),
               "coverage_by_horizon": {str(h): dict(Counter(key for row in rows
               for key, value in row["windows"][str(h)].items()
               if key in ("move_percent", "oi_change_eth", "new_funding_rate_change", "liquidations") and value is not None))
                                       for h in HORIZONS}}
    write(HERE / "shock.json", rows)
    write(HERE / "fomc_pairs.json", pairs)
    write(HERE / "summary.json", summary)
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
