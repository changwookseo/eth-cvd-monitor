import unittest
from m01_context import combine, CONTRACT
class GateTests(unittest.TestCase):
    def test_gate(self):
        t="2026-12-02T00:00:00Z"
        baseline={"probability":0.5698,"target":1822.06}
        r={"source":"synthetic","observed_at":t,"published_at":t,"fetched_at":t,"value":4.0,"unit":"percent","status":"VERIFIED"}
        out=combine(baseline,{"us10y":r,"oi":r,"cvd":r,"eth_btc":r,"liquidations":r,"dxy":dict(r,unit="index",published_at="2026-12-03T00:00:00Z")},t)
        self.assertEqual(out["baseline"],baseline)
        self.assertIsNot(out["baseline"],baseline)
        self.assertEqual(set(out["external_context"]),{"us10y"})
        self.assertEqual(len(out["rejected"]),5)
        self.assertIsNone(out["probability_adjustment"])
        self.assertEqual(len(out["missing"]),11)
if __name__=="__main__": unittest.main()
