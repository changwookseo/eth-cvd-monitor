"""Read-only B09-2 observation over existing Git collector snapshots."""
import argparse
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from io import BytesIO
import json
from math import fsum, isclose
from pathlib import Path
import re
import subprocess

HERE=Path(__file__).resolve().parent
SHOCK=HERE.parents[1]
ROOT=HERE.parents[3]
BASE="2fa581c4f1b0959b45f3002a4c1ff8355f94d34c"
SNAPSHOT="38eda57218075f6892dce7ad968b5474ec2e59e8"
DATA="research/esi3/data"
STEP=timedelta(minutes=5)
RESET=datetime.fromisoformat("2026-12-03T00:00:00+00:00")


def parse(value):
    time=datetime.fromisoformat(value)
    if time.utcoffset() is None:
        raise ValueError("required UTC offset")
    return time


def git(*args, data=None):
    return subprocess.check_output(["git",*args],cwd=ROOT,input=data)


def load_module(path):
    spec=spec_from_file_location(path.parent.name,path)
    module=module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def epoch(ms):
    return datetime.fromtimestamp(int(ms)/1000,timezone.utc)


def collector_history(commit,path,since):
    lines=git("log","--raw","--no-abbrev","--format=%H",f"--since={since.isoformat()}",commit,"--",path).decode().splitlines()
    locators={}
    for line in lines:
        if re.fullmatch(r"[0-9a-f]{40}",line):
            version=line
        elif line.startswith(":"):
            locator=line.split()[3]
            if locator!="0"*40:
                locators.setdefault(locator,version)
    stream=BytesIO(git("cat-file","--batch",data="".join(f"{oid}\n" for oid in locators).encode()))
    for oid,version in locators.items():
        header=stream.readline().split()
        assert len(header)==3 and header[0].decode()==oid and header[1]==b"blob"
        raw=stream.read(int(header[2]))
        assert stream.read(1)==b"\n"
        yield json.loads(raw),{"commit":version,"blob":oid,"sha256":sha256(raw).hexdigest(),"path":path}


def market_history(commit,market,since):
    path=f"{DATA}/"+("spot_live_latest.json" if market=="spot" else "binance_live_latest.json")
    output={}
    for raw,ref in collector_history(commit,path,since):
        if market=="spot":
            item=raw.get("binance") or {}
            if item.get("status")!="VERIFIED_COMPLETED_5M" or item.get("symbol")!="ETHUSDT":
                continue
            observed=parse(raw["checked_utc"])
        else:
            item=raw.get("futures_cvd_5m") or {}
            if raw.get("exchange")!="Binance USD-M" or raw.get("symbol")!="ETHUSDT" or "end_exclusive_epoch_ms" not in item:
                continue
            observed=epoch(raw["collected_epoch_ms"])
        end=epoch(item["end_exclusive_epoch_ms"])
        start=epoch(item["open_epoch_ms"])
        if end-start!=STEP or observed<end or end.minute%5 or end.second or end.microsecond:
            continue
        buy,sell=float(item["taker_buy_eth"]),float(item["taker_sell_eth"])
        assert min(buy,sell)>=0 and isclose(buy-sell,float(item["net_eth"]),abs_tol=1e-6)
        output.setdefault(end,[]).append({"buy_eth":buy,"sell_eth":sell,"observed_at":observed.isoformat(),
            "start":start.isoformat(),"end":end.isoformat(),"source":ref})
    return output


def window(history,end,bars,asof):
    chosen,missing,conflicts=[],[],[]
    for i in reversed(range(bars)):
        close=end-i*STEP
        visible=[row for row in history.get(close,[]) if parse(row["observed_at"])<=asof]
        if len({(r["buy_eth"],r["sell_eth"]) for r in visible})>1:
            conflicts.append(close.isoformat())
        elif visible:
            chosen.append(min(visible,key=lambda r:r["observed_at"]))
        else:
            missing.append(close.isoformat())
    return chosen,{"missing_ends":missing,"conflicting_ends":conflicts}


def totals(rows):
    return {key:fsum(r[key] for r in rows) for key in ("buy_eth","sell_eth")}


def intraday(history,cutoff,asof,relative,attribution):
    result={}
    for h in (5,15,60,240):
        minutes=h//5
        recent,now=window(history,cutoff,minutes,asof)
        prior,previous=window(history,cutoff-h*timedelta(minutes=1),minutes,asof)
        current=totals(recent) if len(recent)==minutes else None
        base=totals(prior) if len(prior)==minutes else None
        result[str(h)]={"current":current,"reference":base,"current_gaps":now,"reference_gaps":previous,
            "current_sources":recent,"reference_sources":prior,
            "I_pct":relative.intensity(current["buy_eth"],current["sell_eth"]) if current else None,
            "relative_and_contributions":attribution.combine(base,current) if current and base else None,
            "price_defense":{"value":None,"reason":"collector snapshots lack original spot 1m OHLC or this market has no frozen defense model"},
            "easing_persistence":{"value":None,"reason":"original standardized one-minute shock sequence unavailable"}}
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-commit",required=True)
    parser.add_argument("--as-of",required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}",args.source_commit):
        parser.error("use a full original source commit SHA")
    decision=parse(args.as_of)
    if decision<RESET:
        parser.error("this version includes the pinned December 3 retrospective")
    if git("merge-base","--is-ancestor",SNAPSHOT,args.source_commit) != b"":
        raise ValueError("source lineage not verified")
    manifest={}
    def read(path,commit=BASE,local=True):
        name=path.relative_to(ROOT).as_posix() if isinstance(path,Path) else path
        raw=git("show",f"{commit}:{name}")
        manifest[name]={"commit":commit,"sha256":sha256(raw).hexdigest()}
        if local:
            assert (ROOT/name).read_bytes()==raw
        return raw

    behavior=SHOCK/"behavioral"
    for n in range(1,6):
        read(behavior/f"b09_1_{n}"/"REPORT.md")
        read(behavior/f"b09_1_{n}"/"CHECKPOINT.json")
    read(behavior/"b06/B07_PROTOCOL.md")
    read(SHOCK/"research_archive/MASTER_RESEARCH_INDEX.md")
    read(behavior/"b09_1_1/calculate.py")
    read(behavior/"b09_1_2/calculate.py")
    relative=load_module(behavior/"b09_1_1/calculate.py")
    attribution=load_module(behavior/"b09_1_2/calculate.py")
    audit=json.loads(read(f"{DATA}/completed_daily_audit.json",args.source_commit,False))
    observed=parse(audit["checked_utc"])
    daily={}
    for market in ("spot","futures"):
        name=f"binance_{market}_daily.csv"
        raw=read(f"{DATA}/{name}",args.source_commit,False)
        if audit["status"]!="VERIFIED" or observed>decision or sha256(raw).hexdigest()!=audit["files"][name]["sha256"]:
            daily[market]={"status":"verified_snapshot_unavailable_at_asof"}
            continue
        bars=relative.daily(raw)
        end=max(bars)
        assert end<=observed and (end-relative.DAY).date().isoformat()==audit["latest_closed_day_utc"]
        detail=[]
        for n in relative.EVAL:
            for m in relative.REF:
                row=relative.compare(bars,end,n,m)
                condition=None
                if row["status"]=="complete":
                    ref,now=row["reference"],row["recent"]
                    condition=attribution.decompose(ref["mean_buy_eth"],ref["mean_sell_eth"],
                                                    now["mean_buy_eth"],now["mean_sell_eth"])
                detail.append(row|{"contributions_eth_per_day":condition})
        daily[market]={"cutoff":end.isoformat(),"audit_observed_at":observed.isoformat(),
                       "age_hours_from_close":(decision-end).total_seconds()/3600,"windows":detail,
                       "price_defense":None,"easing_persistence":None}
    cases={}
    snapshots={"latest":decision,"pre_reset":RESET-timedelta(microseconds=1),
               "post_shock_kst_1900":RESET+timedelta(hours=10)}
    # Collect only existing Git snapshots, retaining historical versions needed for the fixed case.
    recent_since=decision-timedelta(hours=10)
    historic_until=RESET+timedelta(hours=10)
    historic={m:market_history(SNAPSHOT,m,RESET-timedelta(hours=9)) for m in ("spot","futures")}
    recent={m:market_history(args.source_commit,m,recent_since) for m in ("spot","futures")}
    for name,t in snapshots.items():
        if t>decision:
            continue
        limit=t.replace(second=0,microsecond=0)-timedelta(minutes=t.minute%5)
        histories=recent if name=="latest" else historic
        if name!="latest":
            assert t<=historic_until
        # Keep the scheduled boundary as well as the most recent jointly observed completed boundary.
        shared=[end for end in set(histories["spot"]) & set(histories["futures"]) if end<=limit
                and all(any(parse(r["observed_at"])<=t for r in histories[m][end]) for m in histories)]
        end=max(shared) if shared else limit
        cases[name]={"asof":t.isoformat(),"scheduled_cutoff":limit.isoformat(),"common_completed_cutoff":end.isoformat(),
            "lag_minutes_from_cutoff":(t-end).total_seconds()/60,
            "markets":{m:intraday(histories[m],end,t,relative,attribution) for m in histories}}
    case=json.loads(read(behavior/"b09_1_2/DEC03_OBSERVATION.json"))
    price=json.loads(read(behavior/"b09_1/OBSERVATION_DEC03.json"))
    outcomes=json.loads(read(behavior/"b09_1_4/DEC03_OBSERVATION.json"))
    b915=json.loads(read(behavior/"b09_1_5/RESULTS.json"))
    output={"stage":"B09-2","mode":"read_only_observation","source_commit":args.source_commit,
        "asof":decision.isoformat(),"daily":daily,"collector_landmarks":cases,
        "dec03":{"scope":"posthoc_observation_only","through_and_after_trough":case["windows"],
                 "observed_price_defense_15m":price["F_at_captured_minute_cutoff"],
                 "price_defense_cutoff":price["F_cutoff"],"price_defense_observed_at":price["F_first_observed_at"],
                 "saved_outcomes":outcomes["original_outcomes"],
                 "daily_at_dec03_reset_reconstructed":json.loads(read(behavior/"b09_1_1/DEC03_OBSERVATION.json"))["reset_daily_reconstruction"]},
        "b09_1_closure":{"P3":"15-minute independent validation candidate only","B07":"NOT_PROVEN",
            "confirmed_original_pairs":b915["independent_pairs"],"operational_prediction_fields_modified":False},
        "source_manifest":manifest,"extra_exchange_api_requests":0}
    args.output.write_text(json.dumps(output,ensure_ascii=False,allow_nan=False,indent=2)+"\n")


if __name__=="__main__":
    main()
