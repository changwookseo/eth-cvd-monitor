"""Archive public sources for the fixed 180-day M02 window. No feature calculation."""
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
from time import sleep
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
DAY = timedelta(days=1)
START = date(2026, 6, 5)
END = date(2026, 12, 1)
WARMUP = START - timedelta(days=START.weekday(), weeks=200)
SERIES = ("DGS10", "DEXJPUS", "DCOILWTICO", "DCOILBRENTEU", "CPIAUCSL", "PCEPI", "PAYEMS")


def days(start, end):
    return (start + timedelta(days=offset) for offset in range((end - start).days + 1))


def alfred_url(vintage):
    n = len(SERIES)
    return "https://alfred.stlouisfed.org/graph/alfredgraph.csv?" + urlencode({
        "id": ",".join(SERIES),
        "vintage_date": ",".join([vintage.isoformat()] * n),
        "cosd": ",".join([(vintage - timedelta(days=120)).isoformat()] * n),
        "coed": ",".join([vintage.isoformat()] * n),
    })


def plan():
    for day in days(START - DAY, END):
        yield f"alfred/{day}.zip", alfred_url(day)
    start = WARMUP
    while start <= END:
        end = min(start + timedelta(days=249), END)
        yield f"coinbase/{start}.json", "https://api.exchange.coinbase.com/products/ETH-USD/candles?" + urlencode({
            "granularity": 86400, "start": f"{start}T00:00:00Z", "end": f"{end}T00:00:00Z"
        })
        start = end + DAY
    yield "fed/calendar.html", "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"
    for day in ("20260429", "20260617", "20260729", "20260916", "20261028"):
        yield f"fed/{day}.html", f"https://www.federalreserve.gov/newsevents/pressreleases/monetary{day}a.htm"
    yield "boj/calendar.html", "https://www.boj.or.jp/en/mopo/mpmdeci/state_2026/index.htm"
    for day in ("260428", "260616", "260731", "260918", "261030"):
        yield f"boj/{day}.pdf", f"https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k{day}a.pdf"
    yield "etf/nyse_calendar.html", "https://www.nyse.com/trade/hours-calendars"
    yield "etf/farside.html", "https://farside.co.uk/ethereum-etf-flow-all-data/"
    yield "dxy/ice_catalog.html", "https://developer.ice.com/fixed-income-data-services/catalog/ice-data-indices-currency-indices"
    yield "dxy/yahoo_exact_symbol.json", "https://query1.finance.yahoo.com/v8/finance/chart/DX-Y.NYB?" + urlencode({
        "period1": int(datetime(2026, 6, 5, tzinfo=timezone.utc).timestamp()),
        "period2": int(datetime(2026, 12, 2, tzinfo=timezone.utc).timestamp()),
        "interval": "1d",
    })
    yield "geopolitics/ofac.html", "https://ofac.treasury.gov/recent-actions"
    for start in days(START.replace(day=1), END):
        if start.day != 1:
            continue
        stop = min(END, (start.replace(day=28) + timedelta(days=4)).replace(day=1) - DAY)
        for term in ("sanctions", "tariffs"):
            yield f"geopolitics/{start:%Y-%m}-{term}.json", "https://www.federalregister.gov/api/v1/documents.json?" + urlencode({
                "conditions[term]": term, "conditions[publication_date][gte]": max(start, START),
                "conditions[publication_date][lte]": stop, "per_page": 100, "order": "oldest",
            })


def fetch(item):
    path, url = item
    entry = {"file": path, "url": url}
    for attempt in range(1, 4):
        try:
            request = Request(url, headers={"User-Agent": "ETH-Macro-Research/1.0"})
            with urlopen(request, timeout=25) as response:
                data = response.read()
                entry.update(http=response.status, final_url=response.url)
            target = RAW / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            entry.update(sha256=sha256(data).hexdigest(), bytes=len(data))
            break
        except (OSError, TimeoutError) as exc:
            entry["error"] = str(exc)
            if isinstance(exc, HTTPError):
                entry["http"] = exc.code
                if exc.code not in (429, 500, 502, 503, 504):
                    break
            sleep(attempt)
    if "sha256" in entry:
        entry.pop("error", None)
    entry.update(attempts=attempt, fetched_at=datetime.now(timezone.utc).isoformat())
    print(path, entry.get("http"), entry.get("bytes", 0), entry.get("error", ""), flush=True)
    return entry


def main():
    manifest = HERE / "manifest.json"
    previous = {r["file"]: r for r in json.loads(manifest.read_text())} if manifest.exists() else {}
    tasks = list(plan())
    pending = []
    for path, url in tasks:
        old = previous.get(path, {})
        target = RAW / path
        if (not target.exists() or old.get("url") != url
                or sha256(target.read_bytes()).hexdigest() != old.get("sha256")):
            pending.append((path, url))
    with ThreadPoolExecutor(max_workers=10) as pool:
        for result in pool.map(fetch, pending):
            previous[result["file"]] = result
    pages = []
    for path, _ in tasks:
        if not path.startswith("geopolitics/") or not path.endswith(".json"):
            continue
        first = RAW / path
        page = 1
        while first.is_file():
            next_url = json.loads(first.read_text()).get("next_page_url")
            if not next_url:
                break
            if not next_url.startswith("https://www.federalregister.gov/api/v1/documents?"):
                raise ValueError(f"unexpected pagination URL: {next_url}")
            page += 1
            next_path = path.removesuffix(".json") + f"-p{page}.json"
            old = previous.get(next_path, {})
            first = RAW / next_path
            if (not first.is_file() or old.get("url") != next_url
                    or sha256(first.read_bytes()).hexdigest() != old.get("sha256")):
                previous[next_path] = fetch((next_path, next_url))
            pages.append(next_path)
            if "sha256" not in previous[next_path]:
                break
    manifest.write_text(json.dumps([previous[path] for path in [*(path for path, _ in tasks), *pages]], indent=2) + "\n")


if __name__ == "__main__":
    main()
