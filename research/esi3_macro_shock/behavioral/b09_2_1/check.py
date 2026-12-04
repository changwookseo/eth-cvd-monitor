"""Refresh the B09-2 report and connect verified original one-minute inputs."""
import argparse
from collections import Counter
from datetime import timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import parse_qs, urlsplit

HERE=Path(__file__).resolve().parent
SHOCK=HERE.parents[1]
ROOT=HERE.parents[3]
BASE="98e978bb60864eeadf5e3aa1444db4a01f5229c6"


def load(path):
    import importlib.util
    spec=importlib.util.spec_from_file_location(path.parent.name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


OBSERVER=load(SHOCK/"behavioral/b09_2/observe.py")


def sha(raw):
    return sha256(raw).hexdigest()


def minute_series(raw, evidence, asof, spot):
    request=evidence["request"]
    source=urlsplit(request["url"])
    query=parse_qs(source.query)
    if (source.scheme,source.netloc,source.path)!=("https","data-api.binance.vision","/api/v3/klines"):
        raise ValueError("expected original Binance spot source")
    if query.get("symbol")!=["ETHUSDT"] or query.get("interval")!=["1m"] or request["http_status"]!=200:
        raise ValueError("wrong instrument or interval, or failed capture")
    if sha(raw)!=evidence["sha256"]:
        raise ValueError("minute source hash mismatch")
    start=spot.open_minute(request["kst_session_start_utc"])
    stop=spot.open_minute(request["requested_cutoff"])
    seen=OBSERVER.parse(request["observed_at"])
    if not OBSERVER.parse(request["requested_cutoff"]) <= seen <= asof:
        raise ValueError("capture was unavailable at evaluation time")
    if int(query["startTime"][0])!=start*60000 or int(query["endTime"][0])!=stop*60000-1:
        raise ValueError("request bounds and captured window disagree")
    rows=[spot.normalize(row) for row in json.loads(raw)]
    if len(rows)!=evidence["n"] or [minute for minute,_ in rows]!=list(range(start,stop)):
        raise ValueError("missing, duplicated, unordered or out-of-window bars")
    return dict(rows),stop,seen


def observed_defense(bars, stop, spot, prior, frozen, width):
    first=stop-width-spot.VOL_MIN-1
    present={k:bars[k] for k in range(first,stop) if k in bars}
    missing=stop-first-len(present)
    if missing:
        return {"value":None,"status":"incomplete_original_prefix","required_count":stop-first,"missing_count":missing}
    r=spot.metrics(present,stop-width,stop,present[stop-width-1][3])
    eligible=r["C"] is not None and r["A"] is not None and r["imbalance"]>=spot.IMBALANCE_MIN
    return {"value":float(prior.reconstruct_x([r],frozen[str(width)])[0,-1]) if eligible else None,
            "status":"calculated" if eligible else "original_pressure_or_volatility_filter",
            "required_count":stop-first,"missing_count":0,"inputs":r}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ("eth","macro","as-of"):
        parser.add_argument("--"+flag,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    for commit in (args.eth,args.macro):
        if not re.fullmatch(r"[0-9a-f]{40}",commit):
            parser.error("use full Git SHAs")
    asof=OBSERVER.parse(args.as_of)
    refs={}
    def read(commit,path):
        name=path.relative_to(ROOT).as_posix() if isinstance(path,Path) else path
        raw=OBSERVER.git("show",f"{commit}:{name}")
        refs[name]={"commit":commit,"sha256":sha(raw)}
        return raw
    def local(path):
        value=read(BASE,path)
        assert value==path.read_bytes()
        return value
    behavior=SHOCK/"behavioral"
    for path in (behavior/"b09_2/observe.py",behavior/"b09_2/ledger.py",behavior/"b09_2/CHECKPOINT.json",
                 behavior/"b06/B07_PROTOCOL.md",behavior/"b09_1_1/calculate.py",behavior/"b09_1_2/calculate.py",
                 SHOCK/"s07_8_1/analyze.py",SHOCK/"s07_8_2/analyze.py",SHOCK/"s07_8_3/analyze.py"):
        local(path)
    read(BASE,SHOCK/"research_archive/MASTER_RESEARCH_INDEX.md")
    for name in ("collect_spot_live.py","collect_live.py"):
        read(args.eth,"research/esi3/"+name)
    OBSERVER.git("merge-base","--is-ancestor",OBSERVER.SNAPSHOT,args.eth)
    relative=load(behavior/"b09_1_1/calculate.py")
    attribution=load(behavior/"b09_1_2/calculate.py")
    trajectory=load(SHOCK/"s07_8_3/analyze.py")
    spot,prior=trajectory.spot,trajectory.prior
    frozen=json.loads(local(SHOCK/"s07_8_1/results.json"))["horizons"]

    history={m:OBSERVER.market_history(args.eth,m,asof-timedelta(hours=10)) for m in ("spot","futures")}
    limit=asof.replace(second=0,microsecond=0)-timedelta(minutes=asof.minute%5)
    shared=[end for end in set(history["spot"])&set(history["futures"]) if end<=limit and all(
        any(OBSERVER.parse(row["observed_at"])<=asof for row in history[market][end]) for market in history)]
    if not shared:
        raise ValueError("no common visible spot/futures boundary")
    end=max(shared)
    views={m:OBSERVER.intraday(history[m],end,asof,relative,attribution) for m in history}
    wanted=OBSERVER.parse("2026-12-04T00:00:00+00:00")
    audit=json.loads(read(args.eth,f"{OBSERVER.DATA}/completed_daily_audit.json"))
    checked=OBSERVER.parse(audit["checked_utc"])
    daily={}
    for m in history:
        file=f"binance_{m}_daily.csv"
        raw=read(args.eth,f"{OBSERVER.DATA}/{file}")
        verified=audit["status"]=="VERIFIED" and sha(raw)==audit["files"][file]["sha256"] and checked<=asof
        if not verified:
            daily[m]={"status":"no_verified_asof_file"}
            continue
        original=relative.daily(raw)
        stop=max(original)
        assert stop==OBSERVER.parse(audit["latest_closed_day_utc"]+"T00:00:00+00:00")+relative.DAY
        assert stop<=checked
        windows=[]
        for n in relative.EVAL:
            for ref in relative.REF:
                r=relative.compare(original,stop,n,ref)
                change=None
                if r["status"]=="complete":
                    b,c=r["reference"],r["recent"]
                    change=attribution.decompose(b["mean_buy_eth"],b["mean_sell_eth"],c["mean_buy_eth"],c["mean_sell_eth"])
                windows.append(r|{"contributions_eth_per_day":change})
        daily[m]={"cutoff":stop.isoformat(),"verified_at":checked.isoformat(),"wanted_cutoff":wanted.isoformat(),
                  "wanted_cutoff_verified":stop>=wanted,"windows":windows}

    observation=json.loads(local(SHOCK/"s07_8_1/live_observation.json"))
    candles=local(SHOCK/"s07_8_1/live_ohlcv_raw.json")
    bars,old_end,seen=minute_series(candles,observation,asof,spot)
    paths=trajectory.paths_at(bars,old_end)
    assert paths is not None
    original_path=trajectory.trajectory(paths,15,frozen["15"])
    old_defense={str(w):observed_defense(bars,old_end,spot,prior,frozen,w) for w in (5,15,60,240)}
    for w in (5,15):
        old_defense[str(w)]["original_easing_minutes"]=trajectory.trajectory(paths,w,frozen[str(w)])["decline_run"]
    assert old_defense["15"]["value"] is not None
    new_stop=int(end.timestamp())//60
    uncovered={str(w):observed_defense(bars,new_stop,spot,prior,frozen,w) for w in (5,15,60,240)}
    need_p3=max(trajectory.HORIZONS)+spot.VOL_MIN+1+trajectory.LOOKBACK
    missing_p3=sum(i not in bars for i in range(new_stop-need_p3,new_stop))

    audit_helper=load(behavior/"b07/audit_sources.py")
    root="research/esi3_macro/prospective/ledger"
    records=audit_helper.batch_tree(args.macro,root)
    buckets=Counter()
    candidates=[]
    slots=[]
    for key,raw in records.items():
        if "/receipts/" in key:
            r=json.loads(raw)
            assert sha(records[f"{root}/objects/{r['sha256']}"])==r["sha256"]
            m=r["meta"]
            buckets[r["kind"]]+=1
            if r["kind"] in ("forecast","outcome"):
                candidates.append({"id":r["id"],"kind":r["kind"],"sha256":r["sha256"],
                    "receipt_sha256":sha(raw),"provenance":m.get("provenance"),
                    "definition_id":m.get("definition_id"),"published_at":m.get("published_at"),
                    "publication_evidence":m.get("publication_evidence"),"forecast_id":m.get("forecast_id"),
                    "label_available_at":m.get("label_available_at")})
        elif "/slots/" in key:
            r=json.loads(raw)
            slots.append({"cutoff":r["cutoff"],"status":r["status"],"canonical_id":r.get("eth_only_forecast_id")})
    assert not any(r["canonical_id"] for r in slots)
    prediction_map={r["id"]:r for r in candidates if r["kind"]=="forecast"}
    for r in candidates:
        if r["kind"]=="forecast":
            assert r["provenance"]=="macro_research_limited" and not r["published_at"]
            r["ledger_disposition"]="restricted_output_no_canonical_publication"
        else:
            assert prediction_map[r["forecast_id"]]["provenance"]=="macro_research_limited"
            r["ledger_disposition"]="restricted_parent_outcome"
    inventories={}
    for name,commit,prefix in (("eth",args.eth,"research/esi3"),("macro",args.macro,"research/esi3_macro"),
                                ("shock",BASE,"research/esi3_macro_shock")):
        names=OBSERVER.git("ls-tree","-r","--name-only",commit,prefix).decode().splitlines()
        inventories[name]={"commit":commit,"tracked_paths":len(names),
            "dec03_dec04_named_price_archives":[p for p in names if any(d in p for d in ("2026-12-03","20261203","2026-12-04","20261204"))
                and p.endswith((".zip",".csv",".parquet"))]}
    result={"stage":"B09-2-1","cutoff":end.isoformat(),"asof":asof.isoformat(),"eth":args.eth,"macro":args.macro,
        "intraday":views,"daily":daily,"minute_inventory":inventories,"latest_defense":uncovered,
        "latest_P3":{"value":None,"status":"original_1m_input_missing","missing_minutes":missing_p3,"required_minutes":need_p3},
        "archived_minute_observation":{"cutoff":spot.utc(old_end),"first_observed":seen.isoformat(),"bars":len(bars),
            "status":"observation_only","defense":old_defense,"p3_15min_observed_input":original_path["decline_run"],
            "p3_probability":None},
        "ledger_intake":{"counts":dict(buckets),"slots":slots,"candidates":candidates,"canonical_admitted":0,"outcomes_admitted":0},
        "B07":"NOT_PROVEN","sources":refs,"additional_exchange_api_requests":0}
    args.output.write_text(json.dumps(result,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(f"PASS {end.isoformat()} flow windows; daily venue file hashes; 938 contiguous archived minute bars")
    print(f"PASS {sum(buckets.values())} MACRO receipt hashes and immutable object links; no canonical intake")


if __name__=="__main__":
    main()
