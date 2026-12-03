"""Read public sources into a private, disposable path; save receipts without paper bytes."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import UTC, datetime
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from urllib.parse import quote, urlsplit, urlunsplit
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent

def collect(item, private):
    ident,doi,pdf,landing = item
    urls = {"crossref":"https://api.crossref.org/works/"+quote(doi,safe="/"),
            "doi":"https://doi.org/"+doi}
    if pdf:
        urls["pdf"] = pdf
    if landing:
        urls["author_or_institution"] = landing
    results = {}
    for kind,url in urls.items():
        record = {"url":url,"attempt_utc":datetime.now(UTC).isoformat()}
        results[kind] = record
        try:
            with urlopen(Request(url,headers={"User-Agent":"Mozilla/5.0 research-source-audit"}),timeout=12) as response:
                raw = response.read()
                record.update(status=response.status,resolved_url=urlunsplit(urlsplit(response.url)._replace(query="",fragment="")),content_type=response.headers.get("Content-Type"),
                              sha256=sha256(raw).hexdigest(),bytes=len(raw))
            if kind=="crossref":
                m = json.loads(raw)["message"]
                record["bibliography"] = {"title":m["title"][0],"doi":m["DOI"],"authors":[
                    " ".join(a[k] for k in ("given","family") if k in a) for a in m["author"]],
                    "year":m.get("published-print",m.get("published-online",m["issued"]))["date-parts"][0][0],
                    "venue":m.get("container-title",[]),"pages":m.get("page")}
            elif raw.startswith(b"%PDF"):
                path = private/f"{ident}-{kind}.pdf"
                path.write_bytes(raw)
                dest = path.with_suffix(".txt")
                subprocess.run(["pdftotext","-layout",str(path),str(dest)],check=True,timeout=15)
                pages = dest.read_text(errors="replace").split("\f")
                if pages and not pages[-1].strip():
                    pages.pop()
                record["pdf_text"] = {"pages":len(pages),"words":sum(len(p.split()) for p in pages),
                                      "readable_pages":sum(len(p.split())>=15 for p in pages)}
            else:
                (private/f"{ident}-{kind}.html").write_bytes(raw)
        except (OSError,ValueError,KeyError,subprocess.SubprocessError) as error:
            record.update(error=str(error),status=getattr(error,"code",record.get("status")))
    return ident,results

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("private",type=Path)
    parser.add_argument("receipts",type=Path)
    args=parser.parse_args()
    if args.private.resolve().is_relative_to(HERE.parents[2]):
        parser.error("temporary originals must be outside the repository")
    args.private.mkdir(mode=0o700,parents=True,exist_ok=True)
    items=list(csv.reader((HERE/"intake.tsv").open(),delimiter="|"))
    with ThreadPoolExecutor(max_workers=12) as pool:
        results=dict(pool.map(lambda item:collect(item,args.private),items))
    args.receipts.write_text(json.dumps(results,indent=2)+"\n")
    for ident,art in results.items():
        print(ident, {k:(v.get("status"),v.get("pdf_text",{}).get("pages")) for k,v in art.items()})

if __name__=="__main__":
    main()
