from datetime import timedelta
import unittest

from analyze import MINUTE, TARGETS, conditional_metrics, timestamp, transitions


class ConditionalTest(unittest.TestCase):
    def test_empty_cell(self):
        self.assertIsNone(conditional_metrics([])["outcomes"])

    def test_frozen_threshold_ties(self):
        row={"asof":"2026-07-01T00:00:00+00:00",
             "outcomes":dict(zip(TARGETS,(1,0,1,1))),
             "probabilities":{target:{"P0":.5,"P3":.5} for target in TARGETS}}
        result=conditional_metrics([row])
        self.assertEqual(result["outcomes"]["new_low"]["models"]["P0"]["accuracy"],1)
        self.assertIsNone(result["outcomes"]["new_low"]["observed_rate_ci95"])

    def test_transition_and_closing_bar(self):
        start=timestamp("2026-07-01T00:00:00+00:00")
        step=2*MINUTE
        rows=[{"asof":(start+i*step).isoformat(),"state":state} for i,state in
              enumerate(("deterioration","sell_easing","buy_led"))]
        lows={start+i*MINUTE:100 for i in range(4)}
        lows[start+3*MINUTE]=99
        rows,summary=transitions(rows,step,lows,MINUTE,lambda r:(timestamp(r["asof"])-MINUTE).isoformat(),"asof")
        self.assertEqual(summary["observed_transitions_known_origin"],1)
        self.assertEqual(summary["new_low_before_transition_count"],0)
        self.assertTrue(rows[0]["new_low_on_transition_closing_bar"])

    def test_missing_grid_censors_episode(self):
        start=timestamp("2026-07-01T00:00:00+00:00")
        rows=[{"asof":start.isoformat(),"state":"sell_easing"},
              {"asof":(start+timedelta(minutes=6)).isoformat(),"state":"buy_led"}]
        detail,summary=transitions(rows,2*MINUTE,{start-MINUTE:100},MINUTE,
                                   lambda r:(timestamp(r["asof"])-MINUTE).isoformat(),"asof")
        self.assertEqual(detail[0]["status"],"missing_grid")
        self.assertIsNone(summary["new_low_before_transition_rate"])


if __name__=="__main__":
    unittest.main()
