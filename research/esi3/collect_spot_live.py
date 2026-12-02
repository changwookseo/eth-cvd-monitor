"""Collect research-only Binance and Kraken spot taker flow."""
import json
from datetime import datetime, timezone
from decimal import Decimal
from urllib.parse import urlencode

from .collect_daily import OUT, get

UTC = timezone.utc
BAR_MS = 300_000
BINANCE = "https://data-api.binance.vision/api/v3/klines"
KRAKEN = "https://api.kraken.com/0/public/Trades"


def quantity(value):
    amount = Decimal(str(value))
    if not amount.is_finite() or amount < 0:
        raise ValueError("Invalid ETH quantity")
    return amount


def amounts(buy, sell):
    return {"taker_buy_eth": str(buy), "taker_sell_eth": str(sell), "net_eth": str(buy - sell)}


def binance(now):
    url = BINANCE + "?" + urlencode(dict(symbol="ETHUSDT", interval="5m", limit=3))
    bars = json.loads(get(url))
    bar = max((row for row in bars if row[6] < now), key=lambda row: row[0])
    if bar[0] % BAR_MS or bar[6] != bar[0] + BAR_MS - 1 or now - bar[6] > 2 * BAR_MS:
        raise ValueError("Invalid or stale completed Binance spot bar")
    volume, buy = quantity(bar[5]), quantity(bar[9])
    if buy > volume:
        raise ValueError("Taker buy quantity exceeds bar volume")
    return {"status": "VERIFIED_COMPLETED_5M", "source": url, "symbol": "ETHUSDT",
            "open_epoch_ms": bar[0], "end_exclusive_epoch_ms": bar[6] + 1,
            **amounts(buy, volume - buy)}


def kraken(now):
    url = KRAKEN + "?pair=ETHUSD"
    response = json.loads(get(url))
    if response["error"]:
        raise ValueError(str(response["error"]))
    result = response["result"]
    (pair,) = [key for key in result if key != "last"]
    seen = {}
    for row in result[pair]:
        trade_id = str(row[6])
        if trade_id in seen and seen[trade_id] != row:
            raise ValueError("Conflicting Kraken trade ID")
        seen[trade_id] = row
    start = (now // BAR_MS - 1) * BAR_MS
    end = start + BAR_MS
    earliest = newest = None
    buy, sell = Decimal(0), Decimal(0)
    count = 0
    for row in seen.values():
        stamp = Decimal(str(row[2])) * 1000
        size = quantity(row[1])
        if not stamp.is_finite() or stamp <= 0 or stamp > now + 30_000 or row[3] not in ("b", "s"):
            raise ValueError("Invalid Kraken trade")
        earliest = stamp if earliest is None else min(earliest, stamp)
        newest = stamp if newest is None else max(newest, stamp)
        if start <= stamp < end:
            count += 1
            if row[3] == "b":
                buy += size
            else:
                sell += size
    if newest is None or now - newest > 2 * BAR_MS:
        raise ValueError("Empty or stale Kraken trade sample")
    spans = earliest <= start and newest >= end
    return {"status": "SAMPLE_SPANS_WINDOW" if spans else "PARTIAL_TRADE_SAMPLE",
            "source": url, "symbol": pair, "cursor": str(result["last"]),
            "open_epoch_ms": start, "end_exclusive_epoch_ms": end,
            "sample_oldest_epoch_ms": str(earliest), "sample_newest_epoch_ms": str(newest),
            "continuous_coverage_verified": False, "window_trade_count": count, **amounts(buy, sell)}


def collect():
    stamp = datetime.now(UTC)
    now = int(stamp.timestamp() * 1000)
    report = {"checked_utc": stamp.isoformat()}
    for venue, fetch in (("binance", binance), ("kraken", kraken)):
        try:
            report[venue] = fetch(now)
        except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
            report[venue] = {"status": "FAILED", "error": str(error)}
    path = OUT / "spot_live_latest.json"
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(report, indent=2) + "\n")
    temporary.replace(path)
    print(json.dumps(report))
    if any(report[venue]["status"] == "FAILED" for venue in ("binance", "kraken")):
        raise SystemExit(1)


if __name__ == "__main__":
    collect()
