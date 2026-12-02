"""Append missing, completed Binance UTC sessions for ESI3."""
import csv
import hashlib
import io
import json
import zipfile
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode

from .collect_daily import OUT, get
from .collect_funding_recent import collect as funding_events
from .collect_oi import day as archived_oi

UTC = timezone.utc
STEP = timedelta(days=1)
DAY_MS = 86_400_000
VISION = "https://data.binance.vision/data"
FAPI = "https://fapi.binance.com"


def midnight(day):
    return datetime.combine(day, time.min, UTC)


def candle_row(bar, day, futures):
    start = int(midnight(day).timestamp() * 1000)
    if bar[0] != start or bar[6] != start + DAY_MS - 1:
        raise ValueError(f"Unexpected UTC candle bounds for {day}")
    o, h, low, c, volume, buy = (Decimal(bar[i]) for i in (1, 2, 3, 4, 5, 9))
    if not all(x.is_finite() for x in (o, h, low, c, volume, buy)):
        raise ValueError("Nonfinite candle")
    if not (0 < low <= min(o, c) <= max(o, c) <= h and 0 <= buy <= volume):
        raise ValueError("Invalid candle prices or ETH quantities")
    sell = volume - buy
    net = buy - sell
    ratio = lambda value: value / volume if volume else ""
    row = [midnight(day).isoformat(), midnight(day + STEP).isoformat(), o, h, low, c,
           volume, buy, sell, net, ratio(net)]
    return row + ([ratio(buy), ratio(sell)] if futures else [])


def futures_window(start, end):
    params = dict(symbol="ETHUSDT", interval="1d",
                  startTime=int(midnight(start).timestamp() * 1000),
                  endTime=int(midnight(end).timestamp() * 1000) - 1,
                  limit=(end - start).days)
    url = FAPI + "/fapi/v1/klines?" + urlencode(params)
    raw = get(url)
    bars = json.loads(raw)
    if len(bars) != params["limit"]:
        raise ValueError("Missing or duplicate USD-M daily candles")
    rows = [candle_row(bar, start + i * STEP, True) for i, bar in enumerate(bars)]
    return rows, {"url": url, "sha256": hashlib.sha256(raw).hexdigest()}


def archive_candle(day, futures):
    market = "futures/um" if futures else "spot"
    url = f"{VISION}/{market}/daily/klines/ETHUSDT/1d/ETHUSDT-1d-{day}.zip"
    raw = get(url)
    digest = hashlib.sha256(raw).hexdigest()
    if digest != get(url + ".CHECKSUM").decode().split()[0].lower():
        raise ValueError(f"Checksum mismatch for {url}")
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        (member,) = [name for name in archive.namelist() if name.endswith(".csv")]
        with archive.open(member) as source:
            (bar,) = [row for row in csv.reader(io.TextIOWrapper(source, encoding="utf-8-sig"))
                      if row and row[0].isdigit()]
    start, close = int(bar[0]), int(bar[6])
    if start >= 10**15:
        if close % 1000 != 999:
            raise ValueError("Unexpected spot archive microsecond precision")
        start, close = start // 1000, close // 1000
    bar[0], bar[6] = start, close
    return candle_row(bar, day, futures), {"url": url, "sha256": digest}


def spot_day(day):
    try:
        return archive_candle(day, False)
    except HTTPError as error:
        if error.code != 404:
            raise
    start = int(midnight(day).timestamp() * 1000)
    url = "https://data-api.binance.vision/api/v3/klines?" + urlencode(
        dict(symbol="ETHUSDT", interval="1d", startTime=start, endTime=start + DAY_MS - 1, limit=1))
    raw = get(url)
    bars = json.loads(raw)
    if len(bars) != 1:
        raise ValueError(f"Missing spot candle for {day}")
    return candle_row(bars[0], day, False), {"url": url, "sha256": hashlib.sha256(raw).hexdigest()}


def oi_day(day):
    archived = archived_oi(day)
    if archived.get("samples") == 288 and archived["timestamp"] == (midnight(day + STEP) - timedelta(minutes=5)).isoformat():
        return [str(day), archived["timestamp"], archived["oi"], 288], archived
    if archived.get("error") != "HTTP Error 404: Not Found":
        raise ValueError(f"Invalid OI archive: {archived}")
    start = int(midnight(day).timestamp() * 1000)
    url = FAPI + "/futures/data/openInterestHist?" + urlencode(
        dict(symbol="ETHUSDT", period="5m", startTime=start, endTime=start + DAY_MS - 1, limit=500))
    raw = get(url)
    samples = json.loads(raw)
    expected = list(range(start, start + DAY_MS, 300_000))
    if [row["timestamp"] for row in samples] != expected:
        raise ValueError(f"Incomplete or duplicate 5-minute OI slots for {day}")
    quantities = [Decimal(row["sumOpenInterest"]) for row in samples]
    if not all(row["symbol"] == "ETHUSDT" for row in samples) or not all(q.is_finite() and q > 0 for q in quantities):
        raise ValueError(f"Invalid OI quantity or symbol for {day}")
    stamp = datetime.fromtimestamp(expected[-1] / 1000, UTC).isoformat()
    return [str(day), stamp, quantities[-1], len(samples)], {"url": url, "sha256": hashlib.sha256(raw).hexdigest()}


FILES = ("binance_spot_daily.csv", "binance_futures_daily.csv", "binance_oi_daily.csv",
         "binance_funding_recent_events.csv")



FUNDING_JOURNAL = OUT / "binance_funding_live_journal.json"
FUNDING_SLOT_MS = 8 * 60 * 60 * 1000


def slot(timestamp):
    rounded = round(timestamp / FUNDING_SLOT_MS) * FUNDING_SLOT_MS
    if abs(rounded - timestamp) > 1000:
        raise ValueError("Invalid funding slot offset")
    return rounded


def record_funding(snapshot):
    """Keep validated, shared live funding observations for daily REST fallback."""
    if snapshot["symbol"] != "ETHUSDT":
        raise ValueError("Unexpected funding snapshot symbol")
    rate = snapshot["funding"]
    stamp = rate["epoch_ms"]
    key = str(slot(stamp))
    value = Decimal(rate["rate"])
    if not value.is_finite() or abs(value) > Decimal("0.01") or stamp > snapshot["collected_epoch_ms"] + 1000:
        raise ValueError("Invalid shared funding observation")
    journal = json.loads(FUNDING_JOURNAL.read_text()) if FUNDING_JOURNAL.exists() else {}
    if key in journal:
        if Decimal(journal[key]["rate"]) != value:
            raise ValueError("Conflicting shared funding observations")
        return
    journal[key] = rate
    cutoff = int(key) - 30 * DAY_MS
    tmp = FUNDING_JOURNAL.with_suffix(".tmp")
    tmp.write_text(json.dumps({k: v for k, v in sorted(journal.items()) if int(k) >= cutoff}, indent=2) + "\n")
    tmp.replace(FUNDING_JOURNAL)


def funding_window(start, end):
    # A complete shared journal avoids an additional source request.
    journal = json.loads(FUNDING_JOURNAL.read_text()) if FUNDING_JOURNAL.exists() else {}
    expected = list(range(start, end, FUNDING_SLOT_MS))
    if all(str(key) in journal for key in expected):
        observations = [journal[str(key)] for key in expected]
        rows = []
        for key, entry in zip(expected, observations):
            timestamp = entry["epoch_ms"]
            value = Decimal(entry["rate"])
            if slot(timestamp) != key or not value.is_finite() or abs(value) > Decimal("0.01"):
                raise ValueError("Invalid shared journal funding event")
            rows.append([datetime.fromtimestamp(timestamp / 1000, UTC).isoformat(), value, 8])
        return rows, {"source": str(FUNDING_JOURNAL), "observations": observations}
    content, proof = funding_events(start, end, None)
    return list(csv.reader(io.StringIO(content)))[1:], proof


def read_existing(name):
    raw = (OUT / name).read_bytes()
    header, *rows = csv.reader(io.StringIO(raw.decode()))
    keys = [r[0] for r in rows]
    if not keys or keys != sorted(set(keys)) or any(len(row) != len(header) for row in rows):
        raise ValueError(f"Duplicate, unsorted or malformed rows in {name}")
    return raw, header, keys


def collect(now):
    end = now.date()
    existing = {name: read_existing(name) for name in FILES}
    starts = {name: date.fromisoformat(keys[-1][:10]) + STEP for name, (_, _, keys) in existing.items()}
    # The current UTC session is always excluded. An already-current archive requires zero network calls.
    if min(starts.values()) >= end:
        print("Completed Binance daily datasets are current.")
        return
    def interval(name):
        return [starts[name] + i * STEP for i in range((end - starts[name]).days)]
    with ThreadPoolExecutor(max_workers=4) as workers:
        spot = list(workers.map(spot_day, interval(FILES[0])))
        oi = list(workers.map(oi_day, interval(FILES[2])))
    extra = {FILES[0]: ([r for r, _ in spot], [p for _, p in spot]),
             FILES[2]: ([r for r, _ in oi], [p for _, p in oi])}
    if starts[FILES[1]] < end:
        try:
            rows, proof = futures_window(starts[FILES[1]], end)
            extra[FILES[1]] = (rows, [proof])
        except (URLError, TimeoutError):
            archived = [archive_candle(day, True) for day in interval(FILES[1])]
            extra[FILES[1]] = ([r for r, _ in archived], [proof for _, proof in archived])
    if starts[FILES[3]] < end:
        bounds = [int(midnight(d).timestamp() * 1000) for d in (starts[FILES[3]], end)]
        rows, proof = funding_window(*bounds)
        extra[FILES[3]] = (rows, [proof])
    additions = {}
    audit = {"status": "VERIFIED", "checked_utc": now.isoformat(), "latest_closed_day_utc": str(end - STEP), "files": {}}
    for name, (rows, proof) in extra.items():
        if not rows:
            continue
        raw, header, keys = existing[name]
        new_keys = [r[0] for r in rows]
        if new_keys != sorted(set(new_keys)) or min(new_keys) <= keys[-1] or any(len(r) != len(header) for r in rows):
            raise ValueError(f"Invalid append for {name}")
        if name == FILES[3]:
            monthly = read_existing("binance_funding_monthly_events.csv")[2]
            stamps = [datetime.fromisoformat(k) for k in (*monthly, *keys, *new_keys)]
            slots = [round(t.timestamp() / 28800) for t in stamps]
            if len(slots) != len(set(slots)):
                raise ValueError("Duplicate slot across monthly and recent funding")
        elif [r[0][:10] for r in rows] != list(map(str, interval(name))):
            raise ValueError(f"Incomplete daily range for {name}")
        content = io.StringIO(newline="")
        csv.writer(content, lineterminator="\n").writerows(rows)
        new = raw + (b"" if raw.endswith(b"\n") else b"\n") + content.getvalue().encode()
        additions[name] = new
        audit["files"][name] = {"rows_added": len(rows), "first": new_keys[0], "last": new_keys[-1],
                                "sha256": hashlib.sha256(new).hexdigest(), "provenance": proof}
    for name, raw in additions.items():
        tmp = (OUT / name).with_suffix(".tmp")
        tmp.write_bytes(raw)
        tmp.replace(OUT / name)
    (OUT / "completed_daily_audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    print(json.dumps(audit))


if __name__ == "__main__":
    collect(datetime.now(UTC))
