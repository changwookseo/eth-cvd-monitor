# 보류 연구와 재개 기준

재개할 때는 [연구 협업 원칙](RESEARCH_COLLABORATION_PROTOCOL.md)에 따라 관련 원본과 이전 판정을 먼저 확인한다.

| 연구 | 상태와 재개 근거 |
|---|---|
| M08·M09 | 고정 M08 진입 스냅샷은 완결 독립 사건 0이다. 기존 30건·누락률 10% 이하의 점검 및 별도 승인을 따른다. 승인 없이 M08·M09를 실행하지 않는다. |
| S09 | S06의 고정 S07 기준을 따른다. 독립 완결 짝 30 및 기준 방향별 10, 누락률 10% 이하, 동일 시점·목표·만기, 비중첩과 사전 성능·비열등 기준이 필요하다. |
| S07-8-3 | 15분 B를 동결 A에 대조한다. 기존 홀드아웃은 독립 검증에 재사용하지 않는다. |
| S07-8-4 | 저점 재시험의 실행 가능한 원본과 동등성 증거가 있어야 D·F·G를 검증한다. 최초 접촉 함수는 대체하지 않는다. |
| S07-8-5 | 가격 방어 잔차 변화 가설의 입력·결측 규칙·15분 결과를 먼저 고정하고, 신규 비중첩 표본으로 A·B와 비교한다. 새 운영 모델은 없다. |
| 청산 결합 | 실제 시간대별 체결량과 완전한 범위가 필요하다. 스냅샷을 총 청산량으로 보지 않는다. |
| H01~H09 | 후속 가설 9개는 가설 레지스트리에 있다. 기존 부분 작업과 신규 미실행 효과 검증을 구분한다. |

등록 날짜의 상태는 원본 스냅샷의 기록이다. 활성 자동 수집 결과는 기존 소비 경로에서 확인한다. 통합 호출에서 승인이나 채택을 자동 수행하지 않는다.

BEHAVIORAL B03은 관측 변수와 대안 설명을 정의하는 단계다. 별도 연구 지시 뒤 [계획](../behavioral/RESEARCH_PLAN.md)과 [가설](../behavioral/ETH_HYPOTHESES.json)을 읽고 재개한다.

BEHAVIORAL B03 측정 설계는 완료됐다. B04 원천과 시점 감사에는 별도 지시가 필요하다. [B03 체크포인트](../behavioral/b03/CHECKPOINT.json)

BEHAVIORAL B04 후속 문헌 검토를 저장했다. [B04 체크포인트](../behavioral/b04/CHECKPOINT.json) 이후 B05는 별도 지시가 있을 때 진행한다.

BEHAVIORAL B05 문헌 검토를 완료했다. [B05 체크포인트](../behavioral/b05/CHECKPOINT.json)와 [ETH 연결 및 평가 조건](../behavioral/b05/ETH_CONNECTIONS.md)을 재개 시 먼저 참고한다. BH15·BH16에 대해 동일 정의의 독립 검증은 시작하지 않았다. B06은 별도 지시 전 대기한다.

BEHAVIORAL B06 결합 설계를 완료했다. 별도 B07 지시 후 [사전 기준](../behavioral/b06/B07_PROTOCOL.md)과 [체크포인트](../behavioral/b06/CHECKPOINT.json)를 먼저 적용한다. 당시 발행 원본과 성숙 라벨의 독립 비교 쌍이 부족하면 개선을 미입증으로 기록한다.

BEHAVIORAL B07은 정본 발행 증거와 성숙 오류 라벨이 있는 독립 짝이 확보되면 재개한다. [B07 체크포인트](../behavioral/b07/CHECKPOINT.json)와 [오프라인 반입 규격](../behavioral/b07/INTAKE.md)을 적용한다.

B08 데이터베이스 구축은 완료했다. 행동 연구는 [B08 최종 체크포인트](../behavioral/b08/CHECKPOINT.json)에서 재개 조건과 고정 프로토콜 해시를 확인한 뒤 B07 독립 검증을 재개한다.

B09-1에서 계산한 관측은 [결과](../behavioral/b09_1/REPORT.md)와 [체크포인트](../behavioral/b09_1/CHECKPOINT.json)에 있다. 당시 FGI·원본 D/E·성숙 G 자료가 확보되면 해당 부분만 재개한다. B07은 기존 동결 기준을 적용한다.

B09-1-1 [체크포인트](../behavioral/b09_1_1/CHECKPOINT.json)는 거래 방향별 상대 거래량과 순수급의 재사용 범위를 기록한다. 수요 지속성·예측 효과를 검증하려면 시점 증거와 독립 표본을 확보한다.

B09-1-2 [체크포인트](../behavioral/b09_1_2/CHECKPOINT.json)는 일별·분봉 분해와 12월 3일 관찰 전용 조건을 보존한다. 별도 예측 검증은 B07 동결 기준을 유지한다.

B09-1-3 [체크포인트](../behavioral/b09_1_3/CHECKPOINT.json)와 실제 [비교 지표](../behavioral/b09_1_3/RESULTS.json)를 재사용한다. 기존 평가 재사용 결과는 탐색용이며 독립 성능은 동결 B07 기준에 따라 검증한다.

[B09-1-4 체크포인트](../behavioral/b09_1_4/CHECKPOINT.json)에서 P0 동결 및 15분 P3 독립 후보 상태를 확인한다. 기존 분층 성과는 탐색이며 B07 독립 기준을 보존한다.

[B09-1-5 체크포인트](../behavioral/b09_1_5/CHECKPOINT.json)는 원본 시점과 수급 진단을 연결한다. 독립 오류 감소는 같은 시점 정본 발행 증거, 후보 조치와 성숙 결과를 갖춘 뒤 동결 B07 기준으로 검증한다.

[B09-2 호출 및 재개](../behavioral/b09_2/CALL_AND_RESUME.md)에 기존 수집 데이터 갱신과 발행·만기 원장 조건을 기록했다. 자동 수집 설정은 보존하고, B07 독립 검증 조건은 변경하지 않는다.

[B09-2-1 호출](../behavioral/b09_2_1/RUN.md)은 기존 수집 커밋으로 최신 관찰을 갱신한다. 새 일봉 감사, 연속 1분 원본, 당시 정본 발행과 성숙 결과는 검증된 항목만 연결한다.

[B09-2-2 실행·비용](../behavioral/b09_2_2/RUN.md)과 [체크포인트](../behavioral/b09_2_2/CHECKPOINT.json)를 보존한다. 일봉 원본 감사와 정본 발행의 증거가 확보되면 연결하며, 자동화는 별도 승인을 따른다.

[B09-2-3 실행·재개 조건](../behavioral/b09_2_3/RUN.md)에 OI·정본 원장 및 승인 대상을 기록했다. 기존 운영과 동결 B07 조건을 유지한다.

[B09-2-4 체크포인트](../behavioral/b09_2_4/CHECKPOINT.json)와 [정본 발행 원장 접합](../behavioral/b09_2_4/LEDGER_RUNBOOK.md)을 연결했다. 운영 기준과 B07을 보존한다.

[B09-2-5 호출과 복구](../behavioral/b09_2_5/RUN_AND_RECOVER.md)에 미해결 취소와 별도 예약 인증을 기록했다. 기존 ETH·MACRO Cron 및 B07을 보존한다.

B09-2-5의 [취소 원인과 독립 Cron 등록값](../behavioral/b09_2_5/AUTOMATION_CONNECTION.md)을 추가했다. 기존 단계의 후속이며 인증 전 자동 실행을 열지 않는다.

B09-2-5 [예약 인증 후속](../behavioral/b09_2_5/AUTOMATION_CONNECTION.md)은 SHOCK Actions 가드만 열었다. 새 Cron 작업의 Enable job 및 연속 실제 자동 3회 확인은 별도다.
