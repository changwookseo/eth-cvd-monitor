"""Archive only the minute bars and OI records needed by the new event windows."""
import csv
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import io
import json
from pathlib import Path
import subprocess
import sys
from urllib.error import HTTPError
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
ROOT = WORK.parent
BASE = "aaf637ec879dec6814032c125e99783fe1cc613a"
FILES = {
    "state": "PART5_2_STATE_SIGNAL_JOIN_20261201.json",
    "targets": "PART6_1_TARGET_LEVELS_20261201.json",
    "features": "data/stage3_features_daily.csv",
    "extended": "data/stage3_extended_daily.csv",
    "spot": "data/binance_spot_daily.csv",
    "futures": "data/binance_futures_daily.csv",
    "oi": "data/binance_oi_daily.csv",
    "funding_monthly": "data/binance_funding_monthly_events.csv",
    "funding_recent": "data/binance_funding_recent_events.csv",
}
FORMULAS = ("eth_180d_collect.py", "research/esi3/stage3_features.py", "research/esi3/stage3_extended.py",
            "research/esi3/esi3_asof.py", "research/esi3/recovered_execution_model.py")
DAY = timedelta(days=1)
MIN = timedelta(minutes=1)


def load(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def pin(repo):
    events = load(WORK / "01_events/events.json")
    first = (min(datetime.fromisoformat(row["day"]).date() for row in events) - 36 * DAY).isoformat()
    last = "2026-12-01"
    archived, hashes = {}, {}
    for key, path in FILES.items():
        full = "research/esi3/" + path
        raw = subprocess.check_output(["git", "-C", repo, "show", f"{BASE}:{full}"])
        hashes[key] = {"path": full, "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}
        if key == "state":
            # Preserve observed direction and state; discard future labels.
            archived[key] = [{k: r[k] for k in ("date", "dir", "state", "age", "signal")}
                             for r in json.loads(raw)["rows"] if first <= r["date"] <= last]
        elif key == "targets":
            archived[key] = [r for r in json.loads(raw)["rows"] if first <= r["date"] <= last]
        else:
            date_key = {"spot": "open_utc", "futures": "open_utc", "oi": "date_utc",
                        "funding_monthly": "observed_utc", "funding_recent": "observed_utc"}.get(key, "date")
            archived[key] = [r for r in csv.DictReader(io.StringIO(raw.decode())) if first <= r[date_key][:10] <= last]
    for name in FORMULAS:
        raw = subprocess.check_output(["git", "-C", repo, "show", f"{BASE}:{name}"])
        hashes[name] = {"path": name, "sha256": sha256(raw).hexdigest()}
    write(HERE / "baseline_slices.json", archived)
    write(HERE / "baseline_manifest.json", {"commit": BASE, "sources": hashes})


def control_plan(events, archived):
    states = {row["date"]: row["dir"] for row in archived["state"]}
    blocked = {row["day"] for row in events}
    result, used = {}, set()
    for item in events:
        if item["kind"] != "scheduled" or not item["event_anchor_at"]:
            continue
        t = datetime.fromisoformat(item["event_anchor_at"])
        original = states.get(str(t.date() - DAY))
        if item["day"] not in result:
            candidates = [t.date() - j * DAY for j in (7, 14, 21, 28)]
            pick = next((str(d) for d in candidates if str(d) not in blocked | used
                         and original in (-1, 1) and states.get(str(d - DAY)) == original), None)
            result[item["day"]] = pick
            if pick:
                used.add(pick)
    return result


def days_needed(events, controls):
    dates = set()
    for row in events:
        if not row["event_anchor_at"]:
            continue
        event = datetime.fromisoformat(row["event_anchor_at"])
        dates.add(event.date())
        if (event - timedelta(hours=5)).date() != event.date():
            dates.add(event.date() - DAY)
        if row["kind"] == "scheduled":
            for shift in (1, 3, 7):
                t = event - shift * DAY
                dates.update((t.date(), (t - timedelta(hours=1, minutes=1)).date()))
        if row["day"] in controls and controls[row["day"]]:
            control = datetime.fromisoformat(controls[row["day"]]).date()
            dates.update((control, control - DAY) if event.hour < 5 else (control,))
    return sorted(dates)


def fetch(task):
    kind, day = task
    if kind == "oi":
        tail = f"futures/um/daily/metrics/ETHUSDT/ETHUSDT-metrics-{day}.zip"
    else:
        base = "spot" if kind == "spot" else "futures/um"
        tail = f"{base}/daily/klines/ETHUSDT/1m/ETHUSDT-1m-{day}.zip"
    url = "https://data.binance.vision/data/" + tail
    name = f"{kind}/{day}.zip"
    item = {"name": name, "url": url}
    for attempt in range(2):
        try:
            with urlopen(Request(url, headers={"User-Agent": "ETH-ESI event research"}), timeout=20) as source:
                body = source.read()
                item["http"] = source.status
            path = HERE / "raw" / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(body)
            item.update(bytes=len(body), sha256=sha256(body).hexdigest())
            item.pop("error", None)
            break
        except (HTTPError, OSError) as exc:
            item["error"] = str(exc)
            if isinstance(exc, HTTPError):
                item["http"] = exc.code
                if exc.code == 404:
                    break
    item["fetched_at"] = datetime.now(timezone.utc).isoformat()
    print(name, item.get("http"), item.get("bytes", 0), flush=True)
    return item


def main(repo):
    pin(repo)
    events = load(WORK / "01_events/events.json")
    controls = control_plan(events, load(HERE / "baseline_slices.json"))
    dates = days_needed(events, controls)
    write(HERE / "control_plan.json", controls)
    path = HERE / "source_manifest.json"
    prior = {row["name"]: row for row in load(path)} if path.exists() else {}
    with ThreadPoolExecutor(max_workers=16) as pool:
        jobs = [(kind, day) for day in dates for kind in ("spot", "futures", "oi") if f"{kind}/{day}.zip" not in prior]
        for row in pool.map(fetch, jobs):
            prior[row["name"]] = row
    write(path, list(prior.values()))


if __name__ == "__main__":
    main(sys.argv[1])
