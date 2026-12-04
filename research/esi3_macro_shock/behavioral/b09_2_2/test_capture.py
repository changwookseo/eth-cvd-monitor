import json
import unittest

from capture import HERE, SHOCK, boundary, load

CHECK=load(SHOCK/"behavioral/b09_2_1/check.py")
SPOT=load(SHOCK/"s07_8_1/analyze.py")
ACTUAL=HERE/"captures/20261204T0035Z"


class CaptureTest(unittest.TestCase):
    def test_actual_frozen_data_and_boundary(self):
        receipt=json.loads((ACTUAL/"receipt.json").read_bytes())
        receipt["kst_session_start_utc"]=receipt["window_start"]
        observed=CHECK.OBSERVER.parse(receipt["observed_at"])
        data,end,_=CHECK.minute_series((ACTUAL/"response.json").read_bytes(),
            {"request":receipt,"n":480,"sha256":receipt["sha256"]},observed,SPOT)
        self.assertEqual(len(data),480)
        self.assertEqual(max(data),end-1)
        self.assertEqual(boundary(observed).isoformat(),receipt["requested_cutoff"])

    def test_latest_missing_residual_is_not_zero(self):
        saved=json.loads((HERE/"RESULTS.json").read_bytes())
        self.assertTrue(all(row["value"] is None for row in saved["spot_price_defense"].values()))
        self.assertEqual(saved["P3_observation_input"]["value"],0)
        self.assertIsNone(saved["P3_observation_input"]["operational_probability"])
        self.assertEqual(saved["request_count"],1)


if __name__=="__main__":
    unittest.main()
