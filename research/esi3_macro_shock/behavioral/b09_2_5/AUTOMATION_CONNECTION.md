# B09-2-5 예약 연결 후속

## 47241738896 직접 원인

GitHub 체크 실행 144734307209의 주석에는 작업이 **4분 실행 제한을 초과**했다고 표시된다. 실행 API에는 cancelled, 시작 01:15:13 UTC, 완료 01:24:17 UTC로 기록됐다. 이 API 시각 차이 9분 4초는 직접 원인 메시지의 제한 시간과 별개다. 단계별 기록은 비어 있었고 저장 이후 어느 단계에서 막혔는지는 확인하지 못했다.

- **수집 코드**. 해당 실행은 HTTP 200의 증분 5봉과 연속 480봉 결과를 01:15:44 UTC에 원격 커밋 ab2845746fab8508a724ac6156bb7b315b36ba48에 보존했다. 수집 자체가 실패한 증거는 없다. 같은 마감의 새 러너 복원은 성공했다.
- **동시 실행**. 직전 SHOCK 실행은 01:13:47에 완료됐고 다음 실행은 취소 기록 이후 01:25:30에 시작했다. SHOCK 동시성 그룹과 cancel-in-progress=false가 적용됐다. 확인된 실행 구간에는 충돌이 없다.
- **사용자 취소**. actor 및 triggering_actor는 실행을 요청한 계정이며 취소 요청자를 나타내지 않는다. 별도의 사용자 취소 증거는 확인되지 않았다. 직접 주석이 확인한 종료 원인은 시간 제한이다.

SHOCK 전용 작업 제한을 4분에서 **8분**으로 조정했다. 기존 수동 시험 성공 3건과 Ubuntu 과금 0ms 기록을 그대로 보존했다. 같은 시험을 반복하지 않았으므로 8분 완화의 호스티드 효과는 아직 미검증이다. 같은 그룹을 직렬화한다. 밀린 대기가 생기면 GitHub 대기 실행 정책의 영향을 받을 수 있으므로 완료 마감의 누락을 따로 검사한다. 이 변경은 SHOCK 브랜치 파일에만 적용한다. 기존 ETH 2.0·3.0·MACRO 설정과 B07은 변경하지 않았다.

## 독립 Cron 등록값

Cron-job.org에서 기존 작업은 그대로 두고 **새 작업**을 비활성으로 만든다. 이 실행 환경에는 Cron 계정 인증이 없다. 비밀 값은 저장소·보고서·실행 로그·채팅에 저장하지 않는다.

| 항목 | 값 |
|---|---|
| 작업 이름 | SHOCK B09 독립 5분 수급 |
| URL | https://api.github.com/repos/changwookseo/eth-cvd-monitor/actions/workflows/395981496/dispatches |
| HTTP 방식 | POST |
| 헤더 | Authorization: Bearer <SHOCK 전용 GitHub 토큰>, Accept: application/vnd.github+json, Content-Type: application/json, X-GitHub-Api-Version: 2022-11-28 |
| 시간대 | UTC |
| 주기 | 3-58/5 * * * * (03·08·13·18·23·28·33·38·43·48·53·58분) |
| 본문 | {"ref":"research/eth-esi-3-macro-shock","inputs":{"mode":"scheduled"}} |

GitHub Settings → Developer settings → Personal access tokens → Fine-grained tokens에서 소유자 changwookseo, Only select repositories → eth-cvd-monitor를 선택한다. Actions 읽기·쓰기와 자동 메타데이터 읽기만 등록한다. 이 토큰은 지정 저장소 범위이며 워크플로 하나로 한정되지 않는다. Git 쓰기는 기존 워크플로의 job 토큰 사용 조건을 유지한다. 토큰은 Cron-job.org의 요청 헤더에 직접 넣고, 예정 문서와 실행 결과에는 값 없이 기록한다.

## 인증 이후 확인 순서

1. 신규 작업이 비활성이고 UTC 분 설정과 ref가 정확한지 확인한다. 기존 MACRO 01·06·…·56분 및 기존 ETH 정기 작업은 수정하지 않는다.
2. 인증과 GitHub 표준 공개 러너 정책이 확인된 뒤에만 SHOCK의 scheduled 가드를 연다. 새 작업을 활성화하고 실제 5분 예약 실행부터 확인한다. 수동 디스패치는 자동 검증에 합산하지 않는다.
3. 연속 3개의 예약 실행에서 완료·성공, 고유한 5분 마감, 원격 스테이징 SHA, 새 구간 SHA256 및 480봉 연속성을 대조한다. 오류나 추가 과금 신호가 발생하면 신규 작업만 중지한다.

현재 예약 0회이며 scheduled 가드는 닫힌 상태다. [직접 원인 주석](CANCELLED_ANNOTATIONS.json) · [조회한 실행 메타데이터](CANCELLATION_METADATA.json) · [저장 증거](STAGING_VERIFICATION.json)

## HTTP 204 시험 이후

2026-12-04 03:50:24 UTC에 테스트 디스패치에 대응하는 [Actions 47262142992](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/47262142992)가 SHOCK 작업 브랜치에서 생성됐다. 당시 canary 전용 가드가 예약 모드를 건너뛰었고 원격 스테이징은 변경되지 않았다. HTTP 204와 실제 Actions 레코드까지 확인했다.

가드가 열린 원격 커밋은 738dca9331ac63095866afe634a45d69dfaab882다. 예약 모드는 SHOCK 브랜치·공개 저장소·workflow_dispatch에서만 허용하며 과거 cutoff를 넘기면 차단한다. 관찰 자료에 실행 ID, 시도 차수, 모드와 워크플로 SHA를 같이 보존한다. 기존 Cron은 수정하지 않았다. 새 SHOCK의 Enable job을 ON으로 켤 수 있다. 예약 활성 여부와 실제 연속 실행 증거는 별도로 기록한다.

검증 명령은 저장소 루트에서 PYTHONDONTWRITEBYTECODE=1 python research/esi3_macro_shock/behavioral/b09_2_5/verify_scheduled.py 이다. 워크플로 성공, 예약 모드, 실행 ID, 5분 간격, 원격 원본 gzip 및 응답 SHA256, 연속 480봉과 Ubuntu 과금 시간을 대조한다. [최신 원격 대조](SCHEDULED_VERIFICATION.json)
