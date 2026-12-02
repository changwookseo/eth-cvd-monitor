"""Build the fixed ETH ESI 3.0 MACRO LIVE Markdown report."""
import argparse
from decimal import Decimal, InvalidOperation
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "live_r1"))
from snapshot import TITLE, Store, available, payload, snapshot, timestamp

KST = ZoneInfo("Asia/Seoul")
COHORTS = {"original": "ETH 3.0 정본", "macro_research_limited": "MACRO 제한 복원 연구 모델"}
PHASES = {"minus_7d": "7일 전", "minus_3d": "3일 전", "minus_1d": "1일 전",
          "minus_4h": "4시간 전", "minus_1h": "1시간 전", "pre": "발표 직전",
          "plus_5m": "발표 5분 후", "reset_09_kst": "다음 09시"}


def clock(value):
    return timestamp(value).astimezone(KST).strftime("%Y-%m-%d %H:%M:%S KST") if value else "—"


def flow(source, data):
    if source.endswith("/spot_live_latest.json"):
        item = data.get("binance") or {}
        return ("현물", item) if item.get("status") == "VERIFIED_COMPLETED_5M" else ("현물", {})
    return "선물", data.get("futures_cvd_5m") or {}


def lead(store, event, cutoff):
    for slot in sorted(store.rows("slots"), key=lambda row: row["cutoff"]):
        phase = slot["phase"]
        if (slot["event_id"] != event["event_id"] or phase not in PHASES
                or slot["event_revision_id"] != event["receipt_id"] or timestamp(slot["cutoff"]) > cutoff):
            continue
        at = timestamp(slot["cutoff"])
        values = {}
        for source, item in slot["market_observations"].items():
            if not source.endswith(("/spot_live_latest.json", "/binance_live_latest.json")):
                continue
            row = store.get(item["receipt_id"])
            if (not row["meta"].get("observed_at") or not 0 <= item["age_seconds"] <= 900
                    or not available(row, at)):
                continue
            name, observed = flow(source, payload(store, row))
            if observed.get("net_eth") is not None:
                values[name] = observed["net_eth"]
        yield PHASES[phase], clock(slot["cutoff"]), values, slot.get("macro_research_baseline_id"), slot["basis"]


def describe_decision(value):
    return {1: "상승", -1: "하락"}.get(value, "미확정")


def shock(store, event, actual_slots):
    """Describe confirmed joint changes in net flow, without attributing causation."""
    phase = next((row for row in actual_slots if row["phase"] == "plus_5m"
                  and row["event_revision_id"] == event["receipt_id"]), None)
    if not phase or not event["release_at"] or event["receipt_id"] not in (
            phase["macro_auxiliary"]["event_evidence_ids_asof"]):
        return "판단 불가", "검증된 발표와 +5분 반응 쌍이 없습니다."
    at = timestamp(phase["cutoff"])
    release = timestamp(event["release_at"])
    directions = {}
    pairs = phase.get("raw_market_response", {}).get("matched_raw_observations", {})
    for source, pair in pairs.items():
        if not source.endswith(("/spot_live_latest.json", "/binance_live_latest.json")):
            continue
        before, after = (store.get(pair[key]) for key in ("before_id", "after_id"))
        stamps = [row["meta"].get("observed_at") for row in (before, after)]
        if (not all(stamps) or not release - timedelta(minutes=15) <= timestamp(stamps[0]) < release
                or not release <= timestamp(stamps[1]) <= at or not available(after, at)
                or not available(before, release) or timestamp(before["first_seen_at"]) >= release):
            continue
        name, old = flow(source, payload(store, before))
        _, new = flow(source, payload(store, after))
        try:
            old_net, new_net = (Decimal(str(item.get("net_eth", "NaN"))) for item in (old, new))
            if old_net.is_finite() and new_net.is_finite():
                directions[name] = new_net - old_net
        except InvalidOperation:
            continue
    if directions.keys() != {"현물", "선물"}:
        return "판단 불가", "동시대의 완결 현물·선물 수급 비교가 모두 확보되지 않았습니다."
    spot, future = directions["현물"], directions["선물"]
    sign = 1 if spot > 0 and future > 0 else -1 if spot < 0 and future < 0 else 0 if spot == future == 0 else None
    label = {1: "상승 지지", -1: "하락 압력", 0: "중립"}.get(sign, "판단 불가")
    comparison = "미판정"
    ident = phase.get("eth_only_forecast_id") or phase.get("macro_research_baseline_id")
    if ident and sign in (-1, 1):
        raw = payload(store, store.get(ident))
        trend = raw.get("model_output", raw).get("final_prediction", {}).get("observed_direction")
        if trend in (-1, 1):
            comparison = "일치" if trend == sign else "충돌"
    return label, f"+5분 현물 순수급 변화 {spot:+} ETH, 선물 {future:+} ETH. 당시 관측 추세와 {comparison}. 인과 효과 및 가격 예측은 미판정입니다."


def report(store, cutoff, source_commit):
    view = snapshot(store, cutoff)
    out = [f"# {TITLE}", "", f"**조회 기준** {clock(cutoff.isoformat())} · **자료 커밋** `{source_commit}`",
           "", "## ETH 방향·기울기·목표가", ""]
    for cohort, title in COHORTS.items():
        current = view["predictions"].get(cohort)
        if not current:
            out += [f"**{title}** — 이 시점까지 발행이 확인된 원본 예측 없음.", ""]
            continue
        raw = payload(store, store.get(current["receipt_id"]))
        data = raw.get("model_output", raw)
        decision = current["decision"] or {}
        targets = current["targets"] or {}
        features = data.get("existing_features") or {}
        out += [f"**{title}** — 최종 판정 `{decision.get('decision', '미확인')}`, "
                f"관측 추세 {describe_decision(decision.get('observed_direction'))}, "
                f"후보 방향 {describe_decision(decision.get('candidate_direction'))}.",
                f"- 모델 기준 {clock(current['origin_at'])} · 생성 {clock(current['generated_at'])} · 최초 관측 {clock(current['first_seen_at'])}.",
                f"- 목표가 지지 **{targets.get('support', '—')}**, 저항 **{targets.get('resistance', '—')}**.",
                "- 5·10·20일 로그가격 기울기 원본 " + " / ".join(
                    str(features.get(f"price_log_slope_{day}", "—")) for day in (5, 10, 20)) + ".",
                f"- 원본 영수증 `{current['receipt_id']}` · SHA256 `{current['sha256']}`.", ""]
        daily = data.get("part4_observed") or {}
        for key, label in (("spot", "현물"), ("futures", "선물")):
            values = daily.get(key) or {}
            if values:
                out += [f"- {label} 1·3·7·15일 순 CVD ETH " + " / ".join(
                    str(values.get(day, {}).get("cvd", "—")) for day in ("1", "3", "7", "15")) + "."]
        if daily:
            out.append("")
        probabilities = current["probabilities"] or {}
        if {"ABCD", "EFGH"} <= probabilities.keys():
            out += ["| 만기·대상 | A | B | C | D | E | F | G | H |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
            for horizon in ("1", "7", "30"):
                for side, label in (("support", "지지"), ("resistance", "저항")):
                    parts = [row.get("p") for group in ("ABCD", "EFGH")
                             for row in probabilities[group].get(horizon, {}).get(side, [])]
                    if len(parts) == 8:
                        out.append(f"| {horizon}일 {label} | " + " | ".join(
                            f"{p:.4%}" if p is not None else "—" for p in parts) + " |")
            out.append("")
        out.extend(["표의 백분율은 저장된 확률을 표시용으로 변환했습니다.", ""])

    out += ["## 최신 5분 수급", "", "| 시장 | 관측 시각 | 매수 ETH | 매도 ETH | 순수급 ETH |",
            "|---|---|---:|---:|---:|"]
    for row in view["market_observations"]:
        name, item = flow(row["source"], row["data"] or {})
        vals = [item.get(key, "—") for key in ("taker_buy_eth", "taker_sell_eth", "net_eth")]
        out.append(f"| {name} | {clock(row['observed_at'])}{'' if row['fresh'] else ' (지연)'} | "
                   + " | ".join(map(str, vals)) + " |")
    out += ["", "## 매크로 영향과 일치·충돌", ""]
    assessments = [(event["event_id"], *shock(store, event, view["actual_event_cross_checks"]))
                   for event in view["official_events"]]
    if not assessments:
        out += ["**판단 불가.** 평가 가능한 이벤트 근거가 없습니다.", ""]
    for event_id, label, reason in assessments:
        out += [f"- {event_id} **{label}**. {reason}"]
    out.append("")
    treasury = view["macro_market_context"].get("us10y")
    if treasury:
        out += [f"- 미국 10년물 **{treasury['value']}%**. 검증된 저장 관측이며 공개는 {clock(treasury['published_at'])}. "
                "비교 가능한 새 관측이 없어 상승·하락 압력으로 분류하지 않습니다."]
    names = {"CUSR0000SA0": "CPI 지수", "CES0000000001": "비농업 고용(천 명)", "LNS14000000": "실업률(%)"}
    for item in view["bls_vintages"]:
        value = item["latest_returned_row"]
        stale = " · 오래된 수집" if item["collection_stale"] else ""
        out += [f"- BLS {names.get(item['series'], item['series'])} **{value['value']}**, "
                f"{value['year']}-{value['period']} API판{stale}. 최초 발표치와 서프라이즈는 미확인."]
    out += ["", "## 주요 이벤트 7일 전부터", ""]
    if not view["official_events"]:
        out += ["이 조회 범위에 공식 일정 또는 실제 공개 증거가 없습니다.", ""]
    for event in view["official_events"]:
        out += [f"### {event['event_id']}", "",
                f"예정 {clock(event['scheduled_at'])} · 실제 공개 {clock(event['release_at'])}. [공식 출처]({event['source']})", ""]
        observed = list(lead(store, event, cutoff))
        if observed:
            out += ["| 시점 | 마감 | 현물 순수급 ETH | 선물 순수급 ETH | 기준 |",
                    "|---|---|---:|---:|---|"]
            out += [f"| {phase} | {at} | {values.get('현물', '—')} | {values.get('선물', '—')} | "
                    f"{'예정' if basis == 'planned' else '실제'} · {'연구 예측 연결' if ident else '예측 미연결'} |"
                    for phase, at, values, ident, basis in observed]
            out.append("")
        else:
            out += ["봉인된 선행 관측이 없습니다.", ""]
    out += ["## 적용 보류", "",
            "DXY·ETH 현물 ETF·BOJ·지정학은 LIVE 방향 입력에서 보류합니다. 10년물 추가 실험의 Brier 악화와 "
            "M05·M06 기각 기록을 적용합니다. 기존 방향·A–H 확률·목표가에는 보정이 없습니다.", ""]
    return "\n".join(out).rstrip()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", help="ISO 8601 시각. 생략 시 현재 UTC")
    parser.add_argument("--source-commit", required=True, help="조회한 원장의 Git 커밋")
    args = parser.parse_args()
    cutoff = timestamp(args.cutoff) if args.cutoff else datetime.now(timezone.utc)
    print(report(Store(ROOT / "prospective/ledger"), cutoff, args.source_commit))
