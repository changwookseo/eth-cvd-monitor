"""Collect only official calendar and release evidence missing from prior stages."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone, date
from hashlib import sha256
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PRIMARY = ("20260617", "20260729", "20260916", "20261028")
EXTENDED = ("20250129", "20250319", "20250507", "20250618", "20250730", "20250917", "20251029", "20251210",
            "20260128", "20260318", "20260429")


def plan():
    release_base = "https://www.federalreserve.gov/newsevents/pressreleases/"
    for day in PRIMARY + EXTENDED:
        yield f"press_{day}.html", f"https://www.federalreserve.gov/monetarypolicy/fomcpresconf{day}.htm"
    for day in EXTENDED:
        if day == "20260429":  # Already archived in M02.
            continue
        yield f"statement_{day}.html", release_base + f"monetary{day}a.htm"
    yield "schedule_2026.html", release_base + "monetary20240809a.htm"
    yield "schedule_2025.html", release_base + "monetary20230804a.htm"
    yield "boj_schedule_2026.pdf", "https://www.boj.or.jp/en/mopo/mpmsche_minu/m_ref/mref250731a.pdf"
    for row in json.loads((ROOT / "m03_quantification/a_economic_events.json").read_text()):
        if row["kind"] != "new_period":
            continue
        day = datetime.fromisoformat(row["available_by"]).date() - timedelta(days=1)
        label = row["indicator"]
        if label == "PCE":
            period = date.fromisoformat(row["period"])
            url = f"https://www.bea.gov/news/2026/personal-income-and-outlays-{period:%B}".lower() + "-2026"
        else:
            name = "cpi" if label == "CPI" else "empsit"
            url = f"https://www.bls.gov/news.release/archives/{name}_{day:%m%d%Y}.htm"
        yield f"{label}_{day:%Y%m%d}.html", url


def fetch(item):
    name, url = item
    entry = {"file": name, "url": url}
    try:
        with urlopen(Request(url, headers={"User-Agent": "ETH-ESI-M07 archive research"}), timeout=25) as response:
            raw = response.read()
            entry.update(http=response.status, final_url=response.url)
        (HERE / "raw" / name).write_bytes(raw)
        entry.update(sha256=sha256(raw).hexdigest(), bytes=len(raw))
    except OSError as error:
        entry.update(error=str(error))
        if isinstance(error, HTTPError):
            entry["http"] = error.code
    entry["fetched_at"] = datetime.now(timezone.utc).isoformat()
    print(name, entry.get("http"), entry.get("bytes", 0), flush=True)
    return entry


if __name__ == "__main__":
    (HERE / "raw").mkdir(exist_ok=True)
    path = HERE / "source_manifest.json"
    previous = {item["file"]: item for item in json.loads(path.read_text())} if path.exists() else {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(fetch, [item for item in plan() if item[0] not in previous]))
    previous.update({row["file"]: row for row in rows})
    path.write_text(json.dumps(list(previous.values()), indent=2) + "\n")
