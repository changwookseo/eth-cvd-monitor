"""Append-only point-in-time evidence store for the research branch."""
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import fcntl
from hashlib import sha256
import json
import os
from pathlib import Path
import tempfile

UTC = timezone.utc
DAY = timedelta(days=1)
PRE = {"minus_7d": DAY*7, "minus_3d": DAY*3, "minus_1d": DAY,
       "minus_4h": timedelta(hours=4), "minus_1h": timedelta(hours=1), "pre": timedelta(0)}
POST = {f"plus_{minutes}m": timedelta(minutes=minutes) for minutes in (5, 15, 30, 60, 120)}
HORIZONS = {1, 3, 7, 10, 30}


def timestamp(value):
    d = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if d.utcoffset() is None:
        raise ValueError("timezone required")
    return d.astimezone(UTC)


def midnight(d):
    return d.replace(hour=0, minute=0, second=0, microsecond=0)


def json_bytes(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def digest(payload):
    return sha256(payload).hexdigest()


def reject(message):
    raise ValueError(message)


def validate(kind, meta, seen):
    if kind not in ("forecast", "report", "market", "event", "outcome"):
        reject("unsupported evidence kind")
    if not meta.get("source") or not meta.get("source_version"):
        reject("source and immutable source version required")
    for key in ("published_at", "generated_at", "input_cutoff_at", "observed_at"):
        if meta.get(key) and timestamp(meta[key]) > seen:
            reject("future " + key)
    if meta.get("published_at") and not meta.get("publication_evidence"):
        reject("exact publication time requires evidence")
    if meta.get("generated_at") and meta.get("published_at") and timestamp(meta["published_at"]) < timestamp(meta["generated_at"]):
        reject("publication predates generation")
    if kind == "forecast":
        origin = timestamp(meta["origin_at"])
        cutoff = timestamp(meta["input_cutoff_at"])
        generated = timestamp(meta["generated_at"])
        original = meta.get("provenance") == "original" and meta.get("original_qualification_evidence")
        research = (meta.get("provenance") == "macro_research_limited"
                    and meta.get("publication_commit") and meta.get("first_remote_verified_at")
                    and generated <= timestamp(meta["first_remote_verified_at"]) <= seen)
        if not origin <= cutoff <= generated <= seen or not (original or research):
            reject("forecast qualification or chronology is invalid")
        keys = set()
        for item in meta["targets"]:
            k = (item["target_id"], item["definition_id"], item["horizon_days"])
            if not all(k) or k in keys or k[2] not in HORIZONS:
                reject("invalid or repeated target identity")
            if timestamp(item["end_at"]) != origin + DAY * k[2]:
                reject("target maturity is inconsistent with origin and period")
            keys.add(k)
    elif kind == "event":
        if meta["event_type"] not in ("scheduled", "breaking") or not meta["event_id"]:
            reject("invalid event")
        if meta["event_type"] == "scheduled":
            timestamp(meta["scheduled_at"])
        elif meta.get("scheduled_at"):
            reject("breaking news must have no scheduled time")
        for key, proof in (("release_at", "release_evidence"), ("expectation_at", "expectation_evidence")):
            if meta.get(key) and (timestamp(meta[key]) > seen or not meta.get(proof)):
                reject("unverified event time: " + key)
        if meta.get("expected") is not None and not meta.get("expectation_at"):
            reject("expectation has no contemporary timestamp")
        if meta.get("actual") is not None and not meta.get("release_at"):
            reject("actual has no verified release time")
        if meta.get("release_at") and meta.get("expectation_at") and timestamp(meta["expectation_at"]) >= timestamp(meta["release_at"]):
            reject("post-release expectation")
    elif kind == "outcome":
        if meta["horizon_days"] not in HORIZONS or not meta.get("label_evidence"):
            reject("verified outcome evidence and supported horizon required")
        if not timestamp(meta["end_at"]) <= timestamp(meta["label_available_at"]) <= seen:
            reject("outcome is immature or not yet available")
        if "label" not in meta:
            reject("upstream outcome label required")


class Store:
    def __init__(self, root):
        self.root = Path(root)

    @contextmanager
    def locked(self):
        self.root.mkdir(parents=True, exist_ok=True)
        # Temp lock is adjacent to the ledger and must not become an artifact.
        lock = self.root.parent / (".capture-" + self.root.name + ".lock")
        with lock.open("a") as stream:
            fcntl.flock(stream, fcntl.LOCK_EX)
            yield

    def put(self, folder, name, payload):
        path = self.root / folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            if path.read_bytes() != payload:
                reject("immutable record differs: " + name)
            return
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temporary:
            file = Path(temporary.name)
            try:
                temporary.write(payload)
                temporary.flush()
                os.fsync(temporary.fileno())
                os.link(file, path)
            finally:
                file.unlink()

    def rows(self, folder):
        return [json.loads(path.read_bytes()) for path in sorted((self.root / folder).glob("*.json"))]

    def capture(self, kind, payload, meta, now):
        validate(kind, meta, now)
        origin = meta.get("origin_at")
        blob = digest(payload)
        # Keep the first receipt even if a later HEAD contains identical bytes.
        identity = [kind, meta["source"], origin, blob]
        if kind in ("outcome", "event"):
            identity.append(meta)
        elif kind == "forecast":
            identity.append(meta["targets"])
        key = digest(json_bytes(identity))
        filename = self.root / "receipts" / (key + ".json")
        if filename.exists():
            return key, False
        if kind == "outcome":
            self.check_outcome(meta)
        if meta.get("revision_of"):
            parent = self.get(meta["revision_of"])
            if parent["kind"] != kind or (kind != "event" and parent["meta"]["source"] != meta["source"]):
                reject("invalid revision lineage")
            if kind == "event" and parent["meta"]["event_id"] != meta["event_id"]:
                reject("event revision changes event identity")
        self.put("objects", blob, payload)
        self.put("receipts", key + ".json", json_bytes({
            "id": key, "kind": kind, "sha256": blob, "size": len(payload),
            "first_seen_at": now.isoformat(), "ingested_at": now.isoformat(), "meta": meta,
        }))
        return key, True

    def get(self, ident):
        if len(ident) != 64 or any(c not in "0123456789abcdef" for c in ident):
            reject("invalid receipt ID")
        path = self.root / "receipts" / (ident + ".json")
        return json.loads(path.read_bytes())

    def check_outcome(self, meta):
        parent = self.get(meta["forecast_id"])
        if parent["kind"] != "forecast":
            reject("outcome must reference an original forecast")
        keys = ("target_id", "definition_id", "horizon_days", "end_at")
        if not any(all(item[k] == meta[k] for k in keys) for item in parent["meta"]["targets"]):
            reject("outcome target or horizon mismatch")
        identity = tuple(meta[k] for k in ("forecast_id", *keys))
        old = [r for r in self.rows("receipts") if r["kind"] == "outcome"
               and tuple(r["meta"][k] for k in ("forecast_id", *keys)) == identity]
        if old:
            latest = max(old, key=lambda r: r["first_seen_at"])
            if meta.get("revision_of") != latest["id"]:
                reject("outcome already exists; explicit latest revision required")
        if timestamp(parent["first_seen_at"]) >= timestamp(meta["end_at"]):
            reject("forecast first observed at or after target maturity")

    def seal(self, now):
        start = self.root / "start.json"
        if not start.exists():
            self.put("", "start.json", json_bytes({"capture_started_at": now.isoformat()}))
        began = timestamp(json.loads(start.read_text())["capture_started_at"])
        receipts = sorted(self.rows("receipts"), key=lambda row: (row["first_seen_at"], row["id"]))
        events = [r for r in receipts if r["kind"] == "event"]
        slots = []
        day = midnight(began)
        while day <= now:
            slots.append((None, "daily_09_kst", day, False, "daily"))
            day += DAY
        for event in events:
            meta = event["meta"]
            if meta.get("scheduled_at") and meta["event_type"] == "scheduled":
                announced = timestamp(meta["scheduled_at"])
                slots.extend((event, k, announced-d, k == "pre", "planned") for k,d in PRE.items())
            if meta.get("release_at"):
                anchor = timestamp(meta["release_at"])
                if meta["event_type"] == "scheduled":
                    slots.extend((event, k, anchor-d, k == "pre", "actual") for k,d in PRE.items())
                slots.extend((event, k, anchor+d, False, "actual") for k,d in POST.items())
                slots.append((event, "reset_09_kst", midnight(anchor)+DAY, False, "actual"))
        for event, name, at, strict, basis in slots:
            if at > now:
                continue
            key = digest(json_bytes([event["id"] if event else None, name, at.isoformat(), basis]))
            if (self.root / "slots" / (key + ".json")).exists():
                continue
            new = self.snapshot(receipts, event, name, at, strict, basis, began)
            self.put("slots", key + ".json", json_bytes(new))
        linked = []
        daily_issued = []
        outcomes_by_key = set()
        for row in receipts:
            if row["kind"] == "outcome":
                meta = row["meta"]
                linked.append({"outcome_id": row["id"], "forecast_id": meta["forecast_id"],
                               "target_id": meta["target_id"], "horizon_days": meta["horizon_days"]})
                outcomes_by_key.add((meta["forecast_id"], meta["target_id"], meta["definition_id"], meta["horizon_days"]))
            elif row["kind"] == "forecast":
                origin = timestamp(row["meta"]["origin_at"])
                if origin == midnight(origin):
                    daily_issued.append({"forecast_id": row["id"], "slot": origin.isoformat(),
                                         "provenance": row["meta"].get("provenance"),
                                         "first_seen_at": row["first_seen_at"],
                                         "first_seen_after_slot": timestamp(row["first_seen_at"]) > origin})
        waiting = [
            {"forecast_id": r["id"], **target, "state": "missing_mature_label"
             if timestamp(target["end_at"]) <= now else "not_mature"}
            for r in receipts if r["kind"] == "forecast" for target in r["meta"]["targets"]
            if (r["id"], target["target_id"], target["definition_id"], target["horizon_days"]) not in outcomes_by_key
        ]
        released = {r["meta"]["event_id"] for r in events if r["meta"].get("release_at")}
        pending_releases = sorted({r["meta"]["event_id"] for r in events
            if r["meta"].get("scheduled_at") and timestamp(r["meta"]["scheduled_at"]) <= now
            and r["meta"]["event_id"] not in released})
        return {"receipt_counts": counts(receipts, "kind"), "slot_counts": counts(self.rows("slots"), "status"),
                "outcome_links": linked, "unlinked_targets": waiting, "daily_issued": daily_issued,
                "pending_release_evidence": pending_releases}

    @staticmethod
    def snapshot(receipts, event, name, at, strict, basis, began):
        def available(row):
            clocks = [timestamp(row["first_seen_at"])]
            clocks.extend(timestamp(row["meta"][k]) for k in ("published_at", "generated_at", "input_cutoff_at", "observed_at")
                          if row["meta"].get(k))
            return max(clocks) < at if strict else max(clocks) <= at

        eligible = [r for r in receipts if r["kind"] == "forecast" and available(r)]
        match = [r for r in eligible if r["meta"].get("provenance") == "original"]
        research = max((r for r in eligible if r["meta"].get("provenance") == "macro_research_limited"),
                       key=lambda row: (timestamp(row["meta"]["origin_at"]), row["first_seen_at"]), default=None)
        previous = max(match, key=lambda r: (timestamp(r["meta"]["origin_at"]), r["first_seen_at"]), default=None)
        anchor = midnight(at) if name == "daily_09_kst" else at
        # A daily output must represent the report's exact nominal daily origin.
        exact = previous if previous and timestamp(previous["meta"]["origin_at"]) == anchor else None
        if name != "daily_09_kst" and previous and previous["meta"].get("nominal_slot_at"):
            if timestamp(previous["meta"]["nominal_slot_at"]) == at:
                exact = previous
        history = [r for r in receipts if r["kind"] == "event" and event
                   and r["meta"]["event_id"] == event["meta"]["event_id"] and available(r)]
        observed = [r for r in receipts if r["kind"] == "market" and available(r)]
        market = Store.latest_markets(observed)
        response = None
        if event and event["meta"].get("release_at") and basis == "actual" and name not in PRE:
            release = timestamp(event["meta"]["release_at"])
            before = Store.latest_markets(r for r in observed if timestamp(r["first_seen_at"]) < release)
            response = {
                "release_at": release.isoformat(),
                "matched_raw_observations": {
                    source: {"before_id": before[source][1], "after_id": cell[1]}
                    for source, cell in market.items()
                    if source in before and before[source][1] != cell[1] and cell[0] >= release
                    and cell[2]
                },
            }
        status = "original_at_slot" if exact else ("prior_original_only" if previous else
                 "missing_original_at_slot" if at >= began else "before_capture_started")
        comparison = previous if event else exact
        return {"event_revision_id": event["id"] if event else None,
                "event_id": event["meta"]["event_id"] if event else None,
                "cutoff": at.isoformat(), "strict_before": strict, "phase": name, "basis": basis, "status": status,
                "forecast_id": exact["id"] if exact else None, "prior_forecast_id": previous["id"] if previous and not exact else None,
                "prior_forecast_age_seconds": (at - timestamp(previous["meta"]["origin_at"])).total_seconds() if previous and not exact else None,
                "eth_only_forecast_id": comparison["id"] if comparison else None,
                "macro_auxiliary": {"same_forecast_id": comparison["id"] if comparison else None,
                                    "event_evidence_ids_asof": [r["id"] for r in history]},
                **({"macro_research_baseline_id": research["id"]} if research else {}),
                "market_observations": {source: {"receipt_id": r[1], "age_seconds": (at-r[0]).total_seconds()}
                                        for source,r in market.items()},
                **({"raw_market_response": response} if response is not None else {})}

    @staticmethod
    def latest_markets(rows):
        latest = {}
        for row in rows:
            source = row["meta"]["source"]
            observed = row["meta"].get("observed_at")
            stamp = timestamp(observed or row["first_seen_at"])
            if source not in latest or stamp >= latest[source][0]:
                latest[source] = stamp, row["id"], bool(observed)
        return latest

    def audit(self):
        for row in self.rows("receipts"):
            body = (self.root / "objects" / row["sha256"]).read_bytes()
            if len(body) != row["size"] or digest(body) != row["sha256"]:
                reject("archive digest mismatch")
        for slot in self.rows("slots"):
            ids = [slot["forecast_id"], slot["prior_forecast_id"], slot.get("macro_research_baseline_id"), *slot["macro_auxiliary"]["event_evidence_ids_asof"],
                   *(m["receipt_id"] for m in slot["market_observations"].values())]
            reaction = slot.get("raw_market_response", {}).get("matched_raw_observations", {})
            ids.extend(ident for link in reaction.values() for ident in (link["before_id"], link["after_id"]))
            for ident in filter(None, ids):
                row = self.get(ident)
                at = timestamp(slot["cutoff"])
                clocks = [timestamp(row["first_seen_at"]), *(timestamp(row["meta"][k])
                          for k in ("published_at", "generated_at", "input_cutoff_at", "observed_at")
                          if row["meta"].get(k))]
                if max(clocks) > at or (slot["strict_before"] and max(clocks) == at):
                    reject("future data referenced in sealed slot")
        return {"receipts": counts(self.rows("receipts"), "kind"), "slots": counts(self.rows("slots"), "status")}


def counts(rows, key):
    result = {}
    for row in rows:
        value = row[key]
        result[value] = result.get(value, 0) + 1
    return result
