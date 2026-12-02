"""Verify the linked panel's gates and archived evidence boundaries."""
import unittest
from collections import Counter
from run import HERE, read, ts


class LinkageChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read(HERE / "phase_rows.json")
        cls.labels = read(HERE / "outcome_labels.json")
        cls.summary = read(HERE / "summary.json")

    def test_three_phases_and_timestamp_guards(self):
        self.assertEqual(len(self.rows), 144)
        self.assertEqual(set(Counter(r["id"] for r in self.rows).values()), {3})
        self.assertTrue(all(ts(r["eth3_baseline"]["daily_availability_boundary"]) <= ts(r["cutoff"]) for r in self.rows))
        for r in self.rows:
            if r["phase"] == "pre":
                self.assertLess(ts(r["cutoff"]), ts(r["event_at"]))
                self.assertIsNone(r["macro_response"])
            else:
                self.assertLessEqual(ts(r["macro_response"]["available_not_before"]), ts(r["cutoff"]))
            self.assertNotIn("no_matching_confirmation_next_10d", r["eth3_baseline"])

    def test_signal_replay_and_distinct_labels(self):
        self.assertEqual(self.summary["ewma_validation"]["exact_date_direction"], 433)
        self.assertEqual(len(self.summary["ewma_validation"]["prefix_origins"]), 64)
        self.assertEqual(len(self.labels), 12)
        same = self.labels["2026-11-05"]
        self.assertTrue(same["same_direction_confirmed_at_origin_boundary"])
        self.assertTrue(same["no_matching_confirmation_next_10d"])
        self.assertTrue(all(r["mature"] for r in self.labels.values()))

    def test_macro_comparisons_never_reuse_marked_origins(self):
        for sample in self.summary["descriptive_signal_comparison"].values():
            origins = sample["origin_ids"]
            self.assertEqual(len(origins), len(set(origins)))
            self.assertEqual(len(origins), sample["nonoverlap_n"])
            self.assertFalse(any(self.labels[d]["same_direction_confirmed_at_origin_boundary"] for d in origins))
            self.assertEqual(sample["no_confirmation_alerts"] + sample["confirmed_signal_alerts"], sample["alerts_n"])
        self.assertEqual(self.summary["new_independent_n"], 0)
        self.assertEqual(self.summary["original_final_forecast_and_matched_a_to_h_sample_n"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
