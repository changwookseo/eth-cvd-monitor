"""ETH ESI 3.0 MACRO LIVE R1. Read the existing point-in-time evidence ledger."""
import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "prospective"))
from store import Store, digest, timestamp

TITLE = "ETH ESI 3.0 MACRO LIVE"
CLOCKS = ("published_at", "generated_at", "input_cutoff_at", "observed_at",
          "first_remote_verified_at", "release_at", "expectation_at")


def available(row, cutoff):
    times = [timestamp(row["first_seen_at"])]
    times.extend(timestamp(row["meta"][key]) for key in CLOCKS if row["meta"].get(key))
    return max(times) <= cutoff


def payload(store, row):
    raw = (store.root / "objects" / row["sha256"]).read_bytes()
    if digest(raw) != row["sha256"] or len(raw) != row["size"]:
        raise ValueError(f"ledger object mismatch: {row['id']}")
    return json.loads(raw)


def reference(row):
    meta = row["meta"]
    return {"receipt_id": row["id"], "sha256": row["sha256"],
            "first_seen_at": row["first_seen_at"], "source": meta["source"],
            "source_commit": meta.get("source_commit")}


def snapshot(store, cutoff):
    rows = sorted((r for r in store.rows("receipts") if available(r, cutoff)),
                  key=lambda r: (timestamp(r["first_seen_at"]), r["id"]))
    forecasts, markets, releases, bls, fed_sources = {}, {}, {}, {}, {}
    for row in rows:
        meta = row["meta"]
        if row["kind"] == "forecast":
            provenance = meta.get("provenance")
            if provenance in ("original", "macro_research_limited"):
                old = forecasts.get(provenance)
                if not old or timestamp(meta["origin_at"]) >= timestamp(old["meta"]["origin_at"]):
                    forecasts[provenance] = row
        elif row["kind"] == "market" and meta.get("observed_at"):
            previous = markets.get(meta["source"])
            if not previous or timestamp(meta["observed_at"]) >= timestamp(previous["meta"]["observed_at"]):
                markets[meta["source"]] = row
        elif row["kind"] == "event":
            old = releases.get(meta["event_id"])
            if not old or bool(meta.get("release_at")) >= bool(old["meta"].get("release_at")):
                releases[meta["event_id"]] = row
        elif row["kind"] == "report" and meta.get("classification") == "bls_public_api_current_vintage_only":
            bls[meta["series_id"]] = row
        elif row["kind"] == "report" and meta["source"] == "https://www.federalreserve.gov/feeds/press_monetary.xml":
            fed_sources[meta["source"]] = row

    predictions = {}
    for cohort, row in forecasts.items():
        body = payload(store, row)
        data = body.get("model_output", body)
        meta = row["meta"]
        part = data.get("part6", {})
        predictions[cohort] = reference(row) | {
            "origin_at": meta["origin_at"], "generated_at": meta.get("generated_at"),
            "published_at": meta.get("published_at"),
            "decision": data.get("final_prediction", body.get("final_market_decision")),
            "targets": part.get("targets"), "probabilities": part.get("probabilities"),
        }

    market = []
    for row in markets.values():
        observed = timestamp(row["meta"]["observed_at"])
        age = (cutoff - observed).total_seconds()
        market.append(reference(row) | {"observed_at": observed.isoformat(),
                                       "age_seconds": age, "fresh": age <= 900,
                                       "data": payload(store, row) if age <= 900 else None})
    events = []
    for row in releases.values():
        meta = row["meta"]
        times = (meta.get("scheduled_at"), meta.get("release_at"))
        if not any(value and abs(cutoff - timestamp(value)) <= timedelta(days=7) for value in times):
            continue
        keys = ("event_id", "scheduled_at", "release_at", "actual", "expected")
        events.append(reference(row) | {k: meta.get(k) for k in keys})
    vintages = []
    for series, row in bls.items():
        observed = timestamp(row["meta"]["observed_at"])
        stale = cutoff - observed > timedelta(hours=1080)
        latest = payload(store, row)["Results"]["series"][0]["data"][0]
        vintages.append(reference(row) | {"series": series, "scope": "current_vintage_only",
                                          "latest_returned_row": latest, "collection_stale": stale,
                                          "release_time_verified": False})
    saved = json.loads((ROOT / "m01_recovery/results.json").read_bytes())["stored_market_sample"]
    contract = json.loads((ROOT / "M01_INPUT_CONTRACT.json").read_bytes())
    treasury = saved["external_context"].get("us10y")
    market_macro = {}
    if treasury and treasury["status"] == "VERIFIED":
        published = timestamp(treasury["published_at"])
        if max(published, timestamp(treasury["fetched_at"]), timestamp(treasury["observed_at"])) <= cutoff:
            if cutoff - timestamp(treasury["observed_at"]) <= timedelta(hours=contract["freshness"]["us10y"]):
                market_macro["us10y"] = treasury | {
                    "evidence_path": "m01_recovery/results.json", "mode": "saved_observation"
                }
    known = {r["id"] for r in rows}
    slots = [r for r in store.rows("slots") if r["basis"] == "actual"
             and r["phase"] in ("pre", "plus_5m", "reset_09_kst")
             and cutoff - timedelta(days=7) <= timestamp(r["cutoff"]) <= cutoff
             and r["event_revision_id"] in known]
    return {"model": TITLE, "cutoff_utc": cutoff.isoformat(), "predictions": predictions,
            "market_observations": market, "official_events": events, "bls_vintages": vintages,
            "macro_market_context": market_macro,
            "fed_feed_evidence": [reference(row) for row in fed_sources.values()],
            "actual_event_cross_checks": slots, "probability_adjustment": None, "target_adjustment": None}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--cutoff", help="Explicit ISO 8601 cutoff with timezone")
    args = cli.parse_args()
    cutoff = timestamp(args.cutoff) if args.cutoff else datetime.now(timezone.utc)
    print(json.dumps(snapshot(Store(ROOT / "prospective/ledger"), cutoff), ensure_ascii=False, indent=2))
