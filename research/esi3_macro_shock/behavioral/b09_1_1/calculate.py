"""Compute separate relative ETH buy/sell volumes on nonoverlapping windows."""
from collections import Counter
import csv
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import gzip
from hashlib import sha256
from io import StringIO
import json
from math import fsum, isclose, isfinite
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SHOCK = HERE.parents[1].relative_to(ROOT).as_posix()
BASE = "7b1d0e9b1fc764ae9534e7abd86f5a7c9d3e94c4"
ETH = "e98a56b86bf6a6cef1e95edf741f51b75a956328"
LEGACY = "968c186ab27afd8c5863e1c578f4f40a450e6edc"
DATA = "research/esi3/data"
DAY = timedelta(days=1)
MINUTE = timedelta(minutes=1)
EVAL = (1, 3, 7, 15)
REF = (30, 90, 180)
KST_START = datetime.fromisoformat("2026-12-02T15:00:00+00:00")
RESET = datetime.fromisoformat("2026-12-03T00:00:00+00:00")


@dataclass(frozen=True)
class Bar:
    start: datetime
    end: datetime
    opening: float
    close: float
    buy: float
    sell: float


def stamp(value):
    time = datetime.fromisoformat(value)
    if time.utcoffset() is None:
        raise ValueError("missing time zone")
    return time


def epoch(value, units):
    return datetime.fromtimestamp(int(value)/units, timezone.utc)


def make_bar(start, end, opening, close, buy, sell, volume):
    assert all(map(isfinite,(opening,close,buy,sell,volume)))
    assert min(opening,close) > 0 and min(buy,sell) >= 0
    assert isclose(buy+sell, volume, abs_tol=1e-5)
    return Bar(start,end,opening,close,buy,sell)


def daily(raw):
    rows = {}
    for row in csv.DictReader(StringIO(raw.decode())):
        start, end = stamp(row["open_utc"]), stamp(row["close_available_not_before_utc"])
        assert end-start == DAY and end not in rows and not (end.hour or end.minute or end.second)
        bar = make_bar(start,end,*(float(row[key]) for key in
                  ("open","close","buy_eth","sell_eth","volume_eth")))
        assert isclose(bar.buy-bar.sell,float(row["cvd_eth"]),abs_tol=1e-5)
        rows[end] = bar
    return rows


def minute(raw):
    rows = {}
    for row in json.loads(raw):
        units = 10**6 if int(row[0]) >= 10**14 else 1000
        start = epoch(row[0],units)
        assert int(row[0]) % (60*units) == 0 and int(row[6]) == int(row[0])+60*units-1
        end = start+MINUTE
        volume, buy = float(row[5]),float(row[9])
        assert end not in rows
        rows[end] = make_bar(start,end,float(row[1]),float(row[4]),buy,volume-buy,volume)
    return rows


def cut(rows,end,n,step):
    keys = [end-i*step for i in range(n-1,-1,-1)]
    absent = [key.isoformat() for key in keys if key not in rows]
    return ([rows[key] for key in keys] if not absent else None),absent


def intensity(buy,sell):
    return 100*(buy-sell)/(buy+sell) if buy+sell else None


def flows(bars):
    buy,sell = (fsum(getattr(bar,key) for bar in bars) for key in ("buy","sell"))
    return {"first_open":bars[0].start.isoformat(),"last_close":bars[-1].end.isoformat(),
            "buy_eth":buy,"sell_eth":sell,"net_eth":buy-sell,"I_pct":intensity(buy,sell),
            "mean_buy_eth":buy/len(bars),"mean_sell_eth":sell/len(bars),
            "open_to_close_return_pct":100*(bars[-1].close/bars[0].opening-1)}


def classify(rb,rs,intensity_pct,price_change):
    if None in (rb,rs,intensity_pct,price_change):
        return None
    if rb>1 and intensity_pct<0:
        return "buy_inflow_but_sell_dominant"
    if price_change>0 and rb>1 and intensity_pct>0:
        return "buy_growth_rebound"
    if price_change>0 and rb<=1 and rs<1 and intensity_pct>0:
        return "sell_exhaustion_rebound"
    if price_change<0 and rb<1 and rs<=1:
        return "weak_demand_decline"
    return "other_or_mixed"


def compare(rows,end,n,m):
    recent,missing_recent = cut(rows,end,n,DAY)
    prior,missing_prior = cut(rows,end-n*DAY,m,DAY)
    outcome = {"cutoff":end.isoformat(),"eval_days":n,"ref_days":m,
               "missing_eval_closes":missing_recent,"missing_ref_closes":missing_prior}
    if recent is None or prior is None:
        return outcome | {"status":"missing_bars","RB":None,"RS":None,"I_pct":None,"state":None}
    now,base = flows(recent),flows(prior)
    assert prior[-1].end == recent[0].start and recent[-1].end == end
    rb = now["mean_buy_eth"]/base["mean_buy_eth"] if base["mean_buy_eth"]>0 else None
    rs = now["mean_sell_eth"]/base["mean_sell_eth"] if base["mean_sell_eth"]>0 else None
    gaps = [key for key,value in (("RB",rb),("RS",rs),("I_pct",now["I_pct"])) if value is None]
    if not gaps:
        b0,s0 = base["mean_buy_eth"],base["mean_sell_eth"]
        assert isclose(intensity(rb*b0,rs*s0),now["I_pct"],abs_tol=1e-10)
    return outcome | {"status":"zero_denominator" if gaps else "complete","zero_denominators":gaps,
                      "recent":now,"reference":base,"RB":rb,"RS":rs,"I_pct":now["I_pct"],
                      "state":classify(rb,rs,now["I_pct"],now["open_to_close_return_pct"])}


def save(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=False,allow_nan=False,indent=2)+"\n")


def main():
    sources = {}
    def read(commit,path):
        raw = subprocess.check_output(["git","show",f"{commit}:{path}"],cwd=ROOT)
        sources[path] = {"commit":commit,"sha256":sha256(raw).hexdigest()}
        return raw

    for commit,path in (
        (BASE,f"{SHOCK}/behavioral/b09_1/REPORT.md"),(BASE,f"{SHOCK}/behavioral/b06/B07_PROTOCOL.md"),
        (BASE,f"{SHOCK}/behavioral/OBSERVATION_20261203_KST.md"),
        (BASE,f"{SHOCK}/research_archive/MASTER_RESEARCH_INDEX.md"),
        (ETH,"research/esi3/ETH_ESI_3_0_REPORT_CALL_RULES.md"),
        (ETH,"research/esi3/SPACE_FUNCTION_RESUME_CHECKPOINT.md"),
        (LEGACY,"research/esi3/FOUR_AXIS_EVENT_LAG_AUDIT.json"),
        ("519ec3aadc3aa40c81cd29151245de8f49c09241","research/esi3/PART4_4_FLOW_20261201.json"),
    ):
        read(commit,path)
    audit_raw = read(ETH,f"{DATA}/completed_daily_audit.json")
    audit = json.loads(audit_raw)
    checked = stamp(audit["checked_utc"])
    assert audit["status"] == "VERIFIED" and RESET <= checked
    assert stamp(audit["latest_closed_day_utc"]+"T00:00:00+00:00")+DAY == RESET
    daily_output, counts, reset_comparisons = {}, {}, {}
    last = RESET-DAY
    endpoints = [last-i*DAY for i in reversed(range(180))]
    assert len(endpoints) == 180 and max(endpoints) < KST_START
    for market in ("spot","futures"):
        filename = f"binance_{market}_daily.csv"
        raw = read(ETH,f"{DATA}/{filename}")
        assert sha256(raw).hexdigest() == audit["files"][filename]["sha256"]
        (HERE/f"INPUT_{market.upper()}.csv.gz").write_bytes(gzip.compress(raw,mtime=0))
        rows = daily(raw)
        assert max(rows) == RESET
        combinations = [(n,m) for n in EVAL for m in REF]
        daily_output[market] = [compare(rows,end,n,m) for end in endpoints for n,m in combinations]
        reset_comparisons[market] = [compare(rows,RESET,n,m) for n,m in combinations]
        counts[market] = {f"{n}d/{m}d": dict(Counter(r["state"] or r["status"] for r in daily_output[market]
                              if (r["eval_days"],r["ref_days"]) == (n,m))) for n,m in combinations}

    live = json.loads(read(BASE,f"{SHOCK}/s07_8_1/live_observation.json"))
    raw = read(BASE,f"{SHOCK}/s07_8_1/live_ohlcv_raw.json")
    assert sha256(raw).hexdigest() == live["sha256"]
    intraday = minute(raw)
    trough = stamp(live["trough_at"])
    capture_end = stamp(live["request"]["requested_cutoff"])
    capture_seen = stamp(live["request"]["observed_at"])
    assert KST_START < RESET < trough < capture_end <= capture_seen
    assert len(intraday) == live["n"] and max(intraday) == capture_end
    samples = {}
    for size in (5,15):
        segments = {"reset_following":RESET+size*MINUTE,
                    "through_trough":trough,"after_trough":trough+size*MINUTE}
        results = {}
        for key, end in segments.items():
            selected,missing = cut(intraday,end,size,MINUTE)
            results[key] = (flows(selected) if selected else {"missing":missing})
        if all("I_pct" in value for value in results.values()):
            before,after = results["through_trough"],results["after_trough"]
            results["after_minus_through_eth"] = {key:after[key]-before[key] for key in ("buy_eth","sell_eth","net_eth")}
        samples[str(size)] = results

    spot = json.loads(read(ETH,f"{DATA}/spot_live_latest.json"))
    futures = json.loads(read(ETH,f"{DATA}/binance_live_latest.json"))
    live_windows = {}
    for market,item,seen in (("spot",spot["binance"],stamp(spot["checked_utc"])),
                             ("futures",futures["futures_cvd_5m"],epoch(futures["collected_epoch_ms"],1000))):
        end = epoch(item["end_exclusive_epoch_ms"],1000)
        assert end<=seen and end-epoch(item["open_epoch_ms"],1000)==5*MINUTE
        buy,sell = (float(item[key]) for key in ("taker_buy_eth","taker_sell_eth"))
        assert isclose(buy-sell,float(item["net_eth"]),abs_tol=1e-6)
        live_windows[market] = {"closed_at":end.isoformat(),"observed_at":seen.isoformat(),"buy_eth":buy,
                                "sell_eth":sell,"net_eth":buy-sell,"I_pct":intensity(buy,sell)}
    assert live_windows["spot"]["closed_at"] == live_windows["futures"]["closed_at"]
    packed = (json.dumps(daily_output,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n").encode()
    (HERE/"DAILY_RESULTS.json.gz").write_bytes(gzip.compress(packed,mtime=0))
    positive_i = {}
    for market, records in daily_output.items():
        positive_i[market] = {}
        for n in EVAL:
            for m in REF:
                selected = [row for row in records if (row["eval_days"],row["ref_days"])==(n,m)
                            and row["status"]=="complete" and row["I_pct"]>0]
                positive_i[market][f"{n}d/{m}d"] = {"positive_I":len(selected),
                    "positive_I_but_RB_below_1":sum(row["RB"]<1 for row in selected)}
    save("DEC03_OBSERVATION.json",{"scope":"observation_only","reset_daily_reconstruction":reset_comparisons,
        "reset_at":RESET.isoformat(),"reset_data_confirmed_at":checked.isoformat(),"reset_vintage_at_09_verified":False,
        "trough_selected_after_the_fact":trough.isoformat(),"minute_data_observed_at":capture_seen.isoformat(),
        "intraday_spot_same_length_windows":samples,"later_completed_5min_market_windows":live_windows,
        "minute_window_scope":"descriptive only; no comparison with daily-volume means"})
    save("SUMMARY.json",{"history_status":"as_of_vintages_unverified_no_fit","last_cutoff":last.isoformat(),
        "first_cutoff":endpoints[0].isoformat(),"dates_each_market":len(endpoints),"combination_counts":counts,
        "positive_I_and_relative_buy_counts":positive_i,
        "missing_combinations":{key:sum(row["status"]!="complete" for row in values) for key,values in daily_output.items()},
        "last_historical":{key:values[-12:] for key,values in daily_output.items()}})
    save("SOURCE_MANIFEST.json",sources)
    print("PASS original source hashes, candle continuity per window and chronological nonoverlap of reference/evaluation")
    print("PASS original CVD and imbalance identity for both markets; December 3 separately retained")
    print("PASS 180 endpoints × 12 combinations × 2 markets; historical versions unverified at prior cutoffs")

if __name__ == "__main__":
    main()
