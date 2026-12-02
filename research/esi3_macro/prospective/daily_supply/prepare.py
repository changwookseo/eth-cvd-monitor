"""Read-only readiness and replay comparisons for the proposed daily producer."""
import argparse
from datetime import datetime, time, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path

DAILY_FILES = (
    "binance_spot_daily.csv", "binance_futures_daily.csv",
    "binance_oi_daily.csv", "binance_funding_recent_events.csv",
)


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def readiness(data, now):
    now = now.astimezone(timezone.utc)
    audit = read(data / "completed_daily_audit.json")
    day = now.date() - timedelta(days=1)
    reset = datetime.combine(now.date(), time(), timezone.utc)
    checked = datetime.fromisoformat(audit["checked_utc"])
    blockers = []
    if audit.get("status") != "VERIFIED" or audit.get("latest_closed_day_utc") != day.isoformat():
        blockers.append("missing current closed-day verification")
    if not reset <= checked <= now:
        blockers.append("audit observation is outside the current completed-day window")
    for filename in DAILY_FILES:
        record = audit["files"].get(filename, {})
        path = data / filename
        if not path.is_file() or digest(path) != record.get("sha256"):
            blockers.append(f"missing or mismatched audit digest: {filename}")
        elif not str(record.get("last", "")).startswith(day.isoformat()):
            blockers.append(f"file coverage does not reach the target close: {filename}")
    return {"target_utc_day": day.isoformat(), "reset_utc": reset.isoformat(),
            "audit_checked_utc": checked.isoformat(), "ready": not blockers, "blockers": blockers}


def compare(reference, replay):
    saved, actual = read(reference)["model_output"], read(replay)
    expected_part, actual_part = saved["part6"], actual["part6"]
    fields = {
        "direction": saved["final_prediction"] == actual["final_prediction"],
        "targets": expected_part["targets"] == actual_part["targets"],
        "asof": saved["available_utc"] == actual["available_utc"] and saved["date"] == actual["date"],
    }
    count = 0
    disparities = []
    for group in ("ABCD", "EFGH"):
        for horizon in ("1", "7", "30"):
            for side in ("support", "resistance"):
                left = expected_part["probabilities"][group][horizon][side]
                right = actual_part["probabilities"][group][horizon][side]
                count += len(left)
                if len(left) != 4 or left != right:
                    disparities.append({"group": group, "horizon": horizon, "side": side})
    return {"saved_report_sha256": digest(reference), "replay_sha256": digest(replay),
            "fields_equal": fields, "probabilities_compared": count,
            "probability_differences": disparities, "full_model_output_equal": saved == actual,
            "same_selected_output": all(fields.values()) and count == 48 and not disparities}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    ready = commands.add_parser("readiness")
    ready.add_argument("data", type=Path)
    replay = commands.add_parser("compare")
    replay.add_argument("reference", type=Path)
    replay.add_argument("replay", type=Path)
    args = cli.parse_args()
    result = (readiness(args.data, datetime.now(timezone.utc)) if args.command == "readiness"
              else compare(args.reference, args.replay))
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result.get("ready", result.get("same_selected_output")) else 1)


if __name__ == "__main__":
    main()
