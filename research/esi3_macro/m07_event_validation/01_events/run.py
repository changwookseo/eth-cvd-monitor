"""Build the event registry using contemporaneous evidence and frozen M02 inputs."""
from collections import Counter
from datetime import datetime, time, timedelta, timezone
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
from zoneinfo import ZoneInfo

import openpyxl

from collect import HERE, ROOT, PRIMARY, EXTENDED

NY = ZoneInfo("America/New_York")
PRIMARY_START = "2026-06-05"


def load(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def iso(day, clock, zone=NY):
    return datetime.combine(datetime.fromisoformat(day).date(), clock, zone).astimezone(timezone.utc).isoformat()


def plain(path):
    return " ".join(unescape(re.sub(r"<[^>]*>", " ", path.read_text())).split())


def main():
    raw = HERE / "raw"
    manifest = load(HERE / "source_manifest.json")
    for entry in manifest:
        if "sha256" in entry:
            assert sha256((raw / entry["file"]).read_bytes()).hexdigest() == entry["sha256"]
    references = ["m02_collection/event_candidates.json", "m02_remaining/fed_expectations_surprises.json",
                  "m02_remaining/boj_timing_expectations.json", "m02_remaining/geopolitical_review.json",
                  "m02_remaining/etf_publication_evidence.json", "m03_quantification/a_economic_events.json",
                  "m02_collection/asof_alfred.json", "m02_remaining/raw/fed_usmpd.xlsx",
                  "m02_remaining/evidence_manifest.json", "m02_collection/manifest.json"]
    saved = {name: sha256((ROOT / name).read_bytes()).hexdigest() for name in references}
    write(HERE / "prior_sources.json", saved)
    fed = {r["day"]: r for r in load(ROOT / references[1])}
    wb = openpyxl.load_workbook(ROOT / references[7], read_only=True, data_only=True)
    press_time = {r[0].date().isoformat(): r[1].replace(tzinfo=NY).astimezone(timezone.utc).isoformat()
                  for r in list(wb["Press Conferences"].values)[1:]}
    wb.close()
    schedule = plain(raw / "schedule_2026.html")
    assert "August 09, 2024" in schedule and "2:30 p.m. Eastern Time" in schedule
    events, notes = [], []

    def add(key, family, day, kind, published, **columns):
        events.append({"id": key, "family": family, "day": day, "kind": kind,
                       "scope": "core" if day >= PRIMARY_START else "fomc_extended",
                       "actual_release_at": None, "first_schedule_at": None, "schedule_evidence_date": None,
                       "event_anchor_at": published, "expected": None, "actual": None, **columns})

    for compact in sorted(PRIMARY + EXTENDED):
        day = datetime.strptime(compact, "%Y%m%d").date()
        label = str(day)
        official = (ROOT / f"m02_collection/raw/fed/{compact}.html" if compact in (*PRIMARY, "20260429")
                    else raw / f"statement_{compact}.html")
        live = re.search(r"For release at (\d+):(\d+) p\.m\. (EDT|EST)", plain(official))
        assert live
        statement = iso(label, time(int(live[1]) + 12, int(live[2])))
        add(f"FOMC-{label}", "FOMC_statement", label, "scheduled", statement,
            actual_release_at=statement, schedule_evidence_date="2024-08-09",
            actual=fed.get(label, {}).get("actual_target_range_percent"), actual_unit="percent_range",
            sources=[str(official.relative_to(ROOT)), str((raw / "schedule_2026.html").relative_to(ROOT))],
            expected_reason="public predecision consensus not verified in frozen evidence")
        conference = raw / f"press_{compact}.html"
        if not conference.exists() or label not in press_time:
            notes.append({"id": f"FOMC-PC-{label}", "reason": "official page or anchor unavailable"})
            continue
        assert (datetime.fromisoformat(press_time[label]) - datetime.fromisoformat(statement)).total_seconds() == 1800
        add(f"FOMC-PC-{label}", "FOMC_press_conference", label, "scheduled", press_time[label],
            precise_timing_basis="official meeting page and SF Fed event-study timestamp; actual first spoken second unverified",
            actual_release_at=None, schedule_evidence_date="2024-08-09",
            sources=[str(conference.relative_to(ROOT)), references[7]])

    for item in load(ROOT / references[5]):
        if item["kind"] != "new_period":
            continue
        day = (datetime.fromisoformat(item["available_by"]).date() - timedelta(days=1))
        name = f"{item['indicator']}_{day:%Y%m%d}.html"
        path = raw / name
        if not path.exists():
            notes.append({"id": name, "reason": "official release unavailable"})
            continue
        release = plain(path)
        day_text = f"{day:%B} {day.day}, {day.year}"
        # Read the embargo line, rather than the next-release calendar in the body.
        m = re.search(r"embargoed until.{0,180}?8:30 a\.m\..{0,80}?" + re.escape(day_text), release, re.I)
        if not m:
            notes.append({"id": name, "reason": "official embargo timestamp did not match"})
            continue
        anchor = iso(str(day), time(8, 30))
        add(f"{item['indicator']}-{day}", item["indicator"], str(day), "scheduled", anchor,
            actual_release_at=anchor, actual=item["actual"], actual_unit=item["unit"],
            actual_basis="M02 as-of vintage for the released observation period; not a rounded headline change",
            period=item["period"], sources=[str(path.relative_to(ROOT)), references[5]])

    for item in load(ROOT / references[2]):
        day = item["day"]
        # Current M02 confirmed only an outcome-report bound in two cases; a retrospective vendor stamp alone is separate.
        add(f"BOJ-{day}", "BOJ", day, "scheduled", None,
            schedule_evidence_date="2025-07-31", reported_decision_time_unvalidated=item["vendor_reported_decision_time"],
            outcome_available_by=item["independent_published_outcome_available_by"],
            expected=item["expectation_percent"], expected_at=item["expectation_published_at"],
            actual=item["official_rate_percent"], actual_unit="percent",
            policy_interpretation="neutral_if_expected_and_same_rate",
            sources=[references[2], str((raw / "boj_schedule_2026.pdf").relative_to(ROOT))])

    for item in load(ROOT / references[3]):
        if item["state"] != "verified_public_inspection_event":
            continue
        stamp = item["public_inspection_at"]
        add(f"FR-{item['document_number']}", "geopolitical_trade_disclosure", stamp[:10],
            "unscheduled_disclosure_proxy", stamp, actual_release_at=stamp,
            precise_timing_basis="public inspection timestamp; earlier news and schedule unverified",
            title=item["title"], sources=[references[3], item["document_url"]])

    for day, item in load(ROOT / references[4]).items():
        published = item["available_by"]
        add(f"ETF-{day}", "ETH_spot_ETF", published[:10], "publication_bound_only", None,
            outcome_available_by=published, actual=item["historical_total_usd"], actual_unit="USD",
            period=day, sources=[references[4]])

    continuous = []
    seen = set()
    for row in load(ROOT / references[6]):
        for key in ("DGS10", "DEXJPUS", "DCOILWTICO", "DCOILBRENTEU"):
            item = row["series"][key]
            if item["state"] != "asof_eligible" or (key, item["observed_date"]) in seen:
                continue
            seen.add((key, item["observed_date"]))
            record = item["record"]
            assert record["available_by"] <= row["cutoff"]
            continuous.append({"series": key, "observation": item["observed_date"], "value": record["value"],
                               "available_by": record["available_by"], "archive": item["archive_file"],
                               "publication_time": record["published_at"]})
    assert len(events) == len({item["id"] for item in events})
    events.sort(key=lambda x: (x["day"], x["event_anchor_at"] or "", x["id"]))
    result = {"events": dict(Counter(e["family"] for e in events)), "timed_events": sum(bool(e["event_anchor_at"]) for e in events),
              "continuous": dict(Counter(r["series"] for r in continuous)), "DXY": "124 archived values, none point-in-time admitted",
              "unresolved": notes, "first_schedule_exact_times_count": 0}
    write(HERE / "events.json", events)
    write(HERE / "continuous_observations.json", continuous)
    write(HERE / "summary.json", result)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
