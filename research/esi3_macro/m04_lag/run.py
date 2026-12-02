"""M04 on frozen M03 results and read-only ESI 3.0 outcomes."""
from collections import Counter
import csv
from datetime import datetime, timedelta
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean, median, variance

import numpy as np

from explanation import ah_availability, explanation
from statistics_m04 import correlation_result, holm, nonoverlap, regime_difference

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
M03 = ROOT / "m03_quantification"
HORIZONS = (1, 3, 7, 15, 30)
MARKETS = ("DGS10", "DXY", "DEXJPUS", "DCOILWTICO", "DCOILBRENTEU")
DAY = timedelta(days=1)


def load(path):
    return json.loads(path.read_text())


def write(name, data):
    (HERE / name).write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def dt(value):
    result = datetime.fromisoformat(value)
    assert result.utcoffset() == timedelta(0)
    return result


def price_boundaries(rows):
    prices = {}
    for row in rows:
        open_time = dt(row["open_utc"])
        close_time = dt(row["close_available_not_before_utc"])
        value = float(row["close"])
        assert close_time == open_time + DAY and close_time not in prices and np.isfinite(value) and value > 0
        prices[close_time] = value
    assert list(prices) == sorted(prices)
    assert all(a + DAY == b for a, b in zip(list(prices), list(prices)[1:]))
    return prices


def observations(daily, releases, surprises):
    result = {f"{series}:{h}": [] for series in MARKETS for h in HORIZONS}
    for series in ("ETF:flow", "CPI:release", "PCE:release", "employment:release", "Fed:surprise", "BOJ:surprise"):
        result[series] = []
    result.update({f"ETF:sum{h}": [] for h in HORIZONS})
    used = {key: set() for key in result}
    cutoffs = {row["day"]: dt(row["cutoff"]) for row in daily}

    def add(key, identity, day, value, exposure_days, independent_event=False):
        if identity in used[key]:
            if independent_event:
                raise ValueError(f"repeated release: {key} {identity}")
            return
        used[key].add(identity)
        result[key].append({"day": day, "x": value, "anchor": cutoffs[day], "id": identity,
                            "exposure_days": exposure_days})

    for row in daily:
        day = row["day"]
        for series in MARKETS:
            for h in HORIZONS:
                cell = row["market"][series][str(h)]
                if cell["state"] == "computed":
                    add(f"{series}:{h}", cell["end_observation"], day, cell["value"], h)
        for h in HORIZONS:
            total = row["etf"][str(h)]["sum"]
            if total["state"] == "computed":
                add(f"ETF:sum{h}", "|".join(total["verified_days"]), day, total["value"], h)
        for flow in row["new_verified_etf_flows"]:
            assert cutoffs[day] - DAY < dt(flow["available_by"]) <= cutoffs[day]
            add("ETF:flow", flow["observation_day"], day, flow["net_flow_usd"], 0, True)
    for item in releases:
        if item["kind"] == "new_period":
            assert dt(item["available_by"]) <= cutoffs[item["evaluation_day"]]
            add(f'{item["indicator"]}:release', item["period"], item["evaluation_day"],
                item["change"]["value"], 0, True)
    for item in surprises:
        if item["indicator"] in ("Fed", "BOJ") and item["difference"]["state"] == "computed":
            day = item["evaluation_day"]
            assert dt(item["actual_available_by"]) <= cutoffs[day]
            add(f'{item["indicator"]}:surprise', day, day, item["difference"]["value"], 0, True)
    return result, cutoffs


def pair(observation, prices, offset, horizon=1):
    anchor = observation["anchor"]
    end = anchor + offset * DAY
    start = end - horizon * DAY
    if start not in prices or end not in prices:
        return None
    assert (offset <= 0 and end <= anchor) or (offset >= horizon and start >= anchor)
    return {k: observation[k] for k in ("day", "x", "id", "exposure_days")} | {
        "anchor": anchor.isoformat(), "eth_start": start.isoformat(), "eth_end": end.isoformat(),
        "eth_return_percent": (prices[end] / prices[start] - 1) * 100,
        "support_start": min(start, anchor - observation["exposure_days"] * DAY).isoformat(),
        "support_end": max(end, anchor).isoformat(),
    }


def summarize_intensity(daily, intensity_rows, cutoffs, prices):
    a = {row["day"]: row for row in daily}
    out, rows = [], []
    for w in (30, 60, 90):
        computed = []
        used = set()
        for row in intensity_rows:
            cell = row["series"]["DGS10"]["1"][str(w)]
            if cell["state"] != "computed":
                continue
            day = row["day"]
            endpoint = a[day]["market"]["DGS10"]["1"]["end_observation"]
            if endpoint in used:
                continue
            used.add(endpoint)
            z = cell["value"]
            group = "negative_z_le_minus1" if z <= -1 else "positive_z_ge_1" if z >= 1 else "central"
            computed.append(({"day": day, "x": z, "anchor": cutoffs[day], "id": endpoint,
                              "exposure_days": 1}, group))
        for h in HORIZONS:
            for group in ("negative_z_le_minus1", "central", "positive_z_ge_1"):
                r = [p for item, bucket in computed if bucket == group and (p := pair(item, prices, h, h))]
                selected = nonoverlap(r, "eth_start", "eth_end")
                selected_days = {item["day"] for item in selected}
                returns = [item["eth_return_percent"] for item in selected]
                for item in r:
                    rows.append(item | {"z_window": w, "eth_horizon": h, "bucket": group,
                                         "nonoverlap_selected": item["day"] in selected_days})
                row = {"window": w, "eth_horizon": h, "bucket": group, "n_candidates": len(r),
                       "n_nonoverlap": len(selected), "status": "insufficient_sample"}
                if len(returns) >= 8:
                    counts = Counter((v > 0) - (v < 0) for v in returns)
                    row.update(status="computed_descriptive", mean=mean(returns), median=median(returns),
                               variance=variance(returns), up=counts[1], down=counts[-1], flat=counts[0],
                               up_frequency=counts[1] / len(returns), down_frequency=counts[-1] / len(returns))
                out.append(row)
    return out, rows


def run_analysis():
    daily = load(M03 / "a_daily.json")
    intensities = load(M03 / "b_intensity.json")
    comparison = load(M03 / "comparison_keys.json")
    prices = price_boundaries(load(HERE / "eth_close_slice.json"))
    states = load(HERE / "observed_state_slice.json")
    assert "Same-day join of existing observed trend state" in states["method"]
    state_by_date = {row["date"]: row for row in states["rows"]}
    assert len(state_by_date) == len(states["rows"])
    samples, cutoffs = observations(daily, load(M03 / "a_economic_events.json"), load(M03 / "c_surprises.json"))
    calendar = list(cutoffs)
    # The prior calendar date's archived observed direction is known at least one close boundary earlier.
    state_map = {}
    for day, cutoff in cutoffs.items():
        state = state_by_date.get((cutoff - 2 * DAY).date().isoformat())
        if state:
            past_boundary = dt(state["date"] + "T00:00:00+00:00") + DAY
            assert past_boundary < cutoff
            state_map[day] = state | {"earliest_close_boundary": past_boundary.isoformat()}
    correlations, pair_rows = [], []
    offsets = (0, *HORIZONS, *[-h for h in HORIZONS])
    for feature, source in samples.items():
        period = feature.split(":")[1].removeprefix("sum")
        x_h = int(period) if period.isdigit() else 0
        for offset in offsets:
            stage = "A" if offset == 0 else "B"
            paired = [row for item in source if (row := pair(item, prices, offset))]
            block = max(7, x_h + abs(offset) + 1)
            joined = {"stage": stage, "feature": feature, "return_ends_offset_days": offset,
                      "direction": "macro_leads" if offset > 0 else "eth_leads" if offset < 0 else "same_boundary_descriptive",
                      "n_feature_observations": len(source)}
            correlations.append(joined | correlation_result(paired, calendar, block))
            pair_rows.extend(row | joined for row in paired)
    for feature in (*[f"{key}:1" for key in MARKETS], "ETF:flow"):
        for h in HORIZONS:
            groups = {}
            for regime, direction in (("up", 1), ("down", -1), ("sideways", 0)):
                paired = [
                    r | {"state_origin_day": state_map[item["day"]]["date"]}
                    for item in samples[feature]
                    if item["day"] in state_map and state_map[item["day"]]["dir"] == direction
                    and (r := pair(item, prices, h, h))
                ]
                groups[regime] = paired
                metadata = {"stage": "D", "feature": feature, "regime": regime, "eth_horizon": h}
                correlations.append(metadata | correlation_result(paired, calendar, max(7, h + 1)) |
                                    ({"status": "no_archived_sideways_state"} if regime == "sideways" and not paired else {}))
                pair_rows.extend(row | metadata for row in paired)
            correlations.append(
                {"stage": "D", "feature": feature, "regime": "up_minus_down", "eth_horizon": h}
                | regime_difference(groups["up"], groups["down"], calendar, max(7, h + 1))
            )
    corrected = holm(correlations)
    strength, strength_rows = summarize_intensity(daily, intensities, cutoffs, prices)
    e, e_rows = explanation(ROOT / "m02_remaining/raw/backtest_artifact.zip",
                            comparison["signal_hours"], daily)
    ah = ah_availability(HERE, prices)
    summary = {
        "m03_calendar_days": len(calendar), "eth_close_boundaries": len(prices),
        "feature_n": {k: len(v) for k, v in samples.items()},
        "correlation_cells_by_stage": {stage: dict(Counter(row["status"] for row in correlations
                                                          if row["stage"] == stage)) for stage in ("A", "B", "D")},
        "holm_tests": corrected, "holm_significant_at_0_05": sum(
            bool(row.get(metric)) and row[metric].get("p_holm", 1.0) < .05
            for row in correlations for metric in ("pearson", "spearman")
        ),
        "c_buckets_computed": sum(row["status"] == "computed_descriptive" for row in strength),
        "d_available_states": dict(Counter(row["dir"] for row in state_map.values())),
        "a_to_h": ah, "exploratory_e": e,
    }
    for name, value in (("correlations.json", correlations), ("intensity_groups.json", strength),
                        ("state_asof_join.json", state_map), ("summary.json", summary),
                        ("e_exploratory_rows.json", e_rows), ("intensity_pairs.json", strength_rows)):
        write(name, value)
    fields = list(dict.fromkeys(key for row in pair_rows for key in row))
    with (HERE / "correlation_pairs.csv").open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(pair_rows)
    files = [
        M03 / name for name in ("a_daily.json", "a_economic_events.json", "b_intensity.json", "c_surprises.json", "comparison_keys.json")
    ] + [HERE / name for name in ("baseline_sources.json", "eth_close_slice.json", "observed_state_slice.json",
                                "ah_audit.zip", "ah_artifact_metadata.json")] + [ROOT / "m02_remaining/raw/backtest_artifact.zip"]
    write("input_manifest.json", {"input_commit": "fafdeabd5952851ecc1cc009da1a632d0496145b",
                                  "files": {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest() for path in files}})
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    run_analysis()
