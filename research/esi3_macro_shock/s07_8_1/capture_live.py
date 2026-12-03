"""Optional one-off capture of completed Binance spot candles into a new directory."""
import argparse
from datetime import UTC, datetime
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", help="ISO 8601 start with timezone, on a minute boundary")
    parser.add_argument("output", type=Path, help="a new output directory")
    args = parser.parse_args()
    start = datetime.fromisoformat(args.start)
    now = datetime.now(UTC)
    end = now.replace(second=0, microsecond=0)
    if start.utcoffset() is None or start.second or start.microsecond or not 0 < (end-start).total_seconds() <= 60_000:
        parser.error("the requested interval must include 1 to 1,000 completed minutes")
    args.output.mkdir()
    params = urlencode({"symbol":"ETHUSDT", "interval":"1m", "startTime":int(start.timestamp()*1000),
                        "endTime":int(end.timestamp()*1000)-1, "limit":1000})
    url = "https://data-api.binance.vision/api/v3/klines?" + params
    detail = {"url":url, "requested_at":now.isoformat(), "kst_session_start_utc":start.isoformat(),
              "requested_cutoff":end.isoformat()}
    try:
        with urlopen(url, timeout=17) as response:
            payload = response.read()
            detail["http_status"] = response.status
        rows = json.loads(payload)
        if not isinstance(rows, list) or not rows:
            raise ValueError("expected nonempty kline array")
        (args.output / "live_ohlcv_raw.json").write_bytes(payload)
    except (OSError, ValueError) as error:
        detail["error"] = repr(error)
        raise
    finally:
        detail["observed_at"] = datetime.now(UTC).isoformat()
        (args.output / "live_request.json").write_text(json.dumps(detail, indent=2) + "\n")


if __name__ == "__main__":
    main()
