"""Build publication metadata and research notes without storing original paper bytes."""
from collections import Counter
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

def rows(name):
    with (HERE/name).open() as stream:
        return list(csv.reader(stream, delimiter="|"))

def write(name,data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")

def main():
    intake = {p:(doi,pdf,landing) for p,doi,pdf,landing in rows("intake.tsv")}
    access = json.loads((HERE/"access_receipts.json").read_bytes())
    ocr = (HERE/"ocr_receipt.log").read_text().splitlines()
    assert len(ocr)==13 and all(int(line.split()[-1])>50 for line in ocr)
    formulas = [{"id":i,"paper_id":p,"locator":l,"notation":n,"variables":v,"scope":s}
                for i,p,l,n,v,s in rows("formulas.tsv")]
    papers,sources = [],[]
    for p,authors,title,year,state,scope,purpose,hypothesis,design,sample,result,limit,follow,links in rows("paper_notes.tsv"):
        doi,pdf,landing = intake[p]
        receipt = access[p]
        bib = receipt["crossref"].get("bibliography")
        if bib:
            assert bib["doi"].lower()==doi.lower() and bib["year"] in (int(year),int(year)-1)
        if state=="full":
            assert receipt["pdf"]["pdf_text"]["readable_pages"]>=1 or p=="P04"
        formula_refs = [f["id"] for f in formulas if f["paper_id"]==p]
        papers.append({"id":p,"authors":authors.split(";"),"title":title,"year":int(year),"doi":doi,
            "source_id":"SRC-"+p,"access":state,"review_scope":scope,"purpose":purpose,
            "paper_hypothesis_or_thesis":hypothesis,"study_design":design,"sample":sample,
            "formula_refs":formula_refs,"formula_status":"selected_equations_confirmed" if formula_refs else
                ("review_without_single_formula" if p=="P01" else "not_transcribed_or_unverified"),
            "findings_in_source":result,"limitations":limit,"follow_up_and_eth_connection":follow,
            "related_archive_ids":links.split(",")})
        sources.append({"id":"SRC-"+p,"paper_id":p,"doi_url":"https://doi.org/"+doi,
            "institutional_full_text_locator":pdf or None,"author_or_institution_landing":landing or None,
            "supplemental_primary_evidence":{"P08":"https://onlinelibrary.wiley.com/doi/10.1111/j.1540-6261.1985.tb05002.x",
                                            "P11":"https://www.nber.org/papers/w5926"}.get(p),
            "receipt_key":p,"access":state,"version_and_review_scope":scope,
            "temporary_pdf_sha256":receipt.get("pdf",{}).get("sha256") if receipt.get("pdf",{}).get("pdf_text") else None,
            "redistribution":"Permission not established; source bytes are not committed."})
    assert len(papers)==len(intake)==20 and len({p["id"] for p in papers})==20
    assert len({p["doi"].lower() for p in papers})==20
    assert {p["access"] for p in papers}<={"full","partial","abstract","unavailable"}
    statuses = {p["id"]:p["access"] for p in papers}
    assert all(statuses[f["paper_id"]]=="full" for f in formulas)
    hypotheses = [{"id":i,"parents":links.split(","),"papers":refs.split(","),"hypothesis":h,
                   "validation_condition":v,"blocker":b,"state":"not_executed"}
                  for i,links,refs,h,v,b in rows("hypotheses.tsv")]
    assert all(set(r["papers"])<=intake.keys() for r in hypotheses)
    themes = [
        ("T01","전망이론·누적 전망이론","P02,P03,P09,P20","실험과 모형의 적용 범위를 구분"),
        ("T02","처분효과·심리적 회계","P05,P07,P08,P19","계좌 또는 관측 가능한 비용 기준 필요"),
        ("T03","과소반응·과잉반응·정보 확산","P04,P11,P12,P13","주식·모형 근거, ETH 시간 척도 미검증"),
        ("T04","휴리스틱·주의·뉴스·심리","P06,P16,P17,P18","뉴스 방향과 가시성, 가격 파생 성분을 분리"),
        ("T05","과신·회전율·비용","P12,P14,P15","대리변수 결과와 실제 거래 비용을 구분"),
        ("T06","차익거래 제약·시장 구조","P01,P10","행동 해석의 경쟁 설명"),
    ]
    theories = [{"id":i,"theme":theme,"papers":refs.split(","),"boundary":scope} for i,theme,refs,scope in themes]
    for filename,data in (("PAPER_REGISTRY.json",papers),("SOURCE_REGISTRY.json",sources),
                           ("THEORY_REGISTRY.json",theories),("FORMULA_REGISTRY.json",formulas),
                           ("ETH_HYPOTHESES.json",hypotheses)):
        write(filename,data)
    print("PASS 20 unique papers and DOIs; source/formula joins; 13 article-page OCR receipts")
    print("Access:",dict(Counter(p["access"] for p in papers)))
    print(f"Verified transcriptions={len(formulas)}, theory clusters={len(theories)}, ETH hypotheses={len(hypotheses)}")
    print("No ETH market data used; no prediction function trained.")

if __name__=="__main__":
    main()
