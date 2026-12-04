# B09-2-4 최종 운영 승인 자료

## 독립 실행과 비용

공개 저장소에서 표준 GitHub-hosted Ubuntu 러너를 사용한다. 워크플로 ID **395981496**은 기본 브랜치의 .github/workflows/schedule-test.yml에 등록돼 있다. 동일 경로를 사용하는 MACRO 브랜치의 기존 외부 5분 디스패치 성공을 확인했다. SHOCK 브랜치에 상속된 현재 워크플로에는 MACRO 전용 가드가 있다.

**승인 후 적용안**은 SHOCK 브랜치의 해당 파일에 SHOCK 전용 수동 디스패치 구현을 두고, 새 Cron-job.org 작업을 UTC 매시간 03·08·…·58분에 실행하는 방식이다. 기존 API로 정확히 research/eth-esi-3-macro-shock ref를 전달한다. 워크플로에서 저장소·ref·workflow_dispatch를 검증하고 별도 concurrency group과 표준 러너를 사용한다. 디스패치 토큰은 저장소 단위 Actions 읽기·쓰기와 기본 메타데이터 읽기로 제한하고, Git 쓰기는 러너 작업의 GITHUB_TOKEN으로만 수행한다. 운영 브랜치와 기존 Cron 작업은 건드리지 않는다. 신규 SHOCK 워크플로 설치, 신규 Cron 및 전용 스테이징 ref를 승인받은 뒤 수동 canary에서 브랜치 가드·공식 API·저장·원격 재조회와 러너 소요 시간을 확인한다. 저장소 Actions 관리·러너 목록 조회는 403, 개별 job 메타데이터 조회는 502였다. 신규 작업 자체는 아직 실행하지 않았다.

| 180일 정상 실행 | 실측·산정 |
|---|---|
| 실행/API | 51,840회, 명목 51,840요청·가중치 103,680. 복구 구간 요청 별도. |
| 추가 원본 | 259,200봉. 5봉 응답 846 B, gzip 299 B, 영수증 642 B 실측. |
| 저장 | 원문+영수증 약 77.14 MB, gzip+영수증 약 48.78 MB. |
| Git 증가 | 내용 blob 약 37.84 MB 추정. 약 103,680개 파일, 51,840개 스테이징 커밋, 일별 최대 180개 커밋. tree/commit/pack·보고서 오버헤드는 별도다. 180일 Git 실측은 없다. |
| 시간 | 로컬에서 새 체크아웃의 480봉 복원 1.525초. 비교용 기존 MACRO 성공 7회 21~103초, 중앙값 51초. 신규 SHOCK 러너는 미실측. |
| 직접비 | 공개 저장소의 표준 호스티드 러너 **$0**, Cron-job.org **$0** 기준. Git 보존을 사용해 유료 러너·외부 저장소·LFS에 의존하지 않는다. |

공개 Actions 아티팩트의 보존 상한 90일로는 180일 보존이 불가능하다. 운영 비용 추정은 공개 저장소와 표준 러너 조건을 전제로 한다. [GitHub 과금](https://docs.github.com/en/actions/concepts/billing-and-usage) · [아티팩트 보존](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) · [GitHub 트리거](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) · [Cron-job.org 요금](https://cron-job.org/en/faq/)

## 중간 실행 유실과 일별 커밋

임시 러너 로컬에만 저장한 응답은 일별 배치 전에 사라질 수 있다. 매회 원본 gzip과 구간 영수증을 승인된 B09 스테이징 ref에 비강제 fast-forward push하고 원격 해시를 확인한 뒤 성공으로 기록한다. UTC 일별 배치는 확인한 스테이징 커밋을 고정하고 예정 288회와 완료 분봉 1,440개를 대조한다. 누락이나 소급 복구가 있으면 시각·근거를 그대로 남긴다. 배치 실패 시 스테이징에서 재시도한다. 일별 최종 커밋과 원문을 최소 180일 보존한다. 러너 종료 전에 원격 저장되지 않은 캡처의 최초 관측 시각은 복구할 수 없다. 재수집 시 새 관측 시각을 기록한다.

임시 bare Git 원격에서 첫 증분과 다음 증분을 각각 독립 체크아웃에서 push했다. 새 배치 체크아웃으로 두 캡처를 일별 ref에 푸시한 뒤, 또 다른 체크아웃에서 객체·영수증 4개의 SHA256 및 연속 480봉 관찰 결과가 모두 일치했다. 이 검증에서 실제 GitHub 운영 ref나 예약 설정은 생성하지 않았다. [재시작 검증](RESTART_TEST.log)

## 남은 승인과 입력

- SHOCK 전용 워크플로 설치, 신규 Cron 작업, 별도 스테이징 ref와 원본 공개 범위를 승인한 뒤 canary를 진행한다.
- 정본 예측과 같은 ID의 성숙 결과는 원격에서 0쌍이다. 기존 제한 복원 예측·만기 결과는 각각 2건이다. 실제 정본 발행 증거를 제공할 읽기 전용 경로가 필요하다. [발행 원장 접합](LEDGER_RUNBOOK.md)
- 12월 4일 09시 KST 마감분의 UTC 12월 3일 OI ZIP와 체크섬이 09:59 KST에 모두 HTTP 404였다. 288개 슬롯·체크섬을 검증하지 못했다. 공식 아카이브가 게시되면 기존 OI 검사와 기존 일봉 감사 해시를 검증한다. [OI 재조회](oi_probe/RECEIPT.json)
