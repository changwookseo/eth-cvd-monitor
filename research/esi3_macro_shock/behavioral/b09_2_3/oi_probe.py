"""Read only the official OI archive and checksum for a named UTC day."""
import argparse
from datetime import date, datetime, timezone
from hashlib import sha256
from pathlib import Path
from types import ModuleType
from urllib.error import HTTPError, URLError
from urllib.request import urlopen
import json
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
ETH="54a3425e96ed38fc9449e8bc35bf0b8214843581"
PATH="research/esi3/collect_oi.py"


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--day",type=date.fromisoformat,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    args=p.parse_args()
    args.output_dir.mkdir(exist_ok=False,parents=True)
    source=subprocess.check_output(["git","show",f"{ETH}:{PATH}"],cwd=ROOT)
    original=ModuleType("original_oi")
    exec(compile(source,PATH,"exec"),original.__dict__)
    url=f"{original.BASE}ETHUSDT-metrics-{args.day}.zip"
    payloads,requests={},[]
    for suffix,filename in (("","archive.response"),(".CHECKSUM","checksum.response")):
        target=url+suffix
        row={"url":target}
        raw=None
        try:
            with urlopen(target,timeout=20) as response:
                raw=response.read()
                row["http_status"]=response.status
                row["server_date"]=response.headers.get("Date")
        except HTTPError as error:
            raw=error.read()
            row["http_status"]=error.code
        except (URLError,TimeoutError) as error:
            row["transport_error"]=str(error)
        row["observed_at"]=datetime.now(timezone.utc).isoformat()
        if raw is not None:
            (args.output_dir/filename).write_bytes(raw)
            row["sha256"]=sha256(raw).hexdigest()
            row["file"]=filename
        if row.get("http_status")==200:
            payloads[target]=raw
        requests.append(row)
    validated=None
    if len(payloads)==2:
        original.get=lambda u:payloads[u]
        validated=original.day(args.day)
    eligible=bool(validated and validated.get("samples")==288 and validated["timestamp"].endswith("23:55:00+00:00"))
    (args.output_dir/"RECEIPT.json").write_text(json.dumps({"utc_day":str(args.day),"requests":requests,
        "original_validator":{"commit":ETH,"path":PATH,"sha256":sha256(source).hexdigest()},
        "original_validation_result":validated,"eligible_for_existing_daily_path":eligible},indent=2)+"\n")


if __name__=="__main__":
    main()
