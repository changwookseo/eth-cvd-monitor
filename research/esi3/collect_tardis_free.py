import csv,gzip,io,json,hashlib,urllib.request,time
from decimal import Decimal
from pathlib import Path
from datetime import datetime,timezone,timedelta
from concurrent.futures import ThreadPoolExecutor
out=Path("research/esi3/data")
days=[f"{y}-{m:02d}-01" for y in range(2020,datetime.now(timezone.utc).year+1) for m in range(1,13) if (y,m)<=(datetime.now(timezone.utc).year,datetime.now(timezone.utc).month)]
def fetch(day):
 url="https://datasets.tardis.dev/v1/binance-futures/liquidations/"+day.replace("-","/")+"/ETHUSDT.csv.gz"
 r={"date":day,"url":url}
 for attempt in range(3):
  try:
   with urllib.request.urlopen(url,timeout=45) as f:raw=f.read()
   rows=list(csv.DictReader(io.StringIO(gzip.decompress(raw).decode())))
   sums={s:[Decimal(0),Decimal(0)] for s in ("buy","sell")}
   seen=set(); dup=0
   start=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp()*1000000)
   for x in rows:
    if x["exchange"]!="binance-futures" or x["symbol"]!="ETHUSDT" or x["side"] not in sums:raise ValueError("instrument/side")
    q,p=Decimal(x["amount"]),Decimal(x["price"])
    if not q.is_finite() or not p.is_finite() or min(q,p)<=0:raise ValueError("quantity/price")
    if not start<=int(x["local_timestamp"])<start+86400000000:raise ValueError("capture date")
    int(x["timestamp"])
    key=tuple(x.items())
    if key in seen:dup+=1
    seen.add(key)
    sums[x["side"]][0]+=q;sums[x["side"]][1]+=q*p
   return dict(r,status="VERIFIED_SAMPLE" if rows and not dup else "REVIEW",rows=len(rows),exact_duplicate_rows=dup,sha256=hashlib.sha256(raw).hexdigest(),long_eth=str(sums["sell"][0]),short_eth=str(sums["buy"][0]),long_notional_usdt=str(sums["sell"][1]),short_notional_usdt=str(sums["buy"][1]))
  except Exception as e:
   r["error"]=str(e);time.sleep(2**attempt)
 return dict(r,status="FAILED")
manifest_path=out/"tardis_free_liquidation_manifest.json"
previous=json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
retained={r["date"]:r for r in previous.get("sources",[]) if r.get("status")=="VERIFIED_SAMPLE" and r.get("sha256")}
fields=["date","rows","long_eth","short_eth","long_notional_usdt","short_notional_usdt","sha256"]
csv_path=out/"tardis_free_liquidation_daily.csv"
if retained and not csv_path.exists():raise ValueError("verified CSV missing")
if csv_path.exists():
 with csv_path.open(newline="") as f:
  existing=list(csv.DictReader(f))
 if len(existing)!=len(retained) or len({r["date"] for r in existing})!=len(existing):raise ValueError("manifest/CSV mismatch")
 for r in existing:
  if any(str(retained[r["date"]][k])!=r[k] for k in fields):raise ValueError("existing verified data mismatch")
with urllib.request.urlopen("https://api.tardis.dev/v1/exchanges/binance-futures",timeout=45) as response:
 metadata=json.load(response)
exported=datetime.fromisoformat(metadata["datasets"]["exportedUntil"].replace("Z","+00:00"))
pending=[d for d in days if d not in retained and datetime.fromisoformat(d).replace(tzinfo=timezone.utc)+timedelta(days=1)<=exported]
deferred=[dict(date=d,status="PENDING_EXPORT") for d in days if d not in retained and d not in pending]
with ThreadPoolExecutor(max_workers=3) as pool:
 fresh=list(pool.map(fetch,pending))
results=sorted([*retained.values(),*fresh,*deferred],key=lambda r:r["date"])
ok=[r for r in results if r["status"]=="VERIFIED_SAMPLE"]
manifest={"exported_until":exported.isoformat(),"checked_utc":datetime.now(timezone.utc).isoformat(),"status":"FREE_SAMPLE_VERIFIED" if len(ok)==len(days) else "PARTIAL","target_days":len(days),"verified_days":len(ok),"research_days":2519,"uncovered_days":None,"coverage_note":"Monthly first-day samples only; Binance published forceOrder snapshots, not all liquidation events. Grouped by UTC capture date. Exact duplicate rows flagged, not silently removed. Notional is reported amount times reported price, not verified executed value. Raw files not redistributed.","sources":results}
new_ok=[r for r in ok if r["date"] not in retained]
if new_ok:
 with csv_path.open("a",newline="") as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
  if f.tell()==0:w.writeheader()
  w.writerows(new_ok)
# Preserve existing CSV bytes; manifest is an index, not raw data.
if new_ok or not manifest_path.exists() or previous.get("sources")!=results:
 manifest_path.write_text(json.dumps(manifest,indent=2))
