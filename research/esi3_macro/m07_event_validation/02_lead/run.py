from collections import Counter
from datetime import timedelta
import json

from collect import HERE, write
from market import Evidence, dt, verify_manifest


LEADS = {"7d": timedelta(days=7), "3d": timedelta(days=3), "1d": timedelta(days=1),
         "4h": timedelta(hours=4), "1h": timedelta(hours=1), "pre": timedelta(0)}


def main():
    audit = verify_manifest()
    evidence = Evidence()
    rows = []
    for item in evidence.events:
        if item["kind"] != "scheduled" or not item["event_anchor_at"]:
            continue
        when = dt(item["event_anchor_at"])
        windows = {name: evidence.at(when - lag) for name, lag in LEADS.items()}
        control = evidence.control_time(item)
        rows.append({"id": item["id"], "family": item["family"], "scope": item["scope"], "event_at": when.isoformat(),
                     "lead": windows, "control_pre": evidence.at(control) if control else None})
    summary = {"events": len(rows), "event_days": len({r["event_at"][:10] for r in rows}),
               "archives": audit, "matched_control_event_rows": sum(bool(r["control_pre"]) for r in rows),
               "coverage": {name: dict(Counter(k for row in rows for k, available in {
                   "spot_price": row["lead"][name]["spot_close"] is not None,
                   "daily_original_state": row["lead"][name]["daily"]["observed_state"] is not None,
                   "minute_spot_flow": row["lead"][name]["spotFlow60m"]["cvd_usdt"] is not None,
                   "minute_futures_flow": row["lead"][name]["futuresFlow60m"]["cvd_usdt"] is not None,
                   "oi": row["lead"][name]["oi"] is not None,
                   "funding": row["lead"][name]["funding"] is not None,
               }.items() if available)) for name in LEADS},
               "rowwise_a_to_h": 0, "rowwise_selected_direction_forecast": 0}
    write(HERE / "lead.json", rows)
    write(HERE / "summary.json", summary)
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
