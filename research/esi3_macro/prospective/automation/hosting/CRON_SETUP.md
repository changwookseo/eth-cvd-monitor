# MACRO 전용 Cron 등록

GitHub Settings → Developer settings → Personal access tokens → Fine-grained tokens에서 만료 날짜를 지정하고, Resource owner를 `changwookseo`, Repository access를 `Only select repositories` → `eth-cvd-monitor`로 설정한다. Repository permissions에는 `Actions: Read and write`만 추가한다. GitHub가 자동 지정하는 `Metadata: Read-only`는 유지한다. Cron 호출 토큰에는 Contents 또는 Workflows 쓰기 권한이 필요하지 않다. 원장 커밋은 워크플로 작업에만 부여한 `GITHUB_TOKEN`의 Contents 쓰기 권한을 사용한다. Fine-grained Actions 권한은 저장소 단위라 토큰을 하나의 워크플로에 제한하지 못한다.

Cron-job.org 대시보드에서 기존 작업을 편집하지 않고 새 작업을 생성한다.

| 설정 | 값 |
| --- | --- |
| 제목 | `ETH ESI 3.0 MACRO capture` |
| URL | `https://api.github.com/repos/changwookseo/eth-cvd-monitor/actions/workflows/395981496/dispatches` |
| HTTP 방식 | `POST` |
| Content-Type | `application/json` |
| Accept | `application/vnd.github+json` |
| Authorization | `Bearer <전용 GitHub 토큰>` |
| 요청 본문 | `{"ref":"research/eth-esi-3-macro"}` |
| 시간대 / 주기 | UTC, `1-56/5 * * * *` (매시간 01·06·11·16·21·26·31·36·41·46·51·56분) |

토큰은 Cron 작업의 Authorization 헤더에만 입력한다. 시간 설정 UI가 cron 식을 지원하지 않으면 모든 시간·요일에서 위 12개 분을 선택한다. 무료 계정에 작업 추가가 가능한 경우에만 활성화한다. HTTP 204는 호출 접수다. Actions 실행의 `head_branch`와 수집 로그의 원격 검증 SHA를 확인한 뒤, 다음 정기 실행의 시각이 Cron 작업 이력과 일치하는지 확인한다. 새 원장 데이터가 없으면 실행기는 커밋을 생략한다. 기존 저장 간격과 큐 지연에 따라 일부 이벤트 슬롯은 누락될 수 있다.

마켓 자료는 원래 Git 저장소에서 읽는다. Fed·BLS 공식 RSS 원문은 관측 증거로 저장하며, 발행·일정 대조가 완료된 이벤트 및 실제 ETH 3.0 정본 예측·확정 결과는 기존 검증 입력 계약을 사용한다.
