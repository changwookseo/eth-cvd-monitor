"""Signed decomposition of net ETH flow using archived daily and minute observations."""
from collections import Counter
import csv
from datetime import datetime, timedelta, timezone
import gzip
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from io import BytesIO, StringIO
from itertools import groupby
import json
from math import fsum, isclose
from pathlib import Path
from statistics import median
import subprocess
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
SHOCK = HERE.parents[1]
ROOT = HERE.parents[3]
BASE = "b24dad397be9a3fed289803f113e202f09cd46f6"
PREFIX = SHOCK.relative_to(ROOT).as_posix()
MACRO = "research/esi3_macro/"
WIDTHS = (5,15,60,240)
DAY = timedelta(days=1)
START = datetime.fromisoformat("2026-06-05T00:00:00+00:00")
END = START + 180*DAY
EXCLUDE_START = datetime.fromisoformat("2026-12-02T15:00:00+00:00")
STATES = ("buy_led","sell_easing","mixed_improvement","deterioration","unchanged")


def decompose(b0,s0,b1,s1):
    buy = b1-b0
    sell = s0-s1
    change = fsum((buy,sell))
    assert isclose(change,(b1-s1)-(b0-s0),abs_tol=1e-8)
    if isclose(change,0,abs_tol=1e-9):
        state, reason = "unchanged","net_change_zero"
    elif change<0:
        state, reason = "deterioration","no_net_improvement"
    else:
        state = "mixed_improvement" if min(buy,sell)>0 else "buy_led" if buy>0 else "sell_easing"
        reason = None
    return {"baseline_buy":b0,"baseline_sell":s0,"recent_buy":b1,"recent_sell":s1,
            "buy_change":buy,"sell_volume_change":-sell,"sell_reduction_contribution":sell,
            "net_change":change,"state":state,
            "buy_share_pct":None if reason else 100*buy/change,
            "sell_share_pct":None if reason else 100*sell/change,"share_status":reason or "computed"}


def combine(prior,recent):
    row=decompose(prior["buy_eth"],prior["sell_eth"],recent["buy_eth"],recent["sell_eth"])
    b0,s0,b1,s1 = (row[key] for key in ("baseline_buy","baseline_sell","recent_buy","recent_sell"))
    return row | {"RB":b1/b0 if b0 else None,"RS":s1/s0 if s0 else None,
        "I_pct":100*(b1-s1)/(b1+s1) if b1+s1 else None}


def daily_summaries(rows):
    runs=[]
    for state, sequence in groupby(rows,key=lambda row:row["state"]):
        block=list(sequence)
        if state is not None:
            runs.append({"state":state,"first":block[0]["cutoff"],"last":block[-1]["cutoff"],
                         "days":len(block),"left_boundary":block[0] is rows[0],"right_boundary":block[-1] is rows[-1]})
    frequencies=Counter(row["state"] for row in rows)
    by_state={}
    for state in STATES:
        lengths=[r["days"] for r in runs if r["state"]==state]
        closed=[r["days"] for r in runs if r["state"]==state and not(r["left_boundary"] or r["right_boundary"])]
        by_state[state]={"count":frequencies[state],"frequency_pct":100*frequencies[state]/len(rows),
            "runs":len(lengths),"median_observed_days":median(lengths) if lengths else None,
            "max_observed_days":max(lengths,default=None),"closed_runs":len(closed),
            "median_closed_days":median(closed) if closed else None}
    return {"states":by_state,"runs":runs,"missing":frequencies[None]}


def read_git(commit,path):
    return subprocess.check_output(["git","show",f"{commit}:{path}"],cwd=ROOT)


def total(bars,start,stop):
    values=[bars[index] for index in range(start,stop)]
    volume=fsum(row[4] for row in values)
    buy=fsum(row[5] for row in values)
    return {"buy_eth":buy,"sell_eth":volume-buy}


def clock(minute):
    return datetime.fromtimestamp(60*minute,timezone.utc).isoformat()


def paired_minutes(bars,stop,width):
    missing=[clock(i) for i in range(stop-2*width,stop) if i not in bars]
    if missing:
        return {"state":None,"missing_minutes":missing}
    return combine(total(bars,stop-2*width,stop-width),total(bars,stop-width,stop))


def main():
    receipts={}
    def read(relative):
        path=f"{PREFIX}/{relative}"
        raw=read_git(BASE,path)
        receipts[path]={"commit":BASE,"sha256":sha256(raw).hexdigest()}
        assert (ROOT/path).read_bytes()==raw
        return raw

    def save(name,value,compress=False):
        data=(json.dumps(value,ensure_ascii=False,allow_nan=False,indent=None if compress else 2)+"\n").encode()
        (HERE/name).write_bytes(gzip.compress(data,mtime=0) if compress else data)

    source=json.loads(gzip.decompress(read("behavioral/b09_1_1/DAILY_RESULTS.json.gz")))
    for path in ("behavioral/b09_1_1/REPORT.md","behavioral/b06/B07_PROTOCOL.md",
                 "behavioral/b09_1/REPORT.md","research_archive/MASTER_RESEARCH_INDEX.md"):
        read(path)
    path="research/esi3/ETH_ESI_3_0_REPORT_CALL_RULES.md"
    ref="e98a56b86bf6a6cef1e95edf741f51b75a956328"
    receipts[path]={"commit":ref,"sha256":sha256(read_git(ref,path)).hexdigest()}
    c_records=json.loads(read("behavioral/b09_1/HISTORICAL_DAILY.json"))
    c_by_clock={r["bar_cutoff"]:r["C"] for r in c_records}
    f_records=json.loads(read("behavioral/b09_1/HISTORICAL_F.json"))
    daily, summaries={},{}
    for market,rows in source.items():
        assert len(rows)==2160 and len({(r["cutoff"],r["eval_days"],r["ref_days"]) for r in rows})==len(rows)
        daily[market]=[]
        for r in rows:
            keys={key:r.get(key) for key in ("cutoff","eval_days","ref_days","RB","RS","I_pct")}
            if r["status"]!="complete":
                daily[market].append(keys | {"state":None,"missing":r["status"]})
                continue
            before,after=r["reference"],r["recent"]
            assert before["last_close"]==after["first_open"] and datetime.fromisoformat(r["cutoff"])<=END<EXCLUDE_START
            result=decompose(before["mean_buy_eth"],before["mean_sell_eth"],after["mean_buy_eth"],after["mean_sell_eth"])
            assert isclose(result["net_change"],(after["net_eth"]-before["net_eth"]*r["eval_days"]/r["ref_days"])/r["eval_days"],abs_tol=1e-7)
            daily[market].append(keys | result | {"net_change_eth_over_eval_window":result["net_change"]*r["eval_days"],
                "C_link_cutoff":r["cutoff"] if market=="spot" and r["cutoff"] in c_by_clock else None})
        summaries[market]={}
        for n in (1,3,7,15):
            for m in (30,90,180):
                group=[r for r in daily[market] if r["eval_days"]==n and r["ref_days"]==m]
                assert len(group)==180 and all(datetime.fromisoformat(b["cutoff"])-datetime.fromisoformat(a["cutoff"])==DAY
                                             for a,b in zip(group,group[1:]))
                summaries[market][f"{n}d/{m}d"]=daily_summaries(group)
    save("DAILY_DECOMPOSITION.json.gz",daily,True)

    archives=json.loads(read("s07_8_1/sources.json"))
    assert len(archives["archives"])==82
    read("s07_8_1/analyze.py")
    spec=spec_from_file_location("original_spot",SHOCK/"s07_8_1/analyze.py")
    spot=module_from_spec(spec)
    spec.loader.exec_module(spot)
    derivative_sources=json.loads(read("s07_8_2/source_manifest.json"))["sources"]
    libraries={"spot":[(MACRO+item["path"],item["sha256"]) for item in archives["archives"]],
               "futures":[(item["path"],item["sha256"]) for item in derivative_sources if "/futures/" in item["path"]]}
    intraday,minute_summary,bars_by_market,days_by_market={},{},{},{}
    for market,library in libraries.items():
        bars,days={},set()
        for path,digest in library:
            commit=archives["baseline_commit"]
            raw=read_git(commit,path)
            assert sha256(raw).hexdigest()==digest
            receipts[path]={"commit":commit,"sha256":digest}
            with ZipFile(BytesIO(raw)) as zipped:
                [member]=zipped.namelist()
                day=datetime.fromisoformat(member.removeprefix("ETHUSDT-1m-").removesuffix(".csv")+"T00:00:00+00:00")
                assert START<=day<END and day not in days
                days.add(day)
                for line in csv.reader(StringIO(zipped.read(member).decode("utf-8-sig"))):
                    if line[0]=="open_time":
                        continue
                    index,bar=spot.normalize(line)
                    assert day.timestamp()<=index*60<(day+DAY).timestamp() and index not in bars
                    bars[index]=bar
        bars_by_market[market]=bars
        days_by_market[market]=days
        intraday[market],minute_summary[market]={},{}
        for width in WIDTHS:
            records=[]
            for day in sorted(days):
                start=int(day.timestamp())//60
                for stop in range(start+2*width,start+1441,2*width):
                    records.append({"asof":clock(stop),"reference_start":clock(stop-2*width),
                                    "evaluation_start":clock(stop-width),**paired_minutes(bars,stop,width)})
            intraday[market][str(width)]=records
            minute_summary[market][str(width)]={"possible_on_180_days":180*(1440//(2*width)),
                "missing_day_slots":(180-len(days))*(1440//(2*width)),"incomplete_on_archived_days":sum(r["state"] is None for r in records),
                "states":dict(Counter(r["state"] for r in records if r["state"] is not None))}
    f_links=[]
    for r in f_records:
        stop=int(datetime.fromisoformat(r["asof"]).timestamp())//60
        assert datetime.fromisoformat(r["asof"])<EXCLUDE_START
        merged=paired_minutes(bars_by_market["spot"],stop,15)
        if merged["state"] is not None:
            assert isclose(merged["recent_buy"],r["F"]["buy_eth"],abs_tol=1e-7) and isclose(merged["recent_sell"],r["F"]["sell_eth"],abs_tol=1e-7)
        f_links.append({"asof":r["asof"],"decomposition":merged,"F":r["F"]})
    save("MINUTE_DECOMPOSITION.json.gz",intraday,True)
    save("BEHAVIOR_LINKS.json",{"C_spot_daily":{k:v for k,v in c_by_clock.items() if any(r["cutoff"]==k for r in daily["spot"])},
        "F_spot_15min_selected_cases":f_links})

    observed=json.loads(read("behavioral/b09_1_1/DEC03_OBSERVATION.json"))
    dec={}
    for width in ("5","15"):
        segment=observed["intraday_spot_same_length_windows"][width]
        previous,current=segment["through_trough"],segment["after_trough"]
        assert previous["last_close"]==current["first_open"]
        parts=combine(previous,current)
        assert isclose(parts["buy_change"],segment["after_minus_through_eth"]["buy_eth"],abs_tol=1e-8)
        assert isclose(parts["sell_volume_change"],segment["after_minus_through_eth"]["sell_eth"],abs_tol=1e-8)
        dec[width]={"before":previous,"after":current,"decomposition":parts}
    dec15=dec["15"]["decomposition"]
    assert round(dec15["buy_change"],2)==409.20 and round(dec15["sell_reduction_contribution"],2)==3238.69
    save("DEC03_OBSERVATION.json",{"use":"observation_only","ex_post_trough":observed["trough_selected_after_the_fact"],
        "data_observed_at":observed["minute_data_observed_at"],"windows":dec})
    save("SUMMARY.json",{"daily_by_market_and_windows":summaries,"minute_by_market":minute_summary,
        "minute_missing_utc_dates":{key:[(START+i*DAY).date().isoformat() for i in range(180) if START+i*DAY not in value]
                                    for key,value in days_by_market.items()},
        "F_matched":sum(r["decomposition"]["state"] is not None for r in f_links),
        "C_matched_distinct_cutoffs":sum(k in {r["cutoff"] for r in daily["spot"]} for k in c_by_clock),
        "daily_rows":sum(map(len,daily.values())),"archived_minute_days":{k:len(v) for k,v in days_by_market.items()},
        "minute_rows":{k:sum(map(len,v.values())) for k,v in intraday.items()}})
    save("SOURCE_MANIFEST.json",receipts)
    print("PASS 4,320 frozen daily combinations, exact signed decomposition and window separation")
    print(f"PASS pinned spot/futures archives and distinct minutes { {k:len(v) for k,v in bars_by_market.items()} }; completed window gating")
    print("PASS exact contemporaneous F amount identity and December 3 previous arithmetic; no outcomes or fits")


if __name__ == "__main__":
    main()
