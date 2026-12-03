"""Build SHOCK S02 evidence panels from already archived data."""
from collections import Counter
import csv
from datetime import datetime, timedelta, timezone
from functools import lru_cache
import gzip
from hashlib import sha256
import io
import json
from math import isfinite
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
MACRO = HERE.parents[1] / "esi3_macro"
M07 = MACRO / "m07_event_validation"
sys.path.insert(0, str(HERE.parent / "s01"))
from lifecycle import classify
sys.path.insert(0, str(M07 / "02_lead"))
from market import Evidence, bars as legacy_bars, oi_archive

DAY = timedelta(days=1)
MIN = timedelta(minutes=1)
END = datetime.fromisoformat("2026-12-02T00:00:00+00:00")
PIN = "519ec3aadc3aa40c81cd29151245de8f49c09241"
START = {180:"2026-06-05",365:"2025-12-02",730:"2024-12-02"}
MINUTES = (5, 15, 60, 240, 1440)
DAYS = (1, 3, 7, 10, 30)
FEATURES = {"FOMC_statement":"fed","FOMC_press_conference":"fed","CPI":"us_economic",
            "PCE":"us_economic","employment":"us_economic","BOJ":"boj",
            "geopolitical_trade_disclosure":"geopolitics"}


def read(path):
    return json.loads(path.read_bytes())


def dt(text):
    value = datetime.fromisoformat(text)
    assert value.utcoffset() == timedelta(0)
    return value


def write(name, data):
    (HERE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+"\n")


def sha(raw):
    return sha256(raw).hexdigest()


def reference(path):
    return str(path.relative_to(MACRO))


@lru_cache(maxsize=None)
def minutes(market, day):
    prior = M07 / f"02_lead/raw/{market}/{day}.zip"
    if prior.is_file():
        return legacy_bars(market, day), reference(prior)
    new = MACRO / f"live_r3/raw/spot-{day}.zip"
    if market != "spot" or not new.is_file():
        return {}, None
    result = {}
    with ZipFile(new) as archive, archive.open(archive.namelist()[0]) as stream:
        for row in csv.reader(io.TextIOWrapper(stream,encoding="utf-8-sig")):
            if not row[0].isdigit():
                continue
            epoch = int(row[0])
            opened = datetime.fromtimestamp(epoch/(1e6 if epoch>=10**14 else 1000),timezone.utc)
            end_epoch = int(row[6])
            closed = datetime.fromtimestamp(end_epoch/(1e6 if end_epoch>=10**14 else 1000),timezone.utc)
            assert opened.date()==day and opened not in result and opened.second==opened.microsecond==0
            assert opened+MIN-timedelta(milliseconds=1)<=closed<opened+MIN
            close,quote,buy=(float(row[i]) for i in (4,7,10))
            assert all(map(isfinite,(close,quote,buy))) and close>0 and quote>=0 and 0<=buy<=quote+1e-6
            result[opened]=(close,quote,buy)
    return result,reference(new)


def funding(evidence, cutoff):
    record=evidence.funding_asof(cutoff)
    return record if record and record["age_hours"]<=8 else None


def flow(candles):
    if not candles or any(c is None for c in candles):
        return None
    return sum(2*c[2]-c[1] for c in candles)


def change(end,start):
    return 100*(end/start-1) if end is not None and start is not None and start>0 else None


def archived_daily(evidence):
    series={}
    source_commit = {}
    for market in ("spot","futures"):
        path=f"research/esi3/data/binance_{market}_daily.csv"
        content=subprocess.check_output(["git","show",f"{PIN}:{path}"])
        source_commit[path]=sha(content)
        observations={dt(r["close_available_not_before_utc"]):r
                      for r in csv.DictReader(io.StringIO(content.decode()))}
        observations.update(evidence.daily[market])
        series[market]=observations
    return series,source_commit


def daily_return(series, reset, end):
    close=series["spot"]
    first, last=close.get(reset),close.get(end)
    if end>END or first is None or last is None:
        return None
    return change(float(last["close"]),float(first["close"]))


def daily_flow(series, market, reset, end):
    if end>END:
        return None
    values=[series[market].get(reset+i*DAY) for i in range(1,(end-reset).days+1)]
    if not values or any(v is None for v in values):
        return None
    return sum(float(row["cvd_eth"]) for row in values)


def raw_windows(at):
    refs=set()
    path=[]
    start=at-61*MIN
    for i in range(61+1440):
        opened=start+i*MIN
        closed=opened+MIN
        if closed>END:
            break
        values=[]
        for market in ("spot","futures"):
            data, ref=minutes(market,opened.date())
            values.append(data.get(opened))
            if ref:
                refs.add(ref)
        path.append((opened,closed,*values))
    return path,refs


def phase_key(event_id, phase, cutoff):
    return {"event_id":event_id,"phase":phase,"cutoff_utc":cutoff.isoformat(),
            "eth3_origin_day":str(cutoff.date()-DAY),
            "eth3_origin_cutoff":cutoff.replace(hour=0,minute=0,second=0,microsecond=0).isoformat()}


def sample(event, r4, evidence, series, replay):
    at=dt(event["actual_release_at"])
    assert at==dt(r4["at"]) and at.second==at.microsecond==0
    close=at-MIN
    reset=at.replace(hour=0,minute=0)+DAY
    path,refs=raw_windows(at)
    points={p[1]:p for p in path}
    pre=points[close]
    basis=pre[2][0] if pre[2] else None
    assert basis is not None and abs(basis-r4["pre_price"])<1e-8
    baseline=evidence.daily_asof(close)
    archive=replay.get(baseline["boundary"])
    out={"event_id":event["id"],"family":event["family"],
         "s01_classification":classify(FEATURES[event["family"]]),
         "source_cohort":event.get("cohort",r4["scope"]),"actual_release_at":at.isoformat(),
         "release_evidence":event["sources"],"cluster_utc_day":str(at.date()),
         "fundamental":{"actual":event.get("actual"),"unit":event.get("actual_unit"),
                        "expected":event.get("expected"),"expectation_at":event.get("expectation_at"),
                        "revision_status":event.get("revision_status","not_certified")},
         "join":{"event_id":event["id"],"pre_cutoff_utc":close.isoformat(),"release_utc":at.isoformat(),
                 "reset_utc":reset.isoformat(),"eth3_origin_day":baseline["origin"],
                 "eth3_origin_cutoff":baseline["boundary"],"canonical_forecast_id":None,
                 "restricted_replay_sha256":archive["sha256"] if archive else None,
                 "restricted_replay_is_contemporaneous":False},
         "pre_market":{"join_key":phase_key(event["id"],"pre",close),"price":basis,
                       "spot_60m_cvd_usdt":flow([p[2] for p in path if p[1]<=close]),
                       "futures_60m_cvd_usdt":flow([p[3] for p in path if p[1]<=close]),
                       "oi":evidence.oi_asof(close),"funding":funding(evidence,close),
                       "archived_eth3_state":baseline["observed_state"]},
         "intraday":{},"daily":{},"price_availability_policy":"completed_bar_proxy_latency_not_verified"}
    for offset in MINUTES:
        end=at+offset*MIN
        bar=points.get(end)
        price=bar[2][0] if bar and bar[2] else None
        candles=[p for p in path if at<p[1]<=end]
        out["intraday"][str(offset)]={"join_key":phase_key(event["id"],f"plus_{offset}m",end),"end":end.isoformat(),"price":price,"return_pct":change(price,basis),
          "spot_cvd_usdt":flow([p[2] for p in candles]) if len(candles)==offset else None,
          "futures_cvd_usdt":flow([p[3] for p in candles]) if len(candles)==offset else None,
          "oi":evidence.oi_asof(end) if end<=END else None,
          "funding":funding(evidence,end) if end<=END else None}
    reset_row=series["spot"].get(reset)
    out["reset_join_key"]=phase_key(event["id"],"reset_09_kst",reset)
    out["reset_close"]=float(reset_row["close"]) if reset_row and reset<=END else None
    for offset in DAYS:
        end=reset+offset*DAY
        daily_row=series["spot"].get(end) if end<=END else None
        out["daily"][str(offset)]={"join_key":phase_key(event["id"],f"reset_plus_{offset}d",end),"end":end.isoformat(),"price":float(daily_row["close"]) if daily_row else None,
          "return_pct":daily_return(series,reset,end),
          "spot_cvd_eth":daily_flow(series,"spot",reset,end),"futures_cvd_eth":daily_flow(series,"futures",reset,end),
          "oi":evidence.oi_asof(end) if end<=END else None,"funding":funding(evidence,end) if end<=END else None}
    # Carry null gaps exactly, and retain separate streams so they cannot be summed as macro evidence.
    minute_series={"event_id":event["id"],"columns":["bar_end_utc","spot","futures"],
                   "market_columns":["close","quote_volume_usdt","taker_buy_usdt"],
                   "rows":[(closed.isoformat(),spot,futures) for _,closed,spot,futures in path]}
    for day in {p[0].date() for p in path} | {close.date()-DAY, *(dt(r["end"]).date() for r in out["daily"].values())}:
        file=M07 / f"02_lead/raw/oi/{day}.zip"
        if file.is_file() and oi_archive(day):
            refs.add(reference(file))
    lower, upper = path[0][0], path[-1][1]
    minute_series["oi_eth"] = [(stamp.isoformat(),value) for day in sorted({p[0].date() for p in path})
                                for stamp,value in oi_archive(day) if lower<=stamp<upper]
    minute_series["funding_rate"] = [(stamp.isoformat(),value) for stamp,value in evidence.funding
                                     if lower<=stamp<upper]
    return out,minute_series,refs


def coverage(rows, field):
    keys=MINUTES if field=="intraday" else DAYS
    return {str(h):{key:sum(r[field][str(h)][key] is not None for r in rows)
                    for key in rkeys}
            for h in keys for rkeys in (tuple(
                key for key in (rows[0][field][str(h)] if rows else {})
                if key not in ("end","join_key")),)}


def disjoint(rows, field, horizons):
    selected={}
    for horizon in horizons:
        picked,last,cluster=[],None,set()
        for row in sorted(rows,key=lambda r:(r[field][str(horizon)]["end"],r["event_id"])):
            day=row["cluster_utc_day"]
            start=row["pre_market"]["join_key"]["cutoff_utc"] if field=="intraday" else row["reset_join_key"]["cutoff_utc"]
            endpoint=row[field][str(horizon)]
            if endpoint["return_pct"] is None or day in cluster or (last and start<last):
                continue
            picked.append(row["event_id"])
            cluster.add(day)
            last=endpoint["end"]
        selected[str(horizon)]=picked
    return selected


def main():
    evidence=Evidence()
    series,daily_manifest=archived_daily(evidence)
    registry={item["id"]:item for item in read(M07/"01_events/events.json")}
    registry.update({item["id"]:item for item in read(MACRO/"live_r3/event_registry.json")})
    replay={item["asof"]:item for item in read(MACRO/"live_r3/replay_results.json")}
    frozen=read(MACRO/"live_r4/event_rows.json")
    rows,raw,traces=[],[],set()
    qualified={r["id"] for r in frozen}
    assert len(qualified)==len(frozen)
    for r4 in sorted(frozen,key=lambda r:(r["at"],r["id"])):
        event=registry[r4["id"]]
        result,path,sources=sample(event,r4,evidence,series,replay)
        assert abs(result["intraday"]["5"]["return_pct"]-r4["reaction_5m_pct"])<1e-10
        assert dt(result["join"]["eth3_origin_cutoff"])<=dt(result["join"]["pre_cutoff_utc"])<dt(result["actual_release_at"])
        for row in (result["pre_market"],*result["intraday"].values(),*result["daily"].values()):
            for signal in ("oi","funding"):
                if row.get(signal):
                    assert dt(row[signal]["observed_at"])<dt(row["join_key"]["cutoff_utc"])
        rows.append(result)
        raw.append(path)
        traces.update(sources)
        traces.update(s for s in event["sources"] if (MACRO/s).is_file())
    assert len({(r["family"],r["actual_release_at"]) for r in rows})==len(rows)
    spans={}
    for window,start in START.items():
        kept=[r for r in rows if r["actual_release_at"][:10]>=start]
        missing=[r for key,r in registry.items() if key not in qualified and start<=r["day"]<"2026-12-02"]
        spans[str(window)]={"qualified_events":len(kept),"event_families":dict(Counter(r["family"] for r in kept)),
              "noneligible_registry":dict(Counter(r["family"] for r in missing)),
              "pre":{item:sum(r["pre_market"][item] is not None for r in kept)
                     for item in ("price","spot_60m_cvd_usdt","futures_60m_cvd_usdt","oi","funding","archived_eth3_state")},
              "with_reset":sum(r["reset_close"] is not None for r in kept),
              "intraday":coverage(kept,"intraday"),"daily":coverage(kept,"daily"),
              "event_expectation_timed_rows":sum(r["fundamental"]["expected"] is not None and
                  r["fundamental"]["expectation_at"] is not None for r in kept),
              "first_release_values_available":sum(r["fundamental"]["actual"] is not None for r in kept),
              "disjoint_intraday_ids":disjoint(kept,"intraday",MINUTES),
              "disjoint_daily_ids":disjoint(kept,"daily",DAYS)}
    write("evidence_panel.json",rows)
    write("unqualified_registry.json",[r for key,r in sorted(registry.items()) if key not in qualified])
    with gzip.GzipFile(filename=str(HERE/"minute_paths.jsonl.gz"),mode="wb",mtime=0) as stream:
        for path in raw:
            stream.write((json.dumps(path,separators=(",",":"),allow_nan=False)+"\n").encode())
    traces.update(("live_r3/event_registry.json","live_r4/event_rows.json","live_r3/replay_results.json",
                   "live_r3/source_manifest.json","m07_event_validation/01_events/events.json",
                   "m07_event_validation/02_lead/source_manifest.json","m07_event_validation/02_lead/baseline_slices.json"))
    write("source_manifest.json",{"macro_frozen_files":{path:sha((MACRO/path).read_bytes()) for path in sorted(traces)},
           "pinned_daily_commit":PIN,"pinned_daily_sha256":daily_manifest,
           "s01_code_sha256":sha((HERE.parent/"s01/lifecycle.py").read_bytes())})
    write("coverage.json",spans)
    print(json.dumps({k:{"events":v["qualified_events"],"10_phases_price":{
        h:stats["price"] for group in ("intraday","daily") for h0,stats in v[group].items()
        for h in ((h0+"m" if group=="intraday" else h0+"d"),)},
        "pre":v["pre"],"reset":v["with_reset"]} for k,v in spans.items()},ensure_ascii=False))


if __name__=="__main__":
    main()
