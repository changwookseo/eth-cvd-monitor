"""Build and query the immutable B00–B07 behavioral research snapshot."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
BEHAVIORAL = HERE.parent
ROOT = HERE.parents[3]
SCOPE = BEHAVIORAL.relative_to(ROOT).as_posix()
ARCHIVE = BEHAVIORAL.parent.relative_to(ROOT).as_posix() + "/research_archive"
BASE = "c05e5ff7321d338ece19545b0265d110edf56a0d"
CHECKPOINT = "CHECKPOINT.json"
TARGET = HERE / "DATABASE.json"
PRIOR = ("M04", "M05", "M06", "S07", "S08", *(f"S07-8-{i}" for i in range(1, 6)))
BEHAVIOR_IDS = {*(f"B{i:02}" for i in range(8)), *(f"BH{i:02}" for i in range(1, 17))}
STATUSES = ("verification_complete", "not_proven", "on_hold", "rejected")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def read_bytes(path):
    return git("show", f"{BASE}:{path}")


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def build():
    paths = git("ls-tree", "-r", "--name-only", BASE, SCOPE).decode().splitlines()
    source_files = {}
    for path in paths:
        raw = read_bytes(path)
        assert (ROOT / path).read_bytes() == raw, path
        source_files[path] = {"commit": BASE, "sha256": sha256(raw).hexdigest()}
    for filename in ("RESULT_REGISTRY.json", "HYPOTHESIS_REGISTRY.json", "FORMULA_REGISTRY.json",
                     "RESEARCH_COLLABORATION_PROTOCOL.md", "MASTER_RESEARCH_INDEX.md"):
        path = f"{ARCHIVE}/{filename}"
        source_files[path] = {"commit": BASE, "sha256": sha256(read_bytes(path)).hexdigest()}

    def data(relative):
        path = f"{SCOPE}/{relative}"
        assert path in source_files
        return json.loads(read_bytes(path))

    def link(relative):
        path = f"{SCOPE}/{relative}"
        return {"path": path, **source_files[path]}

    papers = {}
    seen_dois = set()
    corpora = (
        ("PAPER_REGISTRY.json", "SOURCE_REGISTRY.json", "access_receipts.json", "P", 20),
        ("b04/FOLLOWUP_PAPERS.json", None, "b04/ACCESS_RECEIPTS.json", "L", 33),
        ("b05/CRYPTO_PAPERS.json", None, "b05/ACCESS_RECEIPTS.json", "C", 36),
    )
    for reg, src, receipt, prefix, count in corpora:
        records = data(reg)
        sources = {s["paper_id"]: s for s in data(src)} if src else {}
        receipts = data(receipt)
        assert len(records) == count and {r["id"] for r in records} == {f"{prefix}{i:02}" for i in range(1, count+1)}
        for record in records:
            ident = record["id"]
            doi = record["doi"].strip().lower()
            assert ident not in papers and doi not in seen_dois and ident in receipts
            seen_dois.add(doi)
            papers[ident] = {"record": record, "source_record": sources.get(ident),
                             "reference": link(reg), "access_receipt": link(receipt) | {"key": ident}}

    formulas = {r["id"]: r for r in data("FORMULA_REGISTRY.json")}
    theories = {r["id"]: r for r in data("THEORY_REGISTRY.json")}
    measurements = {r["id"]: r for r in data("b03/MEASUREMENT_REGISTRY.json")}
    functions = data("b06/SOURCE_MANIFEST.json")["functions"]
    existing = {r["id"]: r for r in data("b03/EXISTING_LINKS.json")}
    hypotheses = data("b06/HYPOTHESIS_LINKS.json")
    originals = {r["id"]: r for filename in ("ETH_HYPOTHESES.json", "b04/ETH_HYPOTHESES.json", "b05/hypotheses.json")
                 for r in data(filename)}
    assert len(formulas) == 6 and len(theories) == 6 and len(measurements) == 12 and len(existing) == 9
    assert set(hypotheses) == set(originals) == {f"BH{i:02}" for i in range(1, 17)}
    for ident, row in hypotheses.items():
        assert row["hypothesis"] == originals[ident]
        assert set(row["function_ids"]) <= functions.keys()
        assert set(row["support_or_analogue"] + row["counter_or_alternative"] + row["earlier_academic_context"]) <= papers.keys()
    for row in formulas.values():
        assert row["paper_id"] in papers
    for row in theories.values():
        assert set(row["papers"]) <= papers.keys()
    for row in measurements.values():
        assert set(row["paper_ids"]) <= papers.keys() and set(row["formula_ids"]) <= formulas.keys()
        assert set(row["existing_links"]) <= existing.keys() and set(row["hypotheses"]) <= hypotheses.keys()
    for source in functions.values():
        ref = source.get("git_blob")
        raw = git("cat-file", "blob", ref) if ref else git("show", f"{source['commit']}:{source['path']}")
        assert sha256(raw).hexdigest() == source["sha256"], source

    registrations = {}
    for kind in ("hypothesis", "formula", "result"):
        path = f"{ARCHIVE}/{kind.upper()}_REGISTRY.json"
        entries = [r for r in json.loads(read_bytes(path)) if r["study_id"] in (BEHAVIOR_IDS | set(PRIOR))]
        assert {r["study_id"] for r in entries} == BEHAVIOR_IDS | set(PRIOR)
        registrations[kind] = {"reference":{"path": path, **source_files[path]}, "history": entries}
    checkpoint = json.loads((HERE / CHECKPOINT).read_bytes())
    admission = data("b07/CHECKPOINT.json")
    assert checkpoint["b07_performance"] == "NOT_PROVEN" and admission["eligible_independent_pairs"] == 0
    assert admission["actual_model_fits"] == 0 and admission["adopted"] == []
    assert checkpoint["resume_requirements"] == admission["next_required"]
    assert checkpoint["frozen_protocol"] == link("b06/B07_PROTOCOL.md")

    return {
        "format_version": 1, "snapshot_commit": BASE, "checkpoint": checkpoint,
        "counts": {"papers": len(papers), "theories": len(theories), "original_formula_records": len(formulas),
                   "measurements": len(measurements), "hypotheses": len(hypotheses),
                   "source_function_refs": len(functions), "files": len(source_files)},
        "papers": papers, "theories": theories, "formulas": formulas, "measurements": measurements,
        "hypotheses": hypotheses, "functions": functions, "existing_links": existing,
        "source_addenda": {relative: link(relative) for relative in (
            "b03/ACADEMIC_PARAMETERS.md", "b04/FORMULA_NOTES.md", "b05/FORMULA_NOTES.md",
            "b06/OBSERVATIONS.md", "b06/B07_PROTOCOL.md", "b07/REPORT.md", "b07/INTAKE.md",
            "b07/SAMPLE_ADMISSION.json", "b07/SOURCE_AUDIT.json", "b07/CHECKPOINT.json")},
        "archive_registrations_through_b07": registrations,
        "status_catalog": json.loads((HERE / "STATUS.json").read_bytes()),
        "source_files": source_files,
    }


def search(db, query):
    index = {}
    for section in ("papers", "theories", "formulas", "measurements", "hypotheses", "functions", "existing_links"):
        for key, record in db[section].items():
            index[f"{section}:{key}"] = record
    for section in ("hypothesis", "formula", "result"):
        for record in db["archive_registrations_through_b07"][section]["history"]:
            key = f"archive_{section}:{record['study_id']}/r{record['revision']}"
            index[key] = record
    terms = query.casefold().split()
    return {key: record for key, record in index.items()
            if all(term in (key + " " + json.dumps(record, ensure_ascii=False)).casefold() for term in terms)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    command = parser.add_subparsers(dest="command", required=True)
    command.add_parser("build")
    command.add_parser("check")
    command.add_parser("summary")
    find = command.add_parser("find")
    find.add_argument("query")
    status = command.add_parser("status")
    status.add_argument("state", choices=STATUSES)
    args = parser.parse_args()
    if args.command in ("build", "check"):
        db = build()
        if args.command == "build":
            TARGET.write_bytes(encode(db))
        else:
            assert TARGET.read_bytes() == encode(db), "database snapshot changed"
            for row in db["status_catalog"]:
                assert row["state"] in STATUSES and row["scope"] and row["evidence"]
                for path in row["evidence"]:
                    assert path in db["source_files"], path
            assert {r["state"] for r in db["status_catalog"]} == set(STATUSES)
            assert search(db,"BH16") and search(db,"F01") and search(db,"B07")
            print("PASS deterministic database; all entity links, source hashes, statuses and lookup smoke checks")
        print(json.dumps(db["counts"], sort_keys=True))
        return
    db = json.loads(TARGET.read_bytes())
    if args.command == "summary":
        result = {"counts": db["counts"], "checkpoint": db["checkpoint"]}
    elif args.command == "status":
        result = [row for row in db["status_catalog"] if row["state"] == args.state]
    else:
        result = search(db, args.query)
    print(encode(result).decode(), end="")


if __name__ == "__main__":
    main()
