"""Regression coverage for prospective admission only."""
from datetime import timedelta
import unittest

from m08_gate import CONTEXT, FREEZE, PRIMARY, TOUCH, gate


class AdmissionTest(unittest.TestCase):
    def test_independent_mature_cohort_and_missing_rate(self):
        rows, slots = [], []
        for i in range(30):
            release = FREEZE + timedelta(days=8+40*i)
            event, forecast, market = (f"{kind}-{i}" for kind in ("e", "f", "m"))
            targets = [{"target_id": side, "horizon_days": days, "definition_id": TOUCH,
                        "end_at": (release+timedelta(days=days)).isoformat()}
                       for side in ("support", "resistance") for days in (1, 7, 30)]
            rows.extend([
                {"id": event, "kind": "event", "first_seen_at": release.isoformat(), "meta": {
                    "event_type": "scheduled", "event_id": event, "release_at": release.isoformat()}},
                {"id": forecast, "kind": "forecast", "meta": {
                    "provenance": "macro_research_limited", "targets": targets}},
                {"id": market, "kind": "market", "meta": {"observed_at": release.isoformat()}},
            ])
            rows.extend({"kind": "outcome", "meta": t | {"forecast_id": forecast}} for t in targets)
            slots.extend({"event_revision_id": event, "phase": phase, "basis": "actual",
                          "market_observations": {"source": {"receipt_id": market, "age_seconds": 0}},
                          "raw_market_response": {"matched_raw_observations": {"source": True}},
                          "macro_auxiliary": {"event_evidence_ids_asof": [event]},
                          "macro_research_baseline_id": forecast} for phase in (*CONTEXT, *PRIMARY))
        clock = FREEZE + timedelta(days=1300)
        ready = gate(rows, slots, clock)
        self.assertTrue(ready["ready_for_manual_review"])
        self.assertEqual(ready["independent_complete_events"], 30)
        self.assertFalse(ready["m08_started"])
        self.assertFalse(ready["transition_analysis_ready"])
        for i in range(4):
            rows.append({"id": f"missing-{i}", "kind": "event", "first_seen_at": FREEZE.isoformat(),
                         "meta": {"event_type": "scheduled", "event_id": f"missing-{i}",
                                  "scheduled_at": (FREEZE+timedelta(days=1)).isoformat()}})
        self.assertFalse(gate(rows, slots, clock)["ready_for_manual_review"])
        rows[0]["meta"]["cluster_id"] = "shared"
        next_event = next(row for row in rows if row.get("id") == "e-1")
        next_event["meta"]["cluster_id"] = "shared"
        self.assertEqual(gate(rows, slots, clock)["independent_complete_events"], 29)

    def test_empty_cohort_is_not_a_zero_missing_rate(self):
        status = gate([], [], FREEZE)
        self.assertIsNone(status["missing_fraction"])
        self.assertFalse(status["ready_for_manual_review"])
