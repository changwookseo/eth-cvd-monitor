"""Execute the unchanged archived ETH 3.0 research entrypoint for two new strata."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from datetime import date, timedelta
import json
from pathlib import Path
import subprocess
import sys

from build import PIN, HERE

DAYS = ("2025-01-28", "2026-03-17")


def run(archive, day):
    command = [sys.executable, "research/esi3/esi3_provisional_integration.py", "--date", day,
               "--skip-historical-signal-audit"]
    subprocess.run(command, cwd=archive, stdout=subprocess.DEVNULL, check=True, timeout=150)
    raw = (archive / f"research/esi3/ESI3_ASOF_PROVISIONAL_{day}.json").read_bytes()
    model = json.loads(raw)
    assert model["date"] == day and model["available_utc"].startswith(str(
        date.fromisoformat(day) + timedelta(days=1)))
    probs = model.get("part6", {}).get("probabilities") or {}
    result = {"day":day,"command":command[1:],"code_and_input_snapshot":PIN,
              "sha256":sha256(raw).hexdigest(),"status":model["status"],"asof":model["available_utc"],
              "qualified_original":False,"historical_publication_verified":False,
              "qualification":"replay feasibility only; retrospective input snapshot and embedded historical references excluded from independent evaluation",
              "direction":model.get("final_prediction"), "targets":model.get("part6",{}).get("targets"),
              "probabilities":probs}
    (HERE / f"replay-{day}.json").write_bytes(raw)
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive", type=Path, help="Isolated extraction of git archive PIN research/esi3")
    args = ap.parse_args()
    with ThreadPoolExecutor(max_workers=2) as pool:
        summaries = list(pool.map(lambda day: run(args.archive,day), DAYS))
    print(json.dumps(summaries,indent=2))
