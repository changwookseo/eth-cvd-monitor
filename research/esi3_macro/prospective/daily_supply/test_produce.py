from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from daily_supply.produce import PROVENANCE, TOUCH, attach_outcomes
from store import Store


class ResearchDailyTest(unittest.TestCase):
    def test_research_cohort_and_completed_touch(self):
        start = datetime(2026, 12, 2, tzinfo=timezone.utc)
        seen = start + timedelta(minutes=10)
        end = start + timedelta(days=1)
        with TemporaryDirectory() as root:
            data = Path(root)
            store = Store(data / "ledger")
            key, _ = store.capture("forecast", b"{}", {
                "source": "fixture", "source_version": "fixture", "provenance": PROVENANCE,
                "publication_commit": "fixture", "first_remote_verified_at": seen.isoformat(),
                "origin_at": start.isoformat(), "input_cutoff_at": start.isoformat(),
                "generated_at": seen.isoformat(), "atr": 4, "levels": {"support": 100},
                "targets": [{"target_id": "support", "definition_id": TOUCH,
                             "horizon_days": 1, "end_at": end.isoformat()}],
            }, seen)
            def slot(cutoff):
                return store.snapshot(store.rows("receipts"), None, "daily_09_kst", cutoff,
                                      False, "daily", start)
            self.assertNotIn("macro_research_baseline_id", slot(start))
            self.assertEqual(slot(seen)["macro_research_baseline_id"], key)
            self.assertIsNone(slot(seen)["forecast_id"])
            candles = data / "binance_spot_daily.csv"
            candles.write_text("open_utc,close_available_not_before_utc,low,high\n")
            attach_outcomes(store, data, {"reset_utc": end.isoformat()}, "fixture", lambda: end)
            self.assertEqual(len(store.rows("receipts")), 1)
            candles.write_text(candles.read_text() + f"{start.isoformat()},{end.isoformat()},101,109\n")
            attach_outcomes(store, data, {"reset_utc": start.isoformat()}, "fixture", lambda: seen)
            self.assertEqual(len(store.rows("receipts")), 1)
            for _ in range(2):
                attach_outcomes(store, data, {"reset_utc": end.isoformat()}, "fixture", lambda: end)
            result, = [row for row in store.rows("receipts") if row["kind"] == "outcome"]
            self.assertTrue(result["meta"]["label"])
            self.assertEqual(result["meta"]["forecast_id"], key)
            store.audit()
