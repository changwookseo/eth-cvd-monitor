"""Store each prior failure's actual outcome and run the M01 regression suite."""
import json
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from m01_context import combine
from test_m01_recovery import AUDIT, CUTOFF, REAL


def main():
    cases = []
    for check in AUDIT["checks"]:
        if check["passed"]:
            continue
        try:
            payload = check.get("sample_json") or {check["key"]: check["sample"]}
            result = combine({}, payload, CUTOFF)
            reason = result["rejected"].get(check["key"])
        except ValueError as error:
            reason = str(error)
        cases.append({"original_case": check, "blocked": bool(reason), "reason": reason})
    suite = unittest.defaultTestLoader.loadTestsFromNames(["test_m01_context", "test_m01_recovery"])
    names = [test.id() for module in suite for group in module for test in group]
    run = unittest.TextTestRunner(verbosity=2).run(suite)
    report = {
        "recovered_cases": cases, "tests": names, "tests_ran": run.testsRun,
        "failures": [test.id() for test, _ in run.failures + run.errors],
        "stored_market_sample": combine({}, {"us10y": REAL}, CUTOFF),
    }
    print(json.dumps(report, indent=2))
    return 0 if run.wasSuccessful() and all(case["blocked"] for case in cases) else 1


if __name__ == "__main__":
    sys.exit(main())
