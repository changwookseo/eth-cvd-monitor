"""Offline B07 intake and cohort gate. The input is an independently sealed export."""
import argparse
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
import json
from math import isfinite
from pathlib import Path

from audit_sources import utc

EXCLUDED_START = utc("2026-12-02T15:00:00+00:00")  # Dec 3 starts in KST
EXCLUDED_END = utc("2026-12-04T00:00:00+00:00")    # Dec 3 ends in UTC
METRICS = ("direction", "early_reversal", "no_reversal_10d", "normal_signal")
FAMILY = tuple(f"{group}:{control}" for group in "ABCDEF" for control in ("T0", "T1")) + ("G:risk",)


def overlaps(start, end, other_start, other_end):
    return start <= other_end and other_start <= end


def artifact(store, evidence):
    """Resolve an immutable byte object by hash; semantic provenance is reviewed at export."""
    digest = evidence.get("sha256")
    if not isinstance(digest, str) or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
        return False
    path = store / digest
    return path.is_file() and sha256(path.read_bytes()).hexdigest() == digest and bool(evidence.get("source"))


def timed(store, record, limit):
    if not record or not artifact(store, record):
        return False
    try:
        return utc(record["effective_at"]) <= utc(record["first_seen_at"]) <= limit
    except (KeyError, TypeError, ValueError):
        return False


def value_present(record):
    value = record.get("value")
    return type(value) in (int, float) and isfinite(value)


def lineage(spec):
    return tuple(spec[key] for key in ("series", "transform", "source_definition_sha256", "unit"))


def missing_columns(row, names, store, cutoff, start):
    observations = row.get("features", {})
    missing = []
    for name in names:
        obj = observations.get(name)
        if not timed(store, obj, cutoff) or not value_present(obj):
            missing.append(name)
            continue
        try:
            if not start <= utc(obj["history_start"]) <= utc(obj["effective_at"]):
                missing.append(name)
        except (KeyError, TypeError, ValueError):
            missing.append(name)
    return missing


def preflight(plan, rows, store, checked_at):
    required = {"T1", *"ABCDEFG"}
    columns = plan["columns"]
    if set(columns) != required or any(not columns[name] for name in required):
        raise ValueError("seal a complete B06 column map before intake")
    specs = plan["feature_definitions"]
    if set(plan["definitions"]) != set(METRICS):
        raise ValueError("seal verified original outcome definitions before intake")
    opens = utc(plan["collection_start"])
    closes = utc(plan["collection_end"])
    if not utc(plan["sealed_at"]) < opens < closes:
        raise ValueError("cohort must be sealed before collection")
    training_end = utc(plan["training_last_label_seen_at"])
    used = [(utc(start), utc(end)) for start,end in plan["prior_research_windows"]]
    forbidden_ids = set(plan["prior_forecast_ids"])
    if not used:
        raise ValueError("record prior research window provenance before intake")
    if set(plan["prior_window_source_ids"]) != {"S06","S07","S08",*(f"S07-8-{n}" for n in range(1,6))}:
        raise ValueError("prior research coverage not reconciled")
    t1 = {lineage(specs[field]) for field in columns["T1"]}
    if len(t1) != len(columns["T1"]):
        raise ValueError("T1 column map contains repeated lineage")
    new_columns = {}
    for group in "ABCDEF":
        seen = set(t1)
        accepted = []
        for field in columns[group]:
            key = lineage(specs[field])
            if key not in seen:
                seen.add(key)
                accepted.append(field)
        new_columns[group] = accepted

    cohort, excluded = [], Counter()
    ids, clusters = set(), set()
    previous_end = None
    for row in sorted(rows, key=lambda item: (utc(item["cutoff"]), item["forecast_id"], item["cluster"])):
        start, cutoff, end = (utc(row[k]) for k in ("history_start", "cutoff", "last_maturity"))
        if not start <= cutoff < end:
            raise ValueError("invalid dependency or outcome window")
        identity, cluster = row["forecast_id"], row["cluster"]
        if not opens <= cutoff < closes or cutoff > checked_at:
            excluded["outside_intake"] += 1
            continue
        if overlaps(start, end, EXCLUDED_START, EXCLUDED_END) and start < EXCLUDED_END:
            excluded["dec03_observation"] += 1
            continue
        if identity in forbidden_ids or any(overlaps(start,end,a,b) for a,b in used) or start <= training_end:
            excluded["prior_selection_or_training_overlap"] += 1
            continue
        if identity in ids or cluster in clusters:
            excluded["duplicate"] += 1
            continue
        if previous_end is not None and start <= previous_end:
            excluded["overlap"] += 1
            continue
        ids.add(identity)
        clusters.add(cluster)
        previous_end = end

        forecast = row.get("forecast") or {}
        canonical = (forecast.get("provenance") == "canonical_as_published"
            and forecast.get("id") == identity and row.get("direction") in ("up", "down")
            and timed(store, forecast, cutoff) and timed(store, forecast.get("publication_evidence"), cutoff))
        feature_missing = {name: missing_columns(row, fields, store, cutoff, start)
                           for name, fields in columns.items()}
        labels = {}
        for metric in METRICS:
            label = row.get("outcomes", {}).get(metric) or {}
            expected = row.get("targets", {}).get(metric) or {}
            if not label or not expected:
                continue
            if label.get("forecast_id") != identity or any(label.get(k) != expected.get(k) or not expected.get(k)
                    for k in ("target_id","definition_id","end_at")):
                continue
            if (label["definition_id"] != plan["definitions"][metric] or type(label.get("label")) is not bool
                or not cutoff < utc(label["end_at"]) <= end or not timed(store,label,checked_at)
                or utc(label["effective_at"]) < utc(label["end_at"])):
                continue
            labels[metric] = label["label"]
        cohort.append({"forecast_id": identity, "cluster": cluster, "direction": row.get("direction"),
                       "cutoff": row["cutoff"], "canonical": canonical, "missing_features": feature_missing,
                       "admitted_labels": labels, "mature": end <= checked_at,
                       "existing_risk_alert": type(row.get("existing_risk_alert")) is bool
                           and timed(store, row.get("existing_risk_alert_evidence"), cutoff)})

    comparisons = {}
    for group in "ABCDEFG":
        def complete(row):
            names = ("T1","C","F","G") if group=="G" else ("T1",group)
            return (row["canonical"] and row["mature"] and
                    all(not row["missing_features"][name] for name in names) and
                    all(metric in row["admitted_labels"] for metric in METRICS) and
                    (group != "G" or row["existing_risk_alert"]))
        usable = [row for row in cohort if complete(row)]
        by_direction = Counter(row["direction"] for row in usable)
        missing_rate = (len(cohort)-len(usable))/len(cohort) if cohort else None
        mature_labels = {metric: sum(metric in row["admitted_labels"] for row in usable) for metric in METRICS}
        eligible = (checked_at >= closes and all(row["mature"] for row in cohort) and
                    len(usable) >= 30 and min(by_direction["up"],by_direction["down"]) >= 10 and missing_rate <= .10)
        comparisons[group] = {"complete":len(usable), "by_direction":dict(by_direction),
            "missing_rate":missing_rate, "mature_labels":mature_labels, "admitted":eligible,
            "new_columns":new_columns.get(group),
            "status":("same_or_unidentifiable" if group != "G" and not new_columns[group] else
                      "ready_for_reviewed_fit" if eligible else "not_proven")}
    return {"checked_at":checked_at.isoformat(), "selected":cohort, "excluded":dict(excluded),
            "pending":sum(not row["mature"] for row in cohort), "comparisons":comparisons,
            "original_missing":sum(not row["canonical"] for row in cohort)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sealed_plan", type=Path)
    parser.add_argument("rows", type=Path)
    parser.add_argument("objects", type=Path)
    parser.add_argument("--as-of", default=datetime.now(timezone.utc).isoformat())
    args = parser.parse_args()
    plan = json.loads(args.sealed_plan.read_bytes())
    rows = [json.loads(line) for line in args.rows.read_text().splitlines() if line.strip()]
    result = preflight(plan, rows, args.objects, utc(args.as_of))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
