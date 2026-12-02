"""Record the earliest reviewed schedule posting evidence without guessing the first announcement."""
from datetime import datetime, time
from hashlib import sha256
import json
import re

from run import HERE, load, plain, iso, write

RAW = HERE / "raw"
events = load(HERE / "events.json") + load(HERE / "supplement.json")["events_added"]
for item in load(HERE / "schedule_sources.json"):
    if "sha256" in item:
        assert sha256((RAW / item["file"]).read_bytes()).hexdigest() == item["sha256"]

confirmed = []
for event in events:
    if event["kind"] != "scheduled":
        continue
    name, day = event["family"], event["day"]
    bound, source, evidence_date = None, None, None
    if name.startswith("FOMC"):
        earlier = day == "2025-01-29"
        source = "fed_2024_early_calendar.html" if earlier else "schedule_2026.html"
        evidence_date = "2023-06-23" if earlier else "2024-08-09"
        content = plain(RAW / source)
        if earlier:
            assert "January 28-29, 2025" in content and "11:30 a.m. EDT" in content
        else:
            assert "1:30 p.m. EDT" in content
        bound = iso(evidence_date, time(11, 30) if earlier else time(13, 30))
    elif name == "BOJ":
        evidence_date = "2025-07-31"
        source = "boj_schedule_2026.pdf"
    else:
        d = datetime.fromisoformat(day)
        date_string = f"{d:%B} {d.day}, {d.year}"
        pool = sorted([*RAW.glob(f"{name}_*.html"), *RAW.glob(f"scheduleproof_{name}_*.html")])
        candidates = []
        for path in pool:
            release_day = datetime.strptime(path.stem[-8:], "%Y%m%d").date()
            if release_day >= d.date():
                continue
            doc = plain(path)
            if re.search(r"(?:scheduled to be (?:published|released) on|Next release:).{0,100}?"
                         + re.escape(date_string) + r".{0,18}?8:30 a\.m\.", doc, re.I):
                stamp = iso(str(release_day), time(8, 30))
                candidates.append((stamp, path.name, str(release_day)))
        if candidates:
            bound, source, evidence_date = min(candidates)
    event_day = datetime.fromisoformat(day).date()
    if bound:
        assert datetime.fromisoformat(bound).date() < event_day
    confirmed.append({"event": event["id"], "first_ever_schedule_public_at": None,
                      "earliest_reviewed_documented_schedule_at": bound,
                      "schedule_document_date": evidence_date, "source": source})
write(HERE / "schedule_proof.json", confirmed)
print(json.dumps({"scheduled_rows": len(confirmed), "documented_publication_times": sum(bool(x["earliest_reviewed_documented_schedule_at"]) for x in confirmed)}))
