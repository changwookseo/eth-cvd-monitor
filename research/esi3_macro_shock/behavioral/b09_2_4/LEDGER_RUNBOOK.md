# 정본 발행부터 성숙 결과까지

1. 원본 발행 담당자가 읽기 전용 정본 발행 위치를 확인한다. 실제 운영 입력·출력 원문, 원본 모델 ID·코드 커밋, 최초 공개 시각을 입증하는 발행 기록을 함께 확보한다. Git 파일 또는 독립 발행 레코드의 run ID·artifact ID·해시·검증된 공개 시각을 연결한다. 계산 시각, KST 09시 초기화, 실제 최초 발행 및 MACRO 최초 관측 시각을 각각 보존한다.
2. 기존 behavioral/b09_2/ledger.py의 put-object로 입력·출력·발행 증거 바이트를 넣는다. append에 정본 publisher의 prediction_id, 모델 ID, 코드·원본 커밋, 대상·정의·만기와 시각, 세 객체 해시, canonical_as_published 분류를 전달한다. 반환된 prediction_receipt_id와 영수증 SHA256을 증거에 연결한다.
3. 실제 만기 후 기존 판정 정의의 원본 결과를 확보한다. 같은 prediction_id, 원본 prediction_receipt_id 및 영수증 SHA256, target_id·definition_id·maturity_at, 실제 결과 가용·관측 시각을 outcome으로 append한다. 승인된 원본 1·7·30일 목표 접촉과 기존 10일 오류의 정의를 분리한다. 미성숙·다른 정의는 편입하지 않는다.
4. verify --prior-inventory로 키·바이트·이전 저장본·만기를 검사하고 승인된 저장 위치에 추가 커밋한다. GitHub 원격 해시와 영수증을 재조회한다. 분석에는 기존 B07 조건을 적용한다.

실행 도구는 B09-2 계약의 기존 put-object, append, verify 그대로다. 확인 시점의 MACRO 원격 자료는 제한 복원과 관측 자료였으며 실발행 정본을 연결할 수 있는 쌍은 0건이다. [기존 원장 계약](../b09_2/CALL_AND_RESUME.md) · [원격 자료 점검](LEDGER_READBACK.json)
