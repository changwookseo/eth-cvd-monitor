"""Read-only price adjustment adoption audit of the pinned M05 evidence."""
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = "0320eb570a7eb32bac0bc0d19c952b118eec0eb0"
INPUTS = (
    "M05_CHECKPOINT.json", "m05_conditional/results.json",
    "m05_conditional/comparison_rows.json", "m05_conditional/results.sha256",
    "m05_conditional/run.py", "m05_conditional/protocol.json",
    "m04_lag/ah_audit.zip", "m04_lag/ah_artifact_metadata.json",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    paths = [ROOT / name for name in INPUTS]
    manifest = {name: sha256(path.read_bytes()).hexdigest() for name, path in zip(INPUTS, paths, strict=True)}
    checkpoint, result, rows = (json.loads(path.read_bytes()) for path in paths[:3])
    for line in paths[3].read_text().splitlines():
        digest, name = line.split()
        require(sha256((paths[3].parent / name).read_bytes()).hexdigest() == digest, f"M05 hash mismatch: {name}")
    for key in ("cohort", "new_out_of_sample_n", "a_to_h", "m04_always_on_comparison_preserved"):
        require(checkpoint[key] == result[key], f"M05 checkpoint mismatch: {key}")
    require(checkpoint["adoption"] == result["decision"], "M05 decision mismatch")
    require(len(rows) == checkpoint["cohort"]["validation"] == len({r["day"] for r in rows}), "invalid cohort")
    require(all(r["partition"] == "validation" for r in rows), "unexpected partition")
    effects = {}
    for name in "ABCD":
        saved = result["results"][name]
        require(checkpoint["adoption"][name] == "reject_price_and_probability_candidate", "unexpected candidate status")
        effects[name] = {key: {k: saved[key][k] for k in ("delta_vs_baseline", "holm_p", "delta_ci95_by_block_days")}
                         for key in ("brier", "log_loss")}
    significant_improvement = [
        [name, metric] for name, metrics in effects.items() for metric, value in metrics.items()
        if value["delta_vs_baseline"] < 0 and value["holm_p"] < .05
    ]
    annotations = {}
    for name in "EF":
        require(checkpoint["adoption"][name] == "retain_as_unvalidated_research_annotation_only", "unexpected annotation")
        unchanged = sum(
            row["candidates"][name]["probability"] == row["candidates"]["baseline"]["probability"]
            and not row["candidates"][name]["probability_overlay_enabled"] for row in rows
        )
        active = sum(row["candidates"][name]["active"] for row in rows)
        require(unchanged == len(rows) and active == result["results"][name]["active_n"], "annotation evidence mismatch")
        annotations[name] = {"active_rows": active, "probability_unchanged_rows": unchanged, "scope": "research_only"}

    artifact, = json.loads(paths[-1].read_text())["artifacts"]
    require(artifact["digest"] == "sha256:" + manifest[INPUTS[-2]], "A–H archive digest mismatch")
    with ZipFile(paths[-2]) as archive:
        member, = archive.namelist()
        historic = json.loads(archive.read(member))
    require(historic["date"] in checkpoint["a_to_h"]["archive_origins"], "A–H origin mismatch")
    # These are independent blockers. Directional scores cannot satisfy the price-loss criterion.
    gaps = {
        "significant_directional_improvements_in_m05": significant_improvement,
        "new_independent_out_of_sample_n": checkpoint["new_out_of_sample_n"],
        "matched_a_to_h_train_validation_origins": checkpoint["a_to_h"]["trainable_and_validatable_same_target_origin_count"],
        "paired_price_loss_estimate": None,
        "paired_price_loss_ci95": None,
        "price_loss_status": "not_estimable_from_frozen_evidence",
    }
    require(not significant_improvement and gaps["new_independent_out_of_sample_n"] == 0
            and gaps["matched_a_to_h_train_validation_origins"] == 0, "M06 review must be revisited for new evidence")
    report = {
        "status": "REJECTED_INSUFFICIENT_PRICE_EVIDENCE", "review_input_commit": BASE,
        "source_sha256": manifest, "cohort": checkpoint["cohort"],
        "preserved_m04_comparison": checkpoint["m04_always_on_comparison_preserved"],
        "m05_exploratory_directional_losses": effects, "criteria_evidence": gaps,
        "annotations": annotations,
        "archived_original_target_example": {"origin": historic["date"], "values": historic["part6"]["targets"],
                                             "artifact_id": artifact["id"]},
        "price_candidate_fitted": False, "existing_targets_modified": False,
        "existing_probabilities_modified": False, "m07_started": False,
    }
    content = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    (HERE / "decision.json").write_text(content)
    print(content, end="")


if __name__ == "__main__":
    main()
