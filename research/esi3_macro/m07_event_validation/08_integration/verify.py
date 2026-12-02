"""Test executed M07 results and reset classification edge cases."""
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "04_shock"))
from shock import classify, calendar_reset
from market import dt, DAY
from collect import load

assert [classify(a, b, .1)["group"] for a, b in (
    (1, 2), (-1, -2), (1, -2), (-1, 2), (1, .5), (-1, -.5), (0, 2),
)] == list("ABCDEFG")
assert classify(.01, 3, .1)["retention"] is None
assert classify(1, 0, .1)["offset_fraction"] == 1
assert calendar_reset(dt("2026-06-17T18:00:00+00:00")).isoformat() == "2026-06-18T00:00:00+00:00"
shocks = load(HERE.parent / "04_shock/shock.json")
for row in shocks:
    event = dt(row["event_at"])
    for h, observed in row["windows"].items():
        assert dt(observed["base_boundary"]) < event < dt(observed["end_boundary"])
        assert (dt(observed["end_boundary"]) - event).total_seconds() == int(h) * 60
        for field in ("spot_flow", "futures_flow"):
            flow = observed[field]
            assert flow["observed_minutes"] == int(h)
            assert abs(flow["buy_usdt"] - flow["sell_usdt"] - flow["cvd_usdt"]) < 1e-5
        for field in ("baseline_oi", "final_oi"):
            assert dt(observed[field]["observed_at"]) < dt(observed["end_boundary"])
resets = load(HERE.parent / "05_reset/reset.json")
assert all(dt(r["through_reset"]["end_boundary"]) < dt(r["reset_at"]) == calendar_reset(dt(r["event_at"])) for r in resets)
matched = load(HERE / "matched_rows.json")
for h, series in matched.items():
    windows = []
    for row in series:
        assert row["event"]["original_observed_direction"] == row["control"]["original_observed_direction"]
        for side in ("event", "control"):
            it = row[side]
            start, end = dt(it["cutoff"]), dt(it["outcome_end"])
            assert end - start == DAY * int(h)
            assert not any(start < b and a < end for a, b in windows)
            windows.append((start, end))
assert load(HERE / "summary.json")["same_target_same_origin_a_to_h_rows"] == 0
print("Verified reset edge cases, point-in-time windows, CVD identities, and nonoverlapping matched outcomes.")
