"""Read-only research collector. Preserve the seed and fetch only missing completed minutes."""
import argparse
from datetime import datetime, timedelta, timezone
from fcntl import flock, LOCK_EX
import gzip
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
SHOCK=HERE.parents[1]

def load(path):
    spec=spec_from_file_location(path.parent.name,path)
    module=module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CAPTURE=load(SHOCK/"behavioral/b09_2_2/capture.py")
CHECK=load(SHOCK/"behavioral/b09_2_1/check.py")
LEDGER=load(SHOCK/"behavioral/b09_2/ledger.py")
TRAJECTORY=load(SHOCK/"s07_8_3/analyze.py")
SPOT=TRAJECTORY.spot
WIDTH=CAPTURE.MINUTES
SEED=SHOCK/"behavioral/b09_2_2/captures/20261204T0035Z"


def clock(minute):
    return datetime.fromtimestamp(minute*60,timezone.utc).isoformat()


def chunks(rows,start,end):
    """Maximal missing ranges on the active window."""
    gaps=[]
    for i in range(start,end):
        if i in rows:
            continue
        if gaps and gaps[-1][1]==i:
            gaps[-1]=(gaps[-1][0],i+1)
        else:
            gaps.append((i,i+1))
    return gaps


def decoded(raw,receipt,asof):
    data,_,_=CHECK.minute_series(raw,{"request":receipt|{"kst_session_start_utc":receipt["window_start"]},
        "n":receipt["expected_rows"],"sha256":receipt["sha256"]},asof,SPOT)
    return data


def merge(rows,new):
    for key,bar in new.items():
        if key in rows and rows[key]!=bar:
            raise ValueError(f"conflicting minute {clock(key)}")
    rows.update(new)


def request(start,end):
    start_actual=CAPTURE.now()
    if CHECK.OBSERVER.parse(clock(end))>start_actual:
        raise ValueError("incomplete candle requested")
    args={"symbol":"ETHUSDT","interval":"1m","limit":end-start,"startTime":start*60000,"endTime":end*60000-1}
    url=CAPTURE.ENDPOINT+"?"+CAPTURE.urlencode(args)
    receipt={"url":url,"requested_at":start_actual.isoformat(),"window_start":clock(start),
             "requested_cutoff":clock(end),"expected_rows":end-start,"requests_attempted":1}
    raw=None
    try:
        with CAPTURE.urlopen(CAPTURE.Request(url,headers={"Accept":"application/json"}),timeout=20) as response:
            if response.geturl()!=url:
                raise ValueError("unexpected final URL")
            raw=response.read()
            receipt.update(http_status=response.status,server_date=response.headers.get("Date"),
                           used_weight_1m=response.headers.get("X-MBX-USED-WEIGHT-1M"))
    except CAPTURE.HTTPError as error:
        receipt["http_status"]=error.code
        raw=error.read()
    except (CAPTURE.URLError,TimeoutError,ValueError) as error:
        receipt["error"]=str(error)
    receipt["observed_at"]=CAPTURE.now().isoformat()
    if raw is not None:
        receipt["sha256"]=sha256(raw).hexdigest()
    return raw,receipt


def repair(rows,start,end,fetch,accept):
    """Recover each missing range exactly once per invocation."""
    gaps=chunks(rows,start,end)
    for left,right in gaps:
        raw,receipt=fetch(left,right)
        validated=accept(raw,receipt,left,right)
        if validated is not None:
            merge(rows,validated)
    return gaps,chunks(rows,start,end)


def range_path(store,left,right):
    return store/"ranges"/clock(left)[:10]/f"{left}_{right}.json"


def object_path(store,value):
    value=LEDGER.sha(value)
    return store/"objects"/value[:2]/f"{value}.json.gz"


def active_indexes(store,start,end):
    day=datetime.fromisoformat(clock(start-WIDTH)).date()
    last=datetime.fromisoformat(clock(end-1)).date()
    while day<=last:
        yield from sorted((store/"ranges"/day.isoformat()).glob("*.json"))
        day+=timedelta(days=1)


def scan(seed,store,asof,start,end):
    info=json.loads((seed/"receipt.json").read_bytes())
    result={}
    selected=[]
    if SPOT.open_minute(info["requested_cutoff"])>start and SPOT.open_minute(info["window_start"])<end:
        merge(result,decoded((seed/"response.json").read_bytes(),info,asof))
        selected.append(info)
    for path in active_indexes(store,start,end):
        left,right=map(int,path.stem.split("_"))
        if right<=start or left>=end:
            continue
        receipt=json.loads(path.read_bytes())
        if CHECK.OBSERVER.parse(receipt["observed_at"])>asof:
            continue
        if (SPOT.open_minute(receipt["window_start"]),SPOT.open_minute(receipt["requested_cutoff"]))!=(left,right):
            raise ValueError("receipt range does not match index")
        compressed=object_path(store,receipt["sha256"]).read_bytes()
        if sha256(compressed).hexdigest()!=receipt["gzip_sha256"]:
            raise ValueError("compressed bytes mismatch")
        subset=decoded(gzip.decompress(compressed),receipt,asof)
        merge(result,subset)
        selected.append(receipt)
    return result,selected


def live_capture(store,rows,start,end):
    fresh=[]
    def accept(raw,receipt,left,right):
        try:
            if receipt.get("http_status")!=200 or raw is None:
                raise ValueError("official capture did not succeed")
            values=decoded(raw,receipt,CAPTURE.now())
            if sorted(values)!=list(range(left,right)):
                raise ValueError("response range unmatched")
        except (ValueError,AssertionError,KeyError,TypeError) as error:
            receipt=receipt|{"failure":str(error)}
            if raw is not None:
                LEDGER.immutable_write(store/"failures"/f"{receipt['sha256']}.body",raw)
            LEDGER.immutable_write(store/"failures"/f"{LEDGER.digest(LEDGER.canonical(receipt))}.json",LEDGER.canonical(receipt))
            return None
        compressed=gzip.compress(raw,mtime=0)
        receipt=receipt|{"raw_bytes":len(raw),"gzip_bytes":len(compressed),
                         "gzip_sha256":sha256(compressed).hexdigest()}
        LEDGER.immutable_write(object_path(store,receipt["sha256"]),compressed)
        LEDGER.immutable_write(range_path(store,left,right),LEDGER.canonical(receipt))
        fresh.append(receipt)
        return values
    attempted,missing=repair(rows,start,end,request,accept)
    return attempted,missing,fresh


def report(rows,end,receipts):
    frozen_path=SHOCK/"s07_8_1/results.json"
    source=frozen_path.read_bytes()
    frozen=json.loads(source)["horizons"]
    attribution=load(SHOCK/"behavioral/b09_1_2/calculate.py")
    data={}
    for width in (5,15,60,240):
        key=str(width)
        defense=CHECK.observed_defense(rows,end,SPOT,TRAJECTORY.prior,frozen,width)
        if defense["status"]=="original_pressure_or_volatility_filter":
            inputs=defense["inputs"]
            defense["ineligible_reasons"]=[name for name,blocked in (
                ("original_net_sell_minimum",inputs["A"] is None),
                ("original_sell_imbalance_minimum",inputs["imbalance"] is None or inputs["imbalance"]<SPOT.IMBALANCE_MIN),
                ("original_volatility_denominator",inputs["C"] is None)) if blocked]
        pair=range(end-2*width,end)
        flow=attribution.paired_minutes(rows,end,width) if all(i in rows for i in pair) else None
        data[key]={"price_defense":defense,"relative_flow":flow}
    consecutive=0
    for i in range(end-1,end-WIDTH-1,-1):
        if i not in rows:
            break
        consecutive+=1
    original_paths=TRAJECTORY.paths_at(rows,end) if consecutive>=81 else None
    value=TRAJECTORY.trajectory(original_paths,15,frozen["15"])["decline_run"] if original_paths else None
    return {"cutoff":clock(end),"consecutive_through_cutoff":consecutive,"frozen_results_sha256":sha256(source).hexdigest(),
        "source_receipts":receipts,"spot_windows":data,
        "P3":{"value":value,"operational_probability":None,"status":
             "input_missing" if consecutive<81 else "original_denominator_unavailable" if value is None else "observation_only"}}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--store",type=Path,required=True)
    parser.add_argument("--seed",type=Path,default=SEED)
    parser.add_argument("--cutoff",type=datetime.fromisoformat)
    parser.add_argument("--as-of",type=datetime.fromisoformat)
    parser.add_argument("--offline",action="store_true")
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    now=CAPTURE.now()
    before=args.as_of or now
    cutoff=args.cutoff or CAPTURE.boundary(before)
    if before.utcoffset() is None or cutoff.utcoffset() is None or cutoff!=CAPTURE.boundary(cutoff) or not cutoff<=before<=now:
        parser.error("require an already-completed five-minute UTC boundary and a valid as-of")
    if args.as_of and not args.offline:
        parser.error("use --as-of only with --offline")
    end,start=int(cutoff.timestamp())//60,int(cutoff.timestamp())//60-WIDTH
    args.store.mkdir(parents=True,exist_ok=True)
    with (args.store/".lock").open("a") as lock:
        flock(lock,LOCK_EX)
        rows,receipts=scan(args.seed,args.store,before,start,end)
        missing=chunks(rows,start,end)
        attempted,fresh=[],[]
        if not args.offline:
            attempted,missing,fresh=live_capture(args.store,rows,start,end)
        result=report(rows,end,receipts+fresh)
        result.update({"as_of":(before if args.offline else CAPTURE.now()).isoformat(),
            "requested_ranges":[[clock(a),clock(b)] for a,b in attempted],
            "api_requests":len(attempted),"new_receipts":fresh,
            "unresolved_ranges":[[clock(a),clock(b)] for a,b in missing]})
        args.output.write_text(json.dumps(result,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
        print(f"{result['cutoff']} | requests={len(attempted)} | consecutive={result['consecutive_through_cutoff']}")
        if missing:
            raise SystemExit(1)


if __name__=="__main__":
    main()
