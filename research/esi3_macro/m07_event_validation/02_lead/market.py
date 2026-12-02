"""Expose archived market events only at completed-bar boundaries."""
from bisect import bisect_left
from collections import Counter
import csv
from datetime import datetime, timedelta, timezone, time
from functools import lru_cache
from hashlib import sha256
import io
from math import isfinite
from zipfile import ZipFile

from collect import HERE, WORK, ROOT, DAY, MIN, load

ZERO = timedelta(0)


def dt(value):
    result = datetime.fromisoformat(value)
    assert result.utcoffset() == ZERO
    return result


def utc_day(day):
    return datetime.combine(day, time(), timezone.utc)


def ts(raw):
    stamp = int(raw)
    return datetime.fromtimestamp(stamp / (1_000_000 if stamp >= 10**14 else 1_000), timezone.utc)


def parse_zip(path):
    with ZipFile(path) as archive:
        (name,) = archive.namelist()
        return list(csv.reader(io.StringIO(archive.read(name).decode("utf-8-sig"))))


@lru_cache(maxsize=None)
def bars(market, day):
    path = HERE / "raw" / market / f"{day}.zip"
    if not path.exists():
        return {}
    output = {}
    for raw in parse_zip(path):
        if not raw[0].isdigit():
            continue
        opened = ts(raw[0])
        closed = opened + MIN
        assert opened.date() == day and opened.second == opened.microsecond == 0
        assert closed - timedelta(milliseconds=1) <= ts(raw[6]) < closed
        assert opened not in output
        close, quote, buy = (float(raw[k]) for k in (4, 7, 10))
        assert all(isfinite(x) for x in (close, quote, buy)) and close > 0 and quote >= 0 and 0 <= buy <= quote + 1e-6
        output[opened] = (close, quote, buy)
    assert len(output) <= 1440
    return output


@lru_cache(maxsize=None)
def oi_archive(day):
    path = HERE / "raw" / "oi" / f"{day}.zip"
    if not path.exists():
        return []
    rows = []
    for record in parse_zip(path)[1:]:
        observed = datetime.fromisoformat(record[0]).replace(tzinfo=timezone.utc)
        if observed.date() == day:
            value = float(record[2])
            assert isfinite(value) and value >= 0
            rows.append((observed, value))
    return sorted(set(rows))


def last_close(market, boundary):
    opened = boundary - MIN
    item = bars(market, opened.date()).get(opened)
    return item[0] if item is not None else None


def flow(market, start, end):
    expected = int((end - start) / MIN)
    opens = [start + i * MIN for i in range(expected)]
    found = [bars(market, t.date()).get(t) for t in opens]
    used = [item for item in found if item is not None]
    report = {"expected_minutes": expected, "observed_minutes": len(used), "buy_usdt": None,
              "sell_usdt": None, "cvd_usdt": None}
    if expected and expected == len(used):
        buy = sum(item[2] for item in used)
        quote = sum(item[1] for item in used)
        sell = quote - buy
        report.update(buy_usdt=buy, sell_usdt=sell, cvd_usdt=buy - sell)
    return report


class Evidence:
    def __init__(self):
        self.b = load(HERE / "baseline_slices.json")
        self.events = load(WORK / "01_events/events.json")
        self.control = load(HERE / "control_plan.json")
        self.state = {r["date"]: r for r in self.b["state"]}
        self.targets = {r["date"]: r for r in self.b["targets"]}
        self.prices = {dt(r["close_available_not_before_utc"]): r for r in self.b["spot"]}
        self.feature = {}
        self.daily = {}
        for key in ("features", "extended"):
            self.feature[key] = {dt(r["available_utc"]): r for r in self.b[key]}
        for key in ("spot", "futures"):
            self.daily[key] = {dt(r["close_available_not_before_utc"]): r for r in self.b[key]}
        funding = {}
        for key in ("funding_monthly", "funding_recent"):
            for row in self.b[key]:
                stamp = dt(row["observed_utc"])
                # Keep conflicting sources unavailable at this time instead of resolving by order.
                funding.setdefault(stamp, set()).add(float(row["funding_rate"]))
        self.funding = sorted((t, next(iter(v)) if len(v) == 1 else None) for t, v in funding.items())
        self.funding_times = [t for t, _ in self.funding]

    def funding_asof(self, anchor):
        i = bisect_left(self.funding_times, anchor) - 1
        if i < 0:
            return None
        stamp, rat = self.funding[i]
        return {"observed_at": stamp.isoformat(), "rate": rat,
                "age_hours": (anchor - stamp).total_seconds() / 3600}

    def oi_asof(self, anchor):
        candidates = [row for d in (anchor.date() - DAY, anchor.date())
                      for row in oi_archive(d) if row[0] < anchor]
        if not candidates:
            return None
        stamp, value = candidates[-1]
        age = (anchor - stamp).total_seconds() / 60
        if age > 10:
            return None
        if any(t == stamp and v != value for t, v in candidates):
            return None
        return {"observed_at": stamp.isoformat(), "oi_eth": value, "age_minutes": age}

    def daily_asof(self, anchor):
        t = utc_day(anchor.date())
        origin = str(t.date() - DAY)
        assert t <= anchor
        return {"boundary": t.isoformat(), "origin": origin, "observed_state": self.state.get(origin),
                "original_target_levels": self.targets.get(origin), "selected_direction_forecast": None,
                "a_to_h_probability_vector": None,
                **{key: value.get(t) for key, value in (self.feature | self.daily).items()}}

    def at(self, anchor):
        # An exact event minute is excluded. The previous complete minute's close is the pre-event reference.
        boundary = anchor.replace(second=0, microsecond=0)
        if boundary == anchor:
            boundary -= MIN
        assert boundary < anchor
        start = boundary - timedelta(hours=1)
        start_price, end_price = last_close("spot", start), last_close("spot", boundary)
        return {
            "anchor": anchor.isoformat(), "bar_boundary": boundary.isoformat(),
            "publication_latency_verified": False, "spot_close": end_price,
            "previous_hour_return_percent": (end_price / start_price - 1) * 100 if start_price and end_price else None,
            "spotFlow60m": flow("spot", start, boundary), "futuresFlow60m": flow("futures", start, boundary),
            "oi": self.oi_asof(boundary), "funding": self.funding_asof(boundary), "daily": self.daily_asof(anchor),
        }

    def control_time(self, item):
        day = self.control.get(item["day"])
        return dt(item["event_anchor_at"]).replace(**dict(zip(
            ("year", "month", "day"), map(int, day.split("-")), strict=True))) if day else None


def verify_manifest():
    source = load(HERE / "source_manifest.json")
    for record in source:
        if "sha256" in record:
            content = (HERE / "raw" / record["name"]).read_bytes()
            assert len(content) == record["bytes"] and sha256(content).hexdigest() == record["sha256"]
    return dict(Counter(str(r.get("http", "unknown")) for r in source))
