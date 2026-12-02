"""Archive official release feeds as source evidence, separate from verified events."""
import json
from urllib.error import URLError
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from collect import HERE, now
from store import Store, digest

FEEDS = (
    "https://www.federalreserve.gov/feeds/press_monetary.xml",
    "https://www.bls.gov/feed/bls_latest.rss",
)
MAX_BYTES = 1024 * 1024


def observe(store, source):
    request = Request(source, headers={"User-Agent": "ETH M07 official release evidence"})
    try:
        with urlopen(request, timeout=8) as response:
            if response.geturl() != source:
                raise ValueError("unexpected feed redirect")
            body = response.read(MAX_BYTES + 1)
            seen = now()
        if len(body) > MAX_BYTES:
            raise ValueError("feed too large")
        if ElementTree.fromstring(body).find("channel/item") is None:
            raise ValueError("RSS release items missing")
    except (OSError, URLError, ValueError, ElementTree.ParseError) as error:
        print(json.dumps({"source": source, "status": "official_feed_unavailable", "reason": str(error)}))
        return
    meta = {
        "source": source, "source_version": digest(body), "observed_at": seen.isoformat(),
        "classification": "official_feed_snapshot_event_qualification_pending",
        "published_at": None,
    }
    with store.locked():
        ident, created = store.capture("report", body, meta, seen)
    print(json.dumps({"source": source, "kind": "report", "receipt": ident, "created": created}))


if __name__ == "__main__":
    ledger = Store(HERE / "ledger")
    for url in FEEDS:
        observe(ledger, url)
