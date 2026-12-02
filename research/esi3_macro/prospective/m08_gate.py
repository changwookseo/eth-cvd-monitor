"""Read-only prospective admission check. It cannot start M08."""
import json
from datetime import timedelta
from pathlib import Path

from collect import HERE, now
from store import Store, midnight, timestamp

VERSION = "M08_ENTRY_V1_20261202"
FREEZE = timestamp("2026-12-02T19:36:00Z")
MIN_INDEPENDENT = 30
MAX_MISSING = 0.10
MARKET_AGE = 900
PRIMARY = ("pre", "plus_5m", "reset_09_kst")
CONTEXT = ("minus_7d", "minus_3d", "minus_1d", "minus_4h", "minus_1h")
TOUCH = "esi3_limited_part6_touch_atr025"
TRANSITION = "esi3_ewma_reversal_10d"


def gate(receipts, slots, clock):
    events, forecasts, evidence, labels, settled = {}, {}, {}, set(), {}
    for row in receipts:
        meta, kind = row["meta"], row["kind"]
        if kind == "event" and meta["event_type"] == "scheduled":
            old = events.get(meta["event_id"])
            if not old or (bool(meta.get("release_at")), row["first_seen_at"]) > (
                    bool(old["meta"].get("release_at")), old["first_seen_at"]):
                events[meta["event_id"]] = row
        elif kind == "forecast" and meta.get("provenance") == "macro_research_limited":
            forecasts[row["id"]] = meta
        elif kind == "market":
            evidence[row["id"]] = meta
        elif kind == "outcome":
            labels.add((meta["forecast_id"], meta["target_id"], meta["definition_id"],
                        meta["horizon_days"]))
            settled.setdefault(meta["forecast_id"], set()).add(meta["definition_id"])
    indexed = {(row["event_revision_id"], row["phase"]): row for row in slots
               if row["basis"] == "actual"}

    def market_ready(slot):
        return any(0 <= item["age_seconds"] <= MARKET_AGE
                   and evidence.get(item["receipt_id"], {}).get("observed_at")
                   for item in slot["market_observations"].values())

    def score(row):
        meta = row["meta"]
        anchor = timestamp(meta.get("release_at") or meta["scheduled_at"])
        result = {"event_id": meta["event_id"], "cluster": meta.get("cluster_id") or meta["event_id"],
                  "anchor_utc": anchor.isoformat(), "phase_controls": {}}
        if not meta.get("release_at"):
            result["state"] = "missing_verified_release"
            return result
        if midnight(anchor) + timedelta(days=1) > clock:
            result["state"] = "pending_reset"
            return result
        linked = {}
        for phase in (*CONTEXT, *PRIMARY):
            slot = indexed.get((row["id"], phase))
            if (not slot or not market_ready(slot)
                    or (phase == "plus_5m" and not
                        slot.get("raw_market_response", {}).get("matched_raw_observations"))):
                continue
            event_evidence = slot["macro_auxiliary"]["event_evidence_ids_asof"]
            if not event_evidence or (phase in PRIMARY[1:] and row["id"] not in event_evidence):
                continue
            ident = slot.get("macro_research_baseline_id")
            if ident in forecasts:
                linked[phase] = ident
        result["phase_controls"] = {phase: {"eth_only": linked[phase], "macro_context": linked[phase]}
                                    for phase in PRIMARY if phase in linked}
        result["missing_primary"] = [phase for phase in PRIMARY if phase not in linked]
        result["missing_context"] = [phase for phase in CONTEXT if phase not in linked]
        if result["missing_primary"] or result["missing_context"]:
            result["state"] = "missing_observation_or_comparable_baseline"
            return result
        ids = set(linked[phase] for phase in PRIMARY)
        deadlines = []
        required = set()
        for ident in ids:
            for target in forecasts[ident]["targets"]:
                if target["definition_id"] == TOUCH:
                    required.add((ident, target["target_id"], TOUCH, target["horizon_days"]))
                    deadlines.append(timestamp(target["end_at"]))
        if len(required) != 6 * len(ids):
            result["state"] = "missing_target_definitions"
            return result
        result["window_start"] = (anchor - timedelta(days=7)).isoformat()
        result["window_end"] = max(deadlines).isoformat()
        result["forecast_ids"] = sorted(ids)
        result["transition_linked"] = any(TRANSITION in settled.get(ident, ()) for ident in ids)
        if required <= labels and max(deadlines) <= clock:
            result["state"] = "complete"
        elif clock <= max(deadlines) + timedelta(days=2):
            result["state"] = "pending_maturity_or_label_grace"
        else:
            result["state"] = "missing_mature_labels"
        return result

    rows = [score(row) for row in events.values()
            if FREEZE <= timestamp(row["meta"].get("release_at") or row["meta"]["scheduled_at"]) <= clock]
    # Earliest-finish selection gives the maximal count of disjoint time windows
    # before the additional forecast/cluster exclusions.
    clusters, samples, controls = set(), [], set()
    for row in sorted((r for r in rows if r["state"] == "complete"),
                      key=lambda r: (r["window_end"], r["event_id"])):
        if (row["cluster"] in clusters or controls.intersection(row["forecast_ids"])
                or (samples and row["window_start"] <= samples[-1]["window_end"])):
            continue
        samples.append(row)
        clusters.add(row["cluster"])
        controls.update(row["forecast_ids"])
    eligible = [r for r in rows if not r["state"].startswith("pending_")]
    missing = sum(r["state"] != "complete" for r in eligible)
    rate = missing / len(eligible) if eligible else None
    transitions = sum(row["transition_linked"] for row in samples)
    ready = len(samples) >= MIN_INDEPENDENT and rate is not None and rate <= MAX_MISSING
    return {
        "policy": VERSION, "ready_for_manual_review": ready, "m08_started": False,
        "minimum_independent_events": MIN_INDEPENDENT, "maximum_missing_fraction": MAX_MISSING,
        "independent_complete_events": len(samples), "selected_events": [r["event_id"] for r in samples],
        "eligible_events_for_missingness": len(eligible), "missing_events": missing,
        "missing_fraction": rate, "pending_events": len(rows) - len(eligible),
        "independent_events_with_10d_label": transitions,
        "transition_analysis_ready": ready and transitions >= MIN_INDEPENDENT,
        "direction_3d": "unlinked", "events": sorted(rows, key=lambda r: r["event_id"]),
    }


if __name__ == "__main__":
    store = Store(HERE / "ledger")
    status = gate(store.rows("receipts"), store.rows("slots"), now())
    body = json.dumps(status, ensure_ascii=False, indent=2) + "\n"
    path = Path(HERE / "daily_supply" / "M08_ENTRY_STATUS.json")
    if not path.exists() or path.read_text() != body:
        path.write_text(body)
    print(json.dumps({"m08_gate": status}))
