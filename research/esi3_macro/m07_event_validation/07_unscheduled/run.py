"""Separate public inspection disclosures from scheduled releases and from the news onset."""
from datetime import timedelta
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "04_shock"))
from shock import window, calendar_reset, classify
from market import Evidence, MIN, dt
from collect import write


def main():
    evidence = Evidence()
    rows = []
    for item in evidence.events:
        if item["kind"] != "unscheduled_disclosure_proxy":
            continue
        at = dt(item["event_anchor_at"])
        prev = evidence.at(at)
        points = {str(m): window(evidence, at, at + timedelta(minutes=m)) for m in (5, 15, 30, 60, 120)}
        reset = calendar_reset(at)
        through = window(evidence, at, reset - MIN)
        rows.append({"event": item["id"], "title": item["title"], "public_inspection_at": at.isoformat(),
                     "earliest_news_at": None, "market_before_descriptive_only": {
                         "spot_return_60m": prev["previous_hour_return_percent"], "spot_flow": prev["spotFlow60m"],
                         "futures_flow": prev["futuresFlow60m"], "observed_state": prev["daily"]["observed_state"]},
                     "shock": points, "reset_at": reset.isoformat(), "through_reset": through,
                     "classification": classify(points["5"]["move_percent"], through["move_percent"], .10)})
    summary = {"public_disclosures": len(rows), "earliest_news_verified": 0, "confirmed_war_or_emergency_onsets": 0,
               "five_minute_returns_percent": [r["shock"]["5"]["move_percent"] for r in rows],
               "reset_returns_percent": [r["through_reset"]["move_percent"] for r in rows]}
    write(HERE / "disclosures.json", rows)
    write(HERE / "summary.json", summary)
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
