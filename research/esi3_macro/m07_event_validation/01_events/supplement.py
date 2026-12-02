"""Recover one missing press-conference link and extract original statement targets."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import re
import json
import openpyxl

from run import HERE, ROOT, plain, load, write


def main():
    proof = load(HERE / "recovery_source.json")
    path = HERE / proof["path"]
    assert sha256(path.read_bytes()).hexdigest() == proof["sha256"]
    assert "Press Conference" in plain(path) and "January 28, 2026" in plain(path)
    book = openpyxl.load_workbook(ROOT / "m02_remaining/raw/fed_usmpd.xlsx", read_only=True, data_only=True)
    anchor, = [row[1].replace(tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc).isoformat()
               for row in list(book["Press Conferences"].values)[1:] if row[0].date().isoformat() == "2026-01-28"]
    book.close()
    new_event = {
        "id": "FOMC-PC-2026-01-28", "family": "FOMC_press_conference", "day": "2026-01-28",
        "kind": "scheduled", "scope": "fomc_extended", "actual_release_at": None, "first_schedule_at": None,
        "schedule_evidence_date": "2024-08-09", "event_anchor_at": anchor, "expected": None, "actual": None,
        "precise_timing_basis": "official meeting page and SF Fed event-study timestamp",
        "sources": [proof["url"], "m02_remaining/raw/fed_usmpd.xlsx"],
    }
    actual = {}
    for row in load(HERE / "events.json"):
        if row["family"] != "FOMC_statement":
            continue
        text = plain(ROOT / row["sources"][0]).replace("‑", "-").replace("–", "-")
        match = re.search(r"target range for the federal funds rate (?:by [^.;]+? to|at) ([\d\-/]+) to ([\d\-/]+) percent", text)
        assert match, row["id"]
        limits = [float(sum(Fraction(f) for f in token.split("-"))) for token in match.groups()]
        assert row["actual"] is None or limits == row["actual"]
        actual[row["id"]] = {"target_percent_range": limits, "official_source": row["sources"][0]}
    result = {"events_added": [new_event], "official_actuals": actual}
    write(HERE / "supplement.json", result)
    print(json.dumps({"events_added": 1, "actual_target_ranges_confirmed": len(actual)}))


if __name__ == "__main__":
    main()
