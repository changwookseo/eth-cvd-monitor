"""Build time-qualified extensions without fitting or joining future labels as inputs."""
from collections import Counter
import csv
from datetime import date, datetime, timedelta, timezone
from fractions import Fraction
from hashlib import sha256
from html import unescape
import io
import json
from math import isfinite
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile
from zoneinfo import ZoneInfo

from collect_r3 import START, END, OLDER_END, DAY, HERE, ROOT, dt, run

RAW = HERE / "raw"
PIN = "519ec3aadc3aa40c81cd29151245de8f49c09241"
NY = ZoneInfo("America/New_York")
M07 = ROOT / "m07_event_validation"
BASE = "https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1m/"
HORIZONS = (1, 3, 7, 10, 30)


def read(path):
    return json.loads(path.read_bytes())


def write(name, data):
    (HERE / name).write_text(json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2)+"\n")


def plain(html):
    return " ".join(unescape(re.sub(r"<[^>]*>", " ", html)).split())


def clock(body):
    match = re.search(r"embargoed until.{0,80}?(\d+):(\d\d) ([ap])\.m\.\s*\(?(ET|EDT|EST)\)?\s*,?\s*"
                      r"(?:[A-Z][a-z]+day,?\s*)?([A-Z][a-z]+ \d{1,2}, \d{4})", body, re.I)
    if not match:
        return None
    hour, minute, ap, zone, day = match.groups()
    local = datetime.strptime(day, "%B %d, %Y").replace(
        hour=int(hour)%12 + (12 if ap.lower()=="p" else 0), minute=int(minute), tzinfo=NY)
    return local.astimezone(timezone.utc) if zone.upper() in ("ET", local.tzname()) else None


def release_value(body, family):
    if family == "CPI":
        match = re.search(r"over the (?:last|past) 12 months.{0,65}?(increased|decreased|rose|fell) ([0-9.]+) percent", body, re.I)
        unit = "headline_yoy_percent"
    elif family == "PCE":
        match = re.search(r"from the preceding month, the PCE price index(?: for [A-Za-z]+)? (increased|decreased|rose|fell)\s*([0-9.]+) percent", body, re.I)
        unit = "headline_price_index_monthly_percent"
    else:
        match = re.search(r"(?:Total )?nonfarm payroll employment (increased|decreased|rose|fell|edged up|edged down) by ([\d,]+)", body, re.I)
        unit = "payroll_change_persons"
        if not match:
            signed = re.search(r"nonfarm payroll employment (?:was little changed|changed little)[^.]{0,45}\(([+-][\d,]+)\)", body, re.I)
            if signed:
                return float(signed[1].replace(",", "")), unit
    if not match:
        return None, unit
    return float(match[2].replace(",", "")) * (-1 if match[1].lower() in ("decreased","fell","edged down") else 1), unit


def fed_value(body):
    pattern = r"target range for the federal funds rate (?:at|(?:by .{1,55}? to)) ([\d./-]+) to ([\d./-]+) percent"
    match = re.search(pattern, body.replace("‑", "-").replace("–", "-"))
    return [float(sum(Fraction(item) for item in term.split("-"))) for term in match.groups()] if match else None


def registry():
    found = {}
    for row in read(M07 / "01_events/events.json"):
        if START.isoformat() <= row["day"] <= END.isoformat():
            item = dict(row, cohort="reused_M07", revision_status="not_verified")
            if row["family"] == "FOMC_statement" and not row["actual"]:
                source = next((ROOT / s for s in row["sources"] if "statement_" in s or "/raw/fed/" in s), None)
                if source and source.is_file():
                    item["actual"] = fed_value(plain(source.read_text()))
            found[row["id"]] = item
    used_groups = {(r["family"], r["day"]) for r in found.values()}
    prior_archive = M07 / "01_events/raw"
    additions = [p for p in prior_archive.glob("scheduleproof_*.html")
                 if re.match(r"scheduleproof_(CPI|PCE|employment)_2026", p.name)]
    for path in sorted([*RAW.glob("*.htm*"), *additions]):
        name = path.name
        family = ("CPI" if re.match(r"bls-cpi-\d", name) else "employment" if re.match(r"bls-empsit-\d", name)
                  else "PCE" if name.startswith("pce-") else None)
        reuse = re.match(r"scheduleproof_(CPI|PCE|employment)_(\d{8})", name)
        if reuse:
            family = reuse[1]
        if family:
            body = plain(path.read_text(errors="replace"))
            release = clock(body)
            if not release and family != "PCE":
                day = datetime.strptime(reuse[2], "%Y%m%d").date() if reuse else date.fromisoformat(path.stem[-10:])
            elif release:
                day = release.date()
            else:
                continue
            if not START <= day <= END or (family, str(day)) in used_groups:
                continue
            actual, unit = release_value(body, family)
            if not release:
                actual = None
            ident = f"{family}-{day}"
            revision = "prior_month_revision_mentioned" if re.search(r"was revised from|were revised from", body, re.I) else "subsequent_revision_not_verified"
        elif re.fullmatch(r"boj-\d{4}-\d\d-\d\d\.htm", name):
            family, day, release = "BOJ", date.fromisoformat(path.stem[4:]), None
            if (family, str(day)) in used_groups:
                continue
            ident, actual, unit, revision = f"BOJ-{day}", None, "policy", "not_verified"
        elif name in ("fed-statement-20241218.html", "fed-press-20241218.html"):
            family = "FOMC_statement" if "-statement-" in name else "FOMC_press_conference"
            day = date(2024, 12, 18)
            body = plain(path.read_text())
            release = datetime(2024, 12, 18, 19, tzinfo=timezone.utc) if (
                family == "FOMC_statement" and "For release at 2:00 p.m. EST" in body and "December 18, 2024" in body) else None
            ident, actual, unit, revision = f"{family}-{day}", fed_value(body) if release else None, "percent_range", "not_verified"
        else:
            continue
        found[ident] = {"id": ident, "family": family, "day": str(day), "cohort": "reused_M07" if reuse else "R3_new_evidence",
                        "actual_release_at": release.isoformat() if release else None,
                        "actual": actual, "actual_unit": unit, "expected": None,
                        "revision_status": revision, "sources": [str(path.relative_to(ROOT))]}
    return sorted(found.values(), key=lambda item: (item["day"], item["id"]))


def market_plan(events):
    for day in sorted({r["day"] for r in events if r["actual_release_at"]}):
        if not (M07 / f"02_lead/raw/spot/{day}.zip").exists():
            yield f"spot-{day}.zip", f"{BASE}ETHUSDT-1m-{day}.zip"


def spot_minutes(day):
    path = M07 / f"02_lead/raw/spot/{day}.zip"
    if not path.is_file():
        path = RAW / f"spot-{day}.zip"
    if not path.is_file():
        return {}, None
    result = {}
    with ZipFile(path) as z:
        with z.open(z.namelist()[0]) as stream:
            for row in csv.reader(io.TextIOWrapper(stream, encoding="utf-8-sig")):
                if not row[0].isdigit():
                    continue
                value = int(row[0])
                instant = datetime.fromtimestamp(value / (1_000_000 if value >= 10**14 else 1000), timezone.utc)
                price = float(row[4])
                assert instant.date().isoformat() == day and instant not in result and isfinite(price) and price > 0
                result[instant] = price
    return result, str(path.relative_to(ROOT))


def market_close():
    result = {}
    for filename in ("binance_spot_daily.csv",):
        contents = subprocess.check_output(["git", "show", f"{PIN}:research/esi3/data/{filename}"], text=True)
        for row in csv.DictReader(io.StringIO(contents)):
            key = datetime.fromisoformat(row["close_available_not_before_utc"])
            assert key not in result
            result[key] = float(row["close"])
    return result


def market_rows(events):
    daily = market_close()
    rows = []
    for event in events:
        if not event["actual_release_at"]:
            continue
        at = datetime.fromisoformat(event["actual_release_at"])
        minute = timedelta(minutes=1)
        assert not at.second and not at.microsecond
        minutes, path = spot_minutes(at.date().isoformat())
        reset = dt(at.date()+DAY)
        # M07 strict pre-publication rule excludes a bar ending at the release.
        pre, after = minutes.get(at - 2*minute), minutes.get(at + 4*minute)
        initial = daily.get(reset)
        future = {str(n): daily.get(reset+n*DAY) for n in HORIZONS}
        rows.append({"id": event["id"], "release": at.isoformat(), "event_cluster": at.date().isoformat(),
                     "scope": event["cohort"], "pre": pre, "plus_5m": after, "reset_at": reset.isoformat(),
                     "reset_close": initial, "minutes_source": path,
                     "market_data_basis": "archived_bar_completion_intraday_publication_latency_unverified",
                     "return_5m_percent": (after/pre-1)*100 if pre and after else None,
                     "outcomes": {n: {"end": (reset+int(n)*DAY).isoformat(), "close": value,
                                      "return_percent": (value/initial-1)*100 if initial and value else None}
                                  for n, value in future.items()}})
    return rows


if __name__ == "__main__":
    import sys
    events = registry()
    if "prices" in sys.argv:
        run(market_plan(events))
    write("event_registry.json", events)
    write("market_reactions.json", market_rows(events))
