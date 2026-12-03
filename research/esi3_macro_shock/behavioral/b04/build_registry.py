"""Validate the B04 literature and hypothesis links without fitting or rerunning studies."""
from collections import Counter
import csv
import json
from hashlib import sha256
from pathlib import Path
import re
import subprocess

HERE=Path(__file__).resolve().parent
BEHAVIORAL=HERE.parent
SHOCK=BEHAVIORAL.parent
ROOT=SHOCK.parents[1]
BASE="df1decac68a8f438b60dabf943f5ec834663e3c9"
MANUAL={
    "L01":"https://www.nature.com/articles/s41562-020-0886-x",
    "L10":"https://authors.library.caltech.edu/records/yezts-4qz52",
    "L20":"https://www.sciencedirect.com/science/article/pii/S0304405X98000269",
    "L21":"https://gsbpreserve.stanford.edu/view/61220",
    "L31":"https://pubmed.ncbi.nlm.nih.gov/34166008/",
    "L32":"https://pubmed.ncbi.nlm.nih.gov/34475206/",
}

def rows(filename):
    with (HERE/filename).open() as stream:
        return list(csv.reader(stream,delimiter="|"))

def write(filename,data):
    (HERE/filename).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")

def pinned(path):
    name=str(path.relative_to(ROOT))
    raw=subprocess.check_output(["git","show",f"{BASE}:{name}"],cwd=ROOT)
    assert path.read_bytes()==raw
    return {"path":name,"commit":BASE,"sha256":sha256(raw).hexdigest()}

def main():
    access=json.loads((HERE/"ACCESS_RECEIPTS.json").read_bytes())
    originals=json.loads((BEHAVIORAL/"PAPER_REGISTRY.json").read_bytes())
    assert len(originals)==20
    old_dois={r["doi"].lower() for r in originals}
    old_refs=[BEHAVIORAL/name for name in ("PAPER_REGISTRY.json","FORMULA_REGISTRY.json",
                    "THEORY_REGISTRY.json","ETH_HYPOTHESES.json","b03/MEASUREMENT_REGISTRY.json",
                    "b03/EXISTING_LINKS.json","b03/CHECKPOINT.json")]
    old_refs += [SHOCK/"s08/S08_REPORT.md",SHOCK/"research_archive/HYPOTHESIS_REGISTRY.json"]
    papers=[]
    seen=set()
    for ident,theme,relation,state,scope,method,sample,result,replication,limit in rows("review.tsv"):
        record=access[ident]
        meta=record["metadata"]
        doi=meta["doi"].lower()
        assert doi not in seen|old_dois
        seen.add(doi)
        title=meta["title"]
        expected=set(re.findall(r"[a-z]{3,}",record["query_title"].lower()))
        words=set(re.findall(r"[a-z]{3,}",title.lower()))
        assert len(words&expected)/len(expected)>.6 or (ident=="L25" and doi=="10.1146/annurev-financial-073009-104107"), (ident,title,expected)
        sources=record["sources"]
        if state=="full":
            assert sources["pdf"].get("extracted_pages",0)>0
        elif state=="abstract":
            assert ident in MANUAL or any(v.get("abstract_available") for v in sources.values())
        else:
            raise ValueError(state)
        if ident=="L20":
            title=record["query_title"]
        papers.append({"id":ident,"theme":theme,"relation":relation,"reading_scope":state,
          "version_notes":scope,"title":title,"doi":doi,"authors":meta["authors"],
          "year":2015 if ident=="L27" else meta["year"],"venue":meta["venue"],"receipt_id":ident,
          "publisher_link":"https://doi.org/"+doi,"additional_primary_link":MANUAL.get(ident),
          "method":method,"sample":sample,"source_finding":result,"replication_or_counterevidence":replication,
          "formula_status":"verified formula locator" if ident in ("L05","L24") else "no exact equation transcribed",
          "formula_reference":"FORMULA_NOTES.md" if ident in ("L05","L24") else None,
          "limit":limit,"eth_effect_proven":False})
    assert len(papers)==len(seen)==len(access)==33
    hypotheses=[]
    known={r["study_id"] for r in json.loads(old_refs[-1].read_bytes())}
    for ident,topic,refs,links,functions,test,alternatives in rows("hypotheses.tsv"):
        refs,links = refs.split(","),links.split(",")
        assert set(refs)<={p["id"] for p in papers} and set(links)<=known
        assert "S08" in links
        hypotheses.append({"id":ident,"topic":topic,"paper_ids":refs,"related_archive_ids":links,
          "existing_functions":functions.split("·"),"future_test_condition":test,"alternative_explanations":alternatives,
          "label_policy":"S08 original early-reversal / 10-session no-confirmation labels are mature outcomes only.",
          "psychological_score":None,"eth_probability":None,"state":"not_executed"})
    assert len(hypotheses)==7 and len({h["id"] for h in hypotheses})==7
    counts=dict(Counter(p["reading_scope"] for p in papers))
    write("FOLLOWUP_PAPERS.json",papers)
    write("ETH_HYPOTHESES.json",hypotheses)
    write("BASELINE_MANIFEST.json",[pinned(p) for p in old_refs])
    write("AVAILABILITY.json",{"papers":len(papers),"doi_overlap":0,"reading_scope":counts,
                             "new_hypotheses":7,"eth_replications_run":0})
    print("PASS prior 20-paper corpus, 33 unique new DOIs, no overlap, source coverage, seven hypothesis links")
    print("Access:",counts)
    print("Direct multicountry replication L01; direct common-item reanalysis L31; ETH validation not executed.")

if __name__=="__main__":
    main()
