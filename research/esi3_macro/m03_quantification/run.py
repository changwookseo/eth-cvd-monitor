"""Quantify the pinned M02 point-in-time sample without baseline model inputs."""
from collections import Counter
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal
from hashlib import sha256
import json
from math import ceil, isfinite
from pathlib import Path
from statistics import mean, stdev
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
HEAD = "cd0d21b04faaab2155cb05cb4ffaceed767e8ff5"
HORIZONS = (1, 3, 7, 15, 30)
WINDOWS = (30, 60, 90)
MARKETS = ("DGS10", "DXY", "DEXJPUS", "DCOILWTICO", "DCOILBRENTEU")
RELEASES = {"CPIAUCSL": "CPI", "PCEPI": "PCE", "PAYEMS": "employment"}
DAY = timedelta(days=1)
INPUTS = {
    "checkpoint": "M02_CHECKPOINT.json",
    "sample": "m02_remaining/validated_sample.json",
    "alfred": "m02_collection/asof_alfred.json",
    "etf": "m02_remaining/etf_publication_evidence.json",
    "calendar": "m02_collection/etf_coverage.json",
    "fed": "m02_remaining/fed_expectations_surprises.json",
    "boj": "m02_remaining/boj_timing_expectations.json",
    "comparison": "m02_remaining/backtest_date_comparison.json",
}


def write(name, data):
    (HERE / name).write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def status(reason, value=None, **fields):
    return {"state": reason, "value": value, **fields}


def num(value):
    if type(value) not in (int, float) or not isfinite(value):
        raise ValueError("non-finite or non-numeric input")
    return Decimal(str(value))


def delta(current, previous, mode):
    current, previous = num(current), num(previous)
    if mode == "percent":
        if previous <= 0:
            return status("nonpositive_return_denominator")
        return status("computed", float((current / previous - 1) * 100))
    return status("computed", float((current - previous) * (100 if mode == "bp" else 1)))


def timestamp(value):
    result = datetime.fromisoformat(value)
    if result.utcoffset() is None:
        raise ValueError("timezone required")
    return result


def market_change(series, end, start):
    if series == "DXY":
        return status("m02_publication_unverified", unit="percent")
    unit = "bp" if series == "DGS10" else "percent"
    if start is None:
        return status("missing_window_start", unit=unit)
    if end is None or end["state"] != "asof_eligible" or start["state"] != "asof_eligible":
        return status("m02_endpoint_unavailable", unit=unit)
    end_date, start_date = end["observed_date"], start["observed_date"]
    fields = dict(unit=unit, start_observation=start_date, end_observation=end_date,
                  actual_observation_days=(date.fromisoformat(end_date) - date.fromisoformat(start_date)).days,
                  new_underlying_information=end["is_new_information"])
    if end_date <= start_date:
        return status("no_distinct_observation" if end_date == start_date else "observation_order_error", **fields)
    result = delta(end["record"]["value"], start["record"]["value"], unit)
    return result | fields


def etf_window(end, horizon, cutoff, coverage, evidence):
    required, included, closed, missed = [], [], [], []
    for lag in range(horizon - 1, -1, -1):
        key = str(end - lag * DAY)
        cell = coverage.get(key)
        if cell is not None and cell["state"] == "market_closed":
            closed.append(key)
            continue
        required.append(key)
        if key in evidence and timestamp(evidence[key]["available_by"]) <= cutoff:
            included.append(key)
        else:
            reason = ("outside_verified_calendar" if cell is None else
                      "not_yet_public" if key in evidence else "publication_unverified_or_missing")
            missed.append({"day": key, "reason": reason})
    subtotal = sum((num(evidence[key]["historical_total_usd"]) for key in included), Decimal(0))
    state = "computed" if required and not missed else "closed_only" if not required else "incomplete_window"
    return status(state, float(subtotal) if state == "computed" else None, unit="USD",
                  verified_subtotal_usd=float(subtotal) if included else None,
                  required_session_count=len(required), verified_count=len(included),
                  verified_days=included, closed_days=closed, missing=missed)


def zscore(value, prior, min_count):
    count = len(prior)
    if count < min_count:
        return status("insufficient_sample", n=count)
    avg, sd = mean(prior), stdev(prior)
    if sd == 0:
        return status("zero_standard_deviation", n=count, mean=avg, sample_sd=sd)
    z = (value - avg) / sd
    return status("computed", z, n=count, mean=avg, sample_sd=sd, outlier_abs_gt_3=abs(z) > 3)


def intensity(rows, day_index, first_day, series, horizon, window):
    row = rows[day_index]
    candidate = row["market"][series][str(horizon)] if series != "ETF" else row["etf"][str(horizon)]["sum"]
    minimum = max(10, ceil(window / 3))
    meta = {"min_n": minimum, "reference_calendar_days": window}
    if candidate["state"] != "computed":
        return status("a_unavailable", n=None, a_state=candidate["state"], **meta)
    day = date.fromisoformat(row["day"])
    if day - (window + horizon) * DAY < first_day:
        return status("missing_history_warmup", n=None, **meta)
    prior = {}
    current_end = candidate.get("end_observation", tuple(candidate.get("verified_days", ())))
    for previous in rows[max(0, day_index - window):day_index]:
        old = (previous["market"][series][str(horizon)] if series != "ETF"
               else previous["etf"][str(horizon)]["sum"])
        if old["state"] == "computed":
            end = old.get("end_observation", tuple(old.get("verified_days", ())))
            if end != current_end:
                prior.setdefault(end, (previous["day"], old["value"]))
    details = [{"evaluation_day": d, "sample_end": key, "value": v} for key, (d, v) in prior.items()]
    return zscore(candidate["value"], [v for _, v in prior.values()], minimum) | meta | {"reference": details}


def publication(entry, cutoff):
    record = entry["record"]
    bound = timestamp(record["published_at"] or record["available_by"])
    assert timestamp(record["observed_at"]) <= bound <= min(cutoff, timestamp(record["fetched_at"]))
    return bound


def evaluate(inputs):
    cohort = inputs["sample"]
    assert inputs["checkpoint"]["status"] == "VALIDATED_SAMPLE_FINALIZED_PARTIAL_COVERAGE"
    assert len(cohort) == len(inputs["alfred"]) == 180
    alfred = {}
    cutoff_map = {}
    for reference, saved in zip(cohort, inputs["alfred"], strict=True):
        assert (reference["day"], reference["cutoff"]) == (saved["day"], saved["cutoff"])
        day = date.fromisoformat(reference["day"])
        cutoff = timestamp(reference["cutoff"])
        assert cutoff == datetime.combine(day + DAY, time(), timezone.utc)
        verified = {key for key, entry in saved["series"].items() if entry["state"] == "asof_eligible"}
        assert verified == set(reference["verified_series"])
        for key in verified:
            publication(saved["series"][key], cutoff)
        alfred[day] = saved["series"]
        cutoff_map[reference["day"]] = cutoff
    first_day = min(alfred)
    assert sorted(alfred) == [first_day + i * DAY for i in range(180)]
    evidence = inputs["etf"]
    assert Counter(d for row in cohort for d in row["etf_observations_newly_available"]) == dict.fromkeys(evidence, 1)
    rows, events = [], []
    previous_release = {}
    for row in cohort:
        day = date.fromisoformat(row["day"])
        cutoff = cutoff_map[row["day"]]
        current = alfred[day]
        market = {}
        for series in MARKETS:
            market[series] = {
                str(h): market_change(series, current.get(series), alfred.get(day - h * DAY, {}).get(series))
                for h in HORIZONS
            }
        etf = {}
        for h in HORIZONS:
            recent = etf_window(day, h, cutoff, inputs["calendar"], evidence)
            previous = etf_window(day - h * DAY, h, cutoff, inputs["calendar"], evidence)
            change = (delta(recent["value"], previous["value"], "native")
                      if recent["state"] == previous["state"] == "computed" else status("incomplete_adjacent_windows"))
            etf[str(h)] = {"sum": recent, "previous_sum": previous, "change_in_sums": change | {"unit": "USD"}}
        new_flows = []
        for observed in row["etf_observations_newly_available"]:
            item = evidence[observed]
            assert item["state"] == "verified_historical_total_available_by_syndication"
            assert cutoff - DAY < timestamp(item["available_by"]) <= cutoff
            new_flows.append({"observation_day": observed, "net_flow_usd": item["historical_total_usd"],
                              "available_by": item["available_by"]})
        for series, indicator in RELEASES.items():
            field = current[series]
            if field["state"] != "asof_eligible":
                continue
            period = field["observed_date"]
            actual_info = field["record"]["value"]
            previous = previous_release.get(series)
            if previous and previous["period"] == period and previous["actual"] == actual_info["actual"]:
                continue
            event = {"indicator": indicator, "series": series, "period": period, "actual": actual_info["actual"],
                     "unit": actual_info["unit"], "available_by": publication(field, cutoff).isoformat(),
                     "evaluation_day": row["day"]}
            if previous is None:
                kind = "initial_state"
            elif previous["period"] == period:
                kind = "asof_revision_same_period"
            else:
                assert previous["period"] < period
                kind = "new_period"
            change = (delta(event["actual"], previous["actual"], "native")
                      if previous else status("initial_state"))
            event.update(kind=kind, prior_period=previous["period"] if previous else None, change=change)
            events.append(event)
            previous_release[series] = event
        rows.append({"day": row["day"], "cutoff": row["cutoff"], "market": market, "etf": etf,
                     "new_verified_etf_flows": new_flows})
    b = []
    for i, row in enumerate(rows):
        values = {}
        for series in (*MARKETS, "ETF"):
            values[series] = {str(h): {str(w): intensity(rows, i, first_day, series, h, w) for w in WINDOWS}
                              for h in HORIZONS}
        b.append({"day": row["day"], "cutoff": row["cutoff"], "series": values})
    c = surprises(inputs, events, cutoff_map)
    return rows, events, b, c


def expected_difference(actual, expected, mode, *, actual_missing="verified_actual_timing_missing",
                        expected_missing="verified_expectation_missing"):
    if actual is None:
        return status(actual_missing)
    if expected is None:
        return status(expected_missing)
    return delta(actual, expected, mode)


def surprises(inputs, events, cutoff_map):
    results = [{
        "indicator": item["indicator"], "period": item["period"], "evaluation_day": item["evaluation_day"],
        "actual": item["actual"], "expected": None, "difference": expected_difference(item["actual"], None, "native"),
        "unit": item["unit"], "kind": item["kind"],
    } for item in events if item["kind"] == "new_period"]
    allowed_fed = {d for r in inputs["sample"] for d in r["official_fomc_statement"]}
    allowed_boj = {d for r in inputs["sample"] for d in r["boj_outcomes_publicly_reported"]}
    for event in inputs["fed"]:
        day = event["day"]
        assert day in allowed_fed and timestamp(event["published_at"]) <= cutoff_map[day]
        assert event["state"].endswith("_derived_values_unverified")
        results.append({"indicator": "Fed", "evaluation_day": day, "actual": event["actual_midpoint_percent"],
                        "expected": None, "unit": "percent", "difference_unit": "bp",
                        "difference": expected_difference(event["actual_midpoint_percent"], None, "bp",
                                                          expected_missing="predecision_expectation_publication_unverified")})
    for event in inputs["boj"]:
        day = event["day"]
        cutoff = cutoff_map[day]
        expected_at = event["expectation_published_at"]
        expected = event["expectation_percent"]
        if expected is not None:
            start_jst = datetime.combine(date.fromisoformat(day), time(), ZoneInfo("Asia/Tokyo"))
            decision = event["official_exact_release_time"] or event["vendor_reported_decision_time"]
            assert timestamp(expected_at) < (timestamp(decision) if decision else start_jst)
        actual = None
        bound = event["independent_published_outcome_available_by"]
        if day in allowed_boj:
            assert bound and timestamp(bound) <= cutoff
            actual = event["official_rate_percent"]
        difference = expected_difference(actual, expected, "bp")
        result = ("neutral_expected_policy" if difference["value"] == 0 else
                  "unclassified" if difference["value"] is None else "rate_surprise_candidate")
        results.append({"indicator": "BOJ", "evaluation_day": day, "actual": actual, "expected": expected,
                        "expected_public_at": expected_at, "expected_source_type": event["expectation_type"],
                        "actual_available_by": bound, "unit": "percent", "difference_unit": "bp",
                        "difference": difference, "policy_interpretation": result})
    return sorted(results, key=lambda row: (row["evaluation_day"], row["indicator"]))


def summarize(a, events, b, c, comparison):
    return {
        "daily_rows": len(a),
        "a_market_counts_by_horizon": {
            series: {str(h): dict(Counter(row["market"][series][str(h)]["state"] for row in a)) for h in HORIZONS}
            for series in MARKETS
        },
        "a_etf_verified_net_flows": sum(len(row["new_verified_etf_flows"]) for row in a),
        "a_etf_counts_by_horizon": {
            str(h): {field: dict(Counter(row["etf"][str(h)][field]["state"] for row in a))
                     for field in ("sum", "change_in_sums")}
            for h in HORIZONS
        },
        "a_economic_updates": {
            indicator: dict(Counter(row["kind"] for row in events if row["indicator"] == indicator))
            for indicator in RELEASES.values()
        },
        "b_counts_by_horizon_and_window": {
            series: {str(h): {str(w): dict(Counter(row["series"][series][str(h)][str(w)]["state"] for row in b))
                              for w in WINDOWS} for h in HORIZONS}
            for series in (*MARKETS, "ETF")
        },
        "b_outliers_by_series": {
            series: sum(row["series"][series][str(h)][str(w)].get("outlier_abs_gt_3", False)
                        for row in b for h in HORIZONS for w in WINDOWS)
            for series in (*MARKETS, "ETF")
        },
        "c_counts": {series: dict(Counter(row["difference"]["state"] for row in c if row["indicator"] == series))
                     for series in ("CPI", "PCE", "employment", "Fed", "BOJ")},
        "comparison_calendar_days": len(comparison["same_date"]),
        "comparison_cutoff_safe_signal_hours": len(comparison["signal_hours"]),
    }


def main():
    inputs = {}
    manifest = {}
    for key, path in INPUTS.items():
        content = (ROOT / path).read_bytes()
        inputs[key] = json.loads(content)
        manifest[key] = {"path": path, "bytes": len(content), "sha256": sha256(content).hexdigest()}
    a, events, b, c = evaluate(inputs)
    comparison = {
        "source_run": inputs["comparison"]["workflow_run_id"],
        "same_date": [
            {"evaluation_day": row["day"], "macro_cutoff": row["cutoff"], "join_kind": "calendar_only"}
            for row in a if row["day"] in inputs["comparison"]["common_calendar_dates"]
        ],
        "signal_hours": inputs["comparison"]["cutoff_safe_match_signal_hours"],
    }
    for row in comparison["signal_hours"]:
        assert timestamp(row["macro_cutoff"]) <= timestamp(row["signal_hour"])
    summary = summarize(a, events, b, c, comparison)
    for name, data in (
        ("input_manifest.json", {"input_commit": HEAD, "files": manifest}),
        ("a_daily.json", a), ("a_economic_events.json", events), ("b_intensity.json", b),
        ("c_surprises.json", c), ("comparison_keys.json", comparison), ("validation_summary.json", summary),
    ):
        write(name, data)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
