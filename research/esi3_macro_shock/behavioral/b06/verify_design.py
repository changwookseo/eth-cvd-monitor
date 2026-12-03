"""Audit read-only B06 references and coverage without executing a model."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
SHOCK = HERE.parents[1]
ROOT = SHOCK.parents[1]
BASE = "32730e9572476e90d920613c5666370e1c74f45d"
CANONICAL = "518d25da5813fc66b7fec70def22da58f7aeaed7"
BH05 = SHOCK / "behavioral/b05"
ARCHIVES = (
    "624f7978b900eedd1f667fd92a0f6e44cfd3805d",
    "c794aceaa3205a3d568420521d52daa73cd6fd8d",
    "244cfea4a80e188299467458658f34ac32c1662d",
    "58bfbdc0ee067966dfa18bda7f6227250b2e0180",
    "db2154a5402987a1dd4d1792de7d03c8a25c4bcd",
)


def load(path):
    return json.loads(path.read_bytes())


def emit(name, value):
    (HERE / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def pin(commit, path, *, match_checkout=False):
    result = subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=ROOT)
    if match_checkout:
        assert (ROOT / path).read_bytes() == result, path
    return {"commit": commit, "path": str(path), "sha256": sha256(result).hexdigest()}


def main():
    behavior = SHOCK / "behavioral"
    prefix = SHOCK.relative_to(ROOT)
    corpora = ("PAPER_REGISTRY.json", "b04/FOLLOWUP_PAPERS.json", "b05/CRYPTO_PAPERS.json")
    corpus = {}
    for path, count in zip(corpora, (20, 33, 36), strict=True):
        papers = load(behavior / path)
        assert len(papers) == count
        corpus.update({paper["id"]: paper for paper in papers})
    assert len(corpus) == len({p["doi"].lower() for p in corpus.values()}) == 89

    hypothesis_files = ("ETH_HYPOTHESES.json", "b04/ETH_HYPOTHESES.json", "b05/hypotheses.json")
    hypotheses = {h["id"]: h for p in hypothesis_files for h in load(behavior / p)}
    evidence = {r["id"]: r for r in load(BH05 / "BH01_BH14_EVIDENCE.json")}
    sources = {}
    for key, _, commit, path, _, _ in csv.reader((behavior / "b03/links.tsv").open(), delimiter="|"):
        full_commit = subprocess.check_output(["git", "rev-parse", commit], cwd=ROOT, text=True).strip()
        sources[key] = pin(full_commit, path)
    sources["STATE"] = pin(CANONICAL, "research/esi3/PART4_6_STATE_INTEGRATION_20261201.json")
    sources["ERROR"] = pin(BASE, prefix / "s08/S08_REPORT.md", match_checkout=True)
    sources["ERROR_CHECKPOINT"] = pin(CANONICAL, "research/esi3/PRICE_REVERSAL_RESUME_CHECKPOINT_20261201.md")
    sources["ERROR_JS_BLOB"] = {"git_blob": "6e9ac9e8b90464db083e6be163abe1b0096b1367",
        "sha256": sha256(subprocess.check_output(
            ["git", "cat-file", "blob", "6e9ac9e8b90464db083e6be163abe1b0096b1367"], cwd=ROOT)).hexdigest()}
    sources["CANONICAL"] = pin(CANONICAL, "research/esi3/ETH_ESI_3_CANONICAL.md")
    sources["BRIDGE"] = pin(BASE, prefix / "s06/bridge.py", match_checkout=True)
    for i, commit in enumerate(ARCHIVES, 1):
        for filename in ("CHECKPOINT.json", "analyze.py", "results.json"):
            sources[f"S07-8-{i}/{filename}"] = pin(commit, prefix / f"s07_8_{i}/{filename}", match_checkout=True)
    protected = [behavior / x for x in (*corpora, *hypothesis_files, "FORMULA_REGISTRY.json",
        "b03/links.tsv", "b03/AVAILABILITY.json", "b03/MEASUREMENT_REGISTRY.json",
        "b04/FORMULA_NOTES.md", "b05/FORMULA_NOTES.md", "b05/BH01_BH14_EVIDENCE.json")]
    protected.extend(SHOCK / x for x in ("ESI3_INTEGRATION_CONTRACT.md", "s06/S07_ADMISSION.md",
        "research_archive/RESEARCH_COLLABORATION_PROTOCOL.md"))
    baseline = [pin(BASE, p.relative_to(ROOT), match_checkout=True) for p in protected]
    baseline.append(pin(BASE, prefix / "research_archive/MASTER_RESEARCH_INDEX.md"))

    matrix = {}
    with (HERE / "design.tsv").open() as stream:
        for ident, groups, support, counter, academic, observations, links, availability, feasibility in csv.reader(stream, delimiter="|"):
            assert ident not in matrix
            group_ids = groups.split(",")
            function_ids = links.split(",")
            assert set(group_ids) <= set("ABCDEFG") and set(function_ids) <= sources.keys()
            support_ids, counter_ids = support.split(","), [] if counter == "-" else counter.split(",")
            academic_ids = academic.split(",")
            assert set(support_ids + counter_ids + academic_ids) <= corpus.keys()
            matrix[ident] = {"hypothesis": hypotheses[ident], "groups": group_ids,
                "support_or_analogue": support_ids, "counter_or_alternative": counter_ids,
                "earlier_academic_context": academic_ids, "prior_evidence": evidence.get(ident),
                "observations": observations, "function_ids": function_ids,
                "availability": availability, "feasibility": feasibility, "status": "design_only"}
    assert set(matrix) == set(hypotheses) == {f"BH{i:02}" for i in range(1, 17)}
    assert {g for r in matrix.values() for g in r["groups"]} == set("ABCDEFG")

    emit("HYPOTHESIS_LINKS.json", matrix)
    emit("SOURCE_MANIFEST.json", {"baseline": baseline, "functions": sources})
    print(f"PASS {len(corpus)} unique literature IDs/DOIs; {len(matrix)} hypothesis links; all seven groups")
    print(f"PASS SHA256 read of {len(baseline)} baseline records and {len(sources)} original function/result references")
    print("PASS S07-8-1 through -5 code, decisions and results match frozen source bytes")
    print("Design/index integrity only; zero models fitted and zero new predictive effects estimated.")


if __name__ == "__main__":
    main()
