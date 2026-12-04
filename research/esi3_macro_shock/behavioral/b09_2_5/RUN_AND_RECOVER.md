# B09-2-5 수동 시험·중단·복구

SHOCK 전용 실제 GitHub Actions 시험은 등록된 워크플로 ID 395981496의 명시적 수동 디스패치만 허용한다. 현재 워크플로는 scheduled 모드를 거부한다. 기존 Cron·기본 브랜치·기존 MACRO 코드와 설정은 수정하지 않았다. 신규 자동화는 활성화하지 않았다.

```sh
gh workflow run 395981496 --ref research/eth-esi-3-macro-shock -f mode=canary
gh workflow run 395981496 --ref research/eth-esi-3-macro-shock -f mode=canary -f cutoff=2026-12-04T01:15:00+00:00
git fetch --no-tags origin refs/heads/research/eth-esi-3-macro-shock-b09-staging
git ls-tree -r --name-only FETCH_HEAD
```

두 번째 명령은 이후 시각에 재실행할 때 이미 보존된 해당 마감의 읽기와 멱등성을 확인한다. 동일 cutoff의 기존 관찰 원문은 바꾸지 않는다. 신규 관찰은 공식 완료 범위만 요청한다.

**중단**. 취소·실패·과금 가능 신호, HTTP 오류, 480봉 연속 실패 또는 원격 해시 불일치가 있으면 예약 등록을 하지 않는다. 장래 활성화 이후에는 새 SHOCK Cron 작업만 중지하고 SHOCK 워크플로의 scheduled 가드를 닫는다. 기존 ETH/MACRO Cron이나 기본 브랜치의 등록 워크플로를 비활성화하지 않는다.

**복구**. 워크플로 최종 상태와 원격 스테이징 SHA를 각각 확인한다. 실행이 취소되어도 먼저 원격 범위 영수증과 원본 gzip을 대조한다. SHA가 같으면 원격 성공 바이트를 보존하고 새 러너에서 이전 결과를 무네트워크 복원한다. 최신 창에 실제 공백이 있으면 수동 canary로 누락 범위만 가져온다. 이미 관측된 cutoff에서는 원문·최초 관측 시각을 바꾸지 않는다. 덮어쓰기와 강제 푸시를 사용하지 않는다. 스테이징에는 삭제·만료를 설정하지 않아 최소 180일 보존이 가능하다. 실제 180일 경과 및 일별 최종 배치 스케줄은 검증하지 않았다.

**예약 재개 게이트**. 새 Cron-job.org 작업을 생성할 수 있는 독립 인증 경로와 SHOCK 전용 GitHub dispatch 자격 증명이 필요하다. 현재 실행 환경에는 GitHub 실행 권한만 확인됐다. 자격 증명은 GitHub 파일, 로그, 채팅에 기록하지 않는다. 별도 Cron 작업을 등록할 수 있고 시간 제한 완화 및 비용 조건이 해소되면 scheduled 가드를 승인 범위에서 열고, 실제 5분 주기 연속 3회 성공·동일 원격 SHA를 확인한다. 향후 POST 대상은 https://api.github.com/repos/changwookseo/eth-cvd-monitor/actions/workflows/395981496/dispatches 이며 본문은 다음과 같다.

```json
{"ref":"research/eth-esi-3-macro-shock","inputs":{"mode":"scheduled"}}
```

신규 작업에서 Authorization Bearer를 전용 GitHub 토큰으로 비공개 설정하고 Content-Type application/json, UTC 03·08·…·58분을 사용한다. 현재는 이 본문을 보내도 workflow의 canary 가드가 저장을 허용하지 않는다.

실제로 발행된 정본 예측과 성숙 원본 결과만 기존 원장으로 연결한다. 제한 복원과 시세 관찰을 기존 방향 모델의 발행 기록으로 기록하지 않는다. [원장 조건](../b09_2_4/LEDGER_RUNBOOK.md)

후속 연결에서는 204 테스트를 확인하고 SHOCK scheduled 가드를 열었다. 위에서 가드가 닫혀 있다는 설명은 초기 수동 시험 당시의 상태다. 현재 연결과 Enable job 이후 검증은 [후속 기록](AUTOMATION_CONNECTION.md)을 따른다.
