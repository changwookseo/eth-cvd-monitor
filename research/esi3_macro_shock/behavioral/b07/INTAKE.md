# B07 연구 전용 수집 및 실행 계약

## 읽기 전용 입력

기존 저장 경로에서 발행 바이트를 복사해 연구용 SHA256 객체 저장소에 넣는다. 원본 저장 경로를 수정하지 않는다. `audit_sources.py`는 고정 ETH·MACRO Git 객체와 연구 아카이브의 해시를 확인한다. 네트워크나 스케줄러는 직접 호출하지 않는다.

- 정본 어댑터에 실제 운영 보고서의 방향, A–H, 목표가, 모델·코드 버전, 공개 시각·발행 증거, 최초 관측 시각 및 내용 해시가 필요하다. 제한 복원은 기존 원장에 분리한다.
- 가격·현물·선물·깊이·비용 및 청산 항목은 같은 시장·단위의 완료 데이터와 실제 관측 시각을 갖춰야 한다. 기사와 FGI는 수정 시각·최초 발행·최초 관측을 보존한다. 미확보 항목은 비워두고 기록에 명시한다.
- 라벨 어댑터는 원본 목표·만기·정의 ID의 성숙 결과 및 해시를 추가한다. 원본 라벨의 방향·오류·정상 의미를 발행 파일과 대조한다. 사후 결과는 정본 및 특징 객체에 넣지 않는다.
- 중첩 목록은 S06/S07/S08과 S07-8-1~5에서 사용한 훈련·검증 및 대조 기간과 예측 ID 전수를 원본으로 봉인한다. 데이터 커버리지와 원본 지표의 재현 여부를 확인한 뒤, 결과 열람 전 수집 설정 및 열 정의를 커밋한다. 신규 코호트는 아직 봉인·모집하지 않았다.

## 실행 가능한 오프라인 검증

`PYTHONDONTWRITEBYTECODE=1 python admission.py <봉인설정.json> <후보행.jsonl> <SHA256객체디렉터리> --as-of <ISO-8601>` 형식이다. 봉인 설정은 `sealed_at`, `collection_start`, `collection_end`, `training_last_label_seen_at`, `prior_research_windows`, `prior_window_source_ids`, `prior_forecast_ids`, `columns`, `feature_definitions`, `definitions`를 갖는다. 열 계보에는 `series`, `transform`, `source_definition_sha256`, `unit`이 필요하다. 실제 원본 정의 ID와 출처 대조가 선행한다.

행은 `forecast_id`, `cluster`, `direction`, `history_start`, `cutoff`, `last_maturity`, `forecast`, `features`, `targets`, `outcomes`를 갖는다. G는 `existing_risk_alert`와 `existing_risk_alert_evidence`가 필요하다. 증거 객체는 `source`, `sha256`, `effective_at`, `first_seen_at`로 바이트에 연결한다. 예측은 정본 출처 분류와 별도 발행 증거, 특징은 실제 입력 이력의 시작과 유한 수치, 결과는 명시적 불리언과 동일 예측·대상·정의·만기가 필요하다. 학습과 홀드아웃은 같은 데이터 가용 시각 규칙이 적용된다. 내용 해시는 일치 여부를 증명하며, 정본·출처 분류와 봉인의 신뢰성은 원본과 커밋을 대조할 때 확정한다.

이 단계의 CLI는 모집 전제·중복·겹침·시간·라벨 성숙·결측과 채택 전 최소 표본을 검사한다. `paired_stats.py`는 승인된 군집별 이진 쌍에 대한 10,000회 신뢰구간 및 무작위화 비교와 고정 13개 Holm 가족을 제공한다. 실제 적합에 필요한 검증된 정본·특징·라벨 어댑터와 독립 코호트가 아직 공급되지 않았다. 따라서 L2 적합·예측·채택 실행은 하지 않았다. 합성 단위 테스트는 기능 확인용이고 시장 표본 수/효과에 포함하지 않는다. 세부 통계 기준은 [동결 B06 문서](../b06/B07_PROTOCOL.md)에 있다.
