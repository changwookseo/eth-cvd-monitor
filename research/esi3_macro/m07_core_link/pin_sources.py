"""Export immutable original branch sources without checking out or mutating it."""
import json
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys

HERE = Path(__file__).resolve().parent
FIXED = "aaf637ec879dec6814032c125e99783fe1cc613a"
SCANNED = "cfba0bd5431b2d8623a8e20a7bcb588f715cd8e1"
SOURCE = (
 ("STAGE3_EWMA_REPLAY.js", FIXED),
 ("data/binance_spot_daily.csv", FIXED),
 ("STAGE3_FILTER_REPLAY_20261201.json", FIXED),
 ("PART5_2_STATE_SIGNAL_JOIN_20261201.json", FIXED),
 ("PART6_1_TARGET_LEVELS_20261201.json", FIXED),
 ("ETH_ESI3_RECOVERY_RESUME_20261202.md", FIXED),
 ("ETH_ESI3_DATA_RECOVERY_20261202.json", FIXED),
 ("ORIGINAL_SOURCE_RECOVERY_INDEX_20261202.json", FIXED),
 ("esi3_provisional_integration.py", FIXED),
 ("esi3_asof.py", FIXED),
 ("ETH_ESI_3_CANONICAL.md", FIXED),
)


def main():
    repo = sys.argv[1]
    refs = {}
    for relative, commit in SOURCE:
        path = "research/esi3/" + relative
        body = check_output(["git", "-C", repo, "show", f"{commit}:{path}"])
        current = check_output(["git", "-C", repo, "rev-parse", f"{SCANNED}:{path}"]).decode().strip()
        original = check_output(["git", "-C", repo, "rev-parse", f"{commit}:{path}"]).decode().strip()
        key = Path(relative).name
        (HERE / "raw" / key).write_bytes(body)
        refs[key] = {"commit": commit, "path": path, "sha256": sha256(body).hexdigest(),
                     "blob": original, "same_blob_on_scanned_head": current == original}
    result = {"scanned_original_ref": "research/eth-esi-3", "scanned_original_head": SCANNED, "sources": refs}
    (HERE / "original_sources.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
