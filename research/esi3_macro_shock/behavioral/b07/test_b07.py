from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from admission import METRICS, preflight
from audit_sources import utc
from paired_stats import holm, paired_inference


class B07Test(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.store = Path(directory.name)
        raw = b"synthetic bytes used only in unit tests"
        self.digest = sha256(raw).hexdigest()
        (self.store / self.digest).write_bytes(raw)
        self.asc = utc("2027-08-01T00:00:00+00:00")
        self.plan = {
            "sealed_at":"2027-01-01T00:00:00+00:00", "collection_start":"2027-02-01T00:00:00+00:00",
            "collection_end":"2027-07-01T00:00:00+00:00", "training_last_label_seen_at":"2027-01-01T00:00:00+00:00",
            "prior_research_windows":[["2026-01-01T00:00:00+00:00","2026-11-01T00:00:00+00:00"]],
            "prior_window_source_ids":["S06","S07","S08",*(f"S07-8-{n}" for n in range(1,6))], "prior_forecast_ids":[],
            "columns":{g:["base"] if g in ("T1","D") else ["new"] for g in ("T1",*"ABCDEFG")},
            "feature_definitions":{x:{"series":x,"transform":"identity","unit":"ETH","source_definition_sha256":self.digest}
                                   for x in ("base","new")},
            "definitions":{x:f"test:{x}" for x in METRICS},
        }
        t = "2027-03-01T00:00:00+00:00"
        maturity = "2027-04-01T00:00:00+00:00"
        evidence = {"sha256":self.digest,"effective_at":t,"first_seen_at":t,"source":"fixture"}
        targets = {x:{"definition_id":f"test:{x}","target_id":x,"end_at":maturity} for x in METRICS}
        self.row = {"cutoff":t,"history_start":"2027-02-01T00:00:00+00:00","last_maturity":maturity,
            "forecast_id":"f1","cluster":"e1","direction":"up",
            "forecast":evidence | {"id":"f1","provenance":"canonical_as_published","publication_evidence":evidence},
            "features":{x:evidence | {"value":1,"history_start":"2027-02-01T00:00:00+00:00"} for x in ("base","new")},
            "targets":targets,
            "outcomes":{x: r | evidence | {"label":False,"effective_at":maturity,"first_seen_at":maturity,
                                         "forecast_id":"f1"} for x,r in targets.items()}}

    def test_candidate_insufficient_and_exact_duplicate(self):
        result = preflight(self.plan,[self.row,deepcopy(self.row)],self.store,self.asc)
        self.assertEqual(result["comparisons"]["A"]["complete"],1)
        self.assertFalse(result["comparisons"]["A"]["admitted"])
        self.assertEqual(result["comparisons"]["D"]["status"],"same_or_unidentifiable")
        self.assertEqual(result["excluded"]["duplicate"],1)

    def test_future_input_and_mismatched_outcome(self):
        self.row["features"]["new"]["first_seen_at"] = "2027-03-02T00:00:00+00:00"
        self.row["outcomes"]["no_reversal_10d"]["target_id"] = "other"
        result = preflight(self.plan,[self.row],self.store,self.asc)
        self.assertEqual(result["selected"][0]["missing_features"]["A"],["new"])
        self.assertNotIn("no_reversal_10d",result["selected"][0]["admitted_labels"])

    def test_maturity_and_limited_replay(self):
        self.row["forecast"]["provenance"]="macro_research_limited"
        result = preflight(self.plan,[self.row],self.store,utc("2027-03-02T00:00:00+00:00"))
        self.assertEqual(result["pending"],1)
        self.assertEqual(result["original_missing"],1)
        self.assertEqual(result["selected"][0]["admitted_labels"],{})

    def test_prior_reuse_and_overlap(self):
        overlap = deepcopy(self.row)
        overlap.update(forecast_id="f2",cluster="e2",cutoff="2027-03-02T00:00:00+00:00")
        result=preflight(self.plan,[self.row,overlap],self.store,self.asc)
        self.assertEqual(result["excluded"]["overlap"],1)
        self.plan["prior_forecast_ids"]=["f1"]
        result=preflight(self.plan,[self.row],self.store,self.asc)
        self.assertEqual(result["excluded"]["prior_selection_or_training_overlap"],1)

    def test_december_observation(self):
        self.plan.update(sealed_at="2026-11-03T00:00:00+00:00", collection_start="2026-11-05T00:00:00+00:00",
            training_last_label_seen_at="2026-11-03T00:00:00+00:00")
        self.row.update(history_start="2026-11-20T00:00:00+00:00",cutoff="2026-12-03T00:00:00+00:00")
        result=preflight(self.plan,[self.row],self.store,self.asc)
        self.assertEqual(result["excluded"]["dec03_observation"],1)

    def test_fixed_family_and_paired_stats(self):
        result = paired_inference([(str(i),False,True) for i in range(30)])
        self.assertEqual(result["ci95"],(1,1))
        family = holm({"A:T0":result["p_raw"]})
        self.assertEqual(len(family),13)
        self.assertEqual(family["G:risk"],{"raw":1,"adjusted":1,"tested":False})


if __name__ == "__main__":
    unittest.main()
