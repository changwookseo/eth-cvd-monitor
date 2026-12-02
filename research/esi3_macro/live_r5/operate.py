"""Read-only R5 report composition using the preserved R1/R2 implementation."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "live_r2"))
from report import COHORTS, Store, clock, payload, report, shock, snapshot, timestamp

REACTION_SIGN = {"상승 지지": 1, "하락 압력": -1}


def read(path):
    return json.loads(path.read_bytes())


def alignment(store, slot, pressure, cohort):
    key = "eth_only_forecast_id" if cohort == "original" else "macro_research_baseline_id"
    ident = slot.get(key) if slot else None
    if ident is None:
        return "판정 불가 · 같은 시점 예측 미확인"
    row = store.get(ident)
    if row["meta"].get("provenance") != cohort:
        raise ValueError("unexpected forecast provenance")
    raw = payload(store, row)
    model = raw.get("model_output", raw)
    decision = model.get("final_prediction") or raw.get("final_market_decision") or {}
    observed = decision.get("observed_direction")
    if observed not in (-1, 1) or pressure not in REACTION_SIGN:
        return "판정 불가 · 비교 가능한 방향 근거 부족"
    state = "일치" if REACTION_SIGN[pressure] == observed else "상충"
    return f"{state} · 당시 ETH 관측 추세 기준"


def risk_table(store, view):
    cutoff = timestamp(view["cutoff_utc"])
    rows = []
    for event in view["official_events"]:
        released, scheduled = event["release_at"], event["scheduled_at"]
        if released:
            status = "공개 확인"
        elif scheduled and timestamp(scheduled) > cutoff:
            status = "발표 대기"
        else:
            status = "실제 공개 시각 미확인"
        label, reason = shock(store, event, view["actual_event_cross_checks"])
        # R2 combines the two display cohorts. R5 shows each comparison separately.
        reason = reason.split(" 당시 관측 추세와 ", 1)[0]
        slot = next((row for row in view["actual_event_cross_checks"]
                     if row["event_revision_id"] == event["receipt_id"] and row["phase"] == "plus_5m"), None)
        rows.append({"event_id":event["event_id"],"status":status,"scheduled_at":scheduled,
                     "release_at":released,"macro_observation":label,"reason":reason,
                     "comparison":{cohort:alignment(store,slot,label,cohort) for cohort in COHORTS},
                     "source":event["source"],"receipt_id":event["receipt_id"]})
    return rows


def operate(store, cutoff, source_commit):
    view = snapshot(store, cutoff)
    risks = risk_table(store, view)
    a = read(ROOT / "live_r4/R4A_RESULTS.json")
    b = read(ROOT / "live_r4/R4B_RESULTS.json")
    # Reuse the full R2 operating layout, including the original 48 displayed probabilities.
    base = report(store, cutoff, source_commit)
    lines = ["## R5 이벤트 위험 관찰", "",
             "공식 일정은 관찰 구간을 정하는 데 사용합니다. 발표 후 수급 분류는 확인된 관측을 설명합니다.", ""]
    for row in risks:
        lines += [f"- **{row['event_id']}** · {row['status']} · {clock(row['release_at'] or row['scheduled_at'])} · "
                  f"**{row['macro_observation']}**. {row['reason']} "
                  f"[공식 출처]({row['source']})"]
        lines += [f"  - {name} — {row['comparison'][cohort]}."
                  for cohort,name in COHORTS.items()]
    if not risks:
        lines += ["검증된 일정 또는 공개 근거가 있는 이벤트가 조회 범위에 없습니다."]
    lines += ["", "## R4 참고 통계", "",
              "| 과거 구간 | 5분 표본 | 상승 / 하락 | 평균 반응 | 평균 95% CI |",
              "|---|---:|---:|---:|---:|"]
    history = {}
    for period in ("180","365","730"):
        cell = a["windows"][period]["windows"]["5m"]
        history[period] = cell
        low, high = cell["mean_ci95_t_descriptive"]
        lines.append(f"| {period}일 | {cell['n']} | {cell['up']} / {cell['down']} | {cell['mean']:+.4f}% "
                     f"| {low:+.4f}% ~ {high:+.4f}% |")
    lines += ["", f"시차 검정 {a['lag_tests']}개. R4의 독립 결합 검증 표본은 "
              f"{b['independent_published_forecast_pairs']}건이며 개선 효과는 미확정입니다. "
              "현재 방향·A–H·목표가에는 가중치를 적용하지 않습니다.", "",
              "## 장기 연구", "",
              "실시간 표본 축적과 M08 진입 점검은 기존 경로를 유지합니다. "
              "정본 예측의 동시대 발행, 매크로 결합 성과, 검증된 서프라이즈와 성숙 결과는 장기 연구에서 다룹니다. "
              "M08·M09는 기존 진입 조건 충족과 별도 승인 후에만 시작합니다."]
    return base + "\n\n" + "\n".join(lines), {"risks":risks,"reference_5m":history,
            "prediction_receipts":{cohort:row["receipt_id"] for cohort,row in view["predictions"].items()},
            "independent_prediction_pairs":b["independent_published_forecast_pairs"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", help="ISO 8601 with timezone")
    args = parser.parse_args()
    head = subprocess.check_output(["git","-C",str(ROOT),"rev-parse","HEAD"],text=True).strip()
    cutoff = timestamp(args.cutoff) if args.cutoff else datetime.now(timezone.utc)
    print(operate(Store(ROOT/"prospective/ledger"),cutoff,head)[0])
