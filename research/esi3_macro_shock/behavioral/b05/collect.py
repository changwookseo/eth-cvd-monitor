"""Inspect scholarly sources. Keep source bytes outside Git and emit metadata only."""
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
import argparse
import csv
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
import subprocess
from urllib.error import HTTPError
from urllib.parse import quote, urlencode, urlsplit, urlunsplit
from urllib.request import Request, urlopen

HERE=Path(__file__).resolve().parent

def strip(text):
    return " ".join(unescape(re.sub("<[^>]+>"," ",text or "")).split())

def get(url):
    started = datetime.now(UTC).isoformat()
    item = {"url":url,"checked_utc":started}
    try:
        with urlopen(Request(url,headers={"User-Agent":"Mozilla/5.0 scholarly source check"}),timeout=13) as r:
            raw=r.read()
            item.update(http=r.status,url_resolved=urlunsplit(urlsplit(r.url)._replace(query="",fragment="")),
                        bytes=len(raw),sha256=sha256(raw).hexdigest())
        return item,raw
    except (OSError,ValueError) as error:
        item.update(http=error.code if isinstance(error,HTTPError) else None,error=type(error).__name__)
        return item,None

def collect(row,tmp):
    ident,title,author,doi,pdf=row
    evidence = {}
    url = ("https://api.crossref.org/works/"+quote(doi,safe="/") if doi else
           "https://api.crossref.org/works?"+urlencode({"query.bibliographic":title+" "+author,"rows":4}))
    evidence["crossref"],raw = get(url)
    metadata = None
    if raw:
        document=json.loads(raw)["message"]
        if "items" in document:
            candidates=document["items"]
            target = set(re.findall(r"[a-z0-9]+", title.lower()))
            def score(r):
                words = set(re.findall(r"[a-z0-9]+", " ".join(r.get("title",[])).lower()))
                return len(words & target)/max(1,len(words | target))
            match=max(candidates,key=score,default=None)
            if match and score(match)<.6:
                match=None
            document=match or {}
        if document.get("DOI"):
            metadata={"doi":document["DOI"],"title":document["title"][0],
               "authors":[" ".join(a.get(k,"") for k in ("given","family")).strip() for a in document.get("author",[])],
               "year":(document.get("published-print") or document.get("published-online") or document["issued"])["date-parts"][0][0],
               "venue":document.get("container-title",[])}
            doi=metadata["doi"]
            abstract=strip(document.get("abstract"))
            evidence["crossref"]["abstract_available"]=bool(abstract)
            if abstract:
                (tmp/f"{ident}-crossref.txt").write_text(abstract)
    if doi:
        evidence["openalex"],payload=get("https://api.openalex.org/works/https://doi.org/"+quote(doi,safe="/"))
        if payload:
            work=json.loads(payload)
            positions=work.get("abstract_inverted_index") or {}
            if positions:
                abstract=" ".join(w for _,w in sorted((i,w) for w,ids in positions.items() for i in ids))
                (tmp/f"{ident}-abstract.txt").write_text(abstract)
            evidence["openalex"]["abstract_available"]=bool(positions)
            if not metadata:
                metadata={"doi":doi,"title":work.get("title"),"authors":[a["author"]["display_name"] for a in work.get("authorships",[])],
                          "year":work.get("publication_year"),"venue":[(work.get("primary_location",{}).get("source") or {}).get("display_name")]}
    if pdf:
        evidence["pdf"],body=get(pdf)
        if body and body.startswith(b"%PDF"):
            target=tmp/f"{ident}.pdf"
            target.write_bytes(body)
            text=target.with_suffix(".txt")
            try:
                subprocess.run(["pdftotext","-layout",str(target),str(text)],check=True,timeout=20)
                pages=[p for p in text.read_text(errors="replace").split("\f") if p.strip()]
                evidence["pdf"].update(extracted_pages=len(pages),text_words=sum(len(p.split()) for p in pages))
            except (OSError,subprocess.SubprocessError):
                evidence["pdf"]["extract_failed"]=True
    return ident,{"query_title":title,"query_author":author,"doi":doi or None,"metadata":metadata,"sources":evidence}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private",type=Path)
    parser.add_argument("--ids", nargs="+")
    args=parser.parse_args()
    tmp=args.private.resolve()
    if tmp.is_relative_to(HERE.parents[3]):
        parser.error("use a private directory outside the repository")
    tmp.mkdir(mode=0o700,parents=True,exist_ok=True)
    with (HERE/"targets.tsv").open() as stream:
        tests=list(csv.reader(stream,delimiter="|"))
    previous = HERE/"ACCESS_RECEIPTS.json"
    records = json.loads(previous.read_text()) if args.ids and previous.exists() else {}
    if args.ids:
        tests = [row for row in tests if row[0] in args.ids]
    with ThreadPoolExecutor(max_workers=8) as pool:
        records.update(pool.map(lambda row:collect(row,tmp),tests))
    (HERE/"ACCESS_RECEIPTS.json").write_text(json.dumps(records,ensure_ascii=False,indent=2)+"\n")
    for ident,record in records.items():
        print(ident,record["metadata"],{k:(v.get("http"),v.get("abstract_available"),v.get("extracted_pages"))
                                       for k,v in record["sources"].items()})

if __name__=="__main__":
    main()
