"""Manual and externally scheduled entry points. No upstream workflow is triggered."""
import argparse
from datetime import datetime, time
from fractions import Fraction
from html import unescape
import json
from pathlib import Path
import re
import subprocess
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from zipfile import ZipFile
from zoneinfo import ZoneInfo

from store import Store, UTC, digest, timestamp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BRANCH = "research/eth-esi-3-macro"
ORIGINAL = "research/eth-esi-3"
REMOTE = "origin"
SOURCE = "https://github.com/changwookseo/eth-cvd-monitor"
NY = ZoneInfo("America/New_York")
CALENDAR = ROOT / "m07_event_validation/01_events/raw/schedule_2026.html"
CALENDAR_SHA = "7b787f1b4943586a3dd895275388dac393e70f4e"
CALENDAR_URL = "https://www.federalreserve.gov/newsevents/pressreleases/monetary20240809a.htm"


def now():
    return datetime.now(UTC)


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def plain(body):
    return " ".join(unescape(re.sub(r"<[^>]*>", " ", body.decode())).split())


def observe_branch(store, repo):
    branch = git(repo, "branch", "--show-current").decode().strip()
    if branch != BRANCH:
        raise ValueError(f"research checkout required: {BRANCH}")
    origin = git(repo, "remote", "get-url", REMOTE).decode().strip().removesuffix(".git")
    if origin != SOURCE:
        raise ValueError("unexpected upstream repository")
    git(repo, "fetch", "--no-tags", "--filter=blob:none", REMOTE, f"refs/heads/{ORIGINAL}")
    commit = git(repo, "rev-parse", "FETCH_HEAD").decode().strip()
    tree = git(repo, "ls-tree", "-r", "--name-only", commit, "research/esi3").decode().splitlines()
    capture = [
        ("market", "research/esi3/data/binance_live_latest.json"),
        ("market", "research/esi3/data/spot_live_latest.json"),
        ("market", "research/esi3/data/binance_live_report.md"),
    ]
    capture.extend(("report", p) for p in tree if p.endswith(".json") and
                   (p.split("/")[-1].startswith("ETH_ESI3_OPERATIONS_") or "/ESI3_ASOF_" in p))
    for kind, path in capture:
        if path not in tree:
            print(json.dumps({"path": path, "status": "upstream_path_missing"}))
            continue
        payload = git(repo, "show", f"{commit}:{path}")
        data = json.loads(payload) if path.endswith(".json") else {}
        meta = {"source": f"{SOURCE}/blob/{ORIGINAL}/{path}",
                "source_version": commit, "source_commit": commit,
                "immutable_source": f"{SOURCE}/blob/{commit}/{path}",
                "published_at": None, "publication_evidence": None}
        if kind == "market" and "collected_epoch_ms" in data:
            meta["observed_at"] = datetime.fromtimestamp(data["collected_epoch_ms"] / 1000, UTC).isoformat()
        elif kind == "market" and data.get("checked_utc"):
            meta["observed_at"] = data["checked_utc"]
        if kind == "report":
            meta.update(classification="archived_report_original_equivalence_unverified",
                        upstream_status=data.get("status"), generated_at=(data.get("generated_at") or {}).get("utc")
                        if isinstance(data.get("generated_at"), dict) else data.get("generated_at"),
                        origin_at=data.get("available_utc") or (data.get("daily", {}).get("model_origin_close") or {}).get("utc"),
                        daily_reset_at=(data.get("daily", {}).get("latest_calendar_close") or {}).get("utc"))
        key, added = store.capture(kind, payload, meta, now())
        print(json.dumps({"path": path, "commit": commit, "kind": kind, "receipt": key, "created": added}))

    return commit


def archived_report(store, archive, metadata):
    artifact, = json.loads(Path(metadata).read_bytes())["artifacts"]
    payload = Path(archive).read_bytes()
    if artifact["digest"] != "sha256:" + digest(payload):
        raise ValueError("artifact digest mismatch")
    with ZipFile(archive) as z:
        member, = z.namelist()
        data = json.loads(z.read(member))
    meta = {
        "source": artifact["url"], "source_version": str(artifact["id"]),
        "source_commit": artifact["workflow_run"]["head_sha"], "workflow_run_id": artifact["workflow_run"]["id"],
        "generated_at": artifact["created_at"], "origin_at": data.get("available_utc"),
        "classification": "archived_replay_not_certified_original_issuance", "upstream_status": data.get("status"),
        "published_at": None, "publication_evidence": None, "archive_member": member,
    }
    return store.capture("report", payload, meta, now())


def seed_calendar(store, seen):
    body = CALENDAR.read_bytes()
    text = plain(body)
    if "December 8, and Wednesday, December 9" not in text or "2:30 p.m. Eastern Time" not in text:
        raise ValueError("official December schedule does not match the supported registry")
    for key, hour, minute in (("statement", 14, 0), ("press", 14, 30)):
        scheduled = datetime(2026, 12, 9, hour, minute, tzinfo=NY).astimezone(UTC).isoformat()
        meta = {"event_id": f"fomc-2026-12-09-{key}", "event_type": "scheduled", "cluster_id": "fomc-2026-12-09",
                "scheduled_at": scheduled, "published_at": "2024-08-09T17:30:00+00:00",
                "publication_evidence": CALENDAR_URL, "source": CALENDAR_URL, "source_version": CALENDAR_SHA,
                "source_commit": CALENDAR_SHA, "expected": None, "actual": None, "release_at": None}
        ident, fresh = store.capture("event", body, meta, seen)
        print(json.dumps({"event": meta["event_id"], "receipt": ident, "created": fresh}))


def fetch_due_statement(store, seen):
    known = [row for row in store.rows("receipts") if row["kind"] == "event" and
             row["meta"]["event_id"] == "fomc-2026-12-09-statement"]
    if not known or any(r["meta"].get("release_at") for r in known):
        return
    parent = max(known, key=lambda row: row["first_seen_at"])
    scheduled = timestamp(parent["meta"]["scheduled_at"])
    if seen < scheduled:
        return
    url = "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm"
    try:
        with urlopen(Request(url, headers={"User-Agent": "ETH M07 official statement research"}), timeout=20) as response:
            body = response.read()
    except (HTTPError, URLError) as error:
        print(json.dumps({"source": url, "status": "release_unavailable", "reason": str(error)}))
        return
    text = plain(body).replace("‑", "-").replace("–", "-")
    match = re.search(r"For release at (\d{1,2}):(\d{2}) p\.m\. (EST|EDT)", text)
    if not match or "December 09, 2026" not in text and "December 9, 2026" not in text:
        raise ValueError("official statement timestamp could not be verified")
    local = scheduled.astimezone(NY)
    stamp = datetime.combine(local.date(), time(int(match[1]) + 12, int(match[2])), NY)
    if stamp.tzname() != match[3]:
        raise ValueError("official statement timezone mismatch")
    actual = re.search(r"target range for the federal funds rate (?:by [^.;]+? to|at) ([\d\-/]+) to ([\d\-/]+) percent", text)
    rates = [float(sum(Fraction(item) for item in term.split("-"))) for term in actual.groups()] if actual else None
    meta = parent["meta"] | {
        "source": url, "source_version": digest(body), "source_commit": None,
        "release_at": stamp.isoformat(), "release_evidence": url, "published_at": stamp.isoformat(),
        "publication_evidence": url, "actual": {"target_rate_percent_range": rates} if rates is not None else None,
        "revision_of": parent["id"],
    }
    ident, fresh = store.capture("event", body, meta, now())
    print(json.dumps({"event": meta["event_id"], "release_receipt": ident, "created": fresh}))


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--store", type=Path, default=HERE / "ledger")
    commands = cli.add_subparsers(dest="command", required=True)
    collect = commands.add_parser("collect")
    collect.add_argument("--repo", type=Path, default=HERE.parents[2])
    collect.add_argument("--daily-research", action="store_true")
    commands.add_parser("audit")
    commands.add_parser("seal")
    arc = commands.add_parser("archive-report")
    arc.add_argument("zip", type=Path)
    arc.add_argument("metadata", type=Path)
    insert = commands.add_parser("ingest")
    insert.add_argument("kind", choices=("forecast", "event", "market", "outcome"))
    insert.add_argument("payload", type=Path)
    insert.add_argument("metadata", type=Path)
    args = cli.parse_args()
    if args.store.resolve() == (HERE / "ledger").resolve() and args.command not in ("collect", "audit"):
        if git(ROOT, "branch", "--show-current").decode().strip() != BRANCH:
            raise ValueError(f"research checkout required: {BRANCH}")
    store = Store(args.store)
    with store.locked():
        if args.command == "collect":
            upstream = observe_branch(store, args.repo)
            if args.daily_research:
                from daily_supply.produce import daily
                try:
                    daily(store, args.repo.resolve(), upstream, now)
                except (ValueError, TypeError, KeyError, OSError, subprocess.SubprocessError) as error:
                    print(json.dumps({"research_daily": "blocked", "reason": str(error)}))
            seed_calendar(store, now())
            fetch_due_statement(store, now())
        elif args.command == "archive-report":
            key, fresh = archived_report(store, args.zip, args.metadata)
            print(json.dumps({"id": key, "created": fresh}))
        elif args.command == "ingest":
            key, fresh = store.capture(args.kind, args.payload.read_bytes(), json.loads(args.metadata.read_bytes()), now())
            print(json.dumps({"id": key, "created": fresh}))
        if args.command == "audit":
            print(json.dumps(store.audit(), sort_keys=True))
        else:
            print(json.dumps(store.seal(now()), sort_keys=True))


if __name__ == "__main__":
    main()
