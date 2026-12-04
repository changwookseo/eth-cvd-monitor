import json
from types import SimpleNamespace
import unittest

from check import OBSERVER, minute_series, observed_defense, sha


class MinuteTest(unittest.TestCase):
    def setUp(self):
        self.spot=SimpleNamespace(open_minute=lambda value:int(OBSERVER.parse(value).timestamp())//60,
                                  normalize=lambda row:(row[0],row[1]),VOL_MIN=60)
        start=self.spot.open_minute("2026-12-03T00:00:00Z")
        self.raw=json.dumps([[start,1],[start+1,2]]).encode()
        self.evidence={"n":2,"sha256":sha(self.raw),"request":{
            "url":f"https://data-api.binance.vision/api/v3/klines?symbol=ETHUSDT&interval=1m&startTime={start*60000}&endTime={(start+2)*60000-1}",
            "http_status":200,"kst_session_start_utc":"2026-12-03T00:00:00Z","requested_cutoff":"2026-12-03T00:02:00Z",
            "observed_at":"2026-12-03T00:02:10Z"}}
        self.asof=OBSERVER.parse("2026-12-03T00:03:00Z")

    def test_correct_and_unavailable(self):
        self.assertEqual(len(minute_series(self.raw,self.evidence,self.asof,self.spot)[0]),2)
        with self.assertRaisesRegex(ValueError,"unavailable"):
            minute_series(self.raw,self.evidence,OBSERVER.parse("2026-12-03T00:02:03Z"),self.spot)

    def test_wrong_match_and_gap(self):
        wrong=self.evidence|{"request":self.evidence["request"]|{"url":self.evidence["request"]["url"].replace("ETHUSDT","BTCUSDT")}}
        with self.assertRaisesRegex(ValueError,"instrument"):
            minute_series(self.raw,wrong,self.asof,self.spot)
        values=json.loads(self.raw)
        values[1][0]+=1
        raw=json.dumps(values).encode()
        with self.assertRaisesRegex(ValueError,"missing"):
            minute_series(raw,self.evidence|{"sha256":sha(raw)},self.asof,self.spot)

    def test_exact_history_missing_never_runs_price_model(self):
        self.assertEqual(observed_defense({999:None},1000,self.spot,None,None,15)["missing_count"],75)


if __name__=="__main__":
    unittest.main()
