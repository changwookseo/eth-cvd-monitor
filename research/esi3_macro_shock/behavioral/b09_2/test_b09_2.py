from datetime import timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from ledger import append, canonical, digest, immutable_write, verify
from observe import parse, window


class ObservationTest(unittest.TestCase):
    def test_future_and_conflicting_snapshot(self):
        end=parse("2026-12-04T00:10:00+00:00")
        available={"buy_eth":2,"sell_eth":3,"observed_at":end.isoformat()}
        future=available|{"buy_eth":3,"observed_at":(end+timedelta(seconds=1)).isoformat()}
        rows,errors=window({end:[available,future]},end,1,end)
        self.assertEqual(rows,[available])
        self.assertFalse(errors["conflicting_ends"])
        rows,errors=window({end:[available,future]},end,1,end+timedelta(seconds=2))
        self.assertEqual(rows,[])
        self.assertEqual(errors["conflicting_ends"],[end.isoformat()])

    def test_immutable_prediction_and_mature_result(self):
        with TemporaryDirectory() as directory:
            root=Path(directory)
            raw=b"synthetic test fixture"
            checksum=digest(raw)
            immutable_write(root/"objects"/checksum,raw)
            common={"prediction_id":"fixture-prediction","source":"fixture only","source_commit":"1"*40}
            pred=common | {"kind":"prediction","model_id":"fixture","provenance":"canonical_as_published",
                "cutoff":"2027-01-05T00:00:00Z","generated_at":"2027-01-05T00:01:00Z",
                "published_at":"2027-01-05T00:02:00Z","first_observed_at":"2027-01-05T00:03:00Z",
                "recorded_at":"2027-01-05T00:04:00Z","input_sha256":checksum,"output_sha256":checksum,
                "publication_evidence_sha256":checksum,
                "targets":{"s":{"definition_id":"fixture","maturity_at":"2027-01-06T00:00:00Z"}}}
            key=append(root,pred)
            self.assertEqual(append(root,pred),key)
            with self.assertRaises(ValueError):
                append(root,pred|{"recorded_at":"2027-01-05T00:05:00Z"})
            settled=common|{"kind":"outcome","target_id":"s","maturity_at":"2027-01-06T00:00:00Z",
                "definition_id":"fixture","prediction_receipt_id":key,"prediction_receipt_sha256":digest(canonical(pred)),
                "outcome_sha256":checksum,"outcome_available_at":"2027-01-06T01:00:00Z",
                "first_observed_at":"2027-01-06T01:01:00Z","recorded_at":"2027-01-06T01:02:00Z"}
            with self.assertRaises(ValueError):
                append(root,settled|{"outcome_available_at":"2027-01-05T01:00:00Z"})
            with self.assertRaises(ValueError):
                append(root,settled|{"definition_id":"wrong"})
            append(root,settled)
            self.assertEqual(len(verify(root)),2)


if __name__=="__main__":
    unittest.main()
