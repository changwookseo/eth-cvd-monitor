# M01 검증 기록 · 2026-12-02

상태는 추가 검증 실패로 미완료다. 기존 입력 계약, 결합 코드, 단위 테스트와 체크포인트는 그대로 유지했다. 원본 ESI 3.0은 `aaf637ec879dec6814032c125e99783fe1cc613a`로 고정했다. 실행한 MACRO 브랜치의 시작 커밋은 `fc411f9d3bef9d6bccfcb3b9b6f6f67d3f5f513d`다. 원본 디렉터리 트리 SHA는 두 커밋에서 동일하다.

- `DGS10.html`은 수집한 원천 응답이다. 수집 시작·종료 UTC 시각은 별도 파일에 있다. FRED 화면의 갱신 시각을 이 관측값의 공개 확인 시각으로 사용했다. 관측 시각은 미국 동부 관측일의 종료 시각을 상한으로 사용했다. 정확한 고시 시각 및 최초 공개 시각은 확인되지 않았다. 이 표본의 시각은 다른 역사적 시점에 적용할 수 없다.
- `audit_results.json`에는 실제 표본, 경과 시간, 검증별 기대값과 실측값, 전체 원본 입력·출력 일치 해시가 있다. `external_context.json`에 외부 환경을 별도로 저장했다. 변동 폭은 (최근 수익률 % − 직전 유효 수익률 %) × 100bp다. 직전 수치는 공개 표의 설명용 비교값으로 사용했다.
- 기존 unittest 1개 통과. 추가 검증 22건 통과, 6건 실패. 오래된 VERIFIED 레코드, 숫자 문자열, 불리언, 숫자 출처, RSI 값 내부의 1시간 주기 및 금지 필드, JSON 중복 키가 허용됐다. 중복 키는 기본 JSON 역직렬화 단계에서 마지막 입력으로 덮어쓴다. 본 감사는 각 검증 표본에 독립적으로 게이트를 호출했다.
- 다음 검증에서는 출처별 공개 주기와 허용 경과 시간, 숫자·이벤트·기술지표별 값 구조, 1D/1W 및 SMA 기간, JSON 수신 단계 중복 거부와 기술지표 독립 가중 차단을 확인한다. M02의 출처 조사까지만 진행했다.

## 재현

MACRO 브랜치 체크아웃의 `research/esi3_macro`에서 실행한다. 처음 두 명령은 원본을 Git 객체에서 읽고 현재 경로에 임시로 둔다. 회귀 검증 스크립트의 종료 코드 1은 위 여섯 건의 실패를 재현한다.

```sh
git show aaf637ec879dec6814032c125e99783fe1cc613a:research/esi3/PART6_1_TARGET_LEVELS_20261201.json > PART6_1_TARGET_LEVELS_20261201.json
git show aaf637ec879dec6814032c125e99783fe1cc613a:research/esi3/PART6_2_TARGET_TOUCH_20261201.json > PART6_2_TARGET_TOUCH_20261201.json
python -m unittest -v test_m01_context.py
python m01_run_20261202/run_audit.py > /tmp/esi3-m01-audit-results.json
cmp /tmp/esi3-m01-audit-results.json m01_run_20261202/audit_results.json
```
