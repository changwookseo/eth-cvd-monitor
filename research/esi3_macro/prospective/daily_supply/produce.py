"""MACRO-only daily baseline publisher. The upstream model runs unmodified."""
import csv
from datetime import timedelta
import json
import math
from pathlib import Path
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory

from .prepare import DAILY_FILES, digest, readiness
from . import transition
from store import digest as payload_digest, json_bytes, timestamp

PIN = "519ec3aadc3aa40c81cd29151245de8f49c09241"
CODE = "0c9168fdbda45e3fdc6969ce8043c408b1174c49"
UPSTREAM = "research/esi3"
PROVENANCE = "macro_research_limited"
TOUCH = "esi3_limited_part6_touch_atr025"
SUPPORTED = (1, 7, 30)


def run_git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def completed_inputs(repo, upstream, data):
    names = (*DAILY_FILES, "completed_daily_audit.json")
    for name in names:
        (data / name).write_bytes(run_git(repo, "show", f"{upstream}:{UPSTREAM}/data/{name}"))


def verify_output(output, day, reset):
    part = output["part6"]
    if (output["status"] != "LIMITED_RECONSTRUCTION_EXECUTED"
            or output["date"] != day or timestamp(output["available_utc"]) != reset
            or not isinstance(output["final_prediction"].get("decision"), str)):
        raise ValueError("unexpected limited model result or origin")
    levels = part["targets"]
    atr = output["part4_observed"]["prior_atr14"]
    if not math.isfinite(atr) or atr <= 0 or not all(
        math.isfinite(levels[side]) for side in ("support", "resistance")
    ):
        raise ValueError("missing targets or ATR")
    for group in ("ABCD", "EFGH"):
        for horizon in SUPPORTED:
            for side in ("support", "resistance"):
                values = part["probabilities"][group][str(horizon)][side]
                if len(values) != 4 or not all(
                    type(row["p"]) in (int, float) and 0 <= row["p"] <= 1 for row in values
                ):
                    raise ValueError("missing probabilities")
    return levels, atr


def promote(store, repo, clock):
    for path in sorted((store.root / "daily_research").glob("*.json")):
        if not path.is_relative_to(repo):
            continue
        relative = path.relative_to(repo).as_posix()
        publication = run_git(repo, "log", "-1", "--format=%H", "HEAD", "--", relative).decode().strip()
        if not publication:
            continue
        body = run_git(repo, "show", f"{publication}:{relative}")
        if body != path.read_bytes():
            raise ValueError("daily publication differs from committed manifest")
        meta = json.loads(body)
        sample = (store.root / "objects" / meta["output_sha256"]).read_bytes()
        if payload_digest(sample) != meta["output_sha256"]:
            raise ValueError("daily publication hash mismatch")
        seen = clock()
        key, created = store.capture("forecast", sample, meta | {
            "published_at": None,
            "source_version": publication,
            "first_remote_verified_at": seen.isoformat(),
            "publication_commit": publication,
        }, seen)
        if created:
            print(json.dumps({"research_forecast_id": key, "publication_commit": publication,
                              "first_remote_verified_at": seen.isoformat()}))


def attach_outcomes(store, data, gate, upstream, clock, repo=None):
    existing = {(r["meta"]["forecast_id"], r["meta"]["target_id"], r["meta"]["horizon_days"])
                for r in store.rows("receipts") if r["kind"] == "outcome"}
    with (data / DAILY_FILES[0]).open(newline="") as stream:
        rows = {timestamp(row["open_utc"]): row for row in csv.DictReader(stream)}
    for forecast in store.rows("receipts"):
        meta = forecast["meta"]
        if forecast["kind"] != "forecast" or meta.get("provenance") != PROVENANCE:
            continue
        start = timestamp(meta["origin_at"])
        for target in meta["targets"]:
            side, days = target["target_id"], target["horizon_days"]
            end = timestamp(target["end_at"])
            if (forecast["id"], side, days) in existing or end > timestamp(gate["reset_utc"]):
                continue
            if timestamp(forecast["first_seen_at"]) >= end:
                continue
            if target["definition_id"] == transition.DEFINITION:
                if repo is not None and rows:
                    source = run_git(repo, "cat-file", "blob", transition.BASELINE_BLOB).decode()
                    transition.save(store, forecast, target, rows, data / DAILY_FILES[0],
                                    source, upstream, clock)
                continue
            bars = [rows.get(start + timedelta(days=step)) for step in range(days)]
            if any(bar is None or timestamp(bar["close_available_not_before_utc"]) > end for bar in bars):
                continue
            margin = 0.25 * meta["atr"]
            level = meta["levels"][side]
            values = [float(bar["low" if side == "support" else "high"]) for bar in bars]
            if not all(math.isfinite(value) for value in values):
                continue
            hit = min(values) <= level + margin if side == "support" else max(values) >= level - margin
            observed = clock()
            store.capture("outcome", json_bytes(bars), target | {
                "forecast_id": forecast["id"], "label": hit,
                "label_available_at": observed.isoformat(), "label_evidence": TOUCH,
                "source": f"https://github.com/changwookseo/eth-cvd-monitor/blob/{upstream}/{UPSTREAM}/data/{DAILY_FILES[0]}",
                "source_version": upstream, "source_commit": upstream,
            }, observed)


def daily(store, repo, upstream, clock):
    promote(store, repo, clock)
    with TemporaryDirectory() as directory:
        root = Path(directory)
        data = root / UPSTREAM / "data"
        data.mkdir(parents=True)
        completed_inputs(repo, upstream, data)
        gate = readiness(data, clock())
        day = gate["target_utc_day"]
        if not gate["ready"]:
            print(json.dumps({"research_daily": "waiting_for_verified_input", **gate}))
            return
        attach_outcomes(store, data, gate, upstream, clock, repo)
        name = day + ".json"
        if (store.root / "daily_research" / name).exists():
            print(json.dumps({"research_daily": "already_saved", "day": day}))
            return
        # Preserve the rehearsed static configuration and code, overlay only the four audited inputs.
        model_root = root / "model"
        model_root.mkdir()
        archive = root / "model.tar"
        with archive.open("wb") as stream:
            subprocess.run(["git", "-C", str(repo), "archive", PIN, UPSTREAM],
                           check=True, stdout=stream)
        with tarfile.open(archive) as tar:
            tar.extractall(model_root, filter="data")
        model = model_root / UPSTREAM
        inputs = {name: digest(data / name) for name in (*DAILY_FILES, "completed_daily_audit.json")}
        for filename in DAILY_FILES:
            (model / "data" / filename).write_bytes((data / filename).read_bytes())
        started = clock()
        subprocess.run([sys.executable, str(model / "esi3_provisional_integration.py"),
                        "--date", day, "--skip-historical-signal-audit"],
                       cwd=model_root, check=True, stdout=subprocess.DEVNULL, timeout=100)
        finished = clock()
        sample = (model / f"ESI3_ASOF_PROVISIONAL_{day}.json").read_bytes()
        reset = timestamp(gate["reset_utc"])
        output = json.loads(sample)
        levels, atr = verify_output(output, day, reset)
        reversal = transition.target_for(output, reset)
        obj = payload_digest(sample)
        store.put("objects", obj, sample)
        store.put("daily_research", name, json_bytes({
            "provenance": PROVENANCE, "source": "https://github.com/changwookseo/eth-cvd-monitor/tree/research/eth-esi-3-macro",
            "origin_at": reset.isoformat(), "input_cutoff_at": reset.isoformat(),
            "generated_at": finished.isoformat(), "calculation_started_at": started.isoformat(),
            "input_audit_checked_at": gate["audit_checked_utc"], "source_commit": CODE,
            "model_snapshot_commit": PIN, "inputs_commit": upstream, "input_sha256": inputs,
            "output_sha256": obj, "levels": levels, "atr": atr,
            "comparison_only_horizons_without_touch_definition": [3, 10],
            "direction_3d_definition": "not_adopted",
            "transition_10d_status": "eligible" if reversal else "no_retained_reversal",
            "transition_direction": output["final_prediction"]["candidate_direction"] if reversal else None,
            "targets": [{"target_id": side, "definition_id": TOUCH, "horizon_days": days,
                         "end_at": (reset + timedelta(days=days)).isoformat()}
                        for side in ("support", "resistance") for days in SUPPORTED] + ([reversal] if reversal else []),
        }))
        print(json.dumps({"research_daily": "staged", "day": day, "sha256": obj}))
