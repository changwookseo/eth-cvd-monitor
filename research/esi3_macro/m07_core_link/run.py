"""Join archived ETH 3.0 inputs to the frozen M07 event phases without refitting."""
from collections import Counter
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from math import sqrt
from pathlib import Path
import subprocess
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RAW = HERE / "raw"
M07 = ROOT / "m07_event_validation"
DAY = timedelta(days=1)
THRESHOLD = .1


def read(path):
    return json.loads(path.read_bytes())


def write(file, data):
    (HERE / file).write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def ts(value):
    parsed = datetime.fromisoformat(value)
    assert parsed.utcoffset() == timedelta(0)
    return parsed


def boundary(origin, days=1):
    return datetime.fromisoformat(origin).replace(tzinfo=timezone.utc) + days * DAY


def original_sources():
    refs = read(HERE / "original_sources.json")
    for file, source in refs["sources"].items():
        assert sha256((RAW / file).read_bytes()).hexdigest() == source["sha256"]
    archive_review = []
    rates = {}
    for path in sorted((RAW / "github").glob("artifacts-*.json")):
        meta, = read(path)["artifacts"]
        identifier = meta["id"]
        body = RAW / "artifacts" / f"{identifier}.zip"
        assert "sha256:" + sha256(body.read_bytes()).hexdigest() == meta["digest"]
        with ZipFile(body) as saved:
            member, = saved.namelist()
            record = json.loads(saved.read(member))
        this = {
            "artifact_id": identifier, "run": meta["workflow_run"]["id"], "sha256": meta["digest"],
            "head_commit": meta["workflow_run"]["head_sha"], "origin": record["date"],
            "asof_boundary": record["available_utc"], "generated_at": meta["created_at"],
            "status": record["status"], "final_prediction": record.get("final_prediction"),
            "exact_original_rowwise_historical_panel": False,
        }
        a_to_d = record.get("part6", {}).get("original_ABCD_audit")
        e_to_h = record.get("part6", {}).get("original_EFGH_audit")
        if a_to_d and e_to_h:
            originals = {}
            for horizon, rows in a_to_d.items():
                originals[horizon] = {f'{r["side"]}:{r["model"]}': r["original"]["p"] for r in rows}
                originals[horizon].update({f'{r["side"]}:{r["model"]}': r["original"] for r in e_to_h[horizon]})
            this["archived_original_probability_count"] = sum(map(len, originals.values()))
            values = {"source_artifact": identifier, "origin": record["date"],
                      "asof_boundary": record["available_utc"], "target_prices": record["part6"]["targets"],
                      "original_a_to_h": originals}
            if record["date"] in rates:
                assert rates[record["date"]]["original_a_to_h"] == originals
            rates.setdefault(record["date"], values)
        archive_review.append(this)
    live = read(RAW / "ETH_ESI3_DATA_RECOVERY_20261202.json")
    return archive_review, rates, live["daily_model"]


def verify_replay(origins):
    archived = read(RAW / "STAGE3_FILTER_REPLAY_20261201.json")["rows"]
    raw = subprocess.check_output(["node", str(HERE / "replay_original.js")], input=json.dumps(origins).encode())
    result = json.loads(raw)
    index = {(r["date"], r["d"]): r for r in archived}
    restored = {(item["date"], item["d"]): item for row in result["rows"] for item in row["rows"]}
    assert len(archived) == len(index) == len(restored) == 433
    assert set(index) == set(restored)
    for key, archived_item in index.items():
        p = restored[key]
        old_status = archived_item["status"]
        assert p["early"] == archived_item["early"]
        assert p["status"] == (old_status if old_status in ("normal", "duplicate") else "error")
    controls = {"archived_signals": len(index), "exact_date_direction": len(restored),
                "early_flag_agreement": len(restored), "three_class_status_agreement": len(restored),
                "prefix_origins": result["prefixChecks"]}
    return result, index, restored, controls


def make_phases():
    leads = read(M07 / "02_lead/lead.json") + read(M07 / "02_lead/supplement.json")
    pre = {r["id"]: r["lead"]["pre"]["bar_boundary"] for r in leads}
    shocks = read(M07 / "04_shock/shock.json")
    resets = {r["id"]: r for r in read(M07 / "05_reset/reset.json")}
    assert len(shocks) == len(pre) == len(resets) == 48
    assert len({r["event_at"][:10] for r in shocks}) == 33
    phase_rows = []
    for row in shocks:
        code = row["id"]
        event = ts(row["event_at"])
        cutoffs = {
            "pre": ts(pre[code]),
            "post_5m": ts(row["windows"]["5"]["end_boundary"]),
            "reset_kst_09": ts(resets[code]["reset_at"]),
        }
        assert cutoffs["pre"] < event < cutoffs["post_5m"] < cutoffs["reset_kst_09"]
        for phase, cutoff in cutoffs.items():
            origin = (cutoff.date() - DAY).isoformat()
            assert boundary(origin) <= cutoff < boundary(origin, 2)
            feature = None
            if phase != "pre":
                stamp = ts(row["windows"]["5"]["end_boundary"])
                assert stamp <= cutoff
                feature = {"first_5m_percent": row["windows"]["5"]["move_percent"], "available_not_before": stamp.isoformat()}
            phase_rows.append({"id": code, "event_at": event.isoformat(), "scope": row["scope"],
                               "phase": phase, "cutoff": cutoff.isoformat(), "origin": origin, "macro_response": feature})
    return phase_rows


def likelihood_ci(k, n):
    if not n:
        return None
    z = 1.959963984540054
    rate = k / n
    middle = (rate + z*z/(2*n)) / (1+z*z/n)
    radius = z*sqrt(rate*(1-rate)/n + z*z/(4*n*n))/(1+z*z/n)
    return [max(0, middle-radius), min(1, middle+radius)]


def join():
    phase_rows = make_phases()
    origins = sorted({x["origin"] for x in phase_rows})
    replay, index, restored, controls = verify_replay(origins)
    artifacts, original_a_to_h, limited_output = original_sources()
    targets = {r["date"]: r for r in read(RAW / "PART6_1_TARGET_LEVELS_20261201.json")["rows"]}
    states = {r["date"]: {k: r[k] for k in ("dir", "state", "age")}
              for r in read(RAW / "PART5_2_STATE_SIGNAL_JOIN_20261201.json")["rows"]}
    signals = {r["date"]: r["direction"] for r in replay["signals"]}
    history = (RAW / "binance_spot_daily.csv").read_text().strip().splitlines()[-1][:10]
    outcome_labels = {}
    for r in phase_rows:
        origin = r["origin"]
        direction = signals.get(origin)
        selected = index.get((origin, direction))
        reconstructed = restored.get((origin, direction))
        target = targets.get(origin)
        baseline = {
            "daily_availability_boundary": boundary(origin).isoformat(), "archived_observed_state": states.get(origin),
            "archived_target_levels": {"up": target["up"], "down": target["down"], "priorNearest": target["priorNearest"]}
            if target else None,
            "exact_final_direction_prediction": None, "exact_same_origin_a_to_h": None,
            "retrospective_a_to_h_audit_reference_if_same_origin": original_a_to_h.get(origin),
            "ewma_candidate_direction": direction,
            "ewma_source": "saved_original_candidate" if selected else "prefix_checked_original_formula" if direction else None,
        }
        shock = (r["macro_response"] or {}).get("first_5m_percent")
        alert = (shock * direction < 0 and abs(shock) >= THRESHOLD) if direction and shock is not None else None
        r.update(eth3_baseline=baseline, macro_auxiliary={"shock_conflict_alert": alert, "threshold_percent": THRESHOLD,
                                                         "prediction_adjustment": None})
        if not direction or origin in outcome_labels:
            continue
        mature = boundary(origin, 11) <= boundary(history)
        matching = [obs for obs in replay["transitions"] if obs["direction"] == direction
                    and boundary(origin) < boundary(obs["confirmed"]) <= boundary(origin, 11)]
        same_day = any(obs["confirmed"] == origin and obs["direction"] == direction for obs in replay["transitions"])
        outcome_labels[origin] = {
            "origin": origin, "direction": direction, "matures_at": boundary(origin, 11).isoformat(),
            "mature": mature, "original_saved_status": selected["status"] if selected else None,
            "original_saved_early": selected["early"] if selected else None,
            "original_replay_matched_event": reconstructed["event"] if reconstructed else None,
            "same_direction_confirmed_at_origin_boundary": same_day,
            "next_10d_confirmed_matching_direction": matching if mature else None,
            "no_matching_confirmation_next_10d": not matching if mature else None,
        }
    coverage, comparison = {}, {}
    for phase in ("pre", "post_5m", "reset_kst_09"):
        rows = [r for r in phase_rows if r["phase"] == phase]
        coverage[phase] = {"event_rows": len(rows), "distinct_origins": len({r["origin"] for r in rows}),
                           **{field: sum(r["eth3_baseline"][field] is not None for r in rows)
                              for field in ("archived_observed_state", "archived_target_levels", "ewma_candidate_direction",
                                            "exact_final_direction_prediction", "exact_same_origin_a_to_h")}}
        for scope in ("core", "fomc_extended", "all"):
            # One event reference per original signal and phase. If a confirmation has already
            # occurred at the origin boundary, exclude it from this forward comparison.
            unique = {}
            for r in rows:
                label = outcome_labels.get(r["origin"])
                if (scope != "all" and r["scope"] != scope) or not label or not label["mature"]:
                    continue
                if label["same_direction_confirmed_at_origin_boundary"]:
                    continue
                unique.setdefault(r["origin"], r)
            eligible = []
            last = ""
            for origin, r in sorted(unique.items()):
                label = outcome_labels[origin]
                if r["cutoff"] >= last:
                    eligible.append(r)
                    last = label["matures_at"]
            alerts = [r for r in eligible if r["macro_auxiliary"]["shock_conflict_alert"] is True]
            errors = sum(outcome_labels[r["origin"]]["no_matching_confirmation_next_10d"] for r in eligible)
            error_alerts = sum(outcome_labels[r["origin"]]["no_matching_confirmation_next_10d"] for r in alerts)
            comparison[f"{phase}:{scope}"] = {
                "mature_unique_candidates_after_same_boundary_exclusion": len(unique),
                "nonoverlap_n": len(eligible), "origin_ids": [r["origin"] for r in eligible],
                "baseline_no_confirmation_n": errors, "baseline_no_confirmation_rate_ci95_descriptive": likelihood_ci(errors, len(eligible)),
                "alerts_n": len(alerts), "alert_origin_ids": [r["origin"] for r in alerts],
                "no_confirmation_alerts": error_alerts, "confirmed_signal_alerts": len(alerts) - error_alerts,
                "archived_normal_alerts": sum(outcome_labels[r["origin"]]["original_saved_status"] == "normal" for r in alerts),
                "archived_early_normal_origins": sum(bool(outcome_labels[r["origin"]]["original_saved_early"]) for r in eligible),
                "scope": "descriptive_reused_original_ewma_candidates_not_final_forecasts",
            }
    result = {"events": 48, "event_days": 33, "tri_phase_rows": len(phase_rows), "coverage": coverage,
              "ewma_validation": controls, "attached_unique_ewma_origins": len(outcome_labels),
              "archived_ah_origin_dates": sorted(original_a_to_h), "archive_runs_reviewed": len(artifacts),
              "original_final_forecast_and_matched_a_to_h_sample_n": 0, "new_independent_n": 0,
              "incremental_explanatory_power": None, "reason": "No exact final direction/A–H event-origin panel or same-cutoff ETH-only refresh; reused exploratory EWMA labels do not identify a macro effect.",
              "descriptive_signal_comparison": comparison}
    write("phase_rows.json", phase_rows)
    write("outcome_labels.json", outcome_labels)
    write("archival_review.json", {"runs": artifacts, "original_archived_a_to_h": original_a_to_h,
                                   "out_of_cohort_limited_reconstruction": limited_output})
    write("reproduction.json", replay)
    write("summary.json", result)
    inputs = [M07 / r for r in ("02_lead/lead.json", "02_lead/supplement.json", "04_shock/shock.json", "05_reset/reset.json")]
    inputs += [HERE / "original_sources.json", *(p for p in RAW.rglob("*") if p.is_file())]
    write("input_manifest.json", {str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest() for p in sorted(inputs)})
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    join()
