"""Regression checks for signed attribution and completed-only minute pairing."""
import unittest

from calculate import combine, daily_summaries, decompose, paired_minutes


class AttributionTest(unittest.TestCase):
    def test_signed_offsets_and_exact_zero(self):
        result=decompose(10,8,16,12)
        self.assertEqual((result["state"],result["net_change"]),("buy_led",2))
        self.assertEqual((result["buy_share_pct"],result["sell_share_pct"]),(300,-200))
        self.assertEqual(decompose(10,8,12,10)["share_status"],"net_change_zero")
        self.assertIsNone(decompose(10,8,12,10)["buy_share_pct"])

    def test_other_states_and_zero_volume(self):
        self.assertEqual(decompose(10,8,9,6)["state"],"sell_easing")
        self.assertEqual(decompose(10,8,12,6)["state"],"mixed_improvement")
        self.assertEqual(decompose(10,8,12,11)["state"],"deterioration")
        result=combine({"buy_eth":0,"sell_eth":0},{"buy_eth":0,"sell_eth":0})
        self.assertIsNone(result["I_pct"])
        self.assertIsNone(result["RB"])

    def test_cutoff_and_missing_minutes(self):
        bars={i:(1,1,1,1,10,6+i/10) for i in range(10)}
        self.assertEqual(paired_minutes(bars,10,5)["state"],"mixed_improvement")
        self.assertEqual(paired_minutes(bars | {10:(1,1,1,1,100,100)},10,5),paired_minutes(bars,10,5))
        del bars[4]
        self.assertIsNone(paired_minutes(bars,10,5)["state"])

    def test_gap_breaks_runs_and_edges_are_censored(self):
        rows=[{"cutoff":str(i),"state":s} for i,s in enumerate(("buy_led","buy_led",None,"buy_led","deterioration"))]
        result=daily_summaries(rows)
        self.assertEqual(result["states"]["buy_led"]["runs"],2)
        self.assertEqual(result["states"]["buy_led"]["median_closed_days"],1)
        self.assertEqual(result["missing"],1)


if __name__=="__main__":
    unittest.main()
