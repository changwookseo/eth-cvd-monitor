"""Audit stored S07 cases without rerunning their forecasts or selecting thresholds."""
from collections import Counter, defaultdict
from dataclasses import replace
from datetime import date, timedelta
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from types import ModuleType

HERE = Path(__file__).resolve().parent
SHOCK = HERE.parent
MACRO = SHOCK.parent / "esi3_macro"
RAW = MACRO / "m07_core_link/raw"
BASE = "50794434eb126288bce088aaf7ad01a787cd3b02"
SUPPLY = "dd3a3faf1e92b03f6e7b3c505fc43b28bc62498a"
WRAPPER = "research/esi3_macro/prospective/daily_supply/transition.py"
ORIGINAL = "6e9ac9e8b90464db083e6be163abe1b0096b1367"
sys.path[:0] = [str(SHOCK / "s06"), str(MACRO / "prospective")]
from bridge import Shock, dt, prepare


def read(path):
    return json.loads(path.read_bytes())


def transition_records():
    # Execute the saved label adapter, never a replacement classifier.
    code = subprocess.check_output(["git", "show", f"{SUPPLY}:{WRAPPER}"])
    adapter = ModuleType("archived_transition")
    exec(compile(code, WRAPPER, "exec"), adapter.__dict__)
    source = RAW / "STAGE3_EWMA_REPLAY.js"
    assert adapter.BASELINE_BLOB == ORIGINAL
    assert subprocess.check_output(["git", "hash-object", str(source)], text=True).strip() == ORIGINAL
    replay = adapter.replay(source.read_text(), RAW / "binance_spot_daily.csv", "2026-11-29")
    records = defaultdict(list)
    for old in read(RAW / "STAGE3_FILTER_REPLAY_20261201.json")["rows"]:
        day, direction = old["date"], old["d"]
        label = adapter.classify(replay, day, direction) if day >= "2025-01-01" else None
        records[day].append({"signal_day": day, "direction": direction,
                             "archived_filter_status": old["status"],
                             "archived_filter_removed": old["removed"],
                             "normal_early_lead": old["early"],
                             "label": label})
    provenance = {"source_commit": SUPPLY, "wrapper": WRAPPER, "wrapper_sha256": sha256(code).hexdigest(),
                  "ewma_blob": ORIGINAL, "definition": adapter.DEFINITION}
    return records, provenance


def event_links(panel, records):
    links = []
    for event in panel:
        origin = date.fromisoformat(event["join"]["eth3_origin_day"])
        close = dt(event["join"]["eth3_origin_cutoff"])
        release = dt(event["actual_release_at"])
        assert close <= release
        for gap in range(10):  # Origin day and preceding nine session dates, diagnostic only.
            for signal in records[(origin - timedelta(days=gap)).isoformat()]:
                links.append({"event": event["event_id"], "release_at": event["actual_release_at"],
                              "origin_close": event["join"]["eth3_origin_cutoff"],
                              "session_offset": gap, "original_forecast_id": event["join"]["canonical_forecast_id"],
                              "eligible_performance_pair": False, **signal})
    return links


def validate_lifecycle(raw, case, event):
    """Exercise the stored bridge on a real baseline with controlled evidence changes."""
    cutoff, expires = case["cutoff"], case["matures_at"]
    anchor = prepare(raw, "limited_reconstruction", cutoff, None)
    direction = anchor["eth3"]["direction"]["observed_direction"]
    assert direction in (-1, 1)
    shock = Shock(event["event_id"], event["actual_release_at"], None, cutoff, cutoff, expires,
                  sha256(raw).hexdigest(), -direction, 1.0, 1.0, prior_conflict=True,
                  evidence_tier="historical_completion_proxy")
    cases = [
        ("conflict", cutoff, shock, "delay_review", True),
        ("absorption", cutoff, replace(shock, absorption_observed=True), "resume_baseline_context", True),
        ("expiry", expires, shock, "unavailable_return_baseline", False),
        ("missing", cutoff, None, "unavailable_return_baseline", False),
    ]
    successes = {}
    for name, stamp, value, expected, alert in cases:
        out = prepare(raw, "limited_reconstruction", stamp, value)
        assert out["eth3"] == anchor["eth3"]
        assert out["target_adjustment"] is out["probability_adjustment"] is None
        assert all(out["variants"][candidate]["status"] == expected for candidate in "BCDEF")
        assert bool(out["variants"]["G"]["alert"]) == alert
        successes[name] = {"status_B_to_F": expected, "G_alert": alert, "baseline_preserved": True}
    return successes


def main():
    records, provenance = transition_records()
    panel = read(SHOCK / "s02/evidence_panel.json")
    by_event = {row["event_id"]: row for row in panel}
    rows = read(SHOCK / "s07/case_rows_s08.json")
    assert len({(row["event"], row["landmark_min"]) for row in rows}) == len(rows)
    assert all(row["early_error"] is None and row["no_transition_10d"] is None for row in rows)
    assert all(event["join"]["canonical_forecast_id"] is None for event in panel)
    links = event_links(panel, records)
    exact = [link for link in links if link["session_offset"] == 0]
    deltas = {}
    resume = []
    flags = []
    for model in "ABCDEFG":
        deltas[model] = {"early_error_reduced": None, "early_error_added": None,
                         "no_transition_10d_reduced": None, "no_transition_10d_added": None,
                         "error_reduction_rate": None, "verified_normal_transition_delays": None,
                         "correct_direction_withheld_proxy": 0}
        for row in rows:
            variant = row["variants"][model]
            ident = {"event": row["event"], "landmark_min": row["landmark_min"], "model": model,
                     "asof": row["cutoff"], "maturity": row["matures_at"]}
            if variant["correct_to_abstention"]:
                flags.append(ident | {"type": "correct_short_direction_withheld"})
                deltas[model]["correct_direction_withheld_proxy"] += 1
            if variant["status"] == "resume_baseline_context":
                resume.append(ident | {"baseline_direction": row["baseline_direction"]})
            if variant["alert"]:
                assert model == "G" and variant["output_direction"] == row["baseline_direction"]
                flags.append(ident | {"type": variant["alert"]})
    assert [deltas[x]["correct_direction_withheld_proxy"] for x in "ABCDEFG"] == [0, 0, 0, 2, 1, 0, 0]
    assert all(row["target_touch_baseline_shared"] for row in rows)
    case = next(row for row in rows if row["event"] == "PCE-2026-05-28" and row["landmark_min"] == 60)
    raw = (SHOCK / "s07/replays/PCE-2026-05-28.json").read_bytes()
    assert sha256(raw).hexdigest() == case["baseline_sha256"]
    contract = validate_lifecycle(raw, case, by_event[case["event"]])
    alert_events = {flag["event"] for flag in flags if flag["model"] == "G"}
    files = [SHOCK / "S00_RESEARCH_CANONICAL.md", SHOCK / "ESI3_INTEGRATION_CONTRACT.md",
             *sorted(SHOCK.glob("s0[1-7]/S0*_CHECKPOINT.json")),
             SHOCK / "s07/case_rows_s08.json", SHOCK / "s06/S07_ADMISSION.md", SHOCK / "s06/bridge.py",
             SHOCK / "s02/evidence_panel.json", RAW / "binance_spot_daily.csv",
             RAW / "STAGE3_EWMA_REPLAY.js", RAW / "STAGE3_FILTER_REPLAY_20261201.json"]
    report = {"base": BASE, "status": "NOT_PROVEN", "definition_source": provenance,
              "input_sha256": {str(f.relative_to(SHOCK.parent)): sha256(f.read_bytes()).hexdigest() for f in files},
              "independent_pairs": 0, "missing_rate": None, "eligible_labels_each_error": 0,
              "s07_case_rows": len(rows), "proximity_links": len(links),
              "exact_origin_links": len(exact), "exact_origin_events": len({x["event"] for x in exact}),
              "exact_origin_labels": dict(Counter(x["label"] or "unresolved" for x in exact)),
              "recent_window": "2025-01-01..2026-11-29",
              "variants": deltas, "historical_resume_contexts": resume,
              "controlled_lifecycle_checks": contract,
              "G_alert_landmarks": sum(flag["model"] == "G" for flag in flags),
              "G_alert_events": sorted(alert_events), "G_detected_risk": None, "G_false_alert_rate": None,
              "operational_candidates": [], "s09_started": False}
    for name, data in (("S08_RESULTS.json", report), ("case_links.json", links), ("case_flags.json", flags)):
        (HERE / name).write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    for key in ("status", "independent_pairs", "proximity_links", "exact_origin_links",
                "exact_origin_labels", "G_alert_landmarks", "controlled_lifecycle_checks"):
        print(f"{key} = {report[key]}")
    print("PASS: S07 D/E harm counts; G direction; bridge restores original fields; source hashes")


if __name__ == "__main__":
    main()
