from copy import deepcopy
from datetime import date, timezone, datetime
import json
import unittest

from run import ROOT, INPUTS, evaluate, expected_difference, market_change, etf_window, zscore


class QuantificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inputs = {key: json.loads((ROOT / path).read_text()) for key, path in INPUTS.items()}
        cls.a, cls.releases, cls.b, cls.c = evaluate(cls.inputs)

    def test_market_units_and_real_zero(self):
        end = {"state": "asof_eligible", "observed_date": "2026-06-03", "is_new_information": True,
               "record": {"value": 4.10}}
        start = deepcopy(end)
        start.update(observed_date="2026-06-01", record={"value": 4.00})
        self.assertEqual(market_change("DGS10", end, start)["value"], 10)
        self.assertEqual(market_change("DEXJPUS", end, start)["value"], 2.5)
        self.assertIsNone(market_change("DXY", end, start)["value"])
        self.assertIsNone(market_change("DGS10", end, end)["value"])
        start["record"]["value"] = 4.10
        self.assertEqual(market_change("DGS10", end, start)["value"], 0)
        start["record"]["value"] = 0.0
        self.assertEqual(market_change("DEXJPUS", end, start)["state"], "nonpositive_return_denominator")

    def test_etf_closure_missing_true_zero_and_cutoff(self):
        day = date(2026, 9, 8)
        cutoff = datetime(2026, 9, 9, tzinfo=timezone.utc)
        evidence = {"2026-09-08": {"available_by": cutoff.isoformat(), "historical_total_usd": 0}}
        cal = {"2026-09-07": {"state": "market_closed"}, "2026-09-08": {"state": "source_row"}}
        same = etf_window(day, 2, cutoff, cal, evidence)
        self.assertEqual(same["value"], 0)
        self.assertEqual(same["required_session_count"], 1)
        self.assertEqual(etf_window(day, 2, cutoff, cal, {})["state"], "incomplete_window")
        self.assertIsNone(etf_window(day, 2, cutoff, cal, {})["value"])
        self.assertEqual(etf_window(date(2026, 9, 7), 1, cutoff, cal, evidence)["state"], "closed_only")
        earlier = datetime(2026, 9, 8, tzinfo=timezone.utc)
        self.assertEqual(etf_window(day, 1, earlier, cal, evidence)["missing"][0]["reason"], "not_yet_public")

    def test_zscore_edge_conditions(self):
        self.assertEqual(zscore(3, [3], 2)["state"], "insufficient_sample")
        self.assertEqual(zscore(3, [1, 1], 2)["state"], "zero_standard_deviation")
        outlier = zscore(100, [0, 1, 2], 3)
        self.assertEqual(outlier["mean"], 1)
        self.assertEqual(outlier["sample_sd"], 1)
        self.assertEqual(outlier["value"], 99)
        self.assertTrue(outlier["outlier_abs_gt_3"])

    def test_finite_numeric_expected_difference(self):
        self.assertEqual(expected_difference(4.0, 3.75, "bp")["value"], 25)
        self.assertEqual(expected_difference(111, 110, "native")["value"], 1)
        self.assertIsNone(expected_difference(111, None, "native")["value"])
        for invalid in (True, "1", float("inf"), float("nan")):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                expected_difference(1, invalid, "bp")

    def test_no_future_in_actual_inputs_and_references(self):
        altered = deepcopy(self.inputs)
        last = altered["alfred"][-1]["series"]["DGS10"]
        last["record"]["value"] = 1000
        a, _, b, _ = evaluate(altered)
        self.assertEqual(a[:-1], self.a[:-1])
        self.assertEqual(b[:-1], self.b[:-1])
        self.assertNotEqual(a[-1], self.a[-1])
        last["record"]["available_by"] = "2099-01-01T00:00:00+00:00"
        with self.assertRaises(AssertionError):
            evaluate(altered)
        for row in self.b:
            for series in row["series"].values():
                for horizon in series.values():
                    for cell in horizon.values():
                        references = cell.get("reference", [])
                        self.assertTrue(all(item["evaluation_day"] < row["day"] for item in references))
                        self.assertEqual(len(references), len({repr(item["sample_end"]) for item in references}))

    def test_saved_sample_surprise_and_missingness(self):
        computed = [row for row in self.c if row["difference"]["state"] == "computed"]
        self.assertEqual([(row["indicator"], row["difference"]["value"], row["policy_interpretation"])
                          for row in computed], [("BOJ", 0, "neutral_expected_policy")] * 2)
        self.assertTrue(all(row["expected"] is None for row in self.c if row["indicator"] == "Fed"))
        self.assertEqual(sum(len(row["new_verified_etf_flows"]) for row in self.a), 4)
        self.assertTrue(all(row["series"]["DGS10"]["1"]["90"]["state"] != "computed" for row in self.b[:91]))
        self.assertTrue(all(row["market"]["DXY"]["30"]["value"] is None for row in self.a))


if __name__ == "__main__":
    unittest.main()
