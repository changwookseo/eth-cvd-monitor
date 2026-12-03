from dataclasses import replace
from datetime import datetime, timedelta, timezone
import unittest

from lifecycle import (Config, Event, Observation, abnormal_reaction, classify,
                       lifecycle, policy_context, surprise)

T = datetime(2026, 1, 1, tzinfo=timezone.utc)
M = timedelta(minutes=1)
CONFIG = Config(2, .2, .5, 2, 5*M, 3*M, 6*M)
EVENT = Event("press", "meeting", "fed", T, T, "official", True)


def row(i, value, tag=None, later=0):
    return Observation(T+i*M,T+(i+later)*M,value,str(i) if tag is None else tag)


class LifecycleTest(unittest.TestCase):
    def test_hysteresis_and_rebound(self):
        result = lifecycle(EVENT,[row(1,2.5),row(2,1.2),row(3,.1),row(4,.1),row(5,3)],CONFIG)
        self.assertEqual([e["state"] for e in result],["onset","absorbing","near_baseline_pending","decayed","post_decay_rebound_review"])
        self.assertTrue(all(e["prediction_adjustment"] is None for e in result))

    def test_no_lookahead_duplicates_or_decode_missing_as_decay(self):
        result = lifecycle(EVENT,[row(1,5,later=1),row(2,2),row(3,.1),row(4,.1,tag="3"),
                                  row(5,.1),row(9,.1),row(10,None)],CONFIG)
        self.assertEqual([e["state"] for e in result],["reaction_unavailable","onset","near_baseline_pending",
            "reaction_unavailable","near_baseline_pending","near_baseline_pending","reaction_unavailable"])
        self.assertEqual(result[-1]["prior_valid_state"],"near_baseline_pending")
        self.assertEqual(lifecycle(replace(EVENT,first_seen_at=T+2*M),[row(1,5)],CONFIG)[0]["state"],"release_unavailable")
        self.assertEqual(lifecycle(EVENT,[row(6,3)],CONFIG)[0]["state"],"onset_window_closed")

    def test_negative_onset_reversal_and_persistence(self):
        rows=[row(1,-3),row(3,-2.7),row(5,-2.7),row(7,-2.7),row(8,2)]
        result=lifecycle(EVENT,rows,CONFIG)
        self.assertEqual([e["state"] for e in result],["onset","sustained","sustained","persistent_review","reversal"])

    def test_classification_and_expected_boj(self):
        self.assertEqual(classify("us10y"),("continuous",None))
        self.assertEqual(classify("eth_etf"),("etf_flow",None))
        self.assertEqual(classify("geopolitics",False),("event","unscheduled"))
        self.assertEqual(lifecycle(replace(EVENT,feature="eth_etf"),[row(1,5)],CONFIG)[0]["state"],"not_event")
        self.assertEqual(policy_context("boj",True,0,False),"expected_policy_neutral")
        self.assertEqual(policy_context("boj",True,0,True),"direction_unassigned")

    def test_units_zero_and_unverified_values(self):
        def q(x, y, unit, stamp):
            return surprise(x,y,unit,"bp",stamp,T,T,actual_verified=True,expectation_verified=True)
        self.assertEqual(q(3,3,"bp",T-M),0)
        self.assertIsNone(q(3,3,"bp",T))
        self.assertIsNone(q(3,3,"percent",T-M))
        self.assertIsNone(q(True,1,"bp",T-M))
        self.assertAlmostEqual(abnormal_reaction(100,102,1,2),.5)
        self.assertIsNone(abnormal_reaction(100,102,0,0))
