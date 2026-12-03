"""Check nonoverlap, denominator handling, and state distinctions."""
import unittest

from calculate import Bar, DAY, classify, compare, intensity, stamp


class RelativeFlowTest(unittest.TestCase):
    def setUp(self):
        self.end = stamp("2026-10-07T00:00:00+00:00")
        amounts = [(12,18),(12,18),(12,18),(7,5),(8,5),(9,5)]
        self.rows = {}
        for index,(buy,sell) in enumerate(amounts):
            date = self.end-(5-index)*DAY
            self.rows[date] = Bar(date-DAY,date,100,102,buy,sell)

    def test_disjoint_means_and_positive_i_weak_buy(self):
        result = compare(self.rows,self.end,3,3)
        self.assertEqual(result["reference"]["last_close"],result["recent"]["first_open"])
        self.assertAlmostEqual(result["RB"],8/12)
        self.assertAlmostEqual(result["RS"],5/18)
        self.assertAlmostEqual(result["I_pct"],300/13)
        self.assertEqual(result["state"],"sell_exhaustion_rebound")

    def test_gap_and_zero(self):
        self.rows.pop(self.end-DAY)
        result = compare(self.rows,self.end,3,3)
        self.assertEqual(result["status"],"missing_bars")
        self.assertEqual(len(result["missing_eval_closes"]),1)
        self.assertIsNone(intensity(0,0))
        date = self.end-3*DAY
        prev = self.rows[date]
        self.rows[date] = Bar(prev.start,prev.end,100,100,0,0)
        result=compare(self.rows,date+DAY,1,1)
        self.assertEqual(set(result["zero_denominators"]),{"RB","RS"})

    def test_state_boundaries(self):
        self.assertEqual(classify(1.2,1.4,-2,1),"buy_inflow_but_sell_dominant")
        self.assertEqual(classify(1.2,1.4,2,1),"buy_growth_rebound")
        self.assertEqual(classify(.8,.7,2,-1),"weak_demand_decline")
        self.assertEqual(classify(.8,1.2,-2,-1),"other_or_mixed")
        self.assertEqual(classify(1,1,0,0),"other_or_mixed")


if __name__ == "__main__":
    unittest.main()
