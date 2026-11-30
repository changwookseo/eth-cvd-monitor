"""Append only verified Nov 24-29 UTC archives; preserve original bytes."""
import csv, io, json, hashlib, zipfile
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
from research.esi3.collect_daily import read_archive
from research.esi3.collect_oi import day
from research.esi3.collect_funding_recent import collect
from urllib.request import urlopen
OUT=Path("research/esi3/data")
START=date(2026,11,24)
END=date(2026,11,30)
dates=[START+timedelta(days=i) for i in range(6)]
audit={}
def add(name, rows, key, expected):
    p=OUT/name
    old=p.read_bytes()
    existing=list(csv.reader(io.StringIO(old.decode())))
    keys=[key(r) for r in existing[1:]]
    if len(keys)!=len(set(keys)): raise ValueError("existing duplicate")
    incoming={key(r):r for r in rows}
    if len(incoming)!=len(rows) or set(incoming)!=set(expected): raise ValueError("coverage")
    for k in set(keys)&set(incoming):
        if existing[keys.index(k)+1]!=list(map(str,incoming[k])): raise ValueError("existing overlap differs")
    buf=io.StringIO(newline="")
    csv.writer(buf,lineterminator="\n").writerows(incoming[k] for k in sorted(incoming) if k not in keys)
    new=old+(b"\n" if not old.endswith(b"\n") else b"")+buf.getvalue().encode()
    p.write_bytes(new)
    return {"rows_added":len(set(incoming)-set(keys)), "sha256":hashlib.sha256(new).hexdigest()}
def candles(futures):
    rows=[]; proofs=[]
    for d in dates:
        base="futures/um" if futures else "spot"
        u=f"https://data.binance.vision/data/{base}/daily/klines/ETHUSDT/1d/ETHUSDT-1d-{d}.zip"
        r,sha=read_archive(u,86400,d,d+timedelta(days=1))
        if len(r)!=1: raise ValueError("daily count")
        if futures:
            # Preserve original decimal precision from the archive.
            raw=urlopen(u,timeout=30).read()
            if hashlib.sha256(raw).hexdigest()!=sha: raise ValueError("archive changed")
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                a=[x for x in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode("utf-8-sig"))) if x[0].isdigit()]
            if len(a)!=1 or int(a[0][6])!=int(a[0][0])+86399999: raise ValueError("close time")
            o,h,l,c,v,b=map(Decimal,[a[0][i] for i in (1,2,3,4,5,9)])
            r=[[r[0][0],r[0][1],o,h,l,c,v,b,v-b,2*b-v,(2*b-v)/v if v else "",b/v if v else "",(v-b)/v if v else ""]]
        rows+=r; proofs.append({"url":u,"sha256":sha})
    return rows,proofs
def run():
    for name,fn in [
        ("binance_spot_daily.csv",lambda:candles(False)),
        ("binance_futures_daily.csv",lambda:candles(True)),
        ("binance_oi_daily.csv",lambda:oi()),
        ("binance_funding_recent_events.csv",lambda:funding())]:
        try:
            rows,proof=fn()
            isfund="funding" in name
            key=(lambda r:round(datetime.fromisoformat(r[0]).timestamp()/28800)) if isfund else (lambda r:r[0][:10])
            expected=list(range(int(datetime(2026,11,24,tzinfo=timezone.utc).timestamp()/28800),int(datetime(2026,11,30,tzinfo=timezone.utc).timestamp()/28800))) if isfund else list(map(str,dates))
            audit[name]={"status":"VERIFIED",**add(name,rows,key,expected),"provenance":proof}
        except Exception as e: audit[name]={"status":"FAILED","error":str(e)}
    (OUT/"backfill_20261124_29_audit.json").write_text(json.dumps(audit,indent=2))
    print(json.dumps(audit))
def oi():
    a=[day(d) for d in dates]
    if any("error" in x or x.get("samples")!=288 for x in a): raise ValueError(str(a))
    return [[x["date"],x["timestamp"],x["oi"],x["samples"]] for x in a],a
def funding():
    bounds=[int(datetime.combine(d,datetime.min.time(),timezone.utc).timestamp()*1000) for d in (START,END)]
    s,m=collect(*bounds,None)
    return list(csv.reader(io.StringIO(s)))[1:],m
if __name__=="__main__": run()
