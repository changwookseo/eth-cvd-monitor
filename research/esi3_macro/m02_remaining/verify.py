"""Resolve M02 residuals and emit separate usable and unverified cohorts."""
from collections import Counter
import csv
from datetime import date, datetime, time, timedelta, timezone
from fractions import Fraction
from decimal import Decimal
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
from subprocess import check_output
from zoneinfo import ZoneInfo
from zipfile import ZipFile

import openpyxl

from technicals import calculate

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
OLD = HERE.parent / "m02_collection"
DAY = timedelta(days=1)
NY = ZoneInfo("America/New_York")
TOKYO = ZoneInfo("Asia/Tokyo")


def read(path):
    return json.loads(path.read_text())


def dump(name, data):
    (HERE / name).write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def text(path):
    if path.suffix == ".pdf":
        return check_output(["pdftotext", "-layout", str(path), "-"], text=True)
    return path.read_text(errors="replace")


def plain(body):
    return " ".join(unescape(re.sub(r"<[^>]*>", " ", body)).split())


def at(day, clock, zone):
    return datetime.combine(day, clock, zone).astimezone(timezone.utc)


def article_published(name):
    match = re.search(r'"datePublished"\s*:\s*"([^"]+)"', text(RAW / name))
    return datetime.fromisoformat(match.group(1).replace("Z", "+00:00"))


def fed_evidence():
    source = read(OLD / "event_candidates.json")["fed"]
    workbook = openpyxl.load_workbook(RAW / "fed_usmpd.xlsx", read_only=True, data_only=True)
    try:
        assert any("10 minutes before to 20 minutes after" in str(row) for row in workbook["README"].values)
        values = iter(workbook["Statements"].values)
        columns = next(values)
        statements = {row[0].date().isoformat(): dict(zip(columns, row, strict=True)) for row in values}
    finally:
        workbook.close()
    rows = []
    for event, month in zip(source[1:], ("jun", "jul", "sep", "oct"), strict=True):
        published = datetime.fromisoformat(event["record"]["published_at"])
        day = published.date().isoformat()
        official = plain(text(OLD / "raw" / event["archive_file"]))
        m = re.search(r"target range for the federal funds rate (?:by [^.;]+? to|at) ([\d\-/]+) to ([\d\-/]+) percent", official)
        lo, hi = [sum(Fraction(piece) for piece in token.split("-")) for token in m.groups()]
        survey_name = f"fed_sme_{month}.pdf"
        survey = text(RAW / survey_name)
        deadline = datetime.strptime(re.search(r"Received by: (\d{2}/\d{2}/\d{4})", survey)[1], "%m/%d/%Y")
        modal = re.search(r"Federal Funds Target Rate or Range Modal Forecasts.*?\nMedian\s+(\d+\.\d+)%", survey, re.S)
        med = float(modal[1])
        stmt = statements[day]
        assert deadline.date() < published.date() and stmt["date_time"].replace(tzinfo=NY) == published
        rows.append({
            "day": day, "published_at": published.isoformat(), "actual_target_range_percent": [float(lo), float(hi)],
            "actual_midpoint_percent": float((lo + hi) / 2), "survey_response_deadline": deadline.date().isoformat(),
            "survey_median_modal_forecast_percent_as_rounded_by_provider": med,
            "statement_window_start": (published - timedelta(minutes=10)).isoformat(),
            "statement_window_end": (published + timedelta(minutes=20)).isoformat(),
            "mp1_basis_points": round(stmt["MP1"] * 100, 9), "mp2_basis_points": round(stmt["MP2"] * 100, 9),
            "survey_archive": survey_name, "surprise_archive": "fed_usmpd.xlsx",
            "state": "retrospective_predecision_survey_and_market_window_verified_publication_of_derived_values_unverified",
        })
    return rows


def boj_evidence():
    preview = text(RAW / "boj_itc_preview.pdf")
    prior_times = preview.split("Prior BoJ rate decision timings:", 1)[1]
    support = {
        "260616": ("Jun 16", "boj_jun_poll.html", 1.0, None),
        "260731": ("Jul 31", "boj_jul_preview.html", 1.0, "boj_jul_report.html"),
        "260918": ("Sep 18", "boj_sep_poll.html", 1.25, None),
        "261030": (None, "boj_oct_predecision.html", 1.25, "boj_oct_report.html"),
    }
    output = []
    for code, (label, poll, expected, report) in support.items():
        day = datetime.strptime(code, "%y%m%d").date()
        official = text(OLD / "raw" / "boj" / (code + ".pdf"))
        rate = float(re.search(r"call rate to remain at around ([\d.]+)\s+percent", official)[1])
        reported = None
        if label:
            tokyo = datetime.strptime(re.search(rf"{label}:\s*(\d{{2}}:\d{{2}}) Tokyo", prior_times)[1], "%H:%M").time()
            reported = at(day, tokyo, TOKYO)
        bound = article_published(report) if report else None
        expected_pub = article_published(poll) if poll else None
        if code == "260731":
            assert "96% probability rates will be kept at the current level of 1.00%" in text(RAW / poll)
        assert expected_pub is None or expected_pub.date() < day
        assert bound is None or bound.astimezone(TOKYO).date() == day
        assert reported is None or bound is None or reported <= bound
        output.append({
            "day": day.isoformat(), "official_rate_percent": rate, "official_exact_release_time": None,
            "vendor_reported_decision_time": reported.isoformat() if reported else None,
            "independent_published_outcome_available_by": bound.isoformat() if bound else None,
            "expectation_percent": expected, "expectation_published_at": expected_pub.isoformat() if expected_pub else None,
            "expectation_type": ("Reuters sources expected hold" if code == "261030" else
                                 "Newsquawk premeeting market pricing (96% hold)" if code == "260731"
                                 else "Reuters economist poll"),
            "same_day_preview_jpy_ois_hike_probability_percent": 1 if code == "261030" else None,
            "same_day_preview_exact_publication_time": None,
            "archives": [x for x in (f"../m02_collection/raw/boj/{code}.pdf", "boj_itc_preview.pdf", poll, report) if x],
        })
    return output


def geopolitics():
    raw = read(OLD / "event_candidates.json")["geopolitics"]
    out = []
    for number, event in sorted(raw.items()):
        title = event["title"]
        correction = re.match(r"C\d+-(\d{4}-\d+)", number)
        if correction or re.search(r";\s*correction\b", title, re.I):
            category = "correction"
        elif re.match(r"Notice of (OFAC|Department of State) Sanctions Actions?\b", title, re.I):
            category = "sanctions_notice"
        elif re.match(r"(Adjusting Imports of|Imposing Tariffs on|Modifying Reciprocal Tariff Rates)\b", title, re.I):
            category = "executive_trade_action"
        elif re.match(r"(Continuation of the National Emergency|Blocking Property)\b", title, re.I):
            category = "national_emergency_or_legal_measure"
        else:
            category = "other_unreviewed"
        item = {
            "document_number": number, "title": title, "category": category,
            "publication_date": event["publication_date"], "archives": event["archives"],
            "correction_of": correction[1] if correction else None,
            "document_url": event["document_url"], "state": "not_admitted_event_identity_or_live_timing_unresolved",
        }
        govinfo = RAW / f"fr_{number}.txt"
        if govinfo.exists():
            assert category == "executive_trade_action" and not correction
            filed = re.search(r"Filed (\d{1,2}-\d{1,2}-\d{2});\s*(\d{1,2}:\d{2}\s+[ap]m)", text(govinfo))
            local = datetime.strptime(f"{filed[1]} {filed[2]}", "%m-%d-%y %I:%M %p")
            inspection = RAW / f"fr_pi_{number}.pdf"
            inspected = text(inspection)
            assert f"federalregister.gov/d/{number}" in inspected
            assert "filed them other than" in text(RAW / "nara_public_inspection.html").lower()
            assert local.date() < date.fromisoformat(event["publication_date"])
            item.update(
                public_inspection_at=local.replace(tzinfo=NY).astimezone(timezone.utc).isoformat(),
                first_other_media_publication_at=None, state="verified_public_inspection_event",
                evidence_files=[govinfo.name, inspection.name, "nara_public_inspection.html"],
            )
        out.append(item)
    assert len(out) == len({r["document_number"] for r in out})
    return out


def fx_and_calendar(evaluations):
    schedule = plain(text(RAW / "usd_h10_schedule.html"))
    assert "On Mondays at 4:15 p.m." in schedule
    holiday_page = plain(text(RAW / "usd_fed_holidays.html"))
    assert "September 7" in holiday_page and "October 12" in holiday_page
    market_holidays = {"2026-06-19", "2026-07-03", "2026-09-07", "2026-10-12", "2026-11-11", "2026-11-26"}
    weekly_audit = []
    for day in evaluations:
        fx = day["series"]["DEXJPUS"]
        if fx["state"] != "rejected":
            continue
        d = date.fromisoformat(day["day"])
        cutoff = datetime.fromisoformat(day["cutoff"])
        age = (cutoff - datetime.fromisoformat(fx["record"]["observed_at"])).total_seconds() / 3600
        name = f"usd_h10_{d:%Y%m%d}.html"
        html = text(RAW / name)
        release = datetime.strptime(re.search(r"Release Date: ([A-Za-z]+ \d+, \d+)", html)[1], "%B %d, %Y").date()
        assert release == d and fx["rejection"] == "stale data" and age > 240
        dates = re.findall(r'<th id="a[3-7]">\s*([A-Za-z]+\.?)\s+(\d+)\s*</th>', html)
        last = dates[-1]
        last_day = datetime.strptime(last[0].rstrip(".") + f" {last[1]} {d.year}", "%b %d %Y").date()
        japan = re.search(r'<th[^>]+>\s*JAPAN\s*</th>(.*?)</tr>', html, re.S)[1]
        rate = float(re.findall(r'<td[^>]*>\s*([0-9.]+)\s*</td>', japan)[-1])
        sure_bound = at(d + DAY, time(), NY)
        weekly_audit.append({
            "evaluation_day": day["day"], "input_cutoff": day["cutoff"], "prior_vintage": day["vintage"],
            "rejected_observation_day": fx["observed_date"], "observed_age_hours": age, "limit_hours": 240,
            "followup_official_release_date": str(release), "prior_week_final_observation_day": str(last_day),
            "official_last_usdjpy": rate, "regular_schedule_time_utc": at(d, time(16, 15), NY).isoformat(),
            "exact_actual_release_time": None, "conservative_date_only_bound": sure_bound.isoformat(),
            "reason": ("Monday holiday moves weekly publication to Tuesday" if d.weekday() == 1
                       else "weekly H.10 schedule and prior-vintage cutoff exclude the Monday release"),
            "admitted_at_original_cutoff": sure_bound <= cutoff, "evidence": name,
        })
    coverage = read(OLD / "daily_observation_coverage.json")
    for key, values in coverage.items():
        for day, cell in values.items():
            label = cell["observation"]
            if label == "source_blank_holiday_or_missing":
                cell["resolved_state"] = ("fed_holiday_and_source_blank" if day in market_holidays and key in {"DGS10", "DEXJPUS"}
                                          else "source_blank_cause_unconfirmed")
            elif label == "missing_or_not_yet_published_at_last_vintage":
                cell["resolved_state"] = "missing_or_release_pending_unresolved"
            elif label in {"observed_numeric", "zero"}:
                cell["resolved_state"] = label
                cell["at_cutoff_state"] = ("not_yet_observed_in_admitted_vintage"
                                            if cell["asof_status"] == "not_yet_in_admitted_vintage" else "available")
            else:
                cell["resolved_state"] = label
    etf = read(OLD / "etf_coverage.json")
    for cell in etf.values():
        if cell.get("total_usd") == 0:
            cell["resolved_state"] = "reported_zero"
        elif cell["state"] == "market_closed":
            cell["resolved_state"] = "market_closed"
        else:
            cell["resolved_state"] = "reported_numeric_publication_unverified" if cell.get("total_usd") is not None else cell["state"]
    return weekly_audit, {"daily_sources": coverage, "etf": etf}


def etf_evidence(coverage):
    dates = {"sep02": "2026-09-02", "sep10": "2026-09-10", "sep18": "2026-09-18", "sep21": "2026-09-21"}
    verified = {}
    for code, day in dates.items():
        name = f"etf_{code}_syndication.html"
        source = RAW / name
        if not source.exists():
            continue
        html = text(source)
        body = plain(html)
        assert "Farside Investors" in body
        published = re.search(r'<time[^>]*datetime="([^"]+)"', html, re.I)
        match = re.search(rf'{day} (?:TOTAL NET FLOW|KABUUANG NET FLOW):\s*(-?\d+(?:\.\d+)?)', body)
        assert published and match, name
        at_syndication = datetime.fromisoformat(published[1])
        assert at_syndication.date() > date.fromisoformat(day)
        total = float(Decimal(match[1]) * 1_000_000)
        current = coverage[day]["total_usd"]
        verified[day] = {
            "observation_day": day, "original_farside_first_publication_at": None,
            "farside_attributed_syndication_published_at": at_syndication.isoformat(),
            "available_by": at_syndication.isoformat(), "historical_total_usd": total,
            "saved_later_total_usd": current,
            "total_revision_between_two_snapshots": "none_detected" if total == current else "different_totals",
            "state": "verified_historical_total_available_by_syndication", "archive": name,
        }
    return verified


def comparison(evaluations):
    artifact = RAW / "backtest_artifact.zip"
    manifest = read(RAW / "backtest_artifacts.json")["artifacts"][0]
    assert manifest["digest"] == "sha256:" + sha256(artifact.read_bytes()).hexdigest()
    with ZipFile(artifact) as archive:
        original_collection = json.loads(archive.read("research_data/collection_status.json"))
        (events_path,) = [name for name in archive.namelist() if name.endswith("/events.csv")]
        events = csv.DictReader(archive.read(events_path).decode().splitlines())
        by_hour = Counter(row["signal_utc_hour"] for row in events)
        (meta_path,) = [name for name in archive.namelist() if name.endswith("/metadata.json")]
        metadata = json.loads(archive.read(meta_path))
    assert sum(by_hour.values()) == metadata["signal_records"]
    original_dates = {hour[:10] for hour in by_hour}
    macro_dates = {row["day"] for row in evaluations}
    indexed = {row["cutoff"]: row for row in evaluations}
    joined = []
    for hour, count in sorted(by_hour.items()):
        if hour[:10] not in macro_dates:
            continue
        signal = datetime.fromisoformat(hour)
        last_cutoff = signal.replace(hour=0, minute=0, second=0)
        joined_day = indexed.get(last_cutoff.isoformat())
        if joined_day:
            assert datetime.fromisoformat(joined_day["cutoff"]) <= signal
            joined.append({"signal_hour": hour, "event_rows": count,
                           "macro_evaluation_day": joined_day["day"], "macro_cutoff": joined_day["cutoff"]})
    return {
        "workflow_run_id": manifest["workflow_run"]["id"], "artifact_id": manifest["id"],
        "original_collection_start": original_collection["start_utc"],
        "original_collection_end_day": original_collection["end_utc_inclusive_day"],
        "original_event_signal_rows": sum(by_hour.values()), "original_distinct_signal_hours": len(by_hour),
        "date_sets_identical": original_dates == macro_dates, "original_signal_dates": sorted(original_dates),
        "macro_dates": sorted(macro_dates), "common_calendar_dates": sorted(original_dates & macro_dates),
        "original_only_dates": sorted(original_dates - macro_dates), "macro_only_dates": sorted(macro_dates - original_dates),
        "cutoff_safe_match_signal_hours": joined,
    }


def main():
    evidence = read(HERE / "evidence_manifest.json")
    for row in evidence:
        if "sha256" in row:
            raw = (RAW / row["file"]).read_bytes()
            assert len(raw) == row["bytes"] and sha256(raw).hexdigest() == row["sha256"]
    evaluations = read(OLD / "asof_alfred.json")
    tech = calculate(evaluations, read(OLD / "coinbase_close_archive.json"))
    fx, coverage = fx_and_calendar(evaluations)
    geo = geopolitics()
    verified_geo = [item for item in geo if item["state"] == "verified_public_inspection_event"]
    fed, boj = fed_evidence(), boj_evidence()
    dates = comparison(evaluations)
    etf = etf_evidence(coverage["etf"])
    strict = []
    unverified = []
    dxy = read(OLD / "dxy_coverage.json")
    core = {"DGS10", "DCOILWTICO", "DCOILBRENTEU", "CPIAUCSL", "PCEPI", "PAYEMS"}
    for row in evaluations:
        accepted = [series for series, entry in row["series"].items() if entry["state"] == "asof_eligible"]
        assert core <= set(accepted)
        cutoff = datetime.fromisoformat(row["cutoff"])
        strict.append({
            "day": row["day"], "cutoff": row["cutoff"], "verified_series": accepted,
            "etf_observations_newly_available": [
                day for day, item in etf.items() if cutoff - DAY < datetime.fromisoformat(item["available_by"]) <= cutoff
            ],
            "verified_trade_public_inspection": [
                item["document_number"] for item in verified_geo if
                datetime.fromisoformat(row["cutoff"]) - DAY
                < datetime.fromisoformat(item["public_inspection_at"]) <= datetime.fromisoformat(row["cutoff"])
            ],
            "official_fomc_statement": [item["day"] for item in fed if item["day"] == row["day"]],
            "boj_outcomes_publicly_reported": [item["day"] for item in boj if item["day"] == row["day"]
                                               and item["independent_published_outcome_available_by"]],
        })
        unverified.append({
            "day": row["day"],
            "dxy": dxy.get(row["day"], {}).get("state", "no_source_row"),
            "eth_etf": etf.get(row["day"], coverage["etf"][row["day"]])["state"],
            "coinbase_technicals": "computation_cutoff_verified_original_vintage_unverified",
            "usdjpy": row["series"]["DEXJPUS"]["state"],
        })
    for name, data in (
        ("etf_publication_evidence.json", etf), ("verification_by_observation.json", unverified),
        ("technical_indicators.json", tech), ("fx_staleness.json", fx), ("coverage_states.json", coverage),
        ("geopolitical_review.json", geo), ("fed_expectations_surprises.json", fed),
        ("boj_timing_expectations.json", boj), ("backtest_date_comparison.json", dates),
        ("validated_sample.json", strict),
    ):
        dump(name, data)
    snapshot = read(RAW / "etf_wayback_nearest.json")["archived_snapshots"]["closest"]
    report = {
        "source_bytes_verified": sum("sha256" in row for row in evidence),
        "evidence_requests_unavailable": [row["file"] for row in evidence if "sha256" not in row],
        "dxy_value_count": sum(row["close_index"] is not None for row in read(OLD / "dxy_coverage.json").values()),
        "dxy_admitted_count": 0,
        "etf_wayback_snapshot_timestamp_utc": datetime.strptime(snapshot["timestamp"], "%Y%m%d%H%M%S")
        .replace(tzinfo=timezone.utc).isoformat(),
        "etf_admitted_with_conservative_time_bound": len(etf),
        "etf_original_first_publication_determined": 0,
        "etf_totals_equal_between_archived_pair": sum(row["total_revision_between_two_snapshots"] == "none_detected"
                                                       for row in etf.values()),
        "technical_daily_rows": len(tech), "technical_weekly_distinct_periods": len({r["1w"]["period_end_day_utc"] for r in tech}),
        "technical_admitted_count": 0, "fed_retrospective_meetings": len(fed),
        "boj_vendor_timed": sum(item["vendor_reported_decision_time"] is not None for item in boj),
        "boj_public_outcome_bounds": sum(item["independent_published_outcome_available_by"] is not None for item in boj),
        "boj_predecision_expectations": sum(item["expectation_percent"] is not None for item in boj),
        "geopolitical_classes": dict(Counter(item["category"] for item in geo)),
        "geopolitical_verified_public_inspection": len(verified_geo), "fx_stale_causes": len(fx),
        "validated_daily_sample": len(strict),
        "common_backtest_dates": len(dates["common_calendar_dates"]),
        "original_signal_dates": len(dates["original_signal_dates"]),
        "date_sets_identical": dates["date_sets_identical"],
        "cutoff_safe_matching_signal_hours": len(dates["cutoff_safe_match_signal_hours"]),
        "cutoff_safe_matching_event_rows": sum(r["event_rows"] for r in dates["cutoff_safe_match_signal_hours"]),
    }
    dump("validation_results.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
