"""Validate isolated external context without mutating the ESI 3.0 baseline."""
from copy import deepcopy
from datetime import datetime, timedelta
import json
from math import isfinite
from pathlib import Path

CONTRACT = json.loads(Path(__file__).with_name("M01_INPUT_CONTRACT.json").read_text())
TECHNICAL = {"rsi", "macd", "sma"}


def timestamp(value):
    if not isinstance(value, str):
        raise ValueError("ISO timestamp required")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.utcoffset() is None:
        raise ValueError("timezone required")
    return parsed


def load_records(payload):
    """Reject duplicate members at every depth before a dict can discard them."""
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON member: {key}")
            result[key] = value
        return result

    def reject_constant(value):
        raise ValueError(f"non-finite JSON number: {value}")

    records = json.loads(payload, object_pairs_hook=unique, parse_constant=reject_constant)
    if not isinstance(records, dict):
        raise ValueError("record map required")
    return records


def number(value):
    return type(value) is int or (type(value) is float and isfinite(value))


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def freshness(key, value):
    """Return the maximum age and its timestamp anchor for a validated value."""
    limits = CONTRACT["freshness"]
    if key in TECHNICAL:
        if not isinstance(value, dict) or value.get("timeframe") not in ("1d", "1w"):
            raise ValueError("technical timeframe must be 1d or 1w")
        fields = {
            "rsi": {"rsi"},
            "macd": {"macd", "signal", "histogram"},
            "sma": {"sma20", "sma50", "sma100", "sma200"},
        }[key]
        if set(value) != fields | {"timeframe"} or not all(number(value[field]) for field in fields):
            raise ValueError("invalid technical value")
        if key == "rsi" and not 0 <= value["rsi"] <= 100:
            raise ValueError("RSI outside 0–100")
        return limits[key][value["timeframe"]], "observed"
    if key in {"fed", "boj", "geopolitics"}:
        allowed = {"title", "rate_percent"} if key != "geopolitics" else {"title"}
        if (not isinstance(value, dict) or not set(value) <= allowed
                or not nonblank(value.get("title"))
                or ("rate_percent" in value and not number(value["rate_percent"]))):
            raise ValueError("invalid event value")
        return limits[key], "published"
    if key == "us_economic":
        if (not isinstance(value, dict) or set(value) != {"series", "actual", "unit"}
                or value["series"] not in ("CPI", "PCE", "PAYEMS")
                or not number(value["actual"]) or value["unit"] not in ("index", "percent", "thousand_persons")):
            raise ValueError("invalid economic release")
        return limits[key], "published"
    if not number(value):
        raise ValueError("finite numeric value required")
    return limits[key], "observed"


def combine(baseline, records, asof, *, historical=False):
    """Join admissible records. For historical replay supply evidence for the exact vintage."""
    cutoff = timestamp(asof)
    if isinstance(records, (str, bytes, bytearray)):
        records = load_records(records)
    if not isinstance(records, dict):
        raise ValueError("record map required")

    accepted = {}
    rejected = {}
    for key, record in records.items():
        if key not in CONTRACT["allowed"]:
            rejected[key] = "not allowlisted"
            continue
        fields = set(CONTRACT["required_record_fields"])
        if historical:
            fields.add("publication_evidence")
            if isinstance(record, dict) and "available_by" in record:
                fields.add("available_by")
        if not isinstance(record, dict) or set(record) != fields:
            rejected[key] = "invalid record schema"
            continue
        try:
            if (record["status"] != "VERIFIED" or record["unit"] != CONTRACT["allowed"][key]
                    or not nonblank(record["source"])):
                raise ValueError("unverified or invalid record")
            observed = timestamp(record["observed_at"])
            fetched = timestamp(record["fetched_at"])
            if historical and "available_by" in record:
                if record["published_at"] is not None:
                    raise ValueError("use an exact publication time or an archival availability bound")
                available = timestamp(record["available_by"])
            else:
                available = timestamp(record["published_at"])
            if not (observed <= available <= fetched and available <= cutoff
                    and (historical or fetched <= cutoff)):
                raise ValueError("timestamp order or future data")
            if historical:
                evidence = record["publication_evidence"]
                if (not isinstance(evidence, dict) or set(evidence) != {"url", "vintage", "sha256"}
                        or not nonblank(evidence["url"]) or not nonblank(evidence["vintage"])
                        or not isinstance(evidence["sha256"], str) or len(evidence["sha256"]) != 64
                        or any(char not in "0123456789abcdef" for char in evidence["sha256"])):
                    raise ValueError("historical publication evidence required")
            hours, anchor = freshness(key, record["value"])
            age = cutoff - (available if anchor == "published" else observed)
            if age > timedelta(hours=hours):
                raise ValueError("stale data")
        except (ValueError, TypeError) as exc:
            rejected[key] = str(exc)
            continue
        accepted[key] = deepcopy(record)
    return {
        "baseline": deepcopy(baseline),
        "external_context": accepted,
        "rejected": rejected,
        "missing": sorted(set(CONTRACT["allowed"]) - set(accepted)),
        "interpretation_policy": CONTRACT["policy"],
        "probability_adjustment": None,
    }
