"""Compare verified BOJ expectations and audit which pre-news hypotheses can be scored."""
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "02_lead"))
from market import Evidence, dt
from collect import load, write


def main():
    evidence = Evidence()
    rows = load(HERE.parent / "02_lead/lead.json")
    prior = []
    for event in evidence.events:
        if event["family"] != "BOJ" or not event["expected_at"]:
            continue
        observed = dt(event["expected_at"])
        assert observed.date() <= datetime.fromisoformat(event["day"]).date()
        previous = evidence.daily_asof(observed)
        verified_outcome = event["outcome_available_by"]
        diff = (event["actual"] - event["expected"]) * 100 if verified_outcome else None
        prior.append({
            "event": event["id"], "expectation_public_at": observed.isoformat(), "expected_rate": event["expected"],
            "expected_direction_for_eth": "neutral_expected_policy", "daily_state": previous["observed_state"],
            "baseline_boundary": previous["boundary"],
            "outcome_available_by": verified_outcome, "rate_surprise_bp": diff,
            "unexpected_policy_effect_estimated": False,
        })
    contexts = []
    seen = set()
    for item in rows:
        key = item["event_at"][:10]
        if key in seen or item["scope"] != "core":
            continue
        seen.add(key)
        snapshot = item["lead"]["pre"]
        p = snapshot["previous_hour_return_percent"]
        c = snapshot["spotFlow60m"]["cvd_usdt"]
        f = snapshot["futuresFlow60m"]["cvd_usdt"]
        contexts.append({
            "day": key, "event": item["id"], "return_60m_pct": p, "spot_cvd_60m_usdt": c, "futures_cvd_60m_usdt": f,
            "price_spot_divergence": p * c < 0 if p is not None and c is not None else None,
            "spot_futures_disagreement": c * f < 0 if c is not None and f is not None else None,
            "news_polarity_verified": None,
        })
    report = {
        "boj_predecision_expectations": len(prior), "verified_same_policy_outcomes": sum(r["rate_surprise_bp"] == 0 for r in prior),
        "core_descriptive_pre_event_market_days": len(contexts),
        "price_spot_divergence": dict(Counter(str(r["price_spot_divergence"]) for r in contexts)),
        "spot_futures_disagreement": dict(Counter(str(r["spot_futures_disagreement"]) for r in contexts)),
        "news_hypotheses": dict.fromkeys(("positive_with_sell", "negative_with_accumulation", "positive_up_acceleration",
                                        "negative_down_acceleration", "competing_news"), "not_estimable_no_verified_pre_event_news_polarity_panel"),
    }
    write(HERE / "expectations.json", prior)
    write(HERE / "pre_event_contexts.json", contexts)
    write(HERE / "summary.json", report)
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
