"""Event response diagnostics. These are research transforms, separate from ESI 3.0 formulas."""
from datetime import timedelta
from math import log
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "02_lead"))
from market import MIN, last_close, flow


def sign(x):
    return (x > 0) - (x < 0) if x is not None else None


def change(end, start):
    return (end / start - 1) * 100 if end is not None and start is not None and start > 0 else None


def window(evidence, anchor, end):
    if anchor.second or anchor.microsecond or end.second or end.microsecond:
        raise ValueError("event windows require a documented minute-grid anchor")
    assert anchor < end
    before = anchor - MIN
    p0 = last_close("spot", before)
    p1 = last_close("spot", end)
    p_prev = last_close("spot", end - MIN)
    p_prev2 = last_close("spot", end - 2 * MIN)
    slope = 100 * log(p1 / p_prev) if p1 and p_prev else None
    accel = slope - 100 * log(p_prev / p_prev2) if slope is not None and p_prev2 else None
    old_oi, new_oi = evidence.oi_asof(before), evidence.oi_asof(end)
    oi = (new_oi["oi_eth"] - old_oi["oi_eth"] if new_oi and old_oi
          and new_oi["observed_at"] != old_oi["observed_at"] else None)
    old_fr, new_fr = evidence.funding_asof(before), evidence.funding_asof(end)
    funding = (new_fr["rate"] - old_fr["rate"] if new_fr and old_fr and new_fr["observed_at"] != old_fr["observed_at"]
               and new_fr["rate"] is not None and old_fr["rate"] is not None else None)
    old_state = evidence.daily_asof(anchor)["observed_state"]
    ret = change(p1, p0)
    return {"base_boundary": before.isoformat(), "end_boundary": end.isoformat(), "base_price": p0, "end_price": p1,
            "move_percent": ret, "instant_log_slope_pct_per_minute": slope,
            "instant_log_acceleration_pct_per_minute2": accel,
            "spot_flow": flow("spot", anchor, end), "futures_flow": flow("futures", anchor, end),
            "baseline_oi": old_oi, "final_oi": new_oi, "oi_change_eth": oi,
            "baseline_funding": old_fr, "final_funding": new_fr, "new_funding_rate_change": funding,
            "liquidations": None, "observed_origin_direction": old_state["dir"] if old_state else None,
            "direction_agreement": sign(ret) == old_state["dir"] if old_state and ret else None}


def calendar_reset(after):
    # KST UTC+9 has no DST. Its 09:00 is 00:00 UTC.
    return after.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)


def classify(initial, cumulative, threshold):
    if initial is None or cumulative is None:
        return {"group": None, "status": "missing_price"}
    if abs(initial) < threshold:
        return {"group": "G", "status": "zero_initial" if initial == 0 else "small_initial", "retention": None}
    after_in_units = (cumulative - initial) / (1 + initial / 100)
    retained = cumulative / initial
    if abs(cumulative) < threshold:
        group = "E" if initial > 0 else "F"
    elif cumulative * initial < 0:
        group = "C" if initial > 0 else "D"
    elif abs(cumulative) >= abs(initial):
        group = "A" if initial > 0 else "B"
    else:
        group = "E" if initial > 0 else "F"
    return {"group": group, "status": "classified", "retention": retained, "offset_fraction": 1 - retained,
            "move_after_initial_percent": after_in_units}
