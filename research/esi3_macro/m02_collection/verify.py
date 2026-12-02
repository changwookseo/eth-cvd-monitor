"""Verify source bytes, normalize archived observations and audit historical cutoffs."""
from collections import Counter
import csv
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal
from hashlib import sha256
from html import unescape
import json
from math import isfinite
from pathlib import Path
import re
import sys
from zoneinfo import ZoneInfo
from zipfile import ZipFile

from collect import DAY, END, HERE, RAW, SERIES, START, WARMUP, days

sys.path.insert(0, str(HERE.parent))
from m01_context import CONTRACT, combine, timestamp

EASTERN = ZoneInfo("America/New_York")
ARCHIVE_TZ = ZoneInfo("America/Chicago")
MARKETS = SERIES[:4]
HOLIDAYS_ETF = {"2026-06-19", "2026-07-03", "2026-09-07", "2026-11-26"}
MONTHLY = {"CPIAUCSL": ("CPI", "index"), "PCEPI": ("PCE", "index"),
           "PAYEMS": ("PAYEMS", "thousand_persons")}
KEYS = {"DGS10": "us10y", "DEXJPUS": "usdjpy", "DCOILWTICO": "oil", "DCOILBRENTEU": "oil"}


def instant(day, clock=time(), tz=timezone.utc):
    return datetime.combine(day, clock, tz).astimezone(timezone.utc)


def plain(html):
    return " ".join(unescape(re.sub(r"<[^>]*>", " ", html)).split())


def dump(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def read_vintage(file, vintage):
    tag = vintage.strftime("%Y%m%d")
    output = {}
    with ZipFile(file) as archive:
        notes = archive.read("README.txt").decode()
        for table in ("daily.csv", "monthly.csv"):
            rows = csv.DictReader(archive.read(table).decode().splitlines())
            assert rows.fieldnames and rows.fieldnames[0] == "observation_date"
            for field in rows.fieldnames[1:]:
                series, got_tag = field.split("_")
                assert got_tag == tag and series in SERIES and series not in output
                update = re.search(rf"^{field}\s.*Data Updated: (\d{{4}}-\d{{2}}-\d{{2}})", notes, re.M)
                if update is None:
                    raise ValueError(f"missing update date for {field}")
                updated = date.fromisoformat(update.group(1))
                assert updated <= vintage, (series, updated, vintage)
                output[series] = {"updated": updated, "observations": {}}
            for row in rows:
                observed = date.fromisoformat(row["observation_date"])
                assert observed <= vintage
                for field in rows.fieldnames[1:]:
                    series = field.split("_")[0]
                    observations = output[series]["observations"]
                    assert observed not in observations
                    token = row[field].strip()
                    value = Decimal(token) if token not in ("", ".") else None
                    assert value is None or value.is_finite()
                    observations[observed] = float(value) if value is not None else None
    assert set(output) == set(SERIES)
    return output


def historical_record(key, value, observed, published, remote, vintage, *, bound=False):
    result = {
        "source": remote["url"], "observed_at": observed.isoformat(),
        "published_at": None if bound else published.isoformat(), "fetched_at": remote["fetched_at"],
        "value": value, "unit": CONTRACT["allowed"][key], "status": "VERIFIED",
        "publication_evidence": {"url": remote["url"], "vintage": vintage, "sha256": remote["sha256"]},
    }
    if bound:
        result["available_by"] = published.isoformat()
    return result


def alfred_audit(manifest):
    vintages = {}
    for vintage in days(START - DAY, END):
        name = f"alfred/{vintage}.zip"
        if "sha256" in manifest[name]:
            vintages[vintage] = read_vintage(RAW / name, vintage)
    evaluations = []
    previous_information = {}
    for day in days(START, END):
        cutoff = instant(day + DAY)
        vintage = day - DAY
        row = {"day": str(day), "cutoff": cutoff.isoformat(), "vintage": str(vintage), "series": {}}
        if vintage not in vintages:
            row["series"] = {series: {"state": "missing_archive"} for series in SERIES}
            evaluations.append(row)
            continue
        for series, data in vintages[vintage].items():
            published_bound = instant(data["updated"] + DAY, tz=ARCHIVE_TZ)
            assert published_bound <= cutoff
            if not (valid := [(day, val) for day, val in data["observations"].items() if val is not None]):
                row["series"][series] = {"state": "no_value_in_vintage"}
                continue
            observed, value = max(valid)
            if series in MONTHLY:
                code, unit = MONTHLY[series]
                key = "us_economic"
                value = {"series": code, "actual": value, "unit": unit}
                month_end = (observed.replace(day=28) + DAY * 4).replace(day=1)
                observation_t = instant(month_end)
            else:
                key = KEYS[series]
                observation_t = instant(observed + DAY, tz=EASTERN)
            assert observed <= data["updated"]
            remote = manifest[f"alfred/{vintage}.zip"]
            record = historical_record(key, value, observation_t, published_bound, remote, str(vintage), bound=True)
            outcome = combine({}, {key: record}, cutoff.isoformat(), historical=True)
            state = "asof_eligible" if key in outcome["external_context"] else "rejected"
            signature = (observed, value)
            is_new = state == "asof_eligible" and previous_information.get(series) != signature
            if is_new:
                previous_information[series] = signature
            row["series"][series] = {
                "is_new_information": is_new,
                "state": state, "observed_date": str(observed), "actual_publication_time": None,
                "availability_basis": "exclusive end of ALFRED series Data Updated date, America/Chicago",
                "archive_file": remote["file"], "record": record, "rejection": outcome["rejected"].get(key),
            }
        evaluations.append(row)

    # Lookahead is used only for this coverage audit, never for generating as-of inputs.
    coverage = {}
    for series in MARKETS:
        states = {}
        for day in days(START, END):
            later = [(v, records[series]["observations"][day]) for v, records in vintages.items()
                     if v >= day and day in records[series]["observations"]]
            numeric = next(((v, value) for v, value in later if value is not None), None)
            cutoff = instant(day + DAY)
            if numeric:
                label = "zero" if numeric[1] == 0 else "observed_numeric"
                available_by_close = instant(numeric[0] + DAY, tz=ARCHIVE_TZ) <= cutoff
                states[str(day)] = {"observation": label, "value": numeric[1],
                                    "first_archived_vintage": str(numeric[0]),
                                    "asof_status": "available" if available_by_close else "not_yet_in_admitted_vintage"}
            elif day.weekday() >= 5:
                states[str(day)] = {"observation": "weekend_closed"}
            elif later:
                states[str(day)] = {"observation": "source_blank_holiday_or_missing"}
            else:
                states[str(day)] = {"observation": "missing_or_not_yet_published_at_last_vintage"}
        coverage[series] = states
    return vintages, evaluations, coverage


def candles_audit(manifest):
    candles = {}
    for name, entry in manifest.items():
        if not name.startswith("coinbase/") or "sha256" not in entry:
            continue
        for epoch, low, high, opening, close, volume in json.loads((RAW / name).read_text()):
            opened = datetime.fromtimestamp(epoch, timezone.utc)
            day = opened.date()
            if not WARMUP <= day <= END:
                continue
            assert opened == instant(day) and low <= min(opening, close) <= max(opening, close) <= high
            assert all(isfinite(n) for n in (low, high, opening, close, volume)) and low > 0 and volume >= 0
            if day in candles:
                raise ValueError(f"duplicate Coinbase observation: {day}")
            candles[day] = {
                "close": close, "observed_at": instant(day + DAY).isoformat(),
                "actual_publication_time": None, "earliest_possible_availability": instant(day + DAY).isoformat(),
                "fetched_at": entry["fetched_at"], "archive_file": name,
                "state": "historical_candle_point_in_time_vintage_unverified",
            }
    weeks = [d for d in days(WARMUP, START) if d.weekday() == 0 and d + DAY * 6 < START]
    complete = sum(all(d + DAY * offset in candles for offset in range(7)) for d in weeks)
    return {str(day): candles[day] for day in sorted(candles)}, {
        "warmup_start": str(WARMUP), "warmup_end": str(START - DAY),
        "warmup_days": sum(day < START for day in candles), "days_in_window": sum(day >= START for day in candles),
        "complete_warmup_weeks": complete,
        "missing_days": [str(day) for day in days(WARMUP, END) if day not in candles],
    }


def events_audit(manifest):
    fed, boj, geopolitical = [], [], {}
    for name, entry in manifest.items():
        if "sha256" not in entry:
            continue
        if re.fullmatch(r"fed/\d{8}\.html", name):
            day = datetime.strptime(Path(name).stem, "%Y%m%d").date()
            html = (RAW / name).read_text()
            match = re.search(r'For release at (\d{1,2}):(\d{2})\s*(a|p)\.m\.\s*(EDT|EST)', html)
            if match:
                hour, minute, ampm, zone = match.groups()
                published = instant(day, time(int(hour) % 12 + (12 if ampm == "p" else 0), int(minute)), EASTERN)
                assert published.astimezone(EASTERN).tzname() == zone
                item = historical_record("fed", {"title": "FOMC statement"}, published, published,
                                         entry, str(day))
                result = combine({}, {"fed": item}, instant(day + DAY).isoformat(), historical=True)
                assert "fed" in result["external_context"]
                fed.append({"record": item, "release_time_source": plain(match.group(0)), "archive_file": name,
                            "state": "asof_eligible"})
            else:
                fed.append({"archive_file": name, "date": str(day), "state": "publication_time_unverified"})
        if re.fullmatch(r"boj/\d{6}\.pdf", name):
            assert (RAW / name).read_bytes().startswith(b"%PDF-")
            day = datetime.strptime(Path(name).stem, "%y%m%d").date()
            boj.append({"archive_file": name, "observed_date": str(day), "published_at": None,
                        "fetched_at": entry["fetched_at"], "state": "publication_time_unverified"})
        if name.startswith("geopolitics/") and name.endswith(".json"):
            response = json.loads((RAW / name).read_text())
            for document in response["results"]:
                number = document["document_number"]
                day = date.fromisoformat(document["publication_date"])
                assert START <= day <= END
                prior = geopolitical.setdefault(number, {
                    "title": document["title"], "publication_date": str(day),
                    "actual_publication_time": None, "document_url": document["html_url"],
                    "state": "candidate_review_and_publication_time_pending", "archives": [],
                })
                assert prior["publication_date"] == str(day)
                prior["archives"].append(name)
    return {"fed": fed, "boj": boj, "geopolitics": geopolitical}


def etf_audit():
    path = RAW / "etf/farside.html"
    rows = {}
    if path.is_file():
        for row in re.findall(r"<tr[^>]*>(.*?)</tr>", path.read_text(), re.S | re.I):
            cells = [plain(cell) for cell in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S | re.I)]
            if len(cells) < 4 or not re.fullmatch(r"\d{2} [A-Z][a-z]{2} \d{4}", cells[0]):
                continue
            day = datetime.strptime(cells[0], "%d %b %Y").date()
            if not START <= day <= END:
                continue
            assert day not in rows
            raw_value = cells[-1]
            value = None
            if re.fullmatch(r"-?[\d,.]+|\([\d,.]+\)", raw_value):
                token = raw_value.replace(",", "").replace("(", "-").replace(")", "")
                value = float(Decimal(token) * 1_000_000)
            rows[day] = {"total_usd": value, "source_cells_usd_million": cells[1:],
                         "published_at": None, "state": "historical_flow_vintage_unverified" if value is not None
                         else "source_blank"}
    return {str(day): rows.get(day, {
        "state": "market_closed" if day.weekday() >= 5 or str(day) in HOLIDAYS_ETF
        else "missing_or_not_yet_published",
    }) for day in days(START, END)}


def federal_register_coverage(manifest):
    report = {}
    for name, entry in manifest.items():
        if not re.fullmatch(r"geopolitics/\d{4}-\d{2}-(tariffs|sanctions)\.json", name):
            continue
        if "sha256" not in entry:
            report[name] = {"state": "missing_first_page"}
            continue
        query = json.loads((RAW / name).read_text())
        expected = query["count"]
        stem = name.removesuffix(".json")
        urls = [name] + [f"{stem}-p{n}.json" for n in range(2, query["total_pages"] + 1)]
        documents = []
        for path in urls:
            if path in manifest and "sha256" in manifest[path]:
                data = json.loads((RAW / path).read_text())
                documents.extend(doc["document_number"] for doc in data["results"])
        duplicates = len(documents) - len(set(documents))
        report[name] = {"expected": expected, "collected": len(documents), "duplicates": duplicates,
                        "complete_query": len(documents) == expected and duplicates == 0}
    return report


def dxy_audit(entry):
    if "sha256" not in entry:
        return {}, {"state": "unavailable", "http": entry.get("http")}
    source = json.loads((RAW / entry["file"]).read_text())["chart"]["result"][0]
    meta = source["meta"]
    assert meta["symbol"] == "DX-Y.NYB" and meta["instrumentType"] == "INDEX"
    assert "ICE US Dollar Index" in meta["shortName"]
    zone = ZoneInfo(meta["exchangeTimezoneName"])
    rows = {}
    for epoch, close in zip(source["timestamp"], source["indicators"]["quote"][0]["close"], strict=True):
        day = datetime.fromtimestamp(epoch, zone).date()
        if not START <= day <= END:
            continue
        assert str(day) not in rows and (close is None or isfinite(close))
        rows[str(day)] = {"close_index": close, "published_at": None,
                          "fetched_at": entry["fetched_at"],
                          "state": "source_blank" if close is None else "historical_close_vintage_unverified"}
    return rows, {"state": "exact_index_collected_point_in_time_vintage_unverified",
                  "provider": "Yahoo Finance", "symbol": meta["symbol"], "http": entry["http"],
                  "rows": dict(Counter(row["state"] for row in rows.values()))}


def main():
    manifest = {entry["file"]: entry for entry in json.loads((HERE / "manifest.json").read_text())}
    for name, entry in manifest.items():
        if "sha256" in entry:
            raw = (RAW / name).read_bytes()
            assert len(raw) == entry["bytes"] and sha256(raw).hexdigest() == entry["sha256"], name
    vintages, evaluations, coverage = alfred_audit(manifest)
    candles, warmup = candles_audit(manifest)
    events = events_audit(manifest)
    etf = etf_audit()
    dxy_rows, dxy = dxy_audit(manifest["dxy/yahoo_exact_symbol.json"])
    fr_coverage = federal_register_coverage(manifest)
    dump("dxy_coverage.json", dxy_rows)
    dump("asof_alfred.json", evaluations)
    dump("daily_observation_coverage.json", coverage)
    dump("coinbase_close_archive.json", candles)
    dump("event_candidates.json", events)
    dump("etf_coverage.json", etf)
    report = {
        "status": "PARTIAL_POINT_IN_TIME_VERIFIED",
        "window": {"start": str(START), "end_inclusive": str(END), "days": len(evaluations)},
        "raw_responses_verified": sum("sha256" in row for row in manifest.values()),
        "request_errors": [row for row in manifest.values() if "sha256" not in row],
        "alfred_vintages_verified": len(vintages),
        "alfred_asof_by_series": {series: dict(Counter(row["series"][series]["state"] for row in evaluations))
                                  for series in SERIES},
        "alfred_new_information_by_series": {
            series: sum(row["series"][series].get("is_new_information", False) for row in evaluations)
            for series in SERIES
        },
        "market_observation_coverage": {series: dict(Counter(row["observation"] for row in rows.values()))
                                        for series, rows in coverage.items()},
        "coinbase": warmup,
        "etf": dict(Counter(row["state"] for row in etf.values())),
        "etf_zero_totals": sum(row.get("total_usd") == 0 for row in etf.values()),
        "fed": dict(Counter(row["state"] for row in events["fed"])),
        "boj": dict(Counter(row["state"] for row in events["boj"])),
        "federal_register_unique_candidates": len(events["geopolitics"]),
        "federal_register_query_coverage": fr_coverage,
        "dxy": dxy,
    }
    dump("validation_results.json", report)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
