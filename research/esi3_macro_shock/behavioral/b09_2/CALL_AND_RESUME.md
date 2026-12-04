# B09-2 호출과 재개

통합 호출은 `행동 수급 관찰`이다. 조회 시에는 [관찰 보고서](REPORT.md)와 [상세 결과](OBSERVATION.json)를 읽는다. 갱신은 연구 브랜치에서 다음처럼 검증된 기존 ETH 3.0 수집 커밋을 지정해 실행한다. 추가 거래소 API나 Cron 설정은 필요 없다. Git 부분 체크아웃은 원래 GitHub 객체를 먼저 불러와야 할 수 있다.

```sh
PYTHONDONTWRITEBYTECODE=1 python research/esi3_macro_shock/behavioral/b09_2/observe.py \
  --source-commit 38eda57218075f6892dce7ad968b5474ec2e59e8 \
  --as-of 2026-12-04T00:10:30+00:00 --output /tmp/b09_2_observation.json
```

현재 창과 기준 창의 같은 거래소·시장·마감 키가 모두 있는 경우만 결합한다. 가용 시각을 넘은 캡처는 차단하고 값이 충돌하면 폐기한다. 현물과 선물은 각기 따로 계산하며 요약의 공통 마감은 가장 최근 양쪽에서 확인된 경계다. 예약 경계와 보고 기준 시각도 보존한다. 소스에 기록된 수집 시각은 관찰의 증거이며 정본 예측 발행의 증거로 사용하지 않는다.

## 향후 실시간 발행과 만기 원장

`ledger.py`의 `put-object`는 원본 입력·예측 출력·실제 발행 증거·결과 원문을 SHA256 경로로 보관한다. `append`는 순서가 고정된 JSON 영수증을 덮어쓰기 없이 원자적으로 추가한다. 같은 ID와 같은 바이트의 재전송은 허용한다. 다른 바이트의 재기록은 거부한다. `verify --prior-inventory <이전에 커밋한 JSON>`으로 기존 영수증 삭제·변경 여부, 원본 해시, 시각 및 만기 링크를 검증한다.

- 예측 영수증은 `kind=prediction`, `model_id`, `prediction_id`, `provenance=canonical_as_published`, 원본 `source`·`source_commit`, `cutoff`·`generated_at`·`published_at`·`first_observed_at`·`recorded_at`, `input_sha256`·`output_sha256`·`publication_evidence_sha256`를 요구한다. `targets`는 원본 목표 ID에 `definition_id`와 `maturity_at`을 연결한다. 같은 마감에서 실제 발행이 더 늦으면 각각의 시각을 보존한다.
- 결과 영수증은 `kind=outcome`, 원본 `prediction_id`와 `prediction_receipt_id`·`prediction_receipt_sha256`, `target_id`·`definition_id`·`maturity_at`·`outcome_available_at`, `source`·`source_commit`·`first_observed_at`·`recorded_at`·`outcome_sha256`를 요구한다. 성숙 전에는 기록하지 않는다. 목표별 성숙 결과는 원본 예측에 새 영수증으로 연결한다.
- 발행 증거의 실제 진위는 기존 읽기 전용 발행 경로와 대조해야 한다. 소스 검증 담당자가 검증한 원본을 입력한다. 원장 인벤토리와 객체·영수증을 Git에 추가하고 원격 SHA를 재조회해 고정한다. 파일 쓰기 방지와 SHA256은 변경 탐지를 제공하며, 관리자의 파일 삭제나 브랜치 강제 재작성을 막는 WORM 또는 저장소 정책은 이번 작업에서 설정하지 않았다.

실제 정본 발행·만기 원장은 공급이 확보될 때 연결한다. 이번에 검증한 원장 테스트는 합성 레코드다. 현재 관찰 출력은 예측·정본 발행 영수증으로 등록하지 않았다. 생성 모델·운영 스케줄러는 설정하지 않았다. B07 독립 짝 기준과 P3의 15분 독립 후보 상태를 유지한다.
