"""Targeted regression tests for the unresolved M01 audit and cutoff handling."""
from datetime import timedelta
import json
from pathlib import Path
import unittest

from m01_context import CONTRACT, combine, timestamp

ARCHIVE = Path(__file__).with_name("m01_run_20261202")
AUDIT = json.loads((ARCHIVE / "audit_results.json").read_text())
CUTOFF = AUDIT["asof"]
REAL = json.loads((ARCHIVE / "external_context.json").read_text())["external_context"]["us10y"]


class RecoveryTests(unittest.TestCase):
    def test_all_six_saved_failures(self):
        failures = [check for check in AUDIT["checks"] if not check["passed"]]
        self.assertEqual(len(failures), 6)
        for check in failures:
            with self.subTest(case=check["case"]):
                if "sample_json" in check:
                    with self.assertRaisesRegex(ValueError, "duplicate JSON member"):
                        combine({}, check["sample_json"], CUTOFF)
                else:
                    result = combine({}, {check["key"]: check["sample"]}, CUTOFF)
                    self.assertIn(check["key"], result["rejected"])

    def test_nonfinite_and_invalid_values(self):
        for value in (float("nan"), float("inf"), -float("inf"), [], {}, None):
            with self.subTest(value=value):
                self.assertIn("us10y", combine({}, {"us10y": dict(REAL, value=value)}, CUTOFF)["rejected"])
        for token in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(token=token), self.assertRaisesRegex(ValueError, "non-finite"):
                combine({}, '{"us10y":'+token+'}', CUTOFF)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            combine({}, '{"rsi":{"value":{"rsi":1,"rsi":2}}}', CUTOFF)

    def test_real_sample_and_all_freshness_boundaries(self):
        self.assertIn("us10y", combine({}, {"us10y": REAL}, CUTOFF)["external_context"])
        values = {
            "fed": {"title": "Decision"}, "boj": {"title": "Decision"},
            "geopolitics": {"title": "Notice"},
            "us_economic": {"series": "CPI", "actual": 300, "unit": "index"},
            "rsi": {"rsi": 42}, "macd": {"macd": 1, "signal": 2, "histogram": -1},
            "sma": dict.fromkeys(("sma20", "sma50", "sma100", "sma200"), 25),
        }
        now = timestamp(CUTOFF)
        for key, limit in CONTRACT["freshness"].items():
            for frame, hours in (limit.items() if isinstance(limit, dict) else [(None, limit)]):
                value = values.get(key, 0)
                if frame:
                    value = dict(value, timeframe=frame)
                with self.subTest(key=key, frame=frame):
                    for seconds, expected in ((0, "external_context"), (1, "rejected")):
                        at = (now - timedelta(hours=hours, seconds=seconds)).isoformat()
                        record = dict(REAL, observed_at=at, published_at=at, value=value,
                                      unit=CONTRACT["allowed"][key])
                        self.assertIn(key, combine({}, {key: record}, CUTOFF)[expected])

    def test_historical_exact_vintage_and_capture(self):
        cutoff = "2026-12-01T22:00:00Z"
        evidence = {"url": "https://example.invalid/archive", "vintage": "test fixture", "sha256": "0" * 64}
        record = dict(REAL, source=evidence["url"], publication_evidence=evidence)
        self.assertIn("us10y", combine({}, {"us10y": record}, cutoff, historical=True)["external_context"])
        self.assertIn("us10y", combine({}, {"us10y": REAL}, cutoff)["rejected"])
        self.assertIn("us10y", combine({}, {"us10y": REAL}, cutoff, historical=True)["rejected"])
        self.assertIn("us10y", combine({}, {"us10y": record}, "2026-12-01T20:00:00Z",
                                      historical=True)["rejected"])

    def test_historical_date_only_archive_bound(self):
        evidence = {"url": "https://example.invalid/archive", "vintage": "date-only", "sha256": "0" * 64}
        bound = "2026-12-02T06:00:00Z"
        record = dict(REAL, publication_evidence=evidence, published_at=None, available_by=bound)
        self.assertIn("us10y", combine({}, {"us10y": record}, bound, historical=True)["external_context"])
        self.assertIn("us10y", combine({}, {"us10y": record}, "2026-12-02T05:59:59Z",
                                      historical=True)["rejected"])


if __name__ == "__main__":
    unittest.main()
