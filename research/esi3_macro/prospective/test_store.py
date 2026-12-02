import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from store import DAY, Store, timestamp
from collect import fetch_due_statement

UTC = timezone.utc
T0 = datetime(2026, 12, 1, tzinfo=UTC)
B = {"source": "https://example.invalid/verified", "source_version": "fixed"}
RAW = b'{"fixture":true}'


class CaptureTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = Store(Path(self.temp.name) / "ledger")

    def add(self, kind, meta, seen=T0, payload=RAW):
        with self.store.locked():
            return self.store.capture(kind, payload, B | meta, seen)

    def seals(self, time):
        with self.store.locked():
            return self.store.seal(time)

    def forecast(self, seen=T0):
        return self.add("forecast", {
            "provenance": "original", "original_qualification_evidence": "fixture operator proof", "origin_at": T0.isoformat(), "input_cutoff_at": T0.isoformat(),
            "generated_at": T0.isoformat(), "targets": [
                {"target_id": "t", "definition_id": "fixed-v1", "horizon_days": h,
                 "end_at": (T0+h*DAY).isoformat()} for h in (1, 3, 7, 10, 30)],
        }, seen)[0]

    def test_reuse_keeps_first_seen_and_exact_raw_bytes(self):
        key, first = self.add("market", {"observed_at": T0.isoformat()})
        same, second = self.add("market", {"observed_at": T0.isoformat(), "source_version": "later"}, T0+DAY)
        self.assertTrue(first)
        self.assertFalse(second)
        self.assertEqual(key, same)
        item = self.store.get(key)
        self.assertEqual(item["first_seen_at"], T0.isoformat())
        self.assertEqual((self.store.root / "objects" / item["sha256"]).read_bytes(), RAW)

    def test_late_daily_original_preserved_without_backfilling(self):
        self.seals(T0)
        new = self.forecast(T0+timedelta(minutes=1))
        result = self.seals(T0+timedelta(minutes=2))
        slot, = self.store.rows("slots")
        self.assertIsNone(slot["forecast_id"])
        self.assertTrue(result["daily_issued"][0]["first_seen_after_slot"])
        self.assertEqual(result["daily_issued"][0]["forecast_id"], new)

    def test_scheduled_slots_and_breaking_slots_and_causal_evidence(self):
        release = T0 + DAY*7
        times = {"event_type": "scheduled", "event_id": "scheduled", "scheduled_at": release.isoformat()}
        self.add("event", times)
        original = self.forecast()
        valid = self.store.get(original)["meta"]
        self.add("forecast", valid | {"source": "https://example.invalid/late"},
                 release+timedelta(minutes=6), b"late")
        self.add("market", {"observed_at": T0.isoformat()}, T0, b"before")
        self.add("market", {"observed_at": release.isoformat()}, release, b"after")
        self.add("event", times | {"release_at": release.isoformat(), "release_evidence": "official", "actual": 2},
                 release, b"release")
        self.add("event", {"event_type": "breaking", "event_id": "breaking", "release_at": release.isoformat(),
                           "release_evidence": "timestamped"}, release, b"breaking")
        self.seals(release+DAY)
        slots = self.store.rows("slots")
        actual = [s for s in slots if s["event_id"] == "scheduled" and s["basis"] == "actual"]
        self.assertEqual(len(actual), 12)
        pre = next(s for s in actual if s["phase"] == "pre")
        self.assertTrue(pre["strict_before"])
        self.assertEqual(pre["market_observations"][B["source"]]["age_seconds"], 7*86400)
        self.assertEqual(len(pre["macro_auxiliary"]["event_evidence_ids_asof"]), 1)
        post = next(s for s in actual if s["phase"] == "plus_5m")
        self.assertTrue(post["market_observations"])
        reset = next(s for s in actual if s["phase"] == "reset_09_kst")
        for slot in (pre, post):
            self.assertEqual(slot["eth_only_forecast_id"], original)
            self.assertEqual(slot["macro_auxiliary"]["same_forecast_id"], original)
        self.assertNotEqual(reset["eth_only_forecast_id"], original)
        self.assertIn(B["source"], post["raw_market_response"]["matched_raw_observations"])
        self.assertEqual(len(post["macro_auxiliary"]["event_evidence_ids_asof"]), 2)
        self.assertEqual(len([s for s in slots if s["event_id"] == "breaking"]), 6)
        self.store.audit()

    def test_outcome_maturity_for_all_horizons_and_idempotence(self):
        f = self.forecast()
        for h in (1, 3, 7, 10, 30):
            end = T0 + DAY*h
            data = {"forecast_id": f, "target_id": "t", "definition_id": "fixed-v1", "horizon_days": h,
                    "end_at": end.isoformat(), "label_available_at": end.isoformat(), "label": h % 2,
                    "label_evidence": "verified-upstream"}
            with self.assertRaises(ValueError):
                self.add("outcome", data, end-timedelta(seconds=1))
            self.assertTrue(self.add("outcome", data, end)[1])
            self.assertFalse(self.add("outcome", data, end+DAY)[1])
            with self.assertRaises(ValueError):
                self.add("outcome", data | {"label": 2}, end+DAY)
        self.assertEqual(len(self.seals(T0+DAY*30)["outcome_links"]), 5)

    def test_after_maturity_capture_not_eligible_for_linkage(self):
        f = self.forecast(T0 + DAY)
        end = T0 + DAY
        with self.assertRaisesRegex(ValueError, "forecast first observed"):
            self.add("outcome", {"forecast_id": f, "target_id": "t", "definition_id": "fixed-v1", "horizon_days": 1,
                                 "end_at": end.isoformat(), "label_available_at": (end + DAY).isoformat(),
                                 "label": 1, "label_evidence": "verified"}, end + DAY)

    def test_future_and_unknown_expectation_rejected(self):
        with self.assertRaises(ValueError):
            self.add("market", {"observed_at": (T0+DAY).isoformat()})
        with self.assertRaises(ValueError):
            self.add("event", {"event_type": "scheduled", "event_id": "x",
                               "scheduled_at": (T0+DAY).isoformat(), "expected": 4})
        with self.assertRaises(ValueError):
            self.add("forecast", {"provenance": "reconstructed", "origin_at": T0.isoformat(),
                                  "input_cutoff_at": T0.isoformat(), "generated_at": T0.isoformat()})

    @patch("collect.urlopen")
    def test_automatic_adapter_skips_before_release(self, fetch):
        self.add("event", {"event_type": "scheduled", "event_id": "fomc-2026-12-09-statement",
                           "scheduled_at": (T0+DAY).isoformat()})
        fetch_due_statement(self.store, T0)
        fetch.assert_not_called()


if __name__ == "__main__":
    unittest.main()
