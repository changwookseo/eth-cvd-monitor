"""Boundary checks for behavioral observation functions."""
from datetime import timedelta
import unittest

from calculate import a_reference, b_rsi, c_rebound, d_trend, e_diffusion, g_alert, stamp


class ObservationsTest(unittest.TestCase):
    def test_latest_equal_peak_and_partial_rebound(self):
        initial = stamp("2026-10-01T00:00:00+00:00")
        window = [
            {"end":initial+timedelta(days=i),"high":20 if i in (10,27) else 19,"close":10,
             "low":9,"buy":10,"sell":3} for i in range(30)
        ]
        window[-1]["close"] = 11
        peak, reference = a_reference(window,window[-1]["end"])
        self.assertEqual(peak,27)
        self.assertEqual(reference["hours_since_peak_bar_close"],48)
        self.assertEqual(c_rebound(window,peak)["rebound_count"],1)
        self.assertTrue(c_rebound(window,peak)["rebound_active"])
        self.assertIsNone(c_rebound(window,peak)["spot_flow_delta_eth_per_bar"])

    def test_rsi_exit_and_missing_fgi(self):
        current = b_rsi([32,29,28,30])
        self.assertTrue(current["exit_oversold"])
        self.assertEqual(current["oversold_run"],0)
        self.assertIsNone(current["fgi_change"])

    def test_native_snapshot_and_article_deduplication(self):
        cutoff = stamp("2026-10-05T00:00:00+00:00")
        record = {"effective_at":"2026-10-01T00:00:00+00:00","first_seen_at":"2026-10-02T00:00:00+00:00",
                  "source_sha256":"synthetic","trend_age":0,"canonical_story_id":"s1","independent_publisher_id":"p1"}
        future = record | {"first_seen_at":"2026-10-06T00:00:00+00:00","canonical_story_id":"s2",
                           "independent_publisher_id":"p2"}
        self.assertEqual(d_trend(record,cutoff)["trend_age"],0)
        self.assertIsNone(d_trend(future,cutoff)["trend_age"])
        articles = [record,record|{"independent_publisher_id":"syndication"},future]
        self.assertEqual(e_diffusion(articles,None,cutoff,cutoff-timedelta(days=10))["deduplicated_source_count_asof"],1)
        self.assertIsNone(e_diffusion()["deduplicated_source_count_asof"])
        self.assertIsNone(g_alert({"rebound_count":1},{"residual":0.1})["alert"])


if __name__ == "__main__":
    unittest.main()
