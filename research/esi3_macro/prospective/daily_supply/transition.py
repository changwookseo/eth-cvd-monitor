"""Use the archived EWMA replay for 10-session transition outcomes."""
from datetime import timedelta
import json
import shutil
import subprocess

from store import json_bytes, timestamp

DEFINITION = "esi3_ewma_reversal_10d"
BASELINE_BLOB = "6e9ac9e8b90464db083e6be163abe1b0096b1367"
WINDOWS = "[['2020-03-06','2024-12-31'],['2025-01-01','2026-11-29']]"
PRINT = "console.log(JSON.stringify(out,null,2));"


def target_for(output, reset):
    final = output["final_prediction"]
    signal = output.get("part7", {}).get("part2_signal")
    if (final["decision"] != "reversal_candidate" or not signal
            or type(signal.get("direction")) is not int
            or signal["direction"] not in (-1, 1)
            or signal["direction"] != final.get("candidate_direction")):
        return None
    return {"target_id": "ewma_reversal", "definition_id": DEFINITION,
            "horizon_days": 10, "end_at": (reset + timedelta(days=10)).isoformat()}


def replay(source, spot, final_day):
    # Parameterize only the terminal day in the original second evaluation window.
    if source.count(WINDOWS) != 1 or source.count(PRINT) != 1:
        raise ValueError("unexpected EWMA replay entrypoint")
    source = source.replace(WINDOWS, json.dumps([["2025-01-01", final_day]]))
    source = source.replace(PRINT, "console.log(JSON.stringify({out, events, windowStart: a.findIndex(row=>row.d>='2025-01-01')}));")
    node = shutil.which("node")
    if node is None:
        raise OSError("Node.js is required to run the archived EWMA")
    return json.loads(subprocess.check_output([node, "-", str(spot)], input=source.encode(), timeout=30))


def classify(result, signal_day, direction):
    matches = [row for row in result["out"][0]["rows"]
               if row["date"] == signal_day and row["d"] == direction]
    if len(matches) != 1:
        return None
    row, = matches
    if row["status"] == "error":
        i = row["i"]
        next_event = next((event for event in result["events"]
                           if event["d"] == direction and event["k"] >= i), None)
        if next_event is None or next_event["e"] < result["windowStart"]:
            return None  # Preserve unresolved and split-boundary rows.
        if next_event["k"] - i > 10:
            return "no_confirmation_within_10_days"
        if i < next_event["e"] - 3:
            return "too_early_error"
        return None
    return row["status"]  # Includes duplicates, and valid early signals remain normal.


def save(store, forecast, target, rows, spot, source, source_commit, clock):
    meta = forecast["meta"]
    origin, end = timestamp(meta["origin_at"]), timestamp(target["end_at"])
    start_day, final_day = (origin - timedelta(days=1)).date(), (end - timedelta(days=1)).date()
    # The original uses session indices. A missing session would change its horizon.
    first = min(rows)
    if any(first + timedelta(days=i) not in rows
           for i in range((end - first).days)):
        return
    result = replay(source, spot, final_day.isoformat())
    label = classify(result, start_day.isoformat(), meta["transition_direction"])
    if label is None:
        return
    observed = clock()
    store.capture("outcome", json_bytes({"label": label, "definition": DEFINITION,
                  "signal_day": start_day.isoformat(), "confirmed_through": final_day.isoformat()}),
                  target | {"forecast_id": forecast["id"], "label": label,
                            "label_available_at": observed.isoformat(), "label_evidence": BASELINE_BLOB,
                            "source": f"https://github.com/changwookseo/eth-cvd-monitor/blob/{source_commit}/research/esi3/data/binance_spot_daily.csv",
                            "source_version": source_commit, "source_commit": source_commit}, observed)
