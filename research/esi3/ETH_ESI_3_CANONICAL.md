# 이더 3.0 정본
2026-12-01 — 사용자 승인 7개 파트 재편 (연구 설계, 운영 모델 확정 아님)

## 1. 연구 목적
ETH의 가격 움직임을 수학적으로 분석하고, 과거 유사한 시장 상태의 데이터를 바탕으로 현재 추세의 원인과 진행 정도를 파악하며, 향후 추세의 지속 및 전환 가능성을 사전에 판단함과 동시에 앞으로의 예상 수치를 예상하는 통합 분석 시스템을 구축한다.

## 2. 연구 원칙
외부 자금 및 매크로 제외. 시장형태 연구는 보류. 신규 독립 모델 반복 생성 지양. 기존 연구 데이터 최대한 활용. 정상 신호 보존 및 오류 개선. main 및 ESI 2.0 변경 금지.

## 3. 전체 연구 진행 구조
1. 기초 데이터 확보 및 통합 — 가격·현물·선물·OI·펀딩비·청산 (청산은 부족한 커버리지로 보조, 필수 아님).
2. 가격 움직임의 수학적 분석 — 기울기·강도·길이·가속도·변동성.
3. 가격 움직임의 원인 분석 — 수급과 가격의 관계 및 시간차.
4. 현재 추세의 진행 정도 분석 — 지속 기간·누적 변화량·감속·가속.
5. 추세 지속 및 전환 가능성 판단 — 기존 함수·전환 신호 통합, 가격·수급 충돌, 목표가 도달 후 돌파·방어·횡보, 추세 무효화 조건, 확률 산출 및 신뢰도 검증.
6. 예상 가격 수치 산출 — 1일·7일·30일 예상 가격 및 변동 범위, 목표가 도달 순서·기간·큰 조정 위험.
7. 최종 통합 검증 — 방향 적중률·가격 오차·선행성·확률 신뢰도.

## 4. 최종적으로 얻고자 하는 결과
|최종 분석 항목|산출 결과|
|---|---|
|현재 시장 상태|상승·하락·둔화·반등 등|
|가격 움직임의 원인|현물·선물·청산·수급 변화 등|
|현재 추세의 강도|수치화|
|현재 추세의 진행 정도|과거 유사 사례 대비 진행 수준|
|추세 지속 가능성|확률|
|추세 전환 가능성|확률|
|예상 가격|1일·7일·30일|
|예상 가격 상단·하단|기간별 가격 범위|
|예상 가격 도달 가능성|가격별 확률|
|기존 판단의 무효화 조건|가격 및 수급 기준|

## 5. 유효 후보 배치 (승인된 연구 활용 방향)
|후보|정본 단계|관측 근거|
|---|---|---|
|지지·저항 거리|4,6|7일 이내 도달: 1 ATR 이내 52/64=81.25%, 1~2 ATR 16/34=47.06%, 2 ATR 초과 8/34=23.53%|
|도달 후 종가 위치|4,5|3일 뒤 돌파: 바깥 10/14, 경계 8/22, 안쪽 5/40|
|선물 수급 가속도|3,4,5|돌파율 양수 22/55=40%, 음수·0 1/21=4.76%|
|가격 위치·수급 통합|5,7|평가 28건 기준 19/28, 위치 21/28, 통합 22/28; Brier .21900/.17255/.16726|
|가격선 도달 시간 및 역방향 위험|4,6|성공 사례 평균 1.62/3.69/4.38일, 1 ATR 이내 역방향 1 ATR 이전 도달 45/64=70.31%|
|청산성 충격 강도|3,6|충격 후보 도달 10/14=71.43%, 일반 66/118=55.93%; 강제청산 직접 확인 아님|

### 적용 순서
기존 전환 신호 유지 → 방향별 목표 가격선 거리·도달 가능성 → 도달 이후 종가 위치와 선물 가속도, 현물·OI·펀딩비로 돌파/방어 재평가 → 다음 가격선 및 추세 지속/전환/횡보 → 기존 신호 오류 검증.
가격 도달과 돌파는 별개 사건. 동일 확률로 보거나 단순 합산·곱셈 금지. 도달 당일 종가는 그날 마감 이후에만 활용. 거리 통계는 재테스트 표본 조건부 통계이며 일반 실시간 확률 아님.
지지저항: 과거 180일 ±5일 확정 피벗, 이전 14일 ATR, 0.25 ATR 접촉 허용. 선물 비중은 고정 50% 문턱 없이 연속 수준·속도·가속도 분석. 3일 거래량 가중 순 CVD 비중의 방향 조정 2차 차분/2를 비중 가속도로 사용. 현물은 중장기 누적 압력, 선물은 단기 추진력 가설. 수급 단독 및 방향 일치 단독은 독립 판단 조건으로 채택하지 않음.
학습 2021.12~2024.12, 평가 2025.01~2026.11. 반복 사용된 평가 구간 및 소표본 한계로 모든 수치는 탐색적 후보. 신규 독립 평가 또는 순차 검증 필요. 미래 데이터 누출 금지.

## 6. 다음 실행 체크포인트
기존 EWMA 433 신호와 오류 분류를 재현. 잠정 94 오류(76 전환 미발생 관련,15 너무 이른 신호,3 기타), 정상 169 고유 및 77 중복, 초기 선행 38은 보존 검증 대상. 94는 평가 자료를 활용한 탐색 결과로 독립 검증 확정 아님. 기존 체크포인트 PRICE_REVERSAL_RESUME_CHECKPOINT_20261201.md와 SPACE_FUNCTION_RESUME_CHECKPOINT.md 유지. 6-4-6 고정 규칙 변경 금지.
전체 신호에 시점별 후보 조건 적용, 정상 손실·오류 감소·신호 지연·Brier·가격 오차 별도 비교. 성능 검증 전 운영 모델 가중치 및 적중률 변경 금지. 실제 코드 통합 및 백테스트는 미수행.

## 7. 연구 재편 및 최신 실행 순서
구 PART5 독립 유사도 연구 종료. 기존 결과와 파일명 보존; 구 PART5-1/2 및 PART5_REVISED_STRUCTURE_20261201.md는 역사 자료이며 후속 실행 계획으로 사용하지 않는다. 구 PART6→신 PART5, 구 PART7→신 PART6, 구 PART8→신 PART7. 기존 6-4-6은 역사적 고정 규칙 식별자로 유지.
신 PART5: 5-1 기존 연구 성과 연결 및 추세 지속·전환 조건 통합(돌파·방어·횡보, 가격·수급 충돌, 무효화 조건 포함); 5-2 기간과 상호 배타적 결과 정의 후 지속·전환·횡보 확률 산출; 5-3 확률 신뢰도 검증. 기존 전환 신호 보존, 미검증 부분만 보완.
신 PART6: 기존 공간 통계 재사용, 목표가·조정 기준가 도달 순서와 실제 큰 조정 빈도, 1/7/30일 가격 및 범위, 도달 기간과 가격별 확률. 동일일 순서 불명 구분. 큰 조정과 추세 무효화 구분.
신 PART7: 최종 통합 및 독립/순차 검증. 기존 후보와 접선 기울기 배치는 목적에 따라 새 번호로 이관. PART2~4 연구 종료는 운영 성능 확정이 아님. PART1 수집 보완 병행. 다음 실행은 신 PART5-1이며 이번 변경은 구조만 수정, 신규 검증 미수행. main 및 ESI2 변경 금지.

## 8. PART5 재검증 및 중복 연구 금지 (최신 실행 우선)
NEW_PART5_2_THREE_OUTCOMES_20261201.json은 역사적 실패 실험으로 보존하되 신규 1 ATR 지속 기준 및 3분류 모델은 후속 적용 제외. 현재 PART2 EWMA 전환 감지, PART3 기존 오류 개선 조건, PART4 상태 및 공간 후보를 그대로 연결. 6-4-6 전체 방향 모델 및 확률은 제외하고 별도 보존. 별개 사건의 확률을 합산하거나 100%로 강제 정규화하지 않음. 신규 횡보 기준 연구는 보류. 기존 자료에 없는 확률만 필요 시 산출. PART5-1 기존 조건 대조 및 날짜별 오류 재집계 완료: NEW_PART5_REVALIDATION_20261201.json, 187→130→125→57→56(마지막 가정), 정상169/중복77/선행38 보존. 94 별도 체크포인트. 날짜 재집계는 규칙 실행 및 독립 검증이 아님. PART5-2 현재 모델의 추세 상태·전환 결과를 동일 시점에 실제 연결하는 작업이 남음; PART5-3 기존 확률의 의미/표본/한계 확인, 완성 모델 검증 PART7. 신규 기준 최적화 금지. main/ESI2 변경 금지.

## 9. PART5 모델 분리 정정 (최우선)
# PART 5 수정 정본 — 2026-12-01
사용자 지시: 6-4-6은 별도 보존 모델이며 현재 ETH ESI 3.0의 기본 방향 모델이 아니다. 기존 47개 조건 전체와 조건별 검증 데이터는 연구 후보 자료로 보존·활용한다. 기존 6-4-6의 일괄 방향 판단 체계, 1/3/7일 방향 출력 및 53~55% 적중률은 현재 모델에 연결하지 않는다. PART3에서 오류 감소에 활용한 조건과 결과는 유지한다. STAGE3_47_REPLAY_20261201.json에서 22개 규칙, 14개 고유 조건, 16383개 조합, 74개 안전 후보, 추가 오류 5건 제거 및 정상 손실0 확인. 최초 47개 전부의 실제 검토 여부는 이 파일만으로 확정 불가. 미검증 조건을 자동 채택하지 않는다. 공통 원천 데이터 사용은 모델 결합이 아니다.
## 5-1 기존 연구 연결
PART2 가격 기울기·가속도·EWMA 전환 신호, PART3 현물·선물·OI·펀딩·공간·접선 오류 개선, PART4 시간·누적 가격 변화·강도·감속·수급·공간 상태를 연결한다. 기존 1.5 prior ATR14 확인 추세는 관측 상태이며 예측 신호와 구분한다. 기존 433 신호, 정상169(선행38 포함), 중복77, 오류187; 기존 보완125, 탐색57, 가정56, 별도94 체크포인트 유지. 날짜 재집계와 실제 규칙 실행 구분. 정상 보호. 새로운 기준 또는 6-4-6 방향 출력 결합 금지.
## 5-2 추세 지속 및 전환 판단
현재 추세 상태와 기존 개선 EWMA 전환 후보를 동일 시점에 연결하고 현물/선물 수급·가격 반응·공간 함수로 기존 유효 조건을 적용한다. 목표가 도달 후 종가 위치 및 선물 가속도로 돌파/방어 후보 재평가. 가격·수급 충돌은 기록, 자동 반전 금지. 추세 무효화는 기존 확인 상태와 후보 조건 구분. 새로운 1 ATR 지속 분류 및 신규 유사도 모델 제외. 기존 규칙의 실제 실행 가능 여부 및 누락 확인 후 연결; 과거 오류 날짜를 실시간 필터로 사용 금지.
## 5-3 현재 모델의 확률 및 적용 조건
PART4-7 소진 후보 7일 반대 종가 43/69, 둔화+원거리 방향 유지32/34; 확정 전환과 반대 종가 구분. 공간 연구 종가 바깥/경계/안쪽 돌파10/14,8/22,5/40; 선물 가속도 양수22/55, 비양수1/21; 위치+수급 통합 적중22/28 Brier .16726. 서로 다른 사건·표본이며 합산 금지. 목표 도달1028/1144, 큰 조정 없는 도달927/1144는 PART6 이관. 기존 통계의 표본·시점·조건·한계 확인, 부족한 확률만 산출. 6-4-6 확률 제외. 독립/최종 통합 검증 PART7. 운영 확률 미확정.
## 상태
이번 수정은 구조 및 출처 정정이며 신규 백테스트 또는 실행 코드 통합 아님. 기존 PART2~4 결과 보존. 다음은 5-1 현재 모델의 실행 가능한 기존 조건 목록과 신호 연결 확인. 이전 NEW_PART5_1_INTEGRATION_20261201.md 및 NEW_PART5_2_THREE_OUTCOMES_20261201.json은 역사 자료. main/ESI2 변경 금지.

## 10. 최신 연구 재개 체크포인트 — 2026-12-02, PART6-4 I-1 사용자 선택
사용자는 I-1을 1/7/30일 모두의 후속 연구 기준으로 선택했다. 운영 모델 확정 아님. I-2(절대 수급·가격 반응 효율 결합) 및 전체 거래량 추세선 일괄 결합은 불채택. 6-4-6 별도 보존, main/ESI2 변경 금지. 기존 PART2~5 연구와 오류 보호 조건 보존하되 I-1 실험에 전체 오류 규칙이 실행되었다고 주장하지 않는다.
I-1 = 기간별 특화 B + 현물/선물 각각 로그 전체 거래량 OLS 단기-장기 기울기 차이, 5배 스케일 및 ±5 clipping. 1일 3-7일, 7일 7-15일, 30일 15-30일. B: 1일 상태 one-hot 4개와 방향보정 접선/가속도 부호; 7일 상태 4개, 방향보정 현물/선물 7일 순수급 부호, 추세 age min(30)/30; 30일 방향보정 현물/선물 7/15일 순수급 부호. 상태: age<=3 초기, 방향보정 7일 가격 변화 및 현물 순수급7일-직전7일 모두 양수 강화, 둘 다 비양수 및 방향보정 현물15일 순수급 비양수 소진, 나머지 둔화. 기준 확률은 거리 ATR 구간 <.5/<1/<2/<3/나머지 및 관측 추세 일치 여부, Beta(2,2) 평활; 성숙 라벨만 순차 로지스틱 offset 학습, lr=.05/sqrt(1+k/200), L2=.02. 신규 두 변수 가중치 현물/선물: 1일 -0.034028/-0.044071, 7일 0.005422/-0.032596, 30일 0.135806/0.139878. 동시 조건 충족 요구 없음.
데이터 Binance 현물/선물 일봉 공통 2525일(2020-01-01~2026-11-29). 2022년 이후 평가 n=3387/3375/3329, 적중 2659/2583/2661 (78.51/76.53/79.93%), Brier .15592791/.16606198/.14319645. 2025년 이후 n=1325/1313/1267, 적중 1058/993/982 (79.85/75.63/77.51%), Brier .14695429/.16985361/.15786857. B 대비 전체 적중 +1/+2/+5건, Brier 1/7일 소폭 악화, 30일 개선. 재구성 단순 기준 전체 Brier는 더 우수. 표본 유지 100%. 반복 사용 평가, 독립 검증 아님.
2026-11-29 기준 종가 1656.21, 상승 목표 1822.06 도달확률 4.10598/43.82526/53.65873%, 하락 목표 1538 도달확률 6.71704/29.83231/64.55389%. 목표 도달 여부이지 예상 종가나 방향 확률 아님. 실시간 수치 아님. 실험은 정확한 가격선 접촉을 사용하여 정본 0.25 ATR 허용 접촉과 다름; 원본 모델과 직접 비교 금지, 최종 통합 전 기준 정합성 확인. 연속 매수/매도 강도 직접 보정 미채택; I-1은 전체 거래량 추세 변화 반영.
다음 실행: PART6-4 예상 종가 산출 마무리(목표가 도달과 구분), 이후 예상 상하단 범위 및 가격 오차/확률 신뢰도, PART7 통합·독립 검증. PART5-1 실행 규칙 누락 및 오류 재현도 최종 통합 전 확인. 이번 저장은 연구 선택과 체크포인트 기록이며 실행 코드 배포나 신규 백테스트 아님.


## 11. PART 7 integration baseline correction (2026-12-02)
User explicitly selects the best prior research result of 57 residual errors as the integration target, not the inferior 73-error intermediate result. Preserve 169 normal, 77 duplicate and 38 early (subset of normal) signals. Historical target: 303 retained signals, 57 errors, 130/187 removed (69.52%). The 16 additional candidate removals (space 8, reaction 12, overlap 4) do not overlap the saved pair/mask/tangent/spot removals. This is a historical date-overlap result, not an executable filter or independent validation. Restore original causal feature definitions and replay the complete union from raw data; do not use dates as filters, invent thresholds, or claim 57 achieved operationally before replay. 73 is only an intermediate replay checkpoint, not the selected final model. Preserve I-1 and relative-distance candidate, keep legacy 6-4-6 separate. No main or ESI2 changes.


## 12. 원본 복원 감사 — 2026-12-02
57건은 기존 탐색 연구 기록의 재집계 확정값(303 신호, 정상169, 중복77, 선행38, 오류57)이며 단순 목표가 아니다. 실행 및 독립 검증은 별개. 과거 대화 검색에서 11/30 접선 중복 제거 후 57건 기록 및 시간순 교차검증 84 오류 중 2 제거/정상14 손실 기록을 찾았으나 정확한 원본 공식은 미확인(대화 검색 요약, 원본 검증 필요). PART5_1_REMAINING_RULE_SOURCE_AUDIT_20261201.json: 공간19/반응16 규칙, 공간 폭/위치/lead 및 반응/정렬 정의 누락, 펀딩 변화 생략. PART5_1_SPACE_DERIVATIVE_JOIN_20261201.json: 확인 피벗 ±5, 180일, prior ATR14, 가격 후방차분 및 선물 가중 비중 가속도 재구성본만 확인. NEW_PART5_REVALIDATION_20261201.json: 57건 날짜 재집계. GitHub 커밋 검색 space 결과 없음(전체 브랜치 이력 조사 완료 아님). 원본 미발견 상태에서 신규 공식이나 날짜 필터 금지. 확인된 출처와 미확인 내용을 분리 보존. 이후 원본 복원시 코드, 변수, 임계값, 데이터 SHA, 결과를 함께 저장. main/ESI2 변경 금지.


## 13. 기존 원본 추가 발견 (2026-12-02)
SPATIAL_ZONE_STRENGTH_REPLAY.json blob 2420e1face0816d34cbf6995f0452a4a8600a6ab: 365d confirmed +/-5 pivots with 10d outcome known strictly before signal; halfwidth .5 current SMA ATR14; within 2 ATR of edge, same side or inside; A >=3 touches span>=90d close-assigned volume share>=5%; B >=2 span>=30d share>=2.5%; C >=2 or share>=2.5%; D otherwise; strongest then nearest. Daily close volume proxy not VPVR. SPATIAL_PIVOT_REPLAY.json blob a17becc915302783eedf8008609615db9352bb80: prior180d strict unique +/-5 pivots confirmed strictly before signal, support below/resistance above, SMA ATR14 distance. REGIME_PRICE_IMPACT_REPLAY.json blob e1ce7a906bb7706a860955ad1119fc9d88105cea: six states volume up/adverse return down; volume up/adverse return not down/efficiency down; volume up other; volume not up/adverse return down; reversal or flat; other. 30 pseudo counts, spot/futures 1/2/3d, pre2025 train, 2025 selection, H1 exploratory, 15d purge, 3d cooldown. PART3_CLOSE_PART4_START_20261201.md blob 89926344740f5856a60bc0f1f03060e49a4170fc confirms retrospective 57, tangent-only45/common15/reaction-only8; annual residual raw 2 removed/14 protected lost, scaled4/6. These are recovered original research definitions, not proof they are identical to the 19 spatial/16 reaction error filters. Do not substitute them without source linkage. Earlier claim that formulas were not saved is withdrawn; location of exact rule definitions remains unresolved. No new thresholds or backtest. main/ESI2 unchanged.


## 14. PART 7 — 57건 산출 경로 정정 (2026-12-02)
이 절은 앞선 §11–13의 73→57 경로를 최종 연구 기준으로 해석한 부분에 우선한다. 원본 STAGE3_TANGENT_OVERLAP_20261201.json: 기존 잔여125, 접선 기울기 제거60, 가격 반응 제거23, 중복15, 순제거68, 잔여57, 정상 손실0. 접선 단독45, 반응 단독8, 공통15. 즉 125−(60+23−15)=57. 최초187 대비130 제거(69.52%), 정상169, 중복77, 선행38(정상의 부분집합), 잔여 전체303, 중복 제외 정상 비중169/226=74.78%. 57은 기존 탐색 연구 결과로 확정하며 73은 별도 재구성 경로의 중간값일 뿐이다. 원본 method: partial reconstructed price reaction comparator, funding change omitted, original spatial-slope rules not replayed, exploratory test-selected rules. STAGE3_TANGENT_NORMALIZED_20261201.json: annual expanding walk-forward, 10-day purge, price derivatives normalized by prior ATR14/previous close in percent, flow derivatives by prior30 rolling imbalance SD; residual raw removed2/protected lost14, scaled removed4/lost6. STAGE3_TANGENT_WALKFORWARD_20261201.json: conditional on retrospective125 baseline, not independent full pipeline. Preserve these source files and exact stored rules; no date filters, no claim of executable full57 or independent performance. PART7 integration uses this historical result, I-1 and relative distance unchanged; no legacy6-4-6 mixing. No new backtest or execution code changes. main/ESI2 unchanged.


## 15. 최종 접선 규칙 원본 확인 (2026-12-02)
STAGE3_TANGENT_AUDIT_20261201.json blob 8b1870859f7876d4de59022d5859a7270876a120: results price 20 rules/21 dates, price+flow 106 rules/52 dates, space+lead 125 rules/60 dates. 최종 선택은 space+lead의 기존 125 규칙이며 106개를 최종으로 오인하지 않는다. 106 대비 추가 날짜 ["2021-07-01","2022-01-09","2022-04-28","2022-06-04","2024-05-03","2024-09-02","2025-10-31","2026-04-09"], 기존 누락 []. 반응23 날짜와 실제 교집합 15, 합집합 68, 잔여 57. 원본 names 및 rules의 j/sign/v 임계값 그대로 보존. 가격 및 3일 정규화 CVD의 causal endpoint quadratic derivatives, 3/5/7일; support/resistance/width/position/spotLead/futureLead 포함. 정확한 feature 생성 코드 연결 및 전체 실행은 아직 미완료. 날짜를 실시간 필터로 사용 금지. 신규 조건 선정 금지. main/ESI2 변경 금지.

## 16. 최종 통합 복구 진행
실행 진입점은 저장소 루트에서 `python research/esi3/esi3_provisional_integration.py --date YYYY-MM-DD`이다. 집계 상태와 누락 정의는 [최종 통합 진행 기록](ETH_ESI3_FINAL_INTEGRATION_PROGRESS.json)에 기록한다.

- PART 3은 현재 EWMA 후보에 문서에 명시된 현물 CVD1/CVD7 오류 조건을 적용한다. 저장된 27개 쌍의 계산 가능한 항목은 진단에 연결했다. 원본 57건 경로의 접선·공간·반응 합집합은 실행 복구가 남아 있다.
- PART 4는 확인 이후 기간, 누적 변위, 방향 보정 가격 미분과 고정 상태 조건을 연결했다. 상태 표시는 기존 후보의 m7 입력과 연구상 지위를 유지하며, 원래 PART 4-6의 m7 입력 정의는 미확인이다.
- PART 5는 7일 현물·선물 수급 정렬과 보조 접촉 연구의 관측 시점 종가 위치·선물 가속도를 출력한다. 최종 지속·전환 판단은 원본 조건 복구가 필요하며 최종 예측은 비어 있다.
- PART 2의 기존 EWMA와 PART 6의 사용자 승인 A–H 실행을 사용한다. PART 6은 승인 기록의 E–H 근사 복원 상태를 따른다. 57건 연구 결과와 별도 6-4-6 자료를 보존한다.

## 17. 추가 원본 탐색 및 PART 5 결합 진단
- PART 3의 106개 가격·수급 규칙과 125개 공간·선행 포함 규칙은 각각 저장된 규칙 그룹이다. 반응 규칙은 16개다. 시점별 실행은 원본 연구의 접선 제거 60건, 반응 제거 23건, 중복 15건, 순제거 68건, 잔여 57건을 과거 연구 참조로 출력한다. [접선 원본](STAGE3_TANGENT_AUDIT_20261201.json) · [57건 산출 기록](STAGE3_TANGENT_OVERLAP_20261201.json)
- PART 5-1의 재구성 기록은 방향 보정한 ATR 정규화 일별 로그 수익률의 7일 평균을 `m7`로 사용한다. 기존 시장 형태 함수의 해당 값을 PART 5 당일 상태·수급·신호 진단에 연결했다. 원래 PART 4-6 계산식의 확인 상태와 기존 PART 4 후보 출력은 유지한다. [PART 5-1 결합 기록](PART5_1_CURRENT_DATE_JOIN_20261201.json) · [PART 5-2 결합 기록](PART5_2_STATE_SIGNAL_JOIN_20261201.json)
- PART 5 당일 진단에는 기존 3일 거래량 가중 선물 CVD의 방향 보정 가속도가 포함된다. 최종 판정은 원본 실행 정의 확인이 필요하다. [PART 5 확률 체크포인트](PART5_3_PROBABILITY_CHECKPOINT_20261201.json)

## 18. 실행 가능한 PART 5 관측 종점
- 당일 결합 진단에 관측 추세 방향의 전방·후방 피벗 거리를 ATR 단위로 연결했다.
- 접촉 3일 뒤 종가 위치는 원점의 0.25 ATR 접촉 밴드로 관측 종료일에 판정한다. 7일 추세 관측 창은 최초 반대 확인일과 종점의 반대 상태 또는 복귀 여부를 기록한다. 두 출력은 관측 사실이며 미래 판정에는 사용하지 않는다. [접촉 기록](PART5_2_3_TOUCH_BREAK_LINK_20261201.json) · [무효화 관측 기록](PART5_2_4_INVALIDATION_20261201.json)
- `--skip-historical-signal-audit`로 과거 EWMA 대조를 생략하고 현재 경로를 실행할 수 있다. 미확보 입력·산식·임계값은 [진행 기록](ETH_ESI3_FINAL_INTEGRATION_PROGRESS.json)의 `unresolved_function_inventory`에 기록한다.

## 19. 사용자 승인 제한 복원 실행 모델
- PART 3 공간 입력은 엄격한 ±5일 확정 피벗과 180일 이력, prior ATR14, 상승 후보의 지지 및 하락 후보의 저항을 사용한다. 접선·공간 결합은 기존 폭·위치·선행 근사와 저장된 125개 쌍의 엄격 비교를 실행한다. 106개 가격·수급 진단은 별도 유지한다.
- 가격 반응 복원값은 각 3·7·15일 종가 변화의 일평균 ATR 배수에 거래량 가중 CVD 부호를 곱한다. 정렬값은 후보 방향을 곱한 가중 CVD 비율이며, 변화값은 최근 7일과 직전 7일의 가중 CVD 비율 차이를 방향 보정한 퍼센트포인트다. 저장된 16개 규칙의 임계값을 그대로 실행한다. 이 입력 변환은 승인된 범위의 복원 선택이다.
- 오류 보정은 현물, 저장된 안전 쌍, 접선·공간, 가격 반응 적중의 합집합이다. 적중이 없고 미확정 규칙이 남으면 보류한다. 57건은 과거 집계이며 이 실행 모델의 성능 지표로 사용하지 않는다.
- PART 4 상태에는 PART 5-1에 기록된 일별 ATR 정규화 로그수익률의 방향 보정 7일 평균을 사용한다. PART 5는 장중 목표가 접촉 후 밴드 밖 종가와 양의 선물 가속도를 돌파 후보, 밴드 안쪽 종가와 비양의 가속도를 방어 후보로 본다. 경계와 충돌은 보류한다.
- 최종 판정은 관측된 ATR 전환, 보정 후 남은 EWMA 전환 후보, 수급과 상태가 지지하는 지속 후보, 둔화와 방어가 함께 나타나는 횡보 후보를 구분한다. 자료 부족 및 근거 충돌 시 `indeterminate`를 반환한다. PART 6 A–H는 기존 목표가 및 조건부 출력으로 함께 제공한다. 복원 과정의 사례 일치 여부와 한계는 [진행 기록](ETH_ESI3_FINAL_INTEGRATION_PROGRESS.json)에 기록한다.
