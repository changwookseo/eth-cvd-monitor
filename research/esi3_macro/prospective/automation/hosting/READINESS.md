# M07 상시 실행 및 공급 경로 점검

## 실행 경로

공개 저장소의 기본 브랜치는 `main`이다. 표준 GitHub-hosted Ubuntu runner 실행 시간은 공개 저장소에서 무료다. 이 방식은 추가 Linux 구매나 유료 서비스 가입을 전제로 하지 않는다. 기존 ETH 3.0 Binance live 작업의 실제 API 기록에는 5분 간격의 성공한 `workflow_dispatch`가 있다(예: 46922154535, 46921436608). MACRO 브랜치는 조회 시 비보호 상태였다. Actions 정책 및 기본 워크플로 토큰 권한은 현재 연동 자격 증명으로 각각 HTTP 403이므로 설정 화면에서 확인해야 한다. 현 Cron-job.org 계정 작업 목록은 인증 없이 HTTP 401이며, 계정 슬롯·권한·기존 작업 설정은 확인되지 않았다.

브랜치의 독립 `schedule`은 기본 브랜치 요구 때문에 선택하지 않는다. 후보는 Cron-job.org의 새 HTTP 예약 작업에서 GitHub의 이미 등록된 `schedule-test.yml`(ID 395981496)을 호출하면서 MACRO ref를 명시하는 방식이다. 기본 브랜치의 같은 경로는 시간 출력만 수행하는 테스트다. 템플릿을 MACRO 브랜치의 해당 경로에만 설치하며, 기본 브랜치나 기존 Cron 파일·계정 작업은 편집하지 않는다. 템플릿 자체에는 GitHub schedule이 없다. 작업 토큰의 쓰기 권한은 MACRO 수집 작업 한 개에만 요청한다. 병행 실행은 직렬화하지만 장시간 대기하면 GitHub가 일부 대기 실행을 건너뛸 수 있다. 5분 단위의 기존 원천 갱신과 GitHub 큐 지연으로 정확한 5분 슬롯을 놓칠 수 있으며 기존 원장의 누락 판정을 적용한다.

권한 승인 후 순서

1. Settings → Actions → General에서 표준 GitHub-hosted runner 및 checkout 사용과 작업 단위 Contents write가 허용되는지 확인한다. 기존 저장소 전체의 기본 쓰기 권한을 넓히지 않는다. 워크플로 파일 설치는 소유자 또는 해당 저장소의 Workflows write가 승인된 연결이 수행한다.
2. 기존 파일은 유지하고 템플릿을 MACRO 브랜치의 `.github/workflows/schedule-test.yml`에만 설치한다. 수동 dispatch 한 번으로 실제 run의 `head_branch`, job 이름, 로그, 저장 커밋을 확인한다. API 성공 코드만으로 배치 성공을 판단하지 않는다.
3. Cron-job.org에서 별도 작업을 생성한다. URL은 `https://api.github.com/repos/changwookseo/eth-cvd-monitor/actions/workflows/395981496/dispatches`이고 메서드는 POST, JSON은 `{"ref":"research/eth-esi-3-macro"}`이다. 헤더는 `Content-Type: application/json`, `Accept: application/vnd.github+json`, `Authorization: Bearer <전용 토큰>`이다. GitHub fine-grained 토큰은 저장소 한정 Actions write와 만료 기간을 지정한다. Cron 계정에서 새 작업의 비밀 헤더 보관 승인이 필요하다. 토큰은 저장소와 실행 로그에 넣지 않는다. 처음에는 기존 시장 저장 주기에 맞춰 5분 간격으로 운용 후보를 잡고, 실제 발행 지연과 MACRO 슬롯 누락을 확인한다.
4. 상시 상태의 증거로 Cron 성공 기록, MACRO 브랜치 Actions run, 실제 신규 원격 원장 및 이후 추가 예약 실행을 확인한다. 기존 Actions와 Cron 설정에 변경이 없는지 비교한다. 예약은 계정·권한 승인 전에는 등록하지 않는다.

## 공급원

| 자료 | 확인 결과와 연결 기준 |
| --- | --- |
| 시장 관측 | 현재 실행기의 Git 읽기 전용 원천을 사용한다. 거래소 API 추가 요청 0건. |
| 방향·확률·목표가 | 읽기 경로 `research/esi3/ETH_ESI3_OPERATIONS_20261202.json`에는 방향 및 Part 6 지지·저항 결과가 있다. KST 09:00은 달력 마감, 모델 기준 시각은 11월 30일 09:00, 계산은 12월 2일 14:22이며 정확한 발행 시각 증거는 확인되지 않았다. 제한 재현 상태이므로 원본 예측 대신 기존 보고서 흐름에 둔다. 날짜 재생 아티팩트 역시 원본 발행 증거가 아니다. 동시대 원본 출력 경로와 발행 증거를 받으면 기존 inbox에 원본 바이트, 모델 커밋, 구분된 기준·계산·발행 시각을 전달한다. |
| 1·3·7·10·30일 확정 결과 | 현재 시장 스냅샷만으로 원래 A~H 대상·판정 정의별 확정 결과를 보증할 수 없다. 원본 예측 ID, 대상 정의와 확정 시각이 있는 공급원이 필요하다. |
| 예정 발표 | 기존 공식 FOMC 일정과 성명 수집 경로를 유지한다. Federal Reserve 통화정책 RSS와 BLS 최신 발표 RSS, BOJ 영문 업데이트 RSS는 HTTP 200으로 확인했다. Fed RSS는 시각과 원문 링크를 제공한다. 피드 도달 가능성만 확인했으며 새로운 발표·예상치 입력은 연결되지 않았다. |
| 돌발 뉴스 | Fed 통화정책 피드는 공식 긴급 정책 발표의 후보 출처다. 발표가 사전 일정에 없었다는 증거와 최초 공개 시각을 별도로 확인해야 한다. 전쟁·관세 등 전 범위 공급원과 검증 계약은 확인되지 않아 기존 inbox 경로를 대기 상태로 둔다. |

공식 문서

- [GitHub 워크플로 트리거 및 기본 브랜치 조건](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch)
- [GitHub REST dispatch와 Actions 쓰기 권한](https://docs.github.com/en/rest/actions/workflows#create-a-workflow-dispatch-event)
- [GitHub Actions 비용](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- [Cron-job.org REST 인증](https://docs.cron-job.org/rest-api.html)
