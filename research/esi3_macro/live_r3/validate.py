"""Check the new archive, coverage, provenance and embargo-safe split."""
from collections import Counter
import csv
from datetime import datetime
from hashlib import sha256
import io
import json
from math import isfinite
import re
from zoneinfo import ZoneInfo
from zipfile import ZipFile

from build import DAY, END, HERE, HORIZONS, OLDER_END, PIN, RAW, ROOT, START, dt, plain, read, write

SERIES = ("DGS10", "DEXJPUS", "DCOILWTICO", "DCOILBRENTEU", "CPIAUCSL", "PCEPI", "PAYEMS")


def files(path):
    with ZipFile(path) as zipfile:
        for member in ("daily.csv", "monthly.csv"):
            with zipfile.open(member) as raw:
                yield list(csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig")))


def number(value):
    if value in ("", ".", None):
        return None
    val = float(value)
    return val if isfinite(val) else None


def series_data():
    retrospective = {series: {} for series in SERIES}
    for group in files(RAW / "fred-latest-vintage.csv"):
        for row in group:
            day = row["observation_date"]
            if START.isoformat() <= day <= END.isoformat():
                for series in SERIES:
                    if series in row and number(row[series]) is not None:
                        retrospective[series][day] = number(row[series])
    vintages = []
    for path in sorted(RAW.glob("vintage-*.zip")):
        day = datetime.strptime(path.stem[8:], "%Y-%m-%d").date()
        items = {}
        suffix = day.strftime("_%Y%m%d")
        for group in files(path):
            for row in group:
                obs = row["observation_date"]
                if obs > day.isoformat():
                    continue
                for series in SERIES:
                    value = number(row.get(series+suffix))
                    if value is not None and (series not in items or obs > items[series]["observation"]):
                        items[series] = {"observation": obs, "value": value}
        vintages.append({"vintage_date": str(day), "earliest_conservative_cutoff": dt(day+DAY).isoformat(),
                         "data": items, "raw_source": path.name})
    return retrospective, vintages


def market_candidates():
    dxy_raw = (RAW / "dxy-exact-symbol.json")
    dxy = {}
    if dxy_raw.exists():
        result = read(dxy_raw)["chart"]["result"][0]
        assert result["meta"]["symbol"] == "DX-Y.NYB"
        ny = ZoneInfo("America/New_York")
        for stamp, close in zip(result["timestamp"], result["indicators"]["quote"][0]["close"], strict=True):
            day = datetime.fromtimestamp(stamp, ny).date()
            if START <= day <= END and close is not None:
                assert str(day) not in dxy
                dxy[str(day)] = close
    etf = {}
    raw = ROOT / "m02_collection/raw/etf/farside.html"
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", raw.read_text(), re.I|re.S):
        cells = [plain(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.I|re.S)]
        if len(cells) < 4 or not re.fullmatch(r"\d{2} [A-Z][a-z]{2} \d{4}", cells[0]):
            continue
        day = datetime.strptime(cells[0], "%d %b %Y").date()
        if START <= day <= END:
            total = cells[-1]
            val = number(total.replace(",", "").replace("(", "-").replace(")", "")) * 1e6 if re.fullmatch(
                r"-?[\d,.]+|\([\d,.]+\)", total) else None
            etf[str(day)] = {"retrospective_total_usd": val, "publication_at": None}
    geo, pages = {}, {}
    for path in sorted(RAW.glob("public-inspection-*.json")):
        doc = read(path)
        pages[path.name] = {"rows": len(doc["results"]), "total_matches": doc["count"],
                            "total_pages": doc["total_pages"], "first_page_only": True}
        for row in doc["results"]:
            geo[row["document_number"]] = {"title": row["title"], "publication_date": row["publication_date"],
                                          "release_at": None, "source": row["html_url"]}
    return dxy, etf, geo, pages


def summarize(events, reactions, series, vintages, dxy, etf):
    legacy = read(ROOT / "m02_remaining/validated_sample.json")
    assert len(legacy) == 180
    extension_days = [(START + n*DAY).isoformat() for n in range((END-START).days+1)]
    assert len(extension_days)==550 and not set(extension_days).intersection(row["day"] for row in legacy)
    prior = {r["day"] for name in ("m04_lag/e_exploratory_rows.json","m05_conditional/comparison_rows.json")
             for r in read(ROOT/name)}
    assert len({r["id"] for r in events}) == len(events)
    assert not set(extension_days).intersection(prior)
    by_family = {}
    cohorts = {}
    for label, start, end in (("365_extension", OLDER_END+DAY, END), ("730_increment", START, OLDER_END)):
        width = (end-start).days+1
        covers = lambda stamp: start.isoformat() <= stamp <= end.isoformat()
        selected = [r for r in events if covers(r["day"])]
        valid_intraday = [r for r in reactions if covers(r["release"][:10])]
        candidates = [r for r in valid_intraday if r["scope"] == "R3_new_evidence" and r["return_5m_percent"] is not None]
        nonoverlap = {}
        for n in HORIZONS:
            last, kept = "", []
            for row in sorted(candidates,key=lambda item:(item["reset_at"],item["id"])):
                outcome = row["outcomes"][str(n)]
                overlaps_prior = any(row["reset_at"][:10] <= day < outcome["end"][:10] for day in prior)
                if row["reset_at"] >= last and outcome["return_percent"] is not None and not overlaps_prior:
                    kept.append(row["id"])
                    last = outcome["end"]
            nonoverlap[str(n)] = kept
        families = {}
        for family in sorted(set(row["family"] for row in selected)):
            group = [row for row in selected if row["family"] == family]
            families[family] = {"archived":len(group),"published_clock":sum(row.get("actual_release_at") is not None for row in group),
                                "original_release_number":sum(row.get("actual") is not None for row in group),
                                "expectation_verified":sum(row.get("expected") is not None for row in group)}
        cohorts[label] = {"start": str(start),"end":str(end),"calendar_days":width,
            "events":len(selected),"new_evidence_events":sum(r["cohort"]=="R3_new_evidence" for r in selected),
            "timed":len(valid_intraday),"with_pre_plus5_reset":sum(all(r[k] is not None for k in ("pre","plus_5m","reset_close")) for r in valid_intraday),
            "with_reaction_by_horizon":{str(n):sum(r["outcomes"][str(n)]["return_percent"] is not None for r in valid_intraday) for n in HORIZONS},
            "candidate_nonoverlap_ids":nonoverlap,
            "vintage_checkpoints":sum(covers(r["vintage_date"]) for r in vintages),
            "retrospective_observations":{k:sum(covers(d) for d in v) for k,v in series.items()} |
                {"DXY":sum(covers(d) for d in dxy),"ETF":sum(covers(d) and v["retrospective_total_usd"] is not None for d,v in etf.items())},
            "by_family":families,"independent_published_forecast_pairs":0}
    return cohorts


if __name__ == "__main__":
    entries = read(HERE/"source_manifest.json")
    for row in entries:
        if row.get("sha256"):
            raw=(RAW/row["file"]).read_bytes()
            assert len(raw)==row["bytes"] and sha256(raw).hexdigest()==row["sha256"]
    series, vintages = series_data()
    dxy, etf, geo, pages = market_candidates()
    write("weekly_asof_vintages.json", vintages)
    write("retrospective_only.json", {"fred":series,"dxy":dxy,"etf":etf,"geo_candidates":geo})
    summary = summarize(read(HERE/"event_registry.json"),read(HERE/"market_reactions.json"),series,vintages,dxy,etf)
    report={"source_archive_hashes_verified":sum("sha256" in row for row in entries),
            "failed_requests":[row["file"] for row in entries if "sha256" not in row],
            "cohorts":summary,"geopolitical_candidates":len(geo),"geopolitical_pages":pages,
            "replay_input_commit":PIN,"independent_qualified_forecast_pairs":0,"r4_started":False}
    write("validation_results.json",report)
    print(json.dumps(report,ensure_ascii=False))
