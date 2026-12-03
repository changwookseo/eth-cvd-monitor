# B08 행동재무학·행동경제학 연구 데이터베이스

**데이터베이스 구축 완료. B07 성능은 미입증이며 재개 대기 중이다.**

B00~B07의 논문 89편, 이론 6개, 등록된 원본 학술 수식 6건과 후속 수식 주석, 관측 변수 12개, BH01~BH16, 원본 함수·자료 참조 30개를 연결한다. 논문 ID·DOI·접근 기록, 변수의 측정 범위, 기존 함수와 대안 설명, 근거·반대 결과, 기존 통합 보관소에 등록된 개정 이력을 보존했다. 원문 재배포 범위는 각 기존 접근 기록을 따른다. 학술 수식이나 관측 변수를 운영 계수로 변환하지 않았다.

| 분류 | 내용 |
|---|---|
| 검증 완료 | B00~B05 학술 자료·출처 검토, B06 설계 및 B07 원본 가용성 감사 |
| 미입증 | B07의 추가 예측력과 기존 오류 감소. 정본 독립 쌍 0건이며 실제 모델 적합과 효과 산출은 이루어지지 않았다. |
| 보류 | B07 재개 및 BH01~BH16의 실증 검정. S07-8-3의 15분 B도 기존 독립 검증 후보다. |
| 기각 | M05 A~D 및 M06 가격 보정의 기존 판단을 해당 연구 범위에 보존한다. B07 성능에는 별도 판정을 부여하지 않았다. |

## 조회

저장소 루트에서 다음 명령을 실행한다.

```sh
python research/esi3_macro_shock/research_archive/archive.py call '행동 연구 데이터베이스'
python research/esi3_macro_shock/behavioral/b08/database.py summary
python research/esi3_macro_shock/behavioral/b08/database.py find BH16
python research/esi3_macro_shock/behavioral/b08/database.py find F01
python research/esi3_macro_shock/behavioral/b08/database.py status on_hold
python research/esi3_macro_shock/behavioral/b08/database.py check
```

`DATABASE.json`은 ID별로 기계 조회할 수 있는 B00~B07 스냅샷이다. `find`는 키, DOI, 용어 및 연결 레코드를 대소문자 구분 없이 조회한다. `status`는 `verification_complete`, `not_proven`, `on_hold`, `rejected`를 반환한다. 기존 원본을 핀한 Git 객체와 SHA256을 사용한다. 새로운 연구의 현재 상태는 통합 보관소에 추가 개정으로 기록한다. B08 스냅샷과 앞선 파일을 보존한다.

## B07 재개

[동결 프로토콜](../b06/B07_PROTOCOL.md)과 [B07 반입 규격](../b07/INTAKE.md)을 적용한다. 당시 정본 발행 증거, 시점별 입력 및 T1 계보, 동일 정의·시점·만기의 성숙 결과, 사전 봉인한 비중첩 독립 코호트를 확보해야 한다. 최소 독립 완결 짝 30건, 방향별 최소 10건, 지표별 성숙 결과 30건, 누락률 10% 이하와 기존 통계·채택 기준을 유지한다. [최종 체크포인트](CHECKPOINT.json)
