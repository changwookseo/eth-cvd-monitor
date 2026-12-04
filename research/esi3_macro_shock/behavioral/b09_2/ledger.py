"""Append and check content-addressed research publication and outcome receipts."""
import argparse
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile


def canonical(data):
    return (json.dumps(data,sort_keys=True,separators=(",",":"),allow_nan=False,ensure_ascii=False)+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def time(value):
    result=datetime.fromisoformat(value)
    if result.utcoffset() is None:
        raise ValueError("timestamp must contain offset")
    return result


def sha(value, size=64):
    if not isinstance(value,str) or re.fullmatch(rf"[0-9a-f]{{{size}}}",value) is None:
        raise ValueError("invalid hash")
    return value


def immutable_write(path, raw):
    path.parent.mkdir(parents=True,exist_ok=True)
    with NamedTemporaryFile(dir=path.parent) as temp:
        temp.write(raw)
        temp.flush()
        os.fsync(temp.fileno())
        os.chmod(temp.name,0o444)
        try:
            os.link(temp.name,path)
        except FileExistsError:
            if path.read_bytes()!=raw:
                raise ValueError(f"immutable record already has different bytes: {path.name}")
        directory_fd=os.open(path.parent,os.O_RDONLY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)


def read_object(root,value):
    obj=(root/"objects"/sha(value)).read_bytes()
    if digest(obj)!=value:
        raise ValueError("object hash mismatch")
    return obj


def receipt_path(root,kind,key):
    if kind not in ("prediction","outcome"):
        raise ValueError("unsupported receipt kind")
    return root/"receipts"/kind/f"{sha(key)}.json"


def identity(record):
    return digest(canonical([record["prediction_receipt_id"],record["target_id"]] if record["kind"]=="outcome" else
                            [record["model_id"],record["prediction_id"]]))


def validate(root,record):
    kind=record["kind"]
    key=identity(record)
    receipt_path(root,kind,key)
    if not record["prediction_id"] or not record["source"]:
        raise ValueError("missing identity/source")
    sha(record["source_commit"],40)
    seen=time(record["first_observed_at"])
    collected=time(record["recorded_at"])
    if seen>collected:
        raise ValueError("recorded before observation")
    if kind=="prediction":
        if not record["model_id"] or record["provenance"]!="canonical_as_published":
            raise ValueError("expected a genuine canonical publication")
        cutoff,generated,published=(time(record[k]) for k in ("cutoff","generated_at","published_at"))
        if not cutoff<=generated<=published<=seen:
            raise ValueError("prediction clock out of order")
        for field in ("input_sha256","output_sha256","publication_evidence_sha256"):
            read_object(root,record[field])
        targets=record["targets"]
        if not targets or any(not entry["definition_id"] or time(entry["maturity_at"])<=published for entry in targets.values()):
            raise ValueError("missing original target or future maturity")
    else:
        parent=sha(record["prediction_receipt_id"])
        parent_raw=receipt_path(root,"prediction",parent).read_bytes()
        if digest(parent_raw)!=record["prediction_receipt_sha256"]:
            raise ValueError("parent receipt changed")
        prediction=json.loads(parent_raw)
        if identity(prediction)!=parent or prediction["prediction_id"]!=record["prediction_id"]:
            raise ValueError("outcome prediction mismatch")
        target=prediction["targets"][record["target_id"]]
        if record["definition_id"]!=target["definition_id"] or record["maturity_at"]!=target["maturity_at"]:
            raise ValueError("outcome definition or maturity mismatch")
        if not time(record["maturity_at"])<=time(record["outcome_available_at"])<=seen:
            raise ValueError("immature or future outcome")
        read_object(root,record["outcome_sha256"])
    return key


def append(root,record):
    key=validate(root,record)
    immutable_write(receipt_path(root,record["kind"],key),canonical(record))
    return key


def verify(root):
    result={}
    for path in sorted((root/"receipts").glob("*/*.json")):
        raw=path.read_bytes()
        record=json.loads(raw)
        key=validate(root,record)
        if path!=receipt_path(root,record["kind"],key) or raw!=canonical(record):
            raise ValueError("receipt identity or byte encoding mismatch")
        result[str(path.relative_to(root))]=digest(raw)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger",type=Path)
    actions=parser.add_subparsers(dest="action",required=True)
    obj=actions.add_parser("put-object")
    obj.add_argument("file",type=Path)
    receipt=actions.add_parser("append")
    receipt.add_argument("file",type=Path)
    check=actions.add_parser("verify")
    check.add_argument("--prior-inventory",type=Path)
    args=parser.parse_args()
    if args.action=="put-object":
        raw=args.file.read_bytes()
        key=digest(raw)
        immutable_write(args.ledger/"objects"/key,raw)
        print(key)
    elif args.action=="append":
        print(append(args.ledger,json.loads(args.file.read_bytes())))
    else:
        current=verify(args.ledger)
        if args.prior_inventory:
            prior=json.loads(args.prior_inventory.read_bytes())
            if any(current.get(path)!=value for path,value in prior.items()):
                raise ValueError("committed receipt removed or changed")
        print(canonical(current).decode(),end="")


if __name__=="__main__":
    main()
