"""Build B05 evidence indexes from reviewed records and committed prior research."""
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
BEHAVIORAL = HERE.parent
SHOCK = BEHAVIORAL.parent
ROOT = SHOCK.parents[1]
BASE = "ebefc6f4a993ad813350643c8c8d64ee0f9ca227"
SOURCES = {
    "C03": "https://link.springer.com/article/10.1007/s40812-019-00130-0",
    "C06": "https://ir.pku.edu.cn/handle/20.500.11897/600808",
    "C08": "https://www.bis.org/publ/work1062.htm",
    "C10": "https://research.cbs.dk/en/publications/not-all-words-are-equal-sentiment-and-jumps-in-the-cryptocurrency/",
    "C11": "https://www.sciencedirect.com/science/article/pii/S305070062600006X",
    "C14": "https://faculty.up.edu.pe/en/publications/technical-analysis-in-cryptocurrency-markets-do-transaction-costs/",
    "C17": "https://www.sciencedirect.com/science/article/pii/S1544612318304628",
    "C18": "https://www.research.ed.ac.uk/en/publications/the-predictive-power-of-public-twitter-sentiment-for-forecasting-/",
    "C27": "https://ris.uni-paderborn.de/record/10279",
    "C30": "https://www.sciencedirect.com/science/article/pii/S221484502500153X",
    "C32": "https://eprints.soton.ac.uk/458065/",
    "C33": "https://www.sciencedirect.com/science/article/pii/S0165176516303640",
    "C34": "https://link.springer.com/article/10.1007/s11156-022-01086-4",
    "C36": "https://www.sciencedirect.com/science/article/pii/S1042443123001750",
}
UNCERTAINTY = {
    "C01": "Planned 95% CI; numerical estimates not verified",
    "C28": "Figure 2: 95% confidence bands, endpoints not transcribed",
    "C31": "Tables 2–3: DEX-clustered inference; exact CI not transcribed",
    "C35": "Table 2 and appendix: clustered standard errors; exact CI not transcribed",
}
FORMULAS = {"C01", "C02", "C16", "C28", "C29", "C31", "C35"}


def read(path):
    return json.loads(path.read_bytes())


def write(filename, value):
    (HERE / filename).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def rows(filename):
    with (HERE / filename).open() as stream:
        return list(csv.reader(stream, delimiter="|"))


def pinned(path):
    name = str(path.relative_to(ROOT))
    data = subprocess.check_output(["git", "show", f"{BASE}:{name}"], cwd=ROOT)
    assert path.read_bytes() == data, name
    return {"path": name, "commit": BASE, "sha256": sha256(data).hexdigest()}


def title_key(title):
    return "".join(re.findall(r"[a-z0-9]", title.lower()))


def main():
    prior = read(BEHAVIORAL / "PAPER_REGISTRY.json") + read(BEHAVIORAL / "b04/FOLLOWUP_PAPERS.json")
    assert len(prior) == 53
    prior_h = read(BEHAVIORAL / "ETH_HYPOTHESES.json") + read(BEHAVIORAL / "b04/ETH_HYPOTHESES.json")
    old_h = {r["id"]: r for r in prior_h}
    assert set(old_h) == {f"BH{i:02}" for i in range(1, 15)}
    seen_doi = {r["doi"].lower() for r in prior}
    seen_title = {title_key(r["title"]) for r in prior}
    access = read(HERE / "ACCESS_RECEIPTS.json")
    papers = []
    for ident, market, level, reading, version, sample, method, result, kind, costs, oos, limit in rows("reviews.tsv"):
        receipt = access[ident]
        meta = receipt["metadata"]
        title, doi = meta["title"], meta["doi"].lower()
        assert doi not in seen_doi and title_key(title) not in seen_title, (ident, doi, title)
        seen_doi.add(doi)
        seen_title.add(title_key(title))
        pdf = receipt["sources"].get("pdf", {})
        if reading == "full":
            assert pdf.get("extracted_pages", 0) > 0 and len(pdf.get("sha256", "")) == 64, ident
        else:
            assert reading == "abstract" and (ident in SOURCES or any(
                s.get("abstract_available") for s in receipt["sources"].values()
            ) or ident in {"C13", "C23", "C24", "C25"}), ident
        papers.append({
            "id": ident, "title": title, "authors": meta["authors"], "doi": doi, "year": meta["year"],
            "venue": meta["venue"], "source": "https://doi.org/" + doi, "additional_primary_source": SOURCES.get(ident),
            "receipt_id": ident, "market": market, "data_level": level, "reading_scope": reading,
            "version_notes": version, "sample_period_context": sample, "method_variables": method,
            "source_result": result, "evidence_type": kind, "transaction_costs": costs, "out_of_sample": oos,
            "uncertainty": UNCERTAINTY.get(ident, "Exact CI not verified or not applicable"),
            "formula_locator": "FORMULA_NOTES.md" if ident in FORMULAS else None,
            "limitations": limit, "eth_incremental_effect_verified": False,
        })
    ids = {p["id"] for p in papers}
    assert len(papers) == len(ids) == 36 and ids == set(access)
    evidence = []
    for ident, support, counter, insufficient in rows("hypothesis_evidence.tsv"):
        refs = set(re.findall(r"C\d\d", support + counter))
        assert refs <= ids
        evidence.append({"id": ident, "hypothesis": old_h[ident], "support_or_analogue": support,
                         "counterevidence_or_alternative": counter, "insufficient": insufficient,
                         "paper_ids": sorted(refs), "eth_hypothesis_tested": False})
    assert len(evidence) == len(old_h) and {e["id"] for e in evidence} == set(old_h)
    hypotheses = read(HERE / "hypotheses.json")
    assert {item["id"] for item in hypotheses} == {"BH15", "BH16"}
    assert all(set(r["paper_ids"]) <= ids and r["state"] == "not_executed" for r in hypotheses)
    refs = [BEHAVIORAL / name for name in (
        "PAPER_REGISTRY.json", "FORMULA_REGISTRY.json", "ETH_HYPOTHESES.json",
        "b03/MEASUREMENT_REGISTRY.json", "b03/EXISTING_LINKS.json", "b04/FOLLOWUP_PAPERS.json",
        "b04/FORMULA_NOTES.md", "b04/ETH_HYPOTHESES.json", "b04/CHECKPOINT.json")]
    refs.extend(SHOCK / name for name in (
        "s08/S08_REPORT.md", "research_archive/RESEARCH_COLLABORATION_PROTOCOL.md"))
    coverage = {
        "prior_papers": len(prior), "new_papers": len(papers), "combined_papers": len(prior) + len(papers),
        "normalized_title_or_doi_overlap": 0,
        **{key: dict(sorted(Counter(p[key] for p in papers).items()))
           for key in ("market", "data_level", "reading_scope", "evidence_type")},
        "old_hypotheses_reviewed": len(evidence), "new_hypotheses_unexecuted": len(hypotheses),
        "eth_models_fitted": 0, "eth_incremental_effects_verified": 0,
    }
    write("CRYPTO_PAPERS.json", papers)
    write("BH01_BH14_EVIDENCE.json", evidence)
    write("BASELINE_MANIFEST.json", [pinned(path) for path in refs])
    write("AVAILABILITY.json", coverage)
    print(json.dumps(coverage, ensure_ascii=False, indent=2))
    print("PASS prior references, 36 unique DOIs and normalized titles, source coverage, BH01–BH16 links")


if __name__ == "__main__":
    main()
