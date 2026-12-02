"""Read existing ESI3-only inputs from their frozen revision without running the model."""
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = "aaf637ec879dec6814032c125e99783fe1cc613a"
SOURCES = {
    "prices": "research/esi3/data/binance_spot_daily.csv",
    "states": "research/esi3/PART5_2_STATE_SIGNAL_JOIN_20261201.json",
}


def prepare(repo):
    data, manifest = {}, {}
    for name, path in SOURCES.items():
        raw = subprocess.check_output(["git", "-C", repo, "show", f"{BASE}:{path}"])
        manifest[name] = {"commit": BASE, "path": path, "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}
        data[name] = raw.decode()
    start, end = "2026-05-05", "2026-12-01"
    prices = [{k: row[k] for k in ("open_utc", "close_available_not_before_utc", "close")}
              for row in csv.DictReader(io.StringIO(data["prices"])) if start <= row["open_utc"][:10] <= end]
    states = json.loads(data["states"])
    state_rows = [{k: row[k] for k in ("date", "dir", "state")}
                  for row in states["rows"] if start <= row["date"] <= end]
    for name, value in (("baseline_sources", manifest), ("eth_close_slice", prices),
                        ("observed_state_slice", {"method": states["method"], "rows": state_rows})):
        (HERE / (name + ".json")).write_text(json.dumps(value, indent=2) + "\n")


if __name__ == "__main__":
    prepare(sys.argv[1])
