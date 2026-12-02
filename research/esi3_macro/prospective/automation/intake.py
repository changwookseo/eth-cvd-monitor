"""Load verified, externally supplied evidence packets before sealing slots."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from collect import now
from store import Store, digest


def import_packets(store, inbox):
    order = {"forecast": 0, "market": 1, "event": 2, "outcome": 3}
    packets = []
    for path in sorted(inbox.glob("*.json")):
        packet = json.loads(path.read_bytes())
        kind, meta = packet["kind"], packet["metadata"]
        payload = path.with_suffix(".payload").read_bytes()
        if digest(payload) != packet["sha256"]:
            raise ValueError(f"{path.name}: payload digest mismatch")
        if kind == "forecast" and not (meta.get("provenance") == "original" and meta.get("published_at") and meta.get("source_commit")
                                       and meta.get("publication_evidence")):
            raise ValueError(f"{path.name}: original publication timestamp and commit required")
        if kind == "event" and meta["event_type"] == "breaking" and not meta.get("release_at"):
            raise ValueError(f"{path.name}: verified first public timestamp required")
        packets.append((order[kind], kind, path, meta, payload))

    with store.locked():
        for _, kind, path, meta, payload in sorted(packets, key=lambda item: (item[0], item[2].name)):
            ident, created = store.capture(kind, payload, meta, now())
            print(json.dumps({"packet": path.name, "kind": kind, "id": ident, "created": created}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("store", type=Path)
    parser.add_argument("inbox", type=Path)
    args = parser.parse_args()
    if not args.inbox.is_dir():
        parser.error("configured evidence inbox is unavailable")
    import_packets(Store(args.store), args.inbox)
