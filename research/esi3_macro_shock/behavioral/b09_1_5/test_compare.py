from datetime import timedelta
import unittest

from compare import clock, followup, relation, shadow


class TimingTest(unittest.TestCase):
    def test_observed_censored_and_no_transition(self):
        t=clock("2026-10-01T00:00:00+00:00")
        episode={"origin_left_censored":False,"transition_at":None,"followed_until":(t+timedelta(days=9)).isoformat()}
        deadline=t+timedelta(days=10)
        self.assertEqual(followup(episode,t,deadline),"right_censored")
        episode["followed_until"]=deadline.isoformat()
        self.assertEqual(followup(episode,t,deadline),"no_transition_by_observation_end")
        episode["transition_at"]=t.isoformat()
        self.assertEqual(followup(episode,t,deadline),"observed_transition")
        self.assertEqual(followup(episode|{"origin_left_censored":True},t,deadline),"unknown_episode_start")

    def test_future_origin_cannot_join(self):
        t=clock("2026-10-01T00:00:00+00:00")
        future=(t+timedelta(minutes=1)).isoformat()
        self.assertIsNone(relation([{"origin":future,"followed_until":future}],t))

    def test_shadow_distinguishes_missing_and_loss(self):
        basic={"archived_removed":False,"archived_normal_lead":False,"daily_episode":None,"conditions":{"x":True}}
        scored=shadow([basic|{"original_label":"normal"},basic|{"original_label":"too_early_error"}],"x")
        self.assertEqual(scored["normal_signals_flagged"],1)
        self.assertEqual(scored["net_flag_count_after_normal_loss"],0)
        self.assertIsNone(shadow([basic|{"original_label":"normal","conditions":{"x":None}}],"x")["net_flag_count_after_normal_loss"])


if __name__=="__main__":
    unittest.main()
