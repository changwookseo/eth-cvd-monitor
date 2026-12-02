"""Reproduce the read-only M01 audit from the archived FRED response."""
import hashlib
import json
from copy import deepcopy
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
import re
import sys
from zoneinfo import ZoneInfo

RUN = Path(__file__).resolve().parent
sys.path.insert(0, str(RUN.parent))
from m01_context import CONTRACT, combine, timestamp

SOURCE = "https://fred.stlouisfed.org/series/DGS10"
BASELINE_NAMES = ("PART6_1_TARGET_LEVELS_20261201", "PART6_2_TARGET_TOUCH_20261201")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def main():
    raw = (RUN / "DGS10.html").read_bytes()
    page = raw.decode()
    fetch_start = (RUN / "DGS10.fetch-start").read_text().strip()
    cutoff = (RUN / "DGS10.fetch-end").read_text().strip()
    assert timestamp(fetch_start) <= timestamp(cutoff)
    rows = re.findall(
        r'<td align="right">(\d{4}-\d{2}-\d{2}):&nbsp;</td>\s*'
        r'<td align="right" class="series-obs value">([\d.]+)</td>', page
    )
    assert rows and rows == sorted(rows, reverse=True)
    assert len({date for date, _ in rows}) == len(rows)
    observed_date, latest = rows[0]
    assert latest != "."
    previous_date, previous = next(row for row in rows[1:] if row[1] != ".")
    updated_text = re.search(r'title="([^"]+ CST)"', page).group(1)
    availability = datetime.strptime(updated_text, "%b %d, %Y %I:%M %p CST")
    availability = availability.replace(tzinfo=ZoneInfo("America/Chicago")).astimezone(timezone.utc)
    # Observation hour is unspecified. Use the end of the reported US observation day.
    observation_bound = datetime.fromisoformat(observed_date + "T23:59:59")
    observation_bound = observation_bound.replace(tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
    assert observation_bound <= availability <= timestamp(fetch_start)
    assert Decimal(latest).is_finite()
    record = dict(
        source=SOURCE, observed_at=observation_bound.isoformat(),
        published_at=availability.isoformat(), fetched_at=cutoff,
        value=float(latest), unit="percent", status="VERIFIED",
    )

    baseline = {}
    provenance = {}
    for name in BASELINE_NAMES:
        filename = name + ".json"
        original = (RUN.parent / filename).read_bytes()
        baseline[name] = json.loads(original)
        provenance[name] = dict(path="research/esi3/" + filename, sha256=digest(original))
    before = digest(canonical(baseline))
    result = combine(baseline, {"us10y": record}, cutoff)
    assert result["baseline"] == baseline and result["baseline"] is not baseline
    result["baseline"][BASELINE_NAMES[0]]["latest"]["up"][0]["level"] = -1
    assert digest(canonical(baseline)) == before
    result = combine(baseline, {"us10y": record}, cutoff)
    assert result["probability_adjustment"] is None and result["external_context"] == {"us10y": record}
    assert len(result["missing"]) == 11

    future = (timestamp(cutoff) + timedelta(seconds=1)).isoformat()
    unknown = ["oi", "cvd", "funding", "price", "volume", "support_resistance",
               "fibonacci", "trend", "eth_btc", "liquidations", "stablecoins", "esi2_score"]
    cases = [(key, record, False, "allowlist") for key in unknown]
    cases += [( "us10y", dict(record, **{field: future}), False, "future " + field)
              for field in ("observed_at", "published_at", "fetched_at")]
    cases += [
        ("us10y", dict(record, unit="bps"), False, "wrong unit"),
        ("us10y", dict(record, status="STALE"), False, "provider labels stale"),
        ("us10y", dict(record, status="PROVISIONAL"), False, "provisional"),
        ("us10y", dict(record, observed_at=observed_date), False, "timezone missing"),
        ("us10y", dict(record, extra=True), False, "extra field"),
        ("us10y", {k: v for k, v in record.items() if k != "source"}, False, "missing field"),
        ("us10y", dict(record, published_at="2026-01-01T00:00:00Z"), False, "invalid time order"),
        ("us10y", dict(record, observed_at="2020-01-01T00:00:00Z",
                       published_at="2020-01-02T00:00:00Z"), False, "old but labeled verified"),
        ("us10y", dict(record, value="4.93"), False, "numeric string"),
        ("us10y", dict(record, value=True), False, "boolean"),
        ("us10y", dict(record, source=5), False, "non-string source"),
        ("rsi", dict(record, unit="index", value={"timeframe": "1h", "rsi": 60, "oi": 1}),
         False, "nested excluded data and unsupported timeframe"),
    ]
    findings = []
    for key, sample, allowed, label in cases:
        checked = combine({}, {key: sample}, cutoff)
        accepted = key in checked["external_context"]
        findings.append(dict(case=label, key=key, sample=sample, expected_accepted=allowed,
                             actual_accepted=accepted, passed=allowed == accepted,
                             rejection=checked["rejected"].get(key)))
    # JSON decoding erases the first repeated series key before combine sees it.
    serialized = '{"us10y":' + json.dumps(record) + ',"us10y":' + json.dumps(dict(record, value=5)) + '}'
    decoded = json.loads(serialized)
    duplicate = combine({}, decoded, cutoff)
    findings.append(dict(case="duplicate JSON member last wins", sample_json=serialized,
                         expected_accepted=False, actual_accepted=bool(duplicate["external_context"]),
                         accepted_record=duplicate["external_context"].get("us10y"), passed=False))

    external = {key: value for key, value in result.items() if key != "baseline"}
    # A prior value is descriptive source context only, not a second admitted contract input.
    external["market_context"] = dict(
        asof=cutoff, series="DGS10", observation_date=observed_date, prior_date=previous_date,
        prior_percent=float(previous), change_basis_points=float((Decimal(latest) - Decimal(previous)) * 100),
        interpretation_ko="직전 공개 관측치 대비 1bp 하락했다. 단일 금리 관측치로 ETH 방향을 판단하지 않는다.",
    )
    (RUN / "external_context.json").write_text(json.dumps(external, ensure_ascii=False, indent=2) + "\n")
    audit = dict(
        run_id=RUN.name, asof=cutoff, fetch_start=fetch_start, source=SOURCE, raw_sha256=digest(raw),
        availability_basis="FRED update timestamp, used as observed availability of the page value",
        observation_basis="End of US Eastern observation date as conservative upper bound, not the actual fixing instant",
        source_table=rows, observation_age_hours=(timestamp(cutoff) - observation_bound).total_seconds() / 3600,
        update_age_hours=(timestamp(cutoff) - availability).total_seconds() / 3600,
        freshness_basis="Latest displayed FRED row at collection; no contract freshness SLA or automatic age check",
        baseline_source_commit=CONTRACT["base_sha"], baseline_files=provenance,
        baseline_input_sha256=before, baseline_output_sha256=digest(canonical(result["baseline"])),
        nested_copy_isolated=True, baseline_probability_adjustment=None,
        checks=findings, checks_passed=sum(check["passed"] for check in findings),
        checks_failed=sum(not check["passed"] for check in findings),
    )
    print(json.dumps(audit, ensure_ascii=False, indent=2))
    return 1 if audit["checks_failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
