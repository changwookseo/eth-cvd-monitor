import csv
from datetime import datetime, timezone
import json
import unittest

import numpy as np

from run import HERE, DAY, pair, observations, M03, load
from statistics_m04 import correlations, holm, nonoverlap, correlation_result


class M04Tests(unittest.TestCase):
    def test_correlation_definitions_and_constant_guard(self):
        estimates = correlations(np.array([1, 2, 3, 4]), np.array([1, 4, 9, 16]))
        self.assertLess(estimates[0], 1)
        self.assertAlmostEqual(estimates[1], 1)
        estimates = correlations(np.arange(5), np.ones(5))
        self.assertTrue(np.isnan(estimates).all())
        self.assertEqual(correlation_result([], [], 7)["status"], "insufficient_pairs")

    def test_holm_monotone_and_bounded(self):
        rows = [{"pearson": {"p_block_approx": p}} for p in (.01, .02, .5)]
        self.assertEqual(holm(rows), 3)
        self.assertEqual([r["pearson"]["p_holm"] for r in rows], [.03, .04, .5])

    def test_disjoint_intervals_and_lag_boundaries(self):
        intervals = [{"day": str(i), "support_start": a, "support_end": b}
                     for i, (a, b) in enumerate(((0, 3), (2, 4), (3, 5), (4, 7)))]
        self.assertEqual([r["day"] for r in nonoverlap(intervals)], ["0", "2"])
        t = datetime(2026, 6, 6, tzinfo=timezone.utc)
        prices = {t + DAY * i: 100 + i for i in range(-10, 11)}
        obs = {"day": "2026-06-05", "anchor": t, "id": "test", "exposure_days": 1, "x": 2}
        after = pair(obs, prices, 3)
        before = pair(obs, prices, -3)
        self.assertEqual(after["eth_start"], (t + DAY * 2).isoformat())
        self.assertEqual(before["eth_end"], (t - DAY * 3).isoformat())
        with self.assertRaises(AssertionError):
            pair(obs, prices, 1, 3)

    def test_actual_events_are_not_reused(self):
        sources, _ = observations(load(M03 / "a_daily.json"), load(M03 / "a_economic_events.json"),
                                  load(M03 / "c_surprises.json"))
        for rows in sources.values():
            self.assertEqual(len(rows), len({r["id"] for r in rows}))
        self.assertEqual(len(sources["CPI:release"]), 6)
        self.assertEqual(len(sources["DXY:1"]), 0)

    def test_archived_join_has_safe_timing_and_distinct_origins(self):
        rows = json.loads((HERE / "e_exploratory_rows.json").read_text())
        result = json.loads((HERE / "summary.json").read_text())
        validation = [r for r in rows if r["partition"] == "validation"]
        training = [r for r in rows if r["partition"] == "training"]
        self.assertEqual(len({r["day"] for r in rows}), len(rows))
        self.assertTrue(all(a["exit"] <= b["entry"] for a, b in zip(rows, rows[1:])))
        self.assertTrue(all(r["macro_cutoff"] <= r["signal"] < r["entry"] < r["exit"] for r in rows))
        self.assertLess(max(r["exit"] for r in training), result["exploratory_e"]["train_labels_mature_before"])
        self.assertLess(result["exploratory_e"]["train_labels_mature_before"], min(r["signal"] for r in validation))
        self.assertIsNone(result["a_to_h"]["paired_brier_delta"])
        states = json.loads((HERE / "state_asof_join.json").read_text())
        with (HERE / "correlation_pairs.csv").open() as f:
            for row in csv.DictReader(f):
                if row["stage"] == "D":
                    self.assertLess(states[row["day"]]["earliest_close_boundary"], row["anchor"])


if __name__ == "__main__":
    unittest.main()
