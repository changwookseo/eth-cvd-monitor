# M07 ETH 3.0 원본 공급 원인 진단

## 탐색 범위

GitHub에서 main과 research/eth-esi-3의 공통 조상 16aeb01252b8dec8fad870d066fdf48370e40f13을 확인했다. 분기 비교에서 ETH 3.0 측은 1,050 커밋, 순변경 파일 198개다. 공통 조상에서 통합 커밋까지 879 커밋·190개 순변경 파일, 통합 커밋 이후 171 커밋·21개 순변경 파일, 운영 보고서 저장 이후 165 커밋·19개 순변경 파일을 비교했다. 파일 목록을 대상으로 호출·정본·운영·통합·PART 6·Actions 경로를 확인했고, 식별된 파일과 개별 커밋 본문을 조회했다. 커넥터의 비교 API는 순변경 파일을 반환하고 디렉터리 재귀 열거와 개별 커밋 전체 목록은 반환하지 않는다. 따라서 분기 변경 범위를 조사했으며, 상속 파일 전체 및 삭제·복구된 모든 중간 버전까지 열람했다는 의미는 아니다.

## 승인·실행·결과

- `research/esi3/ETH_ESI_3_0_REPORT_CALL_RULES.md`, blob `ef8c1f4e1fde9443319a75148a7ac5037e8b4fef`. 2026-12-02 승인 호출명은 ‘이더 3.0 정본’ / ‘ETH ESI 3.0 보고서’. 필수 절차 4–6은 최신 완결 UTC 날짜로 기존 제한 복원 실행, 날짜·입력 SHA·실행 ID와 함께 결과 JSON 저장·재조회, 48개 확률과 최종 판정 검증을 요구한다. KST 09시는 완결 일봉 기준이다. 승인 대상은 보고서 형식과 명시된 제한 복원 운용이다.
- `research/esi3/ETH_ESI_3_CANONICAL.md` §15–19 및 `research/esi3/ETH_ESI3_FINAL_INTEGRATION_PROGRESS.json`. 커밋 `0c9168fdbda45e3fdc6969ce8043c408b1174c49`에서 승인된 7개 제한 복원 함수를 통합했다. 접선은 공간·선행 포함 125개 규칙이 선택됐으며, 57건은 역사 연구 참조다. PART 6의 A–H 실행 승인에는 E–H 근사 복원 범위가 붙는다. 원본 동등성과 예측 성능 검증은 진행 기록에서 미확정이다. `ETH_ESI3_RECOVERY_RESUME_20261202.md`는 확인 run 46775113874, 코드 `ff8b6fa21aa3ee006452286170a8f13d9a8921b6`, 2,495일 목표·ATR 일치와 A–H 적중률 24개 일치를 기록한다. E–H 가중치 차이도 기록돼 있어 전체 일대일 동등성으로 확대할 수 없다.
- 실제 `research/esi3/ETH_ESI3_OPERATIONS_20261202.json`을 저장한 커밋은 `79049c30d76452fa020289e6ea3f331c9e5d937f`다. `model_execution.command`는 `python research/esi3/esi3_provisional_integration.py --date 2026-11-29 --skip-historical-signal-audit`, 입력은 `519ec3aadc3aa40c81cd29151245de8f49c09241`, 모델 코드 커밋은 `0c9168fdbda45e3fdc6969ce8043c408b1174c49`다. 계산 종료는 12월 2일 14:21:21 KST, 보고서 생성은 14:22:01, Git 커밋 메타데이터는 14:22:30이다. 모델 입력의 기준은 11월 30일 09:00 KST, 보고서의 최신 달력상 마감은 12월 2일 09:00이다.
- 결과의 `final_market_decision.decision`은 `indeterminate`, 관측 방향은 `-1`, 후보 방향은 null이다. `model_output.part6.targets`는 지지 1538 및 저항 1822.06. `model_output.part6.probabilities.ABCD/EFGH`에는 지지·저항 × 1·7·30일 × 8개 모델의 확률 48개가 실제로 들어 있다. 최종 상태는 `LIMITED_RECONSTRUCTION_EXECUTED`다.
- 모델 CLI의 직접 출력은 `research/esi3/ESI3_ASOF_PROVISIONAL_<date>.json`이다. `.github/workflows/esi3-date-replay.yml`은 `workflow_dispatch` 및 지정 파일 push에 실행되어 `esi3-date-replay` 아티팩트를 업로드한다. run 46814710672/아티팩트 15572727764는 별도의 제한 복원 실행 증거다. 운영 JSON의 기록된 로컬 명령과 이 run을 같은 발행으로 귀속할 증거는 없다.

## 원인과 MACRO 연결 판정

| 구분 | 진단 |
| --- | --- |
| 원본 계산식 | 전체 산식 소실이 아니다. 승인된 실행 코드와 저장된 조건이 있다. 원본과 완전 동일한 57건 통합 필터 실행, 일부 공간 폭·위치·선행 수급 및 반응 입력 정의는 `ORIGINAL_SOURCE_RECOVERY_INDEX_20261202.json` 및 진행 기록에서 미확보로 남는다. |
| 실행 경로 | CLI와 재생 Actions가 작동한다. 호출 규정은 최신 결과 생성·저장을 요청하지만 재생 YAML에는 매일 자동 게시 스케줄이 없다. 시장 수집 Cron의 작동은 모델 실행·발행 증거와 별개다. |
| 결과 저장 | 단일 운영 JSON에 실제 방향·확률·목표가가 들어 있으므로 이 건은 저장 실패가 아니다. 저장 커밋 이후 분기 비교에서 새 날짜의 운영 JSON은 발견하지 못했다. 현재 MACRO는 운영 JSON을 원본 그대로 읽고 보고서 증거로 보존할 수 있다. |
| 최초 발행 | 모델 기준시각·계산 완료·보고서 생성·커밋 시각은 각각 존재한다. 이 보고서가 최초로 공개된 정확한 시각은 확인하지 못했다. 다른 재생 run의 업로드 시각을 대입할 수 없다. MACRO 관측을 과거 공개 시각으로 소급할 수 없다. |

따라서 승인된 **제한 복원 운영 보고서의 읽기 전용 보존은 가능**하다. 원래 모델과 동등한 동시대 정본 예측의 검증 표본 편입에는 별도의 원본 동등성 및 해당 결과의 발행 증거가 필요하다. 진단 문서만 저장하며 수집기·정본·확률·목표가는 변경하지 않는다.
