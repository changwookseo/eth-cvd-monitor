"""Archive official release feeds as source evidence, separate from verified events."""
import json
from zoneinfo import ZoneInfo
from urllib.error import URLError
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from collect import HERE, now
from store import Store, digest

FED = "https://www.federalreserve.gov/feeds/press_monetary.xml"
BLS = "https://api.bls.gov/publicAPI/v2/timeseries/data/"
BLS_SERIES = ("CUSR0000SA0", "CES0000000001", "LNS14000000")
MAX_BYTES = 1024 * 1024


def bls_series(body, series):
    document = json.loads(body)
    results = document.get("Results", {}).get("series", [])
    if (document.get("status") != "REQUEST_SUCCEEDED" or len(results) != 1
            or results[0].get("seriesID") != series or not results[0].get("data")):
        raise ValueError("missing or unsuccessful BLS series")
    return results[0]["data"][0]


def bls_due(store, source, seen):
    local = seen.astimezone(ZoneInfo("America/New_York"))
    window = local.weekday() < 5 and local.hour == 8 and 30 <= local.minute <= 39
    bootstrap = seen.hour % 6 == 0 and local.minute < 5
    return window or bootstrap and not any(
        row["meta"]["source"] == source for row in store.rows("receipts")
    )


def observe(store, source, series=None):
    request = Request(source, headers={"User-Agent": "ETH M07 official release evidence"})
    try:
        with urlopen(request, timeout=8) as response:
            if response.geturl() != source:
                raise ValueError("unexpected feed redirect")
            body = response.read(MAX_BYTES + 1)
            seen = now()
        if len(body) > MAX_BYTES:
            raise ValueError("feed too large")
        if series:
            bls_series(body, series)
        elif ElementTree.fromstring(body).find("channel/item") is None:
            raise ValueError("RSS release items missing")
    except (OSError, URLError, ValueError, ElementTree.ParseError) as error:
        print(json.dumps({"source": source, "status": "official_feed_unavailable", "reason": str(error)}))
        return
    meta = {
        "source": source, "source_version": digest(body), "observed_at": seen.isoformat(),
        "classification": "official_feed_snapshot_event_qualification_pending",
        "published_at": None,
    }
    if series:
        meta.update(classification="bls_public_api_current_vintage_only", series_id=series,
                    release_time_verified=False)
    with store.locked():
        ident, created = store.capture("report", body, meta, seen)
    print(json.dumps({"source": source, "kind": "report", "receipt": ident, "created": created}))


if __name__ == "__main__":
    ledger = Store(HERE / "ledger")
    observe(ledger, FED)
    for series in BLS_SERIES:
        source = BLS + series
        if bls_due(ledger, source, now()):
            observe(ledger, source, series)
