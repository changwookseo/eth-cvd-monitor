"""One manual official Binance Spot Kline request for a closed 480-minute window."""
import argparse
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

HERE=Path(__file__).resolve().parent
SHOCK=HERE.parents[1]
ENDPOINT="https://data-api.binance.vision/api/v3/klines"
MINUTES=480


def load(path):
    spec=importlib.util.spec_from_file_location(path.parent.name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def now():
    return datetime.now(timezone.utc)


def boundary(current):
    return current.replace(minute=current.minute-current.minute%5,second=0,microsecond=0)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cutoff",type=datetime.fromisoformat)
    p.add_argument("--output-dir",required=True,type=Path)
    a=p.parse_args()
    start_request=now()
    stop=a.cutoff or boundary(start_request)
    if (stop.utcoffset() is None or stop!=boundary(stop) or stop>start_request):
        p.error("cutoff must be a completed five-minute boundary with an offset")
    stop=stop.astimezone(timezone.utc)
    start=stop-timedelta(minutes=MINUTES)
    params={"symbol":"ETHUSDT","interval":"1m","limit":MINUTES,
            "startTime":int(start.timestamp())*1000,"endTime":int(stop.timestamp())*1000-1}
    url=ENDPOINT+"?"+urlencode(params)
    ledger=load(SHOCK/"behavioral/b09_2/ledger.py")
    capture_dir=a.output_dir/stop.strftime("%Y%m%dT%H%MZ")
    a.output_dir.mkdir(parents=True,exist_ok=True)
    try:
        capture_dir.mkdir()
    except FileExistsError:
        p.error("capture boundary already exists; reuse saved response")
    raw=None
    info={"url":url,"requested_at":start_request.isoformat(),"window_start":start.isoformat(),
          "requested_cutoff":stop.isoformat(),"expected_rows":MINUTES,"requests_attempted":1}
    try:
        with urlopen(Request(url,headers={"Accept":"application/json"}),timeout=20) as response:
            if response.geturl()!=url:
                raise ValueError("unexpected final URL")
            raw=response.read()
            info.update(http_status=response.status,server_date=response.headers.get("Date"),
                        used_weight_1m=response.headers.get("X-MBX-USED-WEIGHT-1M"))
    except HTTPError as error:
        raw=error.read()
        info.update(http_status=error.code,error=str(error.reason))
    except (URLError,TimeoutError,ValueError) as error:
        info["error"]=str(error)
    info["observed_at"]=now().isoformat()
    if raw is not None:
        ledger.immutable_write(capture_dir/"response.json",raw)
        info["sha256"]=sha256(raw).hexdigest()
    ledger.immutable_write(capture_dir/"receipt.json",ledger.canonical(info))
    print(capture_dir)
    if info.get("http_status")!=200:
        raise SystemExit(1)


if __name__=="__main__":
    main()
