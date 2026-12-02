"""Align the single recovered FOMC press-conference anchor."""
from collect import HERE, WORK, load, write
from market import Evidence, dt
from run import LEADS
import json

def main():
    evidence = Evidence()
    item, = load(WORK / "01_events/supplement.json")["events_added"]
    assert all(row["id"] != item["id"] for row in load(HERE / "lead.json"))
    when = dt(item["event_anchor_at"])
    windows = {name: evidence.at(when - lag) for name, lag in LEADS.items()}
    assert all(cell["spot_close"] is not None for cell in windows.values())
    control = evidence.control_time(item)
    row = {"id": item["id"], "family": item["family"], "scope": item["scope"], "event_at": when.isoformat(),
           "lead": windows, "control_pre": evidence.at(control) if control else None}
    write(HERE / "supplement.json", [row])
    print(json.dumps({"recovered_event": item["id"], "snapshots": len(windows)}))


if __name__ == "__main__":
    main()
