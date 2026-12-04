"""Compose a point-in-time operator report without new market requests or fitting."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
SHOCK = HERE.parents[1]
ROOT = HERE.parents[3]
ETH = "research/esi3"
MACRO = "research/esi3_macro"
LEDGER = MACRO + "/prospective/ledger"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("eth", "macro", "scheduled", "store", "output"):
        parser.add_argument("--" + arg, required=True)
    args = parser.parse_args()
    sources = {}

    def read(commit, path):
        raw = subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=ROOT)
        sources[path] = {"commit": commit, "sha256": sha256(raw).hexdigest()}
        return raw

    def local(path):
        name = path.relative_to(ROOT).as_posix()
        raw = read("c53dad8ae06d0ef425ec1ad71d3d9b7e2d35532d", name)
        assert raw == path.read_bytes(), name
        return raw

    import sys
    sys.path.insert(0, str(SHOCK / "behavioral/b09_2_3"))
    import incremental as capture

    behavior = SHOCK / "behavioral"
    for module_path in (
        behavior / "b09_2_3/incremental.py", behavior / "b09_2_1/check.py",
        SHOCK / "s07_8_1/results.json", SHOCK / "s07_8_3/analyze.py",
        behavior / "b09_1_1/calculate.py", behavior / "b09_1_2/calculate.py",
        behavior / "b09_1/calculate.py", SHOCK / "s06/bridge.py",
    ):
        local(module_path)
    behavioral = capture.load(behavior / "b09_1/calculate.py")
    relative = capture.load(behavior / "b09_1_1/calculate.py")
    attribution = capture.load(behavior / "b09_1_2/calculate.py")
    bridge = capture.load(SHOCK / "s06/bridge.py")
    scheduled = json.loads(Path(args.scheduled).read_bytes())
    assert len(scheduled["consecutive"]) == 3
    latest = scheduled["consecutive"][-1]
    raw = read(scheduled["staging_sha"], latest["observation_path"])
    assert sha256(raw).hexdigest() == latest["observation_sha256"]
    observation = json.loads(raw)
    cutoff = behavioral.stamp(observation["cutoff"])
    seen = behavioral.stamp(observation["as_of"])
    end = int(cutoff.timestamp()) // 60
    rows, receipts = capture.scan(capture.SEED, Path(args.store), seen, end-capture.WIDTH, end)
    assert not capture.chunks(rows, end-capture.WIDTH, end)
    observed = capture.report(rows, end, receipts)
    for key in ("spot_windows", "P3", "consecutive_through_cutoff", "frozen_results_sha256", "source_receipts"):
        assert observed[key] == observation[key], key
    extrema = {}
    for width in (5, 15, 60, 240):
        window = [rows[i] for i in range(end - width, end)]
        extrema[str(width)] = {
            "low": min(row[2] for row in window), "high": max(row[1] for row in window),
            "close": window[-1][3], "return_pct": 100 * (window[-1][3] / window[0][0] - 1),
        }

    read(args.eth, ETH + "/ETH_ESI_3_0_REPORT_CALL_RULES.md")
    audit = json.loads(read(args.eth, ETH + "/data/completed_daily_audit.json"))
    assert audit["status"] == "VERIFIED" and behavioral.stamp(audit["checked_utc"]) <= seen
    daily = {}
    for market in ("spot", "futures"):
        name = f"binance_{market}_daily.csv"
        raw = read(args.eth, ETH + "/data/" + name)
        assert sha256(raw).hexdigest() == audit["files"][name]["sha256"]
        bars = relative.daily(raw)
        date = max(bars)
        assert date <= behavioral.stamp(audit["checked_utc"])
        assert (date-relative.DAY).date().isoformat() == audit["latest_closed_day_utc"]
        windows = []
        for n in relative.EVAL:
            for m in relative.REF:
                row = relative.compare(bars, date, n, m)
                if row["status"] == "complete":
                    ref, now = row["reference"], row["recent"]
                    row["contributions_eth_per_day"] = attribution.decompose(
                        ref["mean_buy_eth"], ref["mean_sell_eth"], now["mean_buy_eth"], now["mean_sell_eth"])
                windows.append(row)
        daily[market] = {"cutoff": date.isoformat(), "windows": windows}
        if market == "spot":
            spot = behavioral.daily_bars(raw)

    prediction = json.loads(read(args.macro, f"{LEDGER}/daily_research/{audit['latest_closed_day_utc']}.json"))
    assert prediction["provenance"] == "macro_research_limited"
    assert behavioral.stamp(prediction["generated_at"]) <= cutoff
    for name in ("binance_oi_daily.csv", "binance_funding_recent_events.csv"):
        assert sha256(read(args.eth, ETH + "/data/" + name)).hexdigest() == audit["files"][name]["sha256"]
    assert all(prediction["input_sha256"][name] == file["sha256"] for name, file in audit["files"].items()
               if name in prediction["input_sha256"])
    assert prediction["input_sha256"]["completed_daily_audit.json"] == sources[ETH + "/data/completed_daily_audit.json"]["sha256"]
    raw = read(args.macro, f"{LEDGER}/objects/{prediction['output_sha256']}")
    assert sha256(raw).hexdigest() == prediction["output_sha256"]
    model = json.loads(raw)
    assert model["available_utc"] == prediction["input_cutoff_at"]
    assert prediction["levels"] == model["part6"]["targets"]
    context = bridge.prepare(raw, bridge.REPLAY, observation["cutoff"], None)
    assert context["eth3"]["direction"] == model["final_prediction"]
    assert context["eth3"]["probabilities"] == model["part6"]["probabilities"]
    assert context["eth3"]["targets"] == model["part6"]["targets"]
    assert context["probability_adjustment"] is None and context["target_adjustment"] is None

    futures_snapshot = json.loads(read(args.eth, ETH + "/data/binance_live_latest.json"))
    spot_snapshot = json.loads(read(args.eth, ETH + "/data/spot_live_latest.json"))
    assert futures_snapshot["collected_epoch_ms"] <= seen.timestamp() * 1000
    assert behavioral.stamp(spot_snapshot["checked_utc"]) <= seen

    rsi_ref = json.loads(local(behavior / "b08/DATABASE.json"))["functions"]["RSI"]
    reference = read(rsi_ref["commit"], rsi_ref["path"])
    assert sha256(reference).hexdigest() == rsi_ref["sha256"]
    namespace = {"__name__": "frozen_rsi", "__file__": rsi_ref["path"]}
    exec(compile(reference, rsi_ref["path"], "exec"), namespace)
    closes = [row["close"] for row in spot]
    rsi_series = []
    # Only compute the latest RSI pair and extend backwards if the oversold run requires it.
    j = len(closes)
    while j >= 15:
        rsi_series.insert(0, namespace["rsi"](closes[:j], 14))
        if len(rsi_series) >= 2 and rsi_series[0] >= 30:
            break
        j -= 1
    peak, a = behavioral.a_reference(spot[-30:], spot[-1]["end"])
    c = behavioral.c_rebound(spot[-30:], peak)
    w15 = observed["spot_windows"]["15"]
    inputs = w15["price_defense"]["inputs"]
    f = behavioral.f_defense(
        sell_eth=inputs["sell_eth"], net_sell_eth=inputs["net_sell_eth"],
        downside_shock=inputs["C"], price_impact=inputs["A"], residual=w15["price_defense"]["value"],
        buy_rate_change=w15["relative_flow"]["buy_change"] / 15,
        easing_minutes=None  # P3 records a run in bars, not the B09-1 duration field.
    )
    macro_live = json.loads(read(args.macro, MACRO + "/live_r5/OPERATING_RESULT.json"))
    slots = subprocess.check_output(
        ["git", "ls-tree", "-r", "--name-only", args.macro, f"{LEDGER}/slots"], cwd=ROOT,
    ).decode().splitlines()
    result = {
        "point_in_time": {"market_cutoff": observation["cutoff"], "market_observed": observation["as_of"],
                          "daily_close": daily["spot"]["cutoff"], "daily_audited": audit["checked_utc"],
                          "prediction_generated": prediction["generated_at"], "canonical_publication": None},
        "scheduled_market": observation, "prices": extrema, "daily_supply": daily,
        "baseline": context, "model_snapshot": model, "prediction_receipt": prediction,
        "separate_eth_source_snapshots": {"futures": futures_snapshot, "spot": spot_snapshot},
        "behavioral": {"A": a, "B": behavioral.b_rsi(rsi_series), "C": c, "D": behavioral.d_trend(),
                       "E": behavioral.e_diffusion(), "F": f, "G": behavioral.g_alert(c, f)},
        "macro": {"stored_live_context": macro_live["risks"],
                  "slot_receipts": [json.loads(read(args.macro, path)) for path in slots],
                  "shock_input": None, "shock_reason": "no validated as-of release and eligible reaction pair linked"},
        "dec03_ex_post_flow": json.loads(local(behavior / "b09_1_2/DEC03_OBSERVATION.json")),
        "dec03_post_shock_behavior": json.loads(local(behavior / "b09_1/OBSERVATION_DEC03.json")),
        "sources": sources,
    }
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print("PASS 480 remotely saved minutes reproduced; existing inputs verified; 48 probabilities unchanged; 0 API requests")


if __name__ == "__main__":
    main()
