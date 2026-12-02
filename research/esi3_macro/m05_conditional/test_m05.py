from copy import deepcopy
import unittest

from run import assemble, flags, nearest_rank, read_inputs, run_history, score, warning_diagnostics


class ConditionalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inputs, _ = read_inputs()
        cls.calibration, cls.rows = assemble(cls.inputs)
        cls.scores = score(cls.inputs, cls.rows)

    def test_direction_gates_have_dual_and_neutral_cases(self):
        same = flags(5, 2, 1, 1, 5, 2)
        self.assertTrue(same["B"] and same["C"] and same["D"])
        self.assertFalse(same["E"])
        opposite = flags(-4, 1, 1, -1, 5, 2)
        self.assertFalse(opposite["B"] or opposite["C"] or opposite["D"])
        self.assertTrue(opposite["E"])
        self.assertFalse(flags(0, 0, 1, 0, 5, 2)["E"])
        self.assertFalse(flags(5, 2, None, 1, 5, 2)["D"])
        self.assertEqual(nearest_rank([40, 10, 30, 20], .75), 30)

    def test_persistent_runs_reset_on_zero_and_repeated_endpoint_does_not_count(self):
        history = [{"cutoff": f"2026-06-{day:02d}T00:00:00+00:00",
                    "market": {"DGS10": {"1": {"state": "computed", "value": bp,
                                               "end_observation": f"2026-06-{endpoint:02d}"}}}}
                   for day, bp, endpoint in ((2, 1, 1), (3, 1, 1), (4, 1, 3), (5, 0, 4), (6, -1, 5))]
        by_time, finished = run_history(history)
        self.assertEqual([x["run"] for x in by_time.values()], [1, None, 2, 0, 1])
        self.assertEqual(finished[0]["length"], 2)

    def test_changed_validation_labels_cannot_change_rules_or_probabilities(self):
        altered = deepcopy(self.inputs)
        for row in altered["cohort"]:
            if row["partition"] == "validation":
                row["original_return_percent"] = 1 if row["target_y"] == 0 else -1
                row["target_y"] = 1 - row["target_y"]
        calibration, rows = assemble(altered)
        self.assertEqual(self.calibration, calibration)
        for actual, modified in zip(self.rows, rows, strict=True):
            for key, info in actual["candidates"].items():
                self.assertEqual(info["active"], modified["candidates"][key]["active"])
                self.assertEqual(info["probability"], modified["candidates"][key]["probability"])

    def test_same_dates_outcomes_and_neutral_policy_outputs(self):
        self.assertEqual(len(self.rows), 37)
        self.assertEqual(len({row["day"] for row in self.rows}), 37)
        for row in self.rows:
            c = row["candidates"]
            self.assertEqual(c["baseline"]["probability"], c["E"]["probability"])
            self.assertEqual(c["baseline"]["probability"], c["F"]["probability"])
            self.assertFalse(c["D"]["active"] and c["E"]["active"])
            self.assertLessEqual(row["macro_cutoff"], row["signal"])
        self.assertEqual(self.scores["E"]["brier"]["delta_ci95_by_block_days"]["7"], [0, 0])
        warning = warning_diagnostics(self.rows, self.inputs["protocol"])
        self.assertEqual(warning["alert_n_with_direction"], self.scores["E"]["active_n"])

    def test_frozen_m04_metrics_preserved(self):
        old = self.inputs["summary"]["exploratory_e"]
        self.assertAlmostEqual(self.scores["baseline"]["brier"]["value"], old["baseline_brier"], places=14)
        self.assertAlmostEqual(self.scores["A"]["brier"]["value"], old["augmented_brier"], places=14)
        self.assertEqual(self.inputs["summary"]["a_to_h"]["trainable_and_validatable_same_target_origin_count"], 0)


if __name__ == "__main__":
    unittest.main()
