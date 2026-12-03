"""Inventory previously qualified evidence. No empirical stage is rerun."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import subprocess

from lifecycle import TAXONOMY

HERE = Path(__file__).resolve().parent
MACRO = HERE.parents[1] / "esi3_macro"
FILES = ("M01_INPUT_CONTRACT.json", "m03_quantification/README.md", "m06_adoption/decision.json",
         "live_r3/event_registry.json", "live_r3/validation_results.json", "live_r4/R4A_RESULTS.json",
         "live_r4/R4B_RESULTS.json", "live_r5/CALL_RULES.md")
UPSTREAM = "8a38c2141de86760ff85f17710387deecba7e795"
RUNTIME = ("research/esi3/ETH_ESI_3_0_REPORT_CALL_RULES.md", "research/esi3/esi3_provisional_integration.py",
           ".github/workflows/esi3-date-replay.yml")


def read(path):
    return json.loads(path.read_bytes())


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def run():
    assert set(TAXONOMY) == set(read(MACRO/FILES[0])["allowed"])
    a = read(MACRO/"live_r4/R4A_RESULTS.json")
    b = read(MACRO/"live_r4/R4B_RESULTS.json")
    results = {
        "features": TAXONOMY,
        "structural": "candidate_state_only",
        "archived_R3_event_rows": dict(Counter(r["family"] for r in read(MACRO/"live_r3/event_registry.json"))),
        "R4_archived_5m_counts": {k:v["windows"]["5m"]["n"] for k,v in a["windows"].items()},
        "R4_verified_surprise_rows": a["qualified_event_surprise_rows"],
        "R4_independent_forecast_pairs": b["independent_published_forecast_pairs"],
        "preserved_M04_Brier": b["prior_M04"], "preserved_M06": b["prior_M06"],
        "state_machine_empirical_parameters_fitted": False,
        "S02_started": False,
    }
    provenance = {
        "macro_base": "8950de63eb21a8c542289b92d24807f86b75d021",
        "macro_source_sha256": {f:sha(MACRO/f) for f in FILES},
        "S00_contract_sha256": {name:sha(HERE.parent/name) for name in
                                ("S00_RESEARCH_CANONICAL.md","ESI3_INTEGRATION_CONTRACT.md")},
        "ETH_3_readonly_commit": UPSTREAM,
        "runtime_file_blob_sha": {p:subprocess.check_output(
            ["git","rev-parse",f"{UPSTREAM}:{p}"],text=True).strip() for p in RUNTIME},
    }
    (HERE/"RESULTS.json").write_text(json.dumps(results,indent=2)+"\n")
    (HERE/"SOURCE_MANIFEST.json").write_text(json.dumps(provenance,indent=2)+"\n")
    print(json.dumps(results))


if __name__ == "__main__":
    run()
