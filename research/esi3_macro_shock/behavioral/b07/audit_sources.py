"""Inventory pinned original records without replaying prior research."""
from collections import Counter
import csv
from datetime import datetime, timedelta
from hashlib import sha256
from io import BytesIO, StringIO
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SHOCK = HERE.parents[1].relative_to(ROOT)
BASE = "10660bea093e5dbca5b1a6d20bee875ee206740d"
ETH = "2107ac5426156c9a6738d9f5f0b0c706cbd68c7d"
MACRO = "c40b5c73623cf7320025337473293140f863aa36"
LEDGER = "research/esi3_macro/prospective/ledger"
DATA = "research/esi3/data"


def git(*args, payload=None):
    return subprocess.check_output(["git", *args], cwd=ROOT, input=payload)


def utc(value):
    result = datetime.fromisoformat(value)
    if result.utcoffset() is None:
        raise ValueError("timestamp must carry an offset")
    return result


def batch_tree(commit, directory):
    paths = git("ls-tree", "-r", "--name-only", commit, directory).decode().splitlines()
    queries = "".join(f"{commit}:{path}\n" for path in paths).encode()
    stream = BytesIO(git("cat-file", "--batch", payload=queries))
    output = {}
    for path in paths:
        header = stream.readline().split()
        assert len(header) == 3 and header[1] == b"blob", path
        output[path] = stream.read(int(header[2]))
        assert stream.read(1) == b"\n"
    return output


def main():
    manifest = {}
    def pin(commit, path):
        content = git("show", f"{commit}:{path}")
        manifest[str(path)] = {"commit": commit, "sha256": sha256(content).hexdigest()}
        return content

    ledger = batch_tree(MACRO, LEDGER)
    manifest[LEDGER] = {"commit": MACRO, "sha256_by_path":
                        {path: sha256(data).hexdigest() for path, data in ledger.items()}}
    kinds, slot_status = Counter(), Counter()
    original_ids = set()
    restricted = []
    typed = {"forecast": [], "outcome": []}
    absent_publication = Counter()
    first_seen_by_kind = {}
    for path, content in ledger.items():
        if "/receipts/" in path:
            receipt = json.loads(content)
            kind = receipt["kind"]
            kinds[kind] += 1
            assert Path(path).stem == receipt["id"]
            assert sha256(ledger[f"{LEDGER}/objects/{receipt['sha256']}"]).hexdigest() == receipt["sha256"]
            meta = receipt["meta"]
            if kind in typed:
                typed[kind].append({"id": receipt["id"], "first_seen_at": receipt["first_seen_at"],
                    "sha256": receipt["sha256"], "definition_id": meta.get("definition_id"),
                    "provenance": meta.get("provenance"), "forecast_id": meta.get("forecast_id"),
                    "published_at": meta.get("published_at"), "end_at": meta.get("end_at"),
                    "label_available_at": meta.get("label_available_at")})
            observed = utc(receipt["first_seen_at"])
            previous = first_seen_by_kind.get(kind)
            first_seen_by_kind[kind] = min(previous, observed) if previous else observed
            if not (meta.get("published_at") and meta.get("publication_evidence")):
                absent_publication[kind] += 1
        elif "/slots/" in path:
            slot = json.loads(content)
            slot_status[slot["status"]] += 1
            if slot.get("eth_only_forecast_id"):
                original_ids.add(slot["eth_only_forecast_id"])
        elif "/daily_research/" in path:
            result = json.loads(content)
            restricted.append({key: result.get(key) for key in (
                "provenance", "origin_at", "generated_at", "input_audit_checked_at", "input_cutoff_at",
                "output_sha256") } | {"path": path})
    audit = json.loads(pin(ETH, f"{DATA}/completed_daily_audit.json"))
    for name, record in audit["files"].items():
        assert sha256(pin(ETH, f"{DATA}/{name}")).hexdigest() == record["sha256"]
    daily = list(csv.DictReader(StringIO(git("show", f"{ETH}:{DATA}/binance_spot_daily.csv").decode())))
    closes = [utc(row["close_available_not_before_utc"]) for row in daily[-30:]]
    assert len(closes) == 30 and all(b-a == timedelta(days=1) for a,b in zip(closes, closes[1:]))
    report = pin(ETH, f"{DATA}/binance_live_report.md").decode()
    old = json.loads(pin(BASE, SHOCK / "s08/S08_CHECKPOINT.json"))
    original_direction = json.loads(pin(BASE, SHOCK / "s07/S07_CHECKPOINT.json"))
    behavior = SHOCK / "behavioral"
    for relative in ("PAPER_REGISTRY.json", "ETH_HYPOTHESES.json", "b03/AVAILABILITY.json",
        "b04/FOLLOWUP_PAPERS.json", "b04/ETH_HYPOTHESES.json", "b05/CRYPTO_PAPERS.json",
        "b05/hypotheses.json", "b06/B07_PROTOCOL.md", "b06/HYPOTHESIS_LINKS.json", "b06/SOURCE_MANIFEST.json"):
        pin(BASE, behavior / relative)
    for n in range(1,6):
        pin(BASE, SHOCK / f"s07_8_{n}/CHECKPOINT.json")
    pin(BASE, SHOCK / "s07_8_1/live_observation.json")
    raw = pin(BASE, SHOCK / "s07_8_1/live_ohlcv_raw.json")
    live = json.loads(git("show", f"{BASE}:{SHOCK}/s07_8_1/live_observation.json"))
    assert sha256(raw).hexdigest() == live["sha256"]
    results = {"source_heads": {"ETH": ETH, "MACRO": MACRO}, "ledger_receipts": dict(kinds),
        "receipt_publication_evidence_missing": dict(absent_publication),
        "earliest_recorded_receipt_observation": {k: v.isoformat() for k,v in first_seen_by_kind.items()},
        "slot_status": dict(slot_status), "slot_canonical_ids": sorted(original_ids),
        "daily_research_records": restricted, "forecast_and_outcome_receipts": typed,
        "latest_daily_market": {"audit_status": audit["status"], "audit_checked_at": audit["checked_utc"],
            "latest_closed_day": audit["latest_closed_day_utc"], "contiguous_daily_bars_in_checked_slice": len(closes),
            "first_close_not_before": closes[0].isoformat(), "last_close_not_before": closes[-1].isoformat(),
            "live_report_first_line": report.splitlines()[0]},
        "reused_prior_independent_pairs": {"S07": original_direction["independent_pairs"], "S08": old["independent_pairs"]},
        "reused_S08_exact_origin_diagnostics": old["exact_origin_diagnostic_links"],
        "independent_pairs_admitted": 0, "mature_error_comparison_pairs": 0, "models_fitted": 0,
        "excluded_observation": {"first_seen_at":live["request"]["observed_at"],
            "candles":live["n"], "drawdown_pct":live["drawdown_pct"], "sha256":live["sha256"],
            "fit_selection_adoption": "excluded"}}
    for name, data in (("SOURCE_MANIFEST.json",manifest),("SOURCE_AUDIT.json",results)):
        (HERE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    print(f"PASS {sum(kinds.values())} receipts checked against original object hashes; {sum(slot_status.values())} slots reviewed")
    print(f"PASS {len(restricted)} restricted outputs inventoried; {len(original_ids)} canonical slot IDs")
    print("PASS daily source hashes and 30 consecutive market bars; audit time kept separate from close")
    print("PASS December 3 original case SHA256 and historical source references")
    print("No original matched outcome cohort admitted. No performance estimates computed.")


if __name__ == "__main__":
    main()
