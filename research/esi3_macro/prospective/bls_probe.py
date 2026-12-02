"""Verify the production BLS adapter on a hosted runner using a temporary ledger."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from official_feeds import BLS, BLS_SERIES, observe
from store import Store


def main(output):
    with TemporaryDirectory() as root:
        store = Store(Path(root))
        for series in BLS_SERIES:
            observe(store, BLS + series, series)
        receipts = store.rows("receipts")
        if {row["meta"]["series_id"] for row in receipts} != set(BLS_SERIES):
            raise SystemExit("The BLS adapter did not capture all configured series")
        result = {"audit": store.audit(), "series": receipts}
        output.write_text(json.dumps(result, indent=2) + "\n")
        print(result["audit"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    main(parser.parse_args().output)
