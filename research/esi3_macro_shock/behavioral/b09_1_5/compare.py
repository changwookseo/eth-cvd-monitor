"""Join original ETH 3.0 replay signals to observed flow without reclassifying labels."""
from collections import Counter
import csv
from datetime import datetime, timedelta
import gzip
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SHOCK = HERE.parents[1].relative_to(ROOT).as_posix()
BASE = "98eb4401a01f995d6c5dead7eeaec3298d69673a"
ETH = "518d25da5813fc66b7fec70def22da58f7aeaed7"
SOURCE = "research/esi3/"
WIDTH = "15"
DAILY = (7,30)
CONDITIONS = ("RB_below_1","RS_below_1","sell_easing","residual_nonpositive","easing_run_zero")
ERRORS = ("too_early_error","no_confirmation_within_10_days")
DEC03 = datetime.fromisoformat("2026-12-02T15:00:00+00:00")


def clock(s):
    t=datetime.fromisoformat(s)
    assert t.utcoffset() is not None
    return t


def relation(episodes, cutoff):
    eligible=[r for r in episodes if clock(r["origin"])<=cutoff<=clock(r["followed_until"])]
    if not eligible:
        return None
    latest=max(eligible,key=lambda r:r["origin"])
    origin=clock(latest["origin"])
    end=clock(latest["transition_at"]) if latest["transition_at"] else None
    return {"origin":latest["origin"],"origin_left_censored":latest["origin_left_censored"],
            "signal_minutes_after_episode_origin":int((cutoff-origin).total_seconds()/60),
            "transition_at":latest["transition_at"],"overlapping_episode_choices":len(eligible),
            "transition_minutes_after_signal":int((end-cutoff).total_seconds()/60) if end else None,
            "status":latest["status"],"followed_until":latest["followed_until"]}


def followup(episode, cutoff, deadline):
    if episode is None:
        return "no_episode_link"
    if episode["origin_left_censored"]:
        return "unknown_episode_start"
    end = clock(episode["transition_at"]) if episode["transition_at"] else None
    if end is not None and cutoff <= end <= deadline:
        return "observed_transition"
    if clock(episode["followed_until"]) >= deadline:
        return "no_transition_by_observation_end"
    return "right_censored"

def shadow(rows,key):
    known=[r for r in rows if r["original_label"] in (*ERRORS,"normal") and not r["archived_removed"]]
    subset=[r for r in known if r["conditions"][key] is not None]
    flagged=[r for r in subset if r["conditions"][key]]
    hits=Counter(r["original_label"] for r in flagged)
    protected=sum(r["original_label"]=="normal" and r["archived_normal_lead"] for r in flagged)
    timing=[r["daily_episode"] for r in flagged if r["original_label"]=="normal" and r["daily_episode"]
            and not r["daily_episode"]["origin_left_censored"]]
    return {"eligible_original_labels":len(known),"observable":len(subset),"missing":len(known)-len(subset),
            "hypothetical_flagged":len(flagged),
            "original_early_errors_flagged":hits[ERRORS[0]] if subset else None,
            "original_10d_errors_flagged":hits[ERRORS[1]] if subset else None,
            "normal_signals_flagged":hits["normal"] if subset else None,"normal_early_leads_flagged":protected if subset else None,
            "net_flag_count_after_normal_loss":hits[ERRORS[0]]+hits[ERRORS[1]]-hits["normal"] if subset else None,
            "flagged_normals_with_daily_episode":len(timing),
            "flagged_normals_with_later_observed_buy_led":sum(r["transition_minutes_after_signal"] is not None
                                                            and r["transition_minutes_after_signal"]>0 for r in timing)}


def main():
    refs={}
    def read(path,commit=BASE):
        raw=subprocess.check_output(["git","show",f"{commit}:{path}"],cwd=ROOT)
        refs[path]={"commit":commit,"sha256":sha256(raw).hexdigest()}
        return raw
    def local(relative):
        path=f"{SHOCK}/{relative}"
        result=read(path)
        assert result==(ROOT/path).read_bytes()
        return result
    def emit(name,obj):
        (HERE/name).write_text(json.dumps(obj,indent=2,allow_nan=False,ensure_ascii=False)+"\n")

    for relative in ("research_archive/MASTER_RESEARCH_INDEX.md","research_archive/RESEARCH_COLLABORATION_PROTOCOL.md",
                "behavioral/b06/B07_PROTOCOL.md","s08/S08_REPORT.md"):
        local(relative)
    for step in range(1,5):
        local(f"behavioral/b09_1_{step}/REPORT.md")
    read(SOURCE+"PRICE_REVERSAL_RESUME_CHECKPOINT_20261201.md",ETH)
    original_js=read(SOURCE+"STAGE3_EWMA_REPLAY.js",ETH)
    assert subprocess.check_output(["git","hash-object","--stdin"],cwd=ROOT,input=original_js).decode().strip()=="6e9ac9e8b90464db083e6be163abe1b0096b1367"
    s08=json.loads(local("s08/S08_RESULTS.json"))
    definition=s08["definition_source"]
    assert sha256(read(definition["wrapper"],definition["source_commit"])).hexdigest()==definition["wrapper_sha256"]
    assert s08["independent_pairs"]==0
    original=json.loads(read(SOURCE+"STAGE3_FILTER_REPLAY_20261201.json",ETH))
    assert len(original["rows"])==433
    candles=list(csv.DictReader(StringIO(read(SOURCE+"data/binance_spot_daily.csv",ETH).decode())))
    links=json.loads(local("s08/case_links.json"))
    s08_labels={}
    for link in links:
        key=(link["signal_day"],link["direction"])
        if key in s08_labels:
            assert s08_labels[key]==link["label"]
        s08_labels[key]=link["label"]
    previous_flags=json.loads(local("s08/case_flags.json"))
    daily=json.loads(gzip.decompress(local("behavioral/b09_1_2/DAILY_DECOMPOSITION.json.gz")))["spot"]
    grid={r["cutoff"]:r for r in daily if (r["eval_days"],r["ref_days"])==DAILY}
    minute_bars=json.loads(gzip.decompress(local("behavioral/b09_1_2/MINUTE_DECOMPOSITION.json.gz")))["spot"][WIDTH]
    minute_grid={r["asof"]:r for r in minute_bars}
    prior=json.loads(gzip.decompress(local("behavioral/b09_1_4/MINUTE_MODEL_ROWS.json.gz")))[WIDTH]
    easing={r["asof"]:r["flow_features"]["decline_run"] for r in prior}
    old_f=json.loads(local("behavioral/b09_1/HISTORICAL_F.json"))
    residual={r["asof"]:r["F"]["residual"] for r in old_f}
    raw_d=json.loads(gzip.decompress(local("behavioral/b09_1_4/DAILY_ROWS.json.gz")))["spot"]["7d/30d"]["transitions"]
    raw_m=json.loads(gzip.decompress(local("behavioral/b09_1_4/MINUTE_TRANSITIONS.json.gz")))["spot"][WIDTH]
    transition_summary=json.loads(local("behavioral/b09_1_4/MINUTE_TRANSITION_SUMMARY.json"))["spot"][WIDTH]
    assert transition_summary["median_elapsed_minutes"]==150 and transition_summary["new_low_before_transition_count"]==497
    signal_rows=[]
    for row in original["rows"]:
        bar=candles[row["i"]]
        assert bar["open_utc"][:10]==row["date"]
        t=clock(bar["close_available_not_before_utc"])
        if row["d"]!=1 or t.isoformat() not in grid or t>=DEC03:
            continue
        iso=t.isoformat()
        archived=row["status"]
        label=s08_labels.get((row["date"],row["d"]))
        if label is None:
            label={"early":ERRORS[0],"normal":"normal","duplicate":"duplicate"}.get(archived)
        daily_row=grid[iso]
        minute=minute_grid.get(iso)
        assert daily_row["cutoff"]==iso
        signal_rows.append({"session_open_date":row["date"],"candidate_close_anchor":iso,"original_row_index":row["i"],
            "archived_status":archived,"archived_removed":row["removed"],"archived_normal_lead":row["early"],
            "original_label":label,"source_tier":"archived_replay_not_published",
            "daily_7d_30d":{k:daily_row[k] for k in ("RB","RS","I_pct","buy_change","sell_reduction_contribution","state")},
            "minute_15_exact":{k:minute[k] for k in ("RB","RS","state")} if minute else None,
            "daily_episode":relation(raw_d,t),"minute_episode":relation(raw_m,t),
            "conditions":{"RB_below_1":daily_row["RB"]<1,"RS_below_1":daily_row["RS"]<1,
                          "sell_easing":daily_row["state"]=="sell_easing",
                          "residual_nonpositive":residual[iso]<=0 if iso in residual else None,
                          "easing_run_zero":easing[iso]==0 if iso in easing else None},
            "same_time_canonical_publication":None})
    for record in signal_rows:
        cutoff=clock(record["candidate_close_anchor"])
        record["daily_flow_followup_10_sessions"]=followup(record["daily_episode"],cutoff,cutoff+timedelta(days=10))
    exact_min=sum(r["minute_15_exact"] is not None for r in signal_rows)
    coverage={"original_saved_rows":len(original["rows"]),
        "original_status_counts":dict(Counter(r["status"] for r in original["rows"])),
        "diagnostic_upward_signals_exact_daily_anchor":len(signal_rows),"exact_minute_state":exact_min,
        "exact_15min_residual":sum(r["conditions"]["residual_nonpositive"] is not None for r in signal_rows),
        "exact_15min_easing_run":sum(r["conditions"]["easing_run_zero"] is not None for r in signal_rows),
        "daily_episode_at_signal":sum(r["daily_episode"] is not None for r in signal_rows),
        "minute_episode_at_signal":sum(r["minute_episode"] is not None for r in signal_rows),
        "daily_followup_counts":dict(Counter(r["daily_flow_followup_10_sessions"] for r in signal_rows)),
        "diagnostic_label_counts":dict(Counter(r["original_label"] or "unresolved" for r in signal_rows)),
        "diagnostic_archived_removed":sum(r["archived_removed"] for r in signal_rows)}
    emit("SIGNAL_LINKS.json",signal_rows)
    emit("RESULTS.json",{"coverage":coverage,"shadow_flags_on_retained_labeled_replay":{key:shadow(signal_rows,key) for key in CONDITIONS},
        "existing_S08_short_direction_context":dict(Counter(r["model"] for r in previous_flags if r["type"]=="correct_short_direction_withheld")),
        "preserved_spot_15min_episode_summary":transition_summary,
        "independent_pairs":0,"actual_error_reduction":None,"actual_new_errors":None,"actual_normal_signal_loss":None,"actual_net_improvement":None,
        "fit_runs":0})
    emit("DEC03_OBSERVATION.json",{"scope":"observation_only","B09_1_4":json.loads(local("behavioral/b09_1_4/DEC03_OBSERVATION.json")),
        "forecast_scored":False})
    emit("SOURCE_MANIFEST.json",refs)
    print("PASS pinned 433 original rows, original JS blob, S08 adapter and duplicate diagnostic labels.")
    print(f"PASS {len(signal_rows)} upward replay cutoffs; no original publication or paired candidate actions.")
    print("PASS non-overwriting source links, historical observations only and December 3 separate.")


if __name__=="__main__":
    main()
