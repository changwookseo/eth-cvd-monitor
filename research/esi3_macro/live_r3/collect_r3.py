"""Collect only evidence for the extension preceding the frozen 180-day cohort."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import re
from urllib.parse import urlencode, urljoin
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
START, END = date(2024, 12, 2), date(2026, 6, 4)
OLDER_END = date(2025, 12, 1)
DAY = timedelta(days=1)
BLS, BOJ = "https://www.bls.gov", "https://www.boj.or.jp"
FED = "https://www.federalreserve.gov"
spec = importlib.util.spec_from_file_location("m02_sources", ROOT / "m02_collection/collect.py")
m02 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m02)


def dt(day):
    return datetime.combine(day, datetime.min.time(), timezone.utc)


def first():
    yield "bls-cpi-index.html", BLS + "/bls/news-release/cpi.htm"
    yield "bls-empsit-index.html", BLS + "/bls/news-release/empsit.htm"
    for year in (2024, 2025):
        yield f"boj-{year}-index.html", BOJ + f"/en/mopo/mpmdeci/state_{year}/index.htm"
    yield "fed-statement-20241218.html", FED + "/newsevents/pressreleases/monetary20241218a.htm"
    yield "fed-press-20241218.html", FED + "/monetarypolicy/fomcpresconf20241218.htm"
    yield "dxy-exact-symbol.json", "https://query1.finance.yahoo.com/v8/finance/chart/DX-Y.NYB?" + urlencode({
        "period1": int(dt(START).timestamp()), "period2": int(dt(END+DAY).timestamp()), "interval": "1d"})
    yield "fred-latest-vintage.csv", "https://fred.stlouisfed.org/graph/fredgraph.csv?" + urlencode({
        "id": ",".join(m02.SERIES), "cosd": START, "coed": END})
    for left, right in ((START, OLDER_END), (OLDER_END+DAY, END)):
        for term in ("sanctions", "tariffs"):
            yield f"public-inspection-{left}-{term}.json", "https://www.federalregister.gov/api/v1/documents.json?" + urlencode({
                "conditions[term]": term, "conditions[publication_date][gte]": left,
                "conditions[publication_date][lte]": right, "per_page": 100, "order": "oldest"})
    for step in range(0, (END - START).days + 1, 7):
        day = START + DAY * step
        yield f"vintage-{day}.zip", m02.alfred_url(day)


def second():
    for key in ("cpi", "empsit"):
        path = HERE / "raw" / f"bls-{key}-index.html"
        if not path.exists():
            continue
        for stamp in sorted(set(re.findall(rf"/news.release/archives/{key}_(\d{{8}})\.htm", path.read_text(errors="replace")))):
            day = datetime.strptime(stamp, "%m%d%Y").date()
            if START <= day <= END:
                url = BLS + f"/news.release/archives/{key}_{stamp}.htm"
                yield f"bls-{key}-{day}.html", url
    existing = ROOT / "m02_collection/raw/boj/calendar.html"
    for year in (2024, 2025, 2026):
        path = existing if year == 2026 else HERE / "raw" / f"boj-{year}-index.html"
        if not path.exists():
            continue
        for link in sorted(set(re.findall(r'href="([^"]*/(?:mpr|state)_\d{4}/k\d{6}a\.(?:pdf|htm))"', path.read_text(errors="replace")))):
            day = datetime.strptime(re.search(r"k(\d{6})a", link)[1], "%y%m%d").date()
            if START <= day <= END:
                yield f"boj-{day}{Path(link).suffix}", urljoin(BOJ, link)
    month = date(2024, 11, 1)
    while month <= date(2026, 4, 1):
        next_month = (month.replace(day=28) + timedelta(days=4)).replace(day=1)
        pubyear = next_month.year
        name = f"pce-{month:%Y-%m}.html"
        yield name, (f"https://www.bea.gov/news/{pubyear}/personal-income-and-outlays-"
                     f"{month:%B}-{month:%Y}").lower()
        month = next_month


def fetch(item):
    name, url = item
    entry = {"file": name, "url": url}
    try:
        request = Request(url, headers={"User-Agent": "ETH ESI MACRO R3 public archive research"})
        with urlopen(request, timeout=18) as reply:
            raw = reply.read(5_000_001)
            if len(raw) > 5_000_000:
                raise ValueError("response too large")
            entry.update(http=reply.status, final_url=reply.url)
        blob = sha256(raw).hexdigest()
        (HERE / "raw" / name).write_bytes(raw)
        entry.update(sha256=blob, bytes=len(raw))
    except (OSError, ValueError) as error:
        entry.update(error=str(error), http=getattr(error, "code", None))
    entry["fetched_at"] = datetime.now(timezone.utc).isoformat()
    print(name, entry.get("http"), entry.get("bytes", 0), flush=True)
    return entry


def run(plan):
    root = HERE / "raw"
    root.mkdir(exist_ok=True)
    manifest = HERE / "source_manifest.json"
    previous = {item["file"]: item for item in json.loads(manifest.read_text())} if manifest.exists() else {}
    # Avoid downloading already retained responses and reuse equivalent URL evidence.
    prior_urls = set()
    for parent in ("m07_event_validation/01_events/source_manifest.json", "m07_event_validation/01_events/schedule_sources.json"):
        values = json.loads((ROOT / parent).read_text())
        if isinstance(values, list):
            prior_urls.update(row["url"] for row in values if "url" in row and row.get("sha256"))
    missing = [(name, url) for name, url in plan if name not in previous and url not in prior_urls]
    with ThreadPoolExecutor(max_workers=8) as executor:
        for entry in executor.map(fetch, missing):
            previous[entry["file"]] = entry
            manifest.write_text(json.dumps(list(previous.values()), indent=2)+"\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("indexes", "releases"))
    run(first() if p.parse_args().stage == "indexes" else second())
