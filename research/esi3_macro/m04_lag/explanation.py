"""Compare archived exploratory conditions on identical 24-hour events, separately from A–H."""
from collections import defaultdict
import csv
from datetime import datetime, timedelta
from hashlib import sha256
import io
import json
from zipfile import ZipFile

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit

from statistics_m04 import block_indices


def logistic(x, y):
    def objective(beta):
        z = x @ beta
        penalty = beta.copy()
        penalty[0] = 0
        return (float(np.sum(np.logaddexp(0, z) - y * z) + penalty @ penalty / 2),
                x.T @ (expit(z) - y) + penalty)
    result = minimize(objective, np.zeros(x.shape[1]), jac=True, method="BFGS",
                      options={"gtol": 1e-7})
    if not result.success and np.linalg.norm(result.jac) > 1e-6:
        raise RuntimeError(result.message)
    return result.x


def explanation(archive, matches, daily):
    cutoff_index = {row["day"]: row for row in daily}
    signal_index = {row["signal_hour"]: row for row in matches}
    groups = defaultdict(list)
    with ZipFile(archive) as z:
        (name,) = [path for path in z.namelist() if path.endswith("/events.csv")]
        for row in csv.DictReader(io.StringIO(z.read(name).decode())):
            if row["horizon_hours"] == "24" and row["signal_utc_hour"] in signal_index:
                groups[row["signal_utc_hour"]].append(row)
    by_day, last_end = {}, ""
    for signal, group in sorted(groups.items()):
        matched = signal_index[signal]
        day = signal[:10]
        mrow = cutoff_index[matched["macro_evaluation_day"]]
        feature = mrow["market"]["DGS10"]["1"]
        if feature["state"] != "computed" or day in by_day:
            continue
        pairs = {(row["entry_utc_hour"], row["exit_utc_hour"], row["return_pct"]) for row in group}
        assert len(pairs) == 1
        entry, exit_, outcome = pairs.pop()
        assert matched["macro_cutoff"] == mrow["cutoff"] <= signal < entry < exit_
        if entry < last_end:
            continue
        by_day[day] = {"day": day, "signal": signal, "entry": entry, "exit": exit_,
                       "macro_cutoff": matched["macro_cutoff"], "macro_dgs10_bp_1d": feature["value"],
                       "conditions": sorted({row["condition"] for row in group}), "original_return_percent": float(outcome),
                       "target_y": int(float(outcome) > 0)}
        last_end = exit_
    boundary = "2026-09-01T00:00:00+00:00"
    gap_start = (datetime.fromisoformat(boundary) - timedelta(days=7)).isoformat()
    for row in by_day.values():
        row["partition"] = ("validation" if row["signal"] >= boundary else
                            "training" if row["exit"] < gap_start else "purged")
    train = [row for row in by_day.values() if row["partition"] == "training"]
    test = [row for row in by_day.values() if row["partition"] == "validation"]
    result = {"name": "separate_180d_exploratory_condition_comparator", "daily_unique_n": len(by_day),
              "train_n": len(train), "validation_n": len(test), "purged_n": len(by_day) - len(train) - len(test),
              "validation_start": boundary, "train_labels_mature_before": gap_start,
              "independent_A_to_H": False, "target": "archived_24h_return_gt_zero"}
    if min(len(train), len(test)) < 15 or len({row["target_y"] for row in train}) < 2:
        return result | {"status": "insufficient_train_validation"}, list(by_day.values())
    cols = sorted({c for row in train for c in row["conditions"]})
    train_values = np.array([row["macro_dgs10_bp_1d"] for row in train])
    center, scale = train_values.mean(), train_values.std()
    assert scale > 0

    def design(rows, macro):
        return np.array([[1.0, *[float(col in row["conditions"]) for col in cols],
                          *([(row["macro_dgs10_bp_1d"] - center) / scale] if macro else [])] for row in rows])

    target = np.array([row["target_y"] for row in train])
    baseline, augmented = [logistic(design(train, macro), target) for macro in (False, True)]
    p0, p1 = expit(design(test, False) @ baseline), expit(design(test, True) @ augmented)
    y = np.array([row["target_y"] for row in test])
    loss0, loss1 = (p0 - y) ** 2, (p1 - y) ** 2
    for row, base, add in zip(test, p0, p1, strict=True):
        row.update(exploratory_baseline_p=float(base), exploratory_augmented_p=float(add))
    # Seven-calendar-day blocks retain missing days and group nearby outcomes.
    earliest = datetime.fromisoformat(test[0]["day"]).date()
    latest = datetime.fromisoformat(test[-1]["day"]).date()
    length = (latest - earliest).days + 1
    deltas = np.full(length, np.nan)
    for row, item in zip(test, loss1 - loss0, strict=True):
        deltas[(datetime.fromisoformat(row["day"]).date() - earliest).days] = item
    ci = None
    if length >= 28:
        samples = deltas[block_indices(length, 7)]
        draws = np.nanmean(samples, axis=1)
        ci = np.quantile(draws[np.isfinite(draws)], [0.025, 0.975]).tolist()
    result.update(status="computed_exploratory_only", condition_columns=cols, macro_training_mean=float(center),
                  macro_training_sd=float(scale), baseline_coefficients=baseline.tolist(), augmented_coefficients=augmented.tolist(),
                  baseline_brier=float(loss0.mean()), augmented_brier=float(loss1.mean()),
                  delta_brier_augmented_minus_baseline=float((loss1 - loss0).mean()), delta_brier_ci95=ci,
                  validation_positive=int(y.sum()), baseline_log_loss=log_loss(p0, y), augmented_log_loss=log_loss(p1, y))
    return result, list(by_day.values())


def log_loss(p, y):
    p = np.clip(p, 1e-15, 1 - 1e-15)
    return -float(np.mean(y * np.log(p) + (1 - y) * np.log1p(-p)))


def ah_availability(here, close_times):
    metadata = json.loads((here / "ah_artifact_metadata.json").read_text())
    item, = metadata["artifacts"]
    raw = (here / "ah_audit.zip").read_bytes()
    assert item["digest"] == "sha256:" + sha256(raw).hexdigest()
    with ZipFile(io.BytesIO(raw)) as z:
        name, = z.namelist()
        audit = json.loads(z.read(name))
    start = datetime.fromisoformat(audit["available_utc"])
    last = max(close_times)
    horizons = {str(h): start + timedelta(days=h) <= last for h in (1, 7, 30)}
    return {
        "artifact_id": item["id"], "workflow_run_id": item["workflow_run"]["id"],
        "archive_origins": [audit["date"]], "distinct_origin_count": 1, "last_eth_close_boundary": last.isoformat(),
        "outcome_window_mature_by_horizon": horizons, "verified_rowwise_historical_probability_panel": False,
        "trainable_and_validatable_same_target_origin_count": 0, "paired_brier_delta": None,
        "status": "insufficient_a_to_h_rowwise_archival_evidence",
        "aggregate_historical_audit_present": bool(audit["part6"]["historical_metric_audit"]),
    }
