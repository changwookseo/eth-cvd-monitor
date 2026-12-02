"""Verify the production BLS adapter on a hosted runner using a temporary ledger."""
from pathlib import Path
from tempfile import TemporaryDirectory

from official_feeds import BLS, BLS_SERIES, observe
from store import Store


def main():
    with TemporaryDirectory() as root:
        store = Store(Path(root))
        for series in BLS_SERIES:
            observe(store, BLS + series, series)
        receipts = store.rows("receipts")
        if {row["meta"]["series_id"] for row in receipts} != set(BLS_SERIES):
            raise SystemExit("The BLS adapter did not capture all configured series")
        print(store.audit())


if __name__ == "__main__":
    main()
