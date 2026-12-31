## 자동 복구 점검 — 2026-12-31 14:50 KST
- 최신 체크포인트를 먼저 읽었다. 직전 기록은 13:50 KST이며 당시 main head는 `31c48633ad3370758b818c01a2c95dced020245d`. 이후 main에 OI JSON 저장 커밋 [7a74cb0](https://github.com/changwookseo/eth-cvd-monitor/commit/7a74cb0bb02d70ae1c3b5f8fb7cd87b53bdf59b2)이 추가되었고, 메시지는 "Update verified OKX ETH OI", 커밋 시각은 2026-12-31T04:56:31Z (13:56:31 KST)다.
- OI collector blob은 `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob은 `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`; workflow ID `398939455`, cron `2-59/5 * * * *`가 유지된다. 코드의 OKX public endpoint, 단일 ETH-USDT-SWAP 행, 양수 oi/oiCcy/oiUsd, exchange timestamp, -30~300초 freshness 검증 및 원자적 JSON 교체 로직을 확인했다. 코드/예약 정의 자체는 연속 실행 성공 증거가 아니다.
- main의 `eth_oi_okx_latest.json` blob이 새 값으로 갱신됨: OKX ETH-USDT-SWAP 단일 거래소 OI `701385.8910000011 ETH`, 계약 `7013858.910000011`, USD `1156052280.9818418`; 거래소 관측 `2026-12-31T04:56:30.742Z` (13:56:30.742 KST), 수집 `04:56:30.802561Z` (13:56:30.802561 KST). 14:50:05 KST 기준 관측 나이는 약 53분 34초로 300초 freshness FAIL. 이 수치는 **OKX ETH-USDT-SWAP 단일 거래소 OI**이며 Binance OI 또는 전체 시장 OI가 아니다.
- JSON 저장 커밋 [7a74cb0](https://github.com/changwookseo/eth-cvd-monitor/commit/7a74cb0bb02d70ae1c3b5f8fb7cd87b53bdf59b2)은 확인했다. 이 커밋 SHA에 대한 commit-scoped workflow 조회를 `event=schedule` 및 `event=push`로 각각 실행했으나 둘 다 빈 목록이었다. 따라서 새 JSON 갱신은 확인되지만 이를 독립 OI schedule run 및 Job 로그에 연결하지 못했다. 이번 연결 도구에서 workflow ID별 전체 최신 run 목록을 제공하는 기능도 확인되지 않아 5분 연속 cadence/24h 성공률을 확정하지 않는다. 마지막으로 Job 원문까지 직접 입증된 독립 schedule run은 이전 체크포인트의 #52865384850 (08:51:01 KST)이며, 현재 JSON의 새 관측은 13:56 KST지만 run/job linkage는 미검증이다.
- OKX 원시 HTTP response body의 독립 artifact 확보는 미완료. 이번 공개 URL 웹 접근도 도구에서 접근 불가로 실패했다. 저장 JSON의 `status=VERIFIED` 또는 Bot 커밋만으로 새 API 원문을 독립 대조했다고 주장하지 않는다. 최신 OI를 완성 ESI 보고서에 실측 반영한 산출물/실행 증거도 확인되지 않았다.
- `eth_funding_okx_latest.json`은 여전히 OKX ETH-USDT-SWAP 현재 기간 예상 펀딩비 `+0.00814209232882%`, 관측 `2026-12-31T01:42:15.821Z` (10:42:15.821 KST), 수집 `01:43:16.292028Z`; 14:50 기준 약 4시간 8분 경과로 300초 freshness FAIL. OI 선행 게이트 미통과이므로 펀딩비 복구 단계로 승격하지 않는다.
- `eth_futures_cvd_okx_candidate.json`은 `PROVISIONAL_NOT_REPORT_VERIFIED`, `report_eligible=false`, 관측 `2026-12-31T01:40:00Z` (10:40 KST); 24h +158138.511 ETH, 1h +14438.656 ETH, 15m -25786.115 ETH, 5m -3881.028 ETH. `eth_futures_cvd_okx_latest.json` 최종 산출물은 확인되지 않았고 ETH tape 교차검증/지연 안정성도 미완료다.
- 보고서 정본·호출규칙·검증계약을 재조회했다. 7지표 가중치 `20/15/18/20/12/10/5` 유지. 새 OI 실측을 완성 보고서에 반영한 증거 없음. 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터는 수정하지 않았다.
- Binance Cron importer `CRONJOB_API_KEY`는 이전 체크포인트상 미등록. 현재 GitHub 연결에 Secret 쓰기/조회 기능이 없으므로 우회·노출·등록·수정하지 않았다.
- 이번 회차는 이 상태 문서만 갱신한다. OI collector/workflow/JSON, funding/CVD 데이터 및 기존 정본·백데이터는 변경하지 않는다. **OI 전체 게이트 미통과(5분 연속 cadence, 현재 300초 freshness, 독립 raw-body 대조, 보고서 실측 반영 미통과); 펀딩비 단계 승격 보류; 선물 CVD provisional; 전체 복구 미완료; 완료 알림 금지.**

## 자동 복구 점검 — 2026-12-31 13:50 KST
- main의 최신 체크포인트(12:50 KST, commit b185f4edd4afcaf5caffb0d93daf54cdfcf7575f)를 먼저 읽었다. 현재 main 최신 커밋 목록의 HEAD도 b185f4edd4afcaf5caffb0d93daf54cdfcf7575f로, 12:50 이후 신규 커밋은 확인되지 않았다.
- OI collector `eth_oi_okx_live.py` blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow `.github/workflows/eth-oi-okx.yml` blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, workflow ID `398939455` active, cron `2-59/5 * * * *` 유지. 활성/설정은 실행 연속성의 증거와 구분한다.
- GitHub Actions 전역 runs 목록을 최신 페이지부터 조회하고 workflow ID `398939455`로 필터링했다. 최신으로 확인된 독립 OI schedule은 [#52865384850](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52865384850), created `2026-12-30T23:51:01Z` (2026-12-31 08:51:01 KST), conclusion success. Job `163657174363`의 실제 로그 및 단계 4~6을 재확인: Python collector 실행, 300초 freshness/output 계약 검증, JSON commit 모두 success. 다음으로 확인된 과거 OI schedule은 [#52811439654](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52811439654), created `2026-12-30T18:18:26Z` (12/31 03:18:26 KST), success. 이 두 실행 간격은 약 5시간 33분  - 5분 cadence가 아니다. 최신 전역 목록 page 1에는 OI workflow run이 없고, OI 최신 일치 run은 page 2에서 발견됐다. 이번 조회 범위만으로 전체 24시간 기대 288회에 대한 정확한 성공률을 단정하지 않는다.
- 최신 OI Job 로그의 파싱 결과: OKX public endpoint `/api/v5/public/open-interest?instType=SWAP&instId=ETH-USDT-SWAP`; `value=661340.3960000012 ETH`, `oi_contracts=6613403.960000012`, `oi_usd=1053925281.8735219`; 관측 `2026-12-30T23:51:20.137Z` (12/31 08:51:20.137 KST), 수집 `2026-12-30T23:51:20.194725Z` (08:51:20.194725 KST). Job 로그의 파싱 JSON과 main의 `eth_oi_okx_latest.json` 값이 일치하며 저장 커밋 [e744058](https://github.com/changwookseo/eth-cvd-monitor/commit/e74405807e0a5a4e3bd12f26fb356fcb0aff2ef0) 확인. 13:50 KST 기준 관측 나이는 약 4시간 59분으로 300초 freshness FAIL. 이 값은 **OKX ETH-USDT-SWAP 단일 거래소 OI**이며 Binance OI 또는 전체 시장 OI가 아니다.
- Job stdout은 API 호출 후 파싱된 응답 필드/시각을 보여주지만 원시 HTTP response body를 별도 artifact로 보존해 교차 대조한 것은 아니다. 독립 raw-body 검증 미통과. 최신 OI를 완성 ESI 보고서에 실측 반영한 산출물/실행 증거도 확인되지 않음.
- `eth_funding_okx_latest.json` 재조회: OKX ETH-USDT-SWAP indicative current-period funding `+0.00814209232882%`, 관측 `2026-12-31T01:42:15.821Z` (10:42:15.821 KST), 수집 `01:43:16.292028Z` (10:43:16.292 KST). 13:50 기준 3시간 이상 경과, 300초 freshness FAIL. 직전 정산값과 현재 기간 예상값을 구분한다. OI 선행 게이트가 미통과이므로 펀딩비 복구 단계로 승격하지 않는다.
- `eth_futures_cvd_okx_candidate.json`은 `PROVISIONAL_NOT_REPORT_VERIFIED`, `report_eligible=false`; 관측 `2026-12-31T01:40:00Z` (10:40 KST), 24h provisional +158138.511 ETH, 1h +14438.656 ETH, 15m -25786.115 ETH, 5m -3881.028 ETH. `eth_futures_cvd_okx_latest.json`는 404. ETH tape 교차검증 및 지연 안정성 미완료로 선물 CVD 복구 완료 인정 불가.
- 보고서 정본·호출규칙·검증계약 재조회. 고정 가중치 20/15/18/20/12/10/5 유지. 최신 OI 실측 반영 완성 보고서 증거 없음. 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.
- Binance Cron importer `CRONJOB_API_KEY`는 이전 체크포인트상 미등록. GitHub 연결에 Secret 쓰기/조회 기능이 없으므로 우회·노출·수정하지 않았다.
- 이번 회차는 이 상태 문서만 갱신한다. OI collector/workflow/JSON 및 기존 데이터 파일은 수정하지 않는다. **OI 전체 게이트 미통과(5분 연속 cadence, 현재 300초 신선도, 독립 raw-body 대조, 보고서 실측 반영 미통과); 펀딩비 단계 승격 보류; 선물 CVD provisional; 전체 복구 미완료; 완료 알림 금지.**

## 자동 복구 점검 — 2026-12-31 12:50 KST
- main의 최신 체크포인트를 먼저 읽고, OI collector `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 재조회했다. collector blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, workflow ID `398939455` active, cron `2-59/5 * * * *` 유지. 구성/활성은 cadence 성공의 증거와 구분한다.
- 이번 회차에는 전체 Actions runs endpoint를 조회하고 workflow ID로 필터링했다. 최근 반환된 OI 실행은 [#52865384850](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52865384850) 한 건이며 `event=schedule`, created `2026-12-30T23:51:01Z` (2026-12-31 08:51:01 KST), conclusion success, workflow ID `398939455`. Job `163657174363`의 실제 로그를 확보했고 collector, freshness/output validation, JSON commit 단계 모두 성공. 다만 이 실행 이후 12:50 KST까지 새 OI schedule run 및 JSON 갱신은 확인되지 않았다. 5분 cadence는 복구되지 않았으며, 전체 24h 기대 288회에 대한 완전한 workflow별 집계는 현재 반환된 전역 100건 목록만으로 확정하지 않는다.
- Job 원문 로그의 collector 출력: OKX public endpoint `/api/v5/public/open-interest?instType=SWAP&instId=ETH-USDT-SWAP`, `value=661340.3960000012 ETH`, `oi_contracts=6613403.960000012`, `oi_usd=1053925281.8735219`; 거래소 관측 `2026-12-30T23:51:20.137Z` (12/31 08:51:20.137 KST), 수집 `2026-12-30T23:51:20.194725Z` (08:51:20.194725 KST). Job 로그의 파싱 JSON과 main JSON이 일치하며, [e744058](https://github.com/changwookseo/eth-cvd-monitor/commit/e74405807e0a5a4e3bd12f26fb356fcb0aff2ef0) 커밋에서 `eth_oi_okx_latest.json` 저장 성공 확인. 12:50:14 KST 기준 관측 나이는 약 3시간 58분 54초로 300초 freshness FAIL. 이 값은 **OKX ETH-USDT-SWAP 단일 거래소 OI**이며 Binance OI 또는 전체 시장 OI가 아니다.
- Job stdout은 실제 OKX API 호출 뒤 파싱된 응답 필드와 시각을 보여 주지만, 원시 HTTP response body를 별도 artifact로 보존·대조한 것은 아니다. 따라서 독립 raw-body cross-check는 여전히 미검증. 새 OI 관측값이 최신 완성 ESI 보고서에 실측 반영된 산출물/실행 증거도 확인되지 않았다.
- 펀딩 JSON을 재조회했다. OKX ETH-USDT-SWAP indicative current-period funding `+0.00814209232882%`, 관측 `2026-12-31T01:42:15.821Z` (10:42:15.821 KST), 수집 `01:43:16.292028Z` (10:43:16.292 KST), 직전 정산 decimal 별도 필드 존재. 12:50 기준 관측 나이 약 2시간 8분으로 300초 freshness FAIL. 기존 schedule run [#52880740128](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52880740128) 성공은 펀딩 collector의 과거 독립 실행 증거이나, OI 선행 게이트가 미통과이므로 펀딩비 복구 단계로 승격하지 않는다.
- 선물 CVD 후보 `eth_futures_cvd_okx_candidate.json`은 `PROVISIONAL_NOT_REPORT_VERIFIED`, `report_eligible=false`; 관측 `2026-12-31T01:40:00Z` (10:40 KST), 24h provisional +158138.511 ETH, 1h +14438.656 ETH, 15m -25786.115 ETH, 5m -3881.028 ETH. ETH tape 교차검증 및 지연 안정성 미완료. `eth_futures_cvd_okx_latest.json`은 404. 선물 CVD 복구 완료로 인정하지 않는다.
- 보고서 정본·호출규칙·검증계약을 재조회했다. 고정 가중치 20/15/18/20/12/10/5 유지. 최신 OI 실측을 반영한 완성 보고서 증거 없음. 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.
- Binance Cron importer `CRONJOB_API_KEY`는 이전 체크포인트상 미등록이며, 현재 GitHub 연결에서 Secret 쓰기/조회 기능이 제공되지 않는다. 우회·노출·수정하지 않았다.
- 이번 회차는 상태 문서만 갱신한다. OI 코드/workflow/JSON 및 기타 데이터 파일은 수정하지 않는다. **OI 전체 게이트 미통과(연속 5분 cadence, 현재 300초 신선도, 독립 raw-body 대조, 보고서 실측 반영 미통과); 펀딩비 단계 승격 보류; 선물 CVD provisional; 전체 복구 미완료; 완료 알림 금지.**

## 자동 복구 점검 — 2026-12-31 09:50 KST
- 먼저 직전 main 체크포인트(2026-12-31 08:50 KST 기록)를 읽고, 최신 main 커밋 목록과 OI 수집기·workflow·JSON·보고서 호출규칙·정본·검증계약을 재조회했다. 수집기 blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, workflow ID `398939455`, cron `2-59/5 * * * *` 유지. 코드와 예약 설정은 바뀌지 않았다.
- main JSON은 새 값으로 갱신되어 있다. 최신 저장 커밋 [e744058](https://github.com/changwookseo/eth-cvd-monitor/commit/e74405807e0a5a4e3bd12f26fb356fcb0aff2ef0), 작성자 `github-actions[bot]`, 변경 파일은 `eth_oi_okx_latest.json` 단일 파일. JSON의 OKX ETH-USDT-SWAP OI는 `661340.3960000012 ETH`, 계약 `6613403.960000012`, `oiUsd=1053925281.8735219`; 거래소 관측 `2026-12-30T23:51:20.137Z` (2026-12-31 08:51:20.137 KST), 수집 `23:51:20.194725Z` (08:51:20.194725 KST). 이전 JSON(678342.725 ETH) 대비 새 관측 및 저장은 확인됨. 단, 이 값은 **OKX ETH-USDT-SWAP 단일 거래소 OI**이며 Binance OI 또는 전체 시장 OI가 아니다.
- 커밋 e744058에 대해 GitHub 커넥터의 commit-scoped workflow run 조회를 `event=schedule` 및 `event=push`로 각각 실행했으나 모두 빈 목록. 따라서 bot commit과 API/JSON 갱신은 확인되지만 해당 저장을 독립 schedule 실행과 연결하는 run/job 원문 로그는 이번 회차 확보하지 못했다. 최근 24시간 전체 workflow run 목록 조회 기능도 현재 사용 가능한 GitHub 도구 목록에 없어 5분 cadence 성공률을 새로 집계하지 않았다. 예약 설정/이전 과거 성공 기록을 연속 실행 증거로 확대 해석하지 않는다.
- 2026-12-31 09:50:05 KST 기준 JSON 관측값 나이는 약 58분 45초로 300초 초과. 현재 신선도 FAIL이며 최신 실시간 보고서 값으로 사용 금지. OI workflow의 이전 실제 schedule 실행·job 로그 증거는 직전 체크포인트에 기록된 #52811439654뿐이며, 이번에는 그 이후 연속 예약 성공을 입증하지 못했다.
- collector 코드상 OKX public open-interest endpoint 호출, `code=0`, ETH-USDT-SWAP 단일 행, `oi`/`oiCcy`/`oiUsd`/`ts`, 300초 검사, 원자적 JSON replace를 재확인했다. 하지만 이번 회차 원시 HTTP response body 및 신규 실행 stdout/job log를 확보하지 못했으므로 새 JSON의 API payload 독립 대조는 미검증.
- `eth_funding_okx_latest.json`은 존재하지만 관측 `2026-12-30T21:12:04.894Z` (12/31 06:12:04.894 KST), 예상 펀딩비 `+0.00609137368811%`; 09:50 기준 약 3시간 38분 경과로 현재값 사용 금지. OKX ETH-USDT-SWAP 현재 기간 예상치이며 Binance/전체 시장 펀딩비가 아님. `eth_futures_cvd_okx_latest.json`는 main에서 404. OI 게이트 미통과이므로 펀딩비·선물 CVD 복구 단계 미진입.
- 보고서 호출규칙·정본·검증계약은 재조회했고 7지표 가중치 20/15/18/20/12/10/5 유지. 실제 완성 보고서가 새 OI JSON을 실측 반영했다는 산출물/실행 증거는 확인되지 않아 보고서 반영 게이트 FAIL.
- Binance Cron importer `CRONJOB_API_KEY`는 이전 체크포인트상 미등록. 이번에도 Secret 쓰기/조회 기능이 제공되지 않아 등록·상태 재확인 불가; 우회·노출·수정 없음.
- 이번 회차는 이 상태 문서만 갱신한다. OI 수집기/workflow/JSON 외의 파일, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터는 변경하지 않았다. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**



## 자동 복구 점검 — 2026-12-30 23:50 KST
- 최신 22:50 KST 체크포인트를 먼저 읽은 뒤 main의 수집기, workflow, JSON, 보고서 호출규칙을 재조회. 수집기 blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, workflow ID `398939455` active, cron `2-59/5 * * * *` 유지. 설정/활성은 실행 연속성 증거와 구분함.
- GitHub Actions 전체 schedule runs API를 이번 회차에 직접 조회. 최근 24시간 내 해당 workflow의 독립 `event=schedule` 실행 4건이 모두 success: [#52734806209](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52734806209) (2026-12-30 19:52:39 KST), [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) (12:10:37 KST), [#52630851649](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52630851649) (12/30 07:49:12 KST), [#52575148184](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52575148184) (12/30 02:29:13 KST). 실행 간격은 약 7시간 42분, 4시간 21분, 5시간 20분으로 5분 예약 연속 성공은 명백히 FAIL. 24시간 288개 기대 슬롯 대비 확인된 성공 4건(1.39%); 5분 cadence 복구 미완료.
- 최신 schedule run #52734806209 job #163213087284를 조회. 9개 주요 단계(체크아웃, Python 설정, 수집, freshness/output validation, commit) 성공. job 로그의 collector JSON 출력: OKX ETH-USDT-SWAP OI `700700.2060000013 ETH`, 거래소 관측 `2026-12-30T10:52:51.216Z` (19:52:51.216 KST), 수집 `10:52:51.299769Z` (19:52:51.299769 KST), `oiUsd=1105599820.037102`. 로그에 출력된 파싱 결과와 main JSON 내용 일치. 원시 HTTP 응답 본문 자체를 별도 확보한 것은 아니므로 독립 raw-response 대조는 여전히 미검증.
- job 로그는 main에 새로 저장한 것도 확인: [75fc91c](https://github.com/changwookseo/eth-cvd-monitor/commit/75fc91c50ce039d3e0021a8da91adb3e65dc1f6e), 10:52:52Z (19:52:52 KST), 작성자 github-actions[bot], 변경 파일은 `eth_oi_okx_latest.json` 단일 파일. 따라서 이번에는 독립 schedule 실행 1건 + 실제 API 수집/검증 + JSON commit 저장의 연결을 증명함.
- 23:50:08 KST 기준 JSON 관측값 나이는 약 3시간 57분 17초로 300초 제한 초과. 현 시점 최신 실측으로 사용 금지. 수치는 OKX ETH-USDT-SWAP 단일 거래소 OI이며 Binance OI나 전체 시장 OI가 아님.
- 보고서 호출규칙 `docs/ETH_ESI_2_0_REPORT_CALL_RULES.md`는 OKX 단일 거래소 OI를 300초 신선도 통과 시에만 표기하도록 유지. main tree에서 보고서 관련 파일은 정본/호출규칙/검증계약 등 문서이며, 실제 생성된 최신 보고서가 이번 OI 실측을 반영했다는 독립 산출물·실행 증거는 확인되지 않음. 보고서 실측 반영 게이트 FAIL.
- OKX 공식 문서의 public open-interest endpoint 계약은 재확인했으나 별도 외부 원시 HTTP body 요청은 웹 접근 오류로 실패. collector stdout은 파싱된 payload의 필드를 보여 주는 실행 증거이지 원시 HTTP body의 독립 교차검증이 아님.
- Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록. 이번에도 secret 쓰기/조회 도구가 제공되지 않아 상태 재확인·등록 불가; 우회·노출·수정 없음.
- OI 전체 게이트는 독립 schedule 연속성, 현재 신선도, raw response 독립 대조, 보고서 실측 반영이 미통과. 펀딩비 JSON의 과거값을 현재값으로 사용하지 않으며 펀딩비·선물 CVD 복구 단계는 미진입.
- 이번 회차 상태 문서만 갱신. OI 수집기/workflow/JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-30 22:50 KST
- 최신 21:50 KST 체크포인트를 먼저 읽고 main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`, 보고서 호출규칙을 재조회. 수집기 blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, workflow ID `398939455` active, cron `2-59/5 * * * *` 유지. 구성/활성 상태는 실제 예약 실행 성공과 구분함.
- main JSON은 여전히 **OKX ETH-USDT-SWAP 단일 거래소 OI 700700.2060000013 ETH**, 관측 `2026-12-30T10:52:51.216000+00:00` (19:52:51.216 KST), 수집 `10:52:51.299769Z`. 22:50 KST 기준 약 2시간 57분 경과로 300초 신선도 FAIL; 최신값으로 사용 금지. Binance OI 또는 전체 시장 OI가 아님. JSON blob `242f26b5eb5ac73541a90fcceae225cbacc35488` 확인.
- 이전 저장 커밋 [75fc91c](https://github.com/changwookseo/eth-cvd-monitor/commit/75fc91c50ce039d3e0021a8da91adb3e65dc1f6e)은 JSON 변경 및 github-actions[bot] 작성임을 체크포인트에서 확인. 이번 연결 도구로 workflow 정의/활성 상태는 재확인했으나 저장소 전체 최신 schedule run 목록과 해당 시점 job 로그를 조회할 수 있는 목록 기능이 제공되지 않아, 21:50 이후 schedule 성공·연속 실행을 독립 집계하지 못함. commit 단위 schedule run 조회는 개별 커밋에서 0건으로 기록되어 있으며 이를 자동 실행 증거로 확대 해석하지 않음.
- 수집기 코드의 OKX public endpoint, `code=0`, 정확히 하나의 ETH-USDT-SWAP 행, `oi`/`oiCcy`/`oiUsd`, 거래소 관측시각 및 300초 제한, 임시 파일 후 원자적 replace 로직을 재확인. 그러나 이번 회차 별도 원시 HTTP 응답 본문을 확보하지 못했고, 최신 실행 stdout↔JSON 직접 대조도 불가. OKX 공식 문서도 `GET /api/v5/public/open-interest`와 `oi`, `oiCcy`, `oiUsd`, `ts`를 명시하지만 문서 확인은 실제 응답 검증이 아님.
- 보고서 호출규칙은 신선도 통과 시에만 OKX ETH-USDT-SWAP 단일 거래소 OI로 표시하도록 유지. 완성 보고서의 최신 실측 반영 증거는 확인되지 않음. OI 전체 게이트 미통과이므로 펀딩비·선물 CVD 단계는 계속 미진입. 기존 funding JSON의 과거 관측시각을 현재값으로 사용하지 않음.
- Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록이며 이번에도 우회·노출·등록하지 않음. 현재 연결 도구는 Secret 쓰기/직접 상태 검증을 제공하지 않음.
- 이번 회차는 상태 문서만 갱신. OI 코드/workflow/JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치 및 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**

## 자동 복구 점검 — 2026-12-30 18:50 KST
- 17:50 KST 원격 최신 체크포인트 선조회. main 수집기 6661e379, workflow ecf803ff, 호출규칙 ef73b0cf, 정본 00f6c12f, 검증계약 51128569 및 OI JSON 21dd277cdfe1cc33b2316e3d6a49bfdf2302bf7a 유지. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 685878.9400000018 ETH, 관측 12:10:48.286 KST, 수집 12:10:48.379910 KST. 기준 18:50:04 KST 23955.714초 경과, 300초 신선도 FAIL. 현재값으로 사용 금지; Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 972건, 최저 12/24 20:51:27 UTC), workflow_run/dispatch 각각 최근 100건 직접 조회. 최근 24시간(12/29 09:50:04~12/30 09:50:04 UTC) 독립 OI 성공 3/288회(1.04%, 직전 4/288); 전체 schedule 16건, 보조 OI 0건. 12/29 09:25:21 UTC 실행이 24시간 집계 범위를 벗어남. 마지막 독립 [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) 12:10:37 KST success, 직전과 4시간 21분 25초 간격. 신규 OI 실행·저장 없음; 5분 연속 갱신 FAIL.
- 마지막 job #162994637627 9/9 단계 성공 및 실제 stdout의 관측·수집시각, OI, 계약, USD, scope, PASS/STORED 재확인. 최근 OI 저장 커밋 5건 재조회, 마지막 [b1bac1da](https://github.com/changwookseo/eth-cvd-monitor/commit/b1bac1da266571268883269108662e606c186329)의 JSON blob과 main 일치. 과거 실행 증거이지 신규 수집 아님.
- GitHub 공식 상태 https://www.githubstatus.com/ Actions 정상, 12/23~30 UTC 공개 장애 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연·누락 가능성 재확인; 해당 저장소의 구체 원인 미확정. OKX 공식 https://www.okx.com/docs-v5/en/ API 계약 재확인, 원시 HTTP 웹 접근 실패 및 독립 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 코드 결함 증거 없어 임의 수정 보류; 신규 dispatch/Secret 쓰기 도구 없음.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 명칭 없음. 보고서 호출규칙의 단일 거래소 범위/신선도와 정본·검증계약 보존 확인. 실제 완성 보고서 최신 실측 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·정본·7지표 가중치·180일 백데이터 변경하지 않음.


## 자동 복구 점검 — 2026-12-30 17:50 KST
- 16:50 KST 체크포인트 선조회. main 수집기 6661e379, workflow ecf803ff, 호출규칙 ef73b0cf, 정본 00f6c12f, 검증계약 51128569, OI JSON 21dd277cdfe1cc33b2316e3d6a49bfdf2302bf7a 유지. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 685878.9400000018 ETH, 관측 12:10:48.286 KST, 수집 12:10:48.379910 KST. 기준 17:50:05 KST 20356.714초 경과, 300초 신선도 FAIL. 최신값으로 사용 금지; Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 972건, 최저 12/24 20:51:27 UTC), workflow_run/dispatch 각각 최근 100건 조회. 24시간(12/29 08:50:05~12/30 08:50:05 UTC) 독립 OI 성공 4/288회(1.39%, 동일), 전체 schedule 17건, 보조 OI 0건. 마지막 독립 [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) 12:10:37 KST success, 직전과 4시간 21분 25초 간격. 신규 OI 실행/저장 없음; 5분 연속 갱신 FAIL. 별도 펀딩비/선물 CVD workflow 실행을 이번 복구 진입으로 인정하지 않음.
- 마지막 job #162994637627 9/9 단계 success와 stdout의 관측·수집시각·OI·계약·USD·scope·PASS/STORED 재확인. 최근 OI 저장 커밋 5건 조회; 마지막 [b1bac1da](https://github.com/changwookseo/eth-cvd-monitor/commit/b1bac1da266571268883269108662e606c186329)의 JSON blob과 main 일치. 과거 실행 증거이며 신규 수집 아님.
- GitHub 공식 상태 https://www.githubstatus.com/ Actions 정상, 12/23~30 UTC 공개 장애 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성 확인; 저장소 구체 원인 미확정. OKX 공식 API 계약 https://www.okx.com/docs-v5/en/ 확인. 원시 API 웹 접근 실패, 독립 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 코드 결함 증거 없어 임의 코드/cron 변경 보류. 신규 dispatch/Secret 쓰기 도구 없음.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 명칭 없음. 호출규칙의 신선도/단일 거래소 범위 및 정본·검증계약 보존 확인. 실제 완성 보고서 최신 실측 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·정본·7지표 가중치·180일 백데이터 변경하지 않음.


## 자동 복구 점검 — 2026-12-30 16:50 KST
- 15:50 KST 최신 체크포인트 선조회. main 수집기 6661e379, workflow ecf803ff, 호출규칙 ef73b0cf, 정본 00f6c12f, 검증계약 51128569, OI JSON 21dd277cdfe1cc33b2316e3d6a49bfdf2302bf7a 유지. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 685878.9400000018 ETH, 관측 12:10:48.286 KST, 수집 12:10:48.379910 KST. 기준 16:50:05 KST 16756.714초 경과, 300초 신선도 FAIL. 현재값으로 사용 금지; Binance/시장 전체 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 972건, 최저 12/24 20:51:27 UTC), workflow_run/dispatch 각 최근 100건 조회. 24시간(12/29 07:50:05~12/30 07:50:05 UTC) 독립 OI 성공 4/288회(1.39%, 동일), 전체 schedule 17건, 보조 OI 0건. 신규 schedule #52699023637(선물 CVD candidate), #52699546744(펀딩비)는 기존 별도 workflow 자동 실행이며 OI 성공이나 이번 복구 단계 진입으로 인정하지 않음. 마지막 독립 [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) 12:10:37 KST success, 직전과 4시간 21분 25초 간격. 신규 OI 실행/저장 없음; 5분 연속 갱신 FAIL.
- 마지막 job #162994637627 9/9 success 및 실제 로그의 관측·수집시각, OI, 계약, USD, scope, PASS/STORED 확인. 최근 OI 저장 커밋 5건 조회, 마지막 [b1bac1da](https://github.com/changwookseo/eth-cvd-monitor/commit/b1bac1da266571268883269108662e606c186329)의 JSON blob과 main 일치. 해당 과거 실행의 증거이며 신규 수집 아님.
- GitHub 공식 상태 https://www.githubstatus.com/ Actions 정상, 12/23~30 UTC 공개 장애 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성 및 actor 관련 조건 확인, 저장소 구체 원인 미확정. OKX 원시 API 웹 접근 실패 및 독립 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 코드 결함 증거 없고 정상 실행 actor가 changwookseo이므로 임의 코드/cron 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 명칭 없음. 호출규칙 및 정본·검증계약 보존, 실제 완성 보고서 최신 실측 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·정본·7지표 가중치·180일 백데이터 변경하지 않음.


## 자동 복구 점검 — 2026-12-30 15:50 KST
- 14:50 KST 최신 체크포인트 선조회. main 수집기 6661e379, workflow ecf803ff, 호출규칙 ef73b0cf, 정본 00f6c12f, 검증계약 51128569, OI JSON 21dd277cdfe1cc33b2316e3d6a49bfdf2302bf7a 유지. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 685878.9400000018 ETH, 관측 12:10:48.286 KST, 수집 12:10:48.379910 KST. 기준 15:50:05 KST 13156.714초 경과, 300초 신선도 FAIL. 현재값으로 사용 금지; Binance/시장 전체 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 970건, 최저 12/24 19:55:17 UTC), workflow_run/dispatch 각각 최근 100건 조회. 24시간(12/29 06:50:05~12/30 06:50:05 UTC) 독립 OI 성공 4/288회(1.39%, 동일), 전체 schedule 17건(신규 기술지표 실행 #52691474606, OI 아님), 보조 OI 0건. 마지막 독립 [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) 12:10:37 KST success, 직전과 4시간 21분 25초 간격. 신규 OI 실행/저장 없음; 5분 연속 갱신 FAIL.
- 마지막 job #162994637627 9/9 성공 및 실제 로그 관측/수집시각·OI·계약·USD·STORED 재조회. 최근 OI 저장 커밋 5건 중 마지막 [b1bac1da](https://github.com/changwookseo/eth-cvd-monitor/commit/b1bac1da266571268883269108662e606c186329)의 JSON blob과 main 일치. 이는 이전 실행의 증거이지 신규 수집이 아님.
- GitHub 공식 상태 https://www.githubstatus.com/ Actions 정상, 12/23~30 UTC 공개 장애 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성 확인, 저장소 구체 원인 미확정. OKX 원시 API 웹 접근 실패 및 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 수집 코드 결함 증거 없어 임의 코드/cron 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 명칭 없음. 호출규칙·정본·검증계약 보존, 실제 완성 보고서 최신 실측 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·정본·7지표 가중치·180일 백데이터 변경하지 않음.


## 자동 복구 점검 — 2026-12-30 14:50 KST
- 13:50 KST 최신 원격 체크포인트 선조회. main 수집기 6661e379, workflow ecf803ff, 보고서 호출규칙 ef73b0cf, 정본 00f6c12f, 검증계약 51128569 및 OI JSON 21dd277cdfe1cc33b2316e3d6a49bfdf2302bf7a 유지. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 685878.9400000018 ETH, 관측 12:10:48.286 KST, 수집 12:10:48.379910 KST. 14:50:05 기준 9556.714초 경과, 300초 신선도 FAIL. 최신값으로 사용 금지, Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 969건, 최저 12/24 17:14:58 UTC), workflow_run/dispatch 각각 최근 100건 재조회. 최근 24시간(12/29 05:50:05~12/30 05:50:05 UTC) 독립 OI 성공 4/288회(1.39%, 동일), 전체 schedule 16건, 보조 OI 0건. 마지막 독립 [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) 12:10:37 KST success/actor changwookseo, 개별 run 및 job #162994637627 9/9 성공 재조회. 직전 독립 실행과 4시간 21분 25초 간격. 신규 OI 실행·저장 없음; 5분 연속 갱신 FAIL. Schedule Test도 24시간 4회에 그침.
- OI 최근 저장 커밋 5건 재조회, 마지막 [b1bac1da](https://github.com/changwookseo/eth-cvd-monitor/commit/b1bac1da266571268883269108662e606c186329)의 JSON blob과 main 일치. 이전 12:50 로그/JSON 13/13 일치는 해당 실행에만 유효. 이번 회차 신규 로그 없음.
- GitHub 공식 상태 https://www.githubstatus.com/ Actions 정상, 12/23~30 UTC 공개 장애 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 의 예약 지연/누락 설명 재확인, 저장소 구체 원인 미확정. OKX 원시 API 웹 접근 실패 및 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 없음. 신규 수집 코드 결함 증거 없어 임의 수정/cron 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 명칭 산출물 없음. 보고서 호출규칙의 300초 신선도, 단일 거래소 범위 및 7지표 가중치 보존. 실제 완성 보고서 최신 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경하지 않음.


## 자동 복구 점검 — 2026-12-30 13:50 KST
- 12:50 KST 원격 최신 체크포인트 선조회. main 기본 브랜치, 저장소 활성·비보관. 수집기 6661e379, workflow ecf803ff, 호출규칙 ef73b0cf, 정본 00f6c12f, 검증계약 51128569 및 OI JSON 21dd277cdfe1cc33b2316e3d6a49bfdf2302bf7a 유지. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 685878.9400000018 ETH, 관측 12:10:48.286 KST, 수집 12:10:48.379910 KST. 기준 13:50:05 KST 5956.714초 경과, 300초 신선도 FAIL; 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 969건, 최저 12/24 17:14:58 UTC), workflow_run/dispatch 각 최근 100건 재조회. 최근 24시간(12/29 04:50:05~12/30 04:50:05 UTC) 독립 OI 성공 4/288회(1.39%, 동일), 전체 schedule 16건, 보조 OI 0건. 마지막 독립 [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) 12:10:37 KST success/actor changwookseo 개별 재조회. 직전과 4시간 21분 25초 간격. 신규 OI 실행/저장 없음, 5분 연속 갱신 FAIL. Schedule Test도 24시간 내 4회만 실행된 사실을 별도로 확인했으나 OI cron 누락 원인을 확정할 수 없음.
- OI 저장 커밋 최근 5건 재조회, 마지막 [b1bac1da](https://github.com/changwookseo/eth-cvd-monitor/commit/b1bac1da266571268883269108662e606c186329) JSON blob과 main 일치. 마지막 job #162994637627 9/9 단계 success 재조회. 12:50 로그/JSON 13/13 일치 증거는 해당 실행에만 유효.
- GitHub 공식 상태 https://www.githubstatus.com/ Actions 정상, 12/23~30 UTC 공개 장애 없음. 공식 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성 확인. 저장소의 구체적 원인 미확정. OKX 원시 API 웹 직접 접근 실패 및 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 없음. 신규 코드 결함 증거 없어 임의 코드/cron 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 이름 산출물 없음. 호출규칙의 OKX 단일 거래소 범위, 신선도 및 7지표 가중치 유지. 실제 완성 보고서 최신 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 이번 회차 상태 문서 외 기존 수집 코드·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 12:50 KST
- 11:50 KST 원격 체크포인트 선조회. main 수집기 6661e379, workflow ecf803ff, 호출규칙 ef73b0cf, 정본 00f6c12f, 검증계약 51128569 유지. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 685878.9400000018 ETH, 관측 12:10:48.286 KST, 수집 12:10:48.379910 KST, 관측~수집 0.093910초. Binance/전체 시장 OI 아님. 12:50:05 기준 2356.714초 경과, 300초 신선도 FAIL; 최신값 사용 금지.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 969건, 최저 12/24 17:14:58 UTC) 및 workflow_run/dispatch 각 최근 100건 확인. 24시간(12/29 03:50:05~12/30 03:50:05 UTC) 독립 OI 성공 4/288회(1.39%, 직전 3/288), 전체 schedule 16건, 보조 OI 0건. 신규 독립 [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) 12:10:37 KST success, actor changwookseo; 직전 07:49:12 KST와 4시간 21분 25초 간격. 5분 연속 갱신 FAIL.
- 신규 job #162994637627 9/9 단계 success; stdout JSON과 저장 JSON 13/13 필드 일치 직접 대조, STORED 로그 및 [b1bac1da](https://github.com/changwookseo/eth-cvd-monitor/commit/b1bac1da266571268883269108662e606c186329) 저장 확인. 해당 커밋과 main JSON blob 21dd277cdfe1cc33b2316e3d6a49bfdf2302bf7a 동일. 수집기 파싱 출력과 별도 원시 HTTP 검증은 구분.
- GitHub 공식 상태 https://www.githubstatus.com/ Actions 정상, 12/27~30 UTC 공개 장애 없음; 공식 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성 재확인. 저장소 구체 원인 미확정. OKX 원시 API 웹 접근 실패 및 독립 urllib DNS 오류 재현. 새 수집기 결함 증거 없어 코드/cron 임의 변경 보류. 신규 dispatch 및 Secret 쓰기 도구 없음.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 이름 산출물 없음. 호출규칙의 300초 신선도 및 단일 거래소 범위 유지; 완성 보고서 최신 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가, 우회·노출·등록 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·정본·7지표 가중치·180일 백데이터 수정 없음.


## 자동 복구 점검 — 2026-12-30 11:50 KST
- 최신 10:50 KST 원격 체크포인트 먼저 조회. main 기본 브랜치, 저장소 비보관/활성. 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 검증 계약 51128569, 정본 00f6c12f 및 OI JSON a64cce9e65eca9d87a279f350e0b67798572e62c 유지. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 682439.0990000014 ETH, 관측 07:49:25.786 KST, 수집 07:49:25.845867 KST. 기준 11:50:10 KST 경과 14444.214초, 300초 신선도 FAIL, 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 968건, 최저 12/24 16:49:24 UTC), workflow_run/dispatch 각각 최근 100건 직접 조회. 최근 24시간(12/29 02:50:10~12/30 02:50:10 UTC) 독립 OI 성공 3/288회(1.04%, 직전 4/288에서 하락; 기존 1건의 24시간 창 이탈), 전체 schedule 17건, 보조 OI 0건. 마지막 독립 [#52630851649](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52630851649) 07:49:12 KST success/actor changwookseo 개별 조회 재확인. 직전 독립 실행과 5시간 19분 59초 간격. 신규 OI 실행 및 저장 없음, 5분 연속 갱신 FAIL.
- OI 저장 커밋 최근 5건 직접 조회, 마지막 [af02cc12](https://github.com/changwookseo/eth-cvd-monitor/commit/af02cc1240c62d4b10ade03c344dc610e8cd7ee7) 및 main JSON 동일. 마지막 job #162868565924 단계 9/9 success 재조회. 이전 로그/JSON 13/13 증거는 해당 실행에만 유효.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~30 UTC 공개 장애 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows) 예약 지연·누락 및 actor 조건 재확인. 구체적 예약 누락 원인 미확정. OKX 원시 API 웹 접근 불가 및 별도 urllib 직접 호출 DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch 및 Secret 쓰기 도구 미지원. 신규 수집기 결함 증거 없어 임의 코드/cron 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 명칭 산출물 없음. 호출 규칙의 300초 신선도 정책, 단일 거래소 범위 및 7지표 가중치 보존. 실제 완성 보고서 최신 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 신규 복구 진척 없음; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 이번 회차 상태 문서 외 기존 수집 코드·현물 CVD·기술지표·정본·7지표 가중치·180일 백데이터 변경하지 않음.


## 자동 복구 점검 — 2026-12-30 10:50 KST
- 최신 09:50 KST 원격 체크포인트 선조회. main 기본 브랜치, 저장소 비보관/활성. 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 검증 계약 51128569, 정본 00f6c12f 및 OI JSON a64cce9e65eca9d87a279f350e0b67798572e62c 유지. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 682439.0990000014 ETH, 관측 07:49:25.786 KST, 수집 07:49:25.845867 KST. 기준 10:50:04 KST 경과 10838.214초, 300초 신선도 FAIL. 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 967건, 최저 12/24 15:38:27 UTC), workflow_run/dispatch 각각 최근 100건 직접 조회. 최근 24시간(12/29 01:50:04~12/30 01:50:04 UTC) 독립 OI 성공 4/288회(1.39%, 동일), 전체 schedule 17건, 보조 OI 0건. 마지막 독립 [#52630851649](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52630851649) 07:49:12 KST success/actor changwookseo 개별 조회 재확인. 직전 독립 실행과 5시간 19분 59초 간격. 신규 OI 실행 및 저장 없음, 5분 연속 갱신 FAIL.
- OI 저장 커밋 최근 5건 조회, 마지막 [af02cc12](https://github.com/changwookseo/eth-cvd-monitor/commit/af02cc1240c62d4b10ade03c344dc610e8cd7ee7) 및 main JSON 동일. 신규 job 없음; 이전 실행 job 9/9 및 로그/JSON 13/13 증거는 해당 실행에만 유효.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~30 UTC 공개 장애 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows) 예약 지연·누락 및 actor 조건 확인. 구체적 예약 누락 원인 미확정. OKX 원시 API 웹 접근 불가, 별도 urllib 직접 조회 DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch 및 Secret 쓰기 도구 미지원. 신규 수집기 결함 증거 없어 임의 코드/cron 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 명칭 산출물 없음. 호출 규칙 및 검증 계약/정본의 신선도·단일 거래소 범위·7지표 가중치 확인. 완성 보고서의 최신 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 신규 복구 진척 없음; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 이번 회차 상태 문서 외 기존 수집 코드·현물 CVD·기술지표·정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 09:50 KST
- 최신 08:50 KST 원격 체크포인트 먼저 조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 검증 계약 51128569, 정본 00f6c12f 및 OI JSON a64cce9e65eca9d87a279f350e0b67798572e62c 유지. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 682439.0990000014 ETH, 관측 07:49:25.786 KST, 수집 07:49:25.845867 KST. 기준 09:50:05 KST 경과 7239.214초(2시간 39.214초), 300초 신선도 FAIL, 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 967건, 최저 12/24 15:38:27 UTC), workflow_run/dispatch 각각 최근 100건 직접 확인. 최근 24시간(12/29 00:50:05~12/30 00:50:05 UTC) 독립 OI 성공 4/288회(1.39%, 동일), 전체 schedule 17건, 보조 OI 0건. 마지막 독립 [#52630851649](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52630851649) 07:49:12 KST success/actor changwookseo 개별 조회 재확인; 직전과 5시간 19분 59초 간격. 신규 OI 실행 및 저장 없음, 5분 연속 갱신 FAIL. 다른 파생 워크플로 실행은 OI 성공으로 산입하지 않음.
- OI 저장 커밋 최근 5건 조회, 마지막 [af02cc12](https://github.com/changwookseo/eth-cvd-monitor/commit/af02cc1240c62d4b10ade03c344dc610e8cd7ee7) 및 main JSON 동일. 신규 OI job 없음; 이전 실행 job 9/9 및 로그/JSON 13/13 증거는 당시 실행에만 유효.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~30 UTC 공개 장애 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows) 예약 지연/누락 가능성 확인; 저장소의 구체적 원인은 미확정. OKX 원시 API 웹 접근 불가 및 독립 urllib 직접 호출 DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch 및 Secret 쓰기 도구 미지원. 신규 수집기 결함 증거 없어 근거 없는 코드/cron 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 명칭 산출물 없음. 호출 규칙 및 검증 계약의 신선도·단일 거래소 범위·7지표 가중치 확인. 완성 보고서의 최신 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 신규 복구 진척 없음; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 이번 회차 상태 문서 외 기존 수집 코드·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 08:50 KST
- 최신 07:50 KST 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 검증 계약 51128569, 정본 00f6c12f 및 OI JSON blob a64cce9e65eca9d87a279f350e0b67798572e62c 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 682439.0990000014 ETH, 관측 07:49:25.786 KST, 수집 07:49:25.845867 KST. 08:50:05 KST 기준 3639.214초(1시간 39.214초) 경과, 300초 신선도 FAIL(직전 PASS에서 악화); 최신값으로 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 965건, 최저 12/24 10:05:59 UTC), workflow_run/dispatch 각 최근 100건 직접 조회. 최근 24시간(12/28 23:50:05~12/29 23:50:05 UTC) 독립 OI 성공 4/288회(1.39%, 동일), 전체 schedule 16건, 보조 OI 0건. 마지막 독립 [#52630851649](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52630851649) 07:49:12 KST success/actor changwookseo 개별 조회 재확인; 직전 독립 실행과 5시간 19분 59초 간격. 신규 실행 및 저장 없음, 5분 연속 갱신 FAIL. 워크플로별 runs 컬렉션 직접 경로는 커넥터 400 거절; 저장소 전체 event별 조회로 대조.
- OI 저장 커밋 최근 5건 조회, 마지막 [af02cc12](https://github.com/changwookseo/eth-cvd-monitor/commit/af02cc1240c62d4b10ade03c344dc610e8cd7ee7) 및 main JSON 동일. 신규 job 없음; 직전 검증 job 9/9, 로그/JSON 13/13 일치 증거는 기존 실행에 한해 유지. 독립 원시 HTTP 응답과 구분.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상 및 12/27~29 UTC 공개 장애 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows) 예약 지연/누락 가능성 재확인; 본 저장소의 원인 미확정. OKX 공개 API 웹 접근 불가 및 별도 urllib 요청 DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 미지원. 신규 수집기 결함 증거 없으므로 임의 코드/cron 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 명칭 산출물 없음. 호출 규칙의 신선도 및 단일 거래소 범위 확인; 실제 완성 보고서의 최신 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 신규 복구 진척 없음, 신선도 FAIL; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 이번 회차 상태 문서 외 기존 수집 코드·현물 CVD·기술지표·정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 07:50 KST
- 최신 06:50 KST 원격 체크포인트 선조회. 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 검증 계약 51128569, 정본 00f6c12f 유지. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 682439.0990000014 ETH, 관측 07:49:25.786 KST, 수집 07:49:25.845867 KST, main JSON blob a64cce9e65eca9d87a279f350e0b67798572e62c. 07:50:05 KST 기준 39.214초 경과로 300초 신선도 PASS(해당 기준시각에만 유효). Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 965건, 최저 12/24 10:05:59 UTC)에서 24시간(12/28 22:50:05~12/29 22:50:05 UTC) 독립 OI 성공 4/288회(1.39%, 직전 3/288), 전체 schedule 17건. workflow_run/dispatch 최근 100건에 24시간 내 OI 보조 실행 없음. 신규 독립 [#52630851649](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52630851649), 07:49:12 KST success, 직전 독립 실행과 5시간 19분 59초 간격. 인접 5분 독립 예약 연속 갱신 FAIL.
- 신규 job #162868565924 단계 9/9 success. 실제 API 파싱 출력 로그의 13개 JSON 필드 13/13이 저장 커밋 [af02cc12](https://github.com/changwookseo/eth-cvd-monitor/commit/af02cc1240c62d4b10ade03c344dc610e8cd7ee7)의 JSON과 일치하고 main blob도 일치. 로그에 main push 및 STORED 확인. 새 수집·저장 성공은 검증했으나 독립 원시 HTTP 응답과 구분.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows)는 예약 지연·누락 가능성을 명시. 새 독립 예약 성공으로 수집기 자체 오류 증거 없음, 예약 누락 원인 미확정. OKX 원시 API 웹 접근 불가 및 별도 urllib 직접 요청 DNS 오류 재현. 신규 dispatch/Secret 쓰기 도구 미지원. 근거 없는 cron/수집 코드 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 report/ESI2 명칭 산출물 없음. 호출 규칙의 신선도 및 단일 거래소 범위 재확인. 완성 ETH ESI 2.0 보고서의 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 신규 단일 실행·저장 및 신선도 검증 진척, 연속성 미충족; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가; 우회·노출·등록 없음. 이번 회차 상태 문서 외 기존 수집 코드·현물 CVD·기술지표·정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 06:50 KST
- 최신 05:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 검증 계약 51128569, 정본 00f6c12f, OI JSON blob 2383806fd230216ce245faa3d960929fe96037ac 동일 확인. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 688929.9970000017 ETH, 관측 12/30 02:29:40.565 KST, 수집 02:29:40.619480 KST. 06:50:05 KST 기준 15624.435초(4시간 20분 24.435초) 경과, 300초 신선도 FAIL, 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 963건, 최저 12/24 08:04:15 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 최근 5건 직접 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 동일), 전체 schedule 15건, 보조 OI 0건. 마지막 독립 [#52575148184](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52575148184) 12/30 02:29:13 KST; 직전 대비 8시간 3분 52초. 신규 OI 실행·저장 없음, 5분 연속 갱신 FAIL.
- 최신 [OI 저장 커밋 3a88d270](https://github.com/changwookseo/eth-cvd-monitor/commit/3a88d270a331dc12b9b162aa7a7bc09339510908) 및 main JSON 동일. 기존 job 9/9 및 로그/JSON 13/13 PASS는 이전 검증 증거로만 유지; 신규 job 없음. 별도 원시 HTTP 응답 검증과 구분.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows)는 고부하 지연/누락 및 actor 비활성 시 예약 중단 가능성을 명시. 이 저장소에는 간헐적 예약 성공이 존재하며 actor 비활성이나 특정 원인은 입증되지 않음. OKX 원시 API 웹 접근 불가, 독립 urllib 요청 DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 미지원. 수집기 신규 결함 증거가 없으므로 cron 또는 코드 임의 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음(ESI3 replay 제외). 호출 규칙의 신선도·단일 거래소 범위 재확인. 실제 완성 보고서의 최신 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 신규 복구 진척 없음; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준이며 직접 재조회 불가, 우회·노출·등록 없음. 이번 회차 상태 문서 외 기존 수집 코드·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 05:50 KST
- 최신 04:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 검증 계약 51128569, 정본 00f6c12f, OI JSON blob 2383806fd230216ce245faa3d960929fe96037ac 확인. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 688929.9970000017 ETH, 관측 12/30 02:29:40.565 KST, 수집 02:29:40.619480 KST. 05:50:05 KST 기준 12024.435초(3시간 20분 24.435초) 경과, 300초 신선도 FAIL, 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 962건, 최저 12/24 07:58:57 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 최근 5건 직접 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 동일), 전체 schedule 16건, 보조 OI 0건. 마지막 독립 [#52575148184](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52575148184) 12/30 02:29:13 KST; 직전 대비 8시간 3분 52초. 신규 실행·저장 없음, 5분 연속 갱신 FAIL.
- 최신 [OI 저장 커밋 3a88d270](https://github.com/changwookseo/eth-cvd-monitor/commit/3a88d270a331dc12b9b162aa7a7bc09339510908) 및 main JSON 동일 상태. 기존 체크포인트의 job 9/9 및 로그/JSON 13/13 PASS 증거 유지(이번 회차 신규 job 없으므로 동일 원문 로그 대조 반복하지 않음). 별도 원시 HTTP 응답 확인과 구분.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 고부하 지연·누락 가능성 확인, 본 저장소의 근본 원인 미확정. OKX 원시 API 웹 접근 불가 및 urllib 직접 요청 DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 접근 미확보. 신규 수집기 결함 증거 없어 코드 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 신선도·단일 거래소 범위 확인. 실제 완성 보고서의 최신 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 신규 복구 진척 없음; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 직접 재조회 불가, 우회·노출·등록 없음. 이번 회차 상태 문서 외 기존 수집 코드·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 04:50 KST
- 최신 03:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 검증 계약 51128569, OI JSON blob 2383806fd230216ce245faa3d960929fe96037ac 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 688929.9970000017 ETH, 관측 12/30 02:29:40.565 KST, 수집 02:29:40.619480 KST. 04:50:07 KST 기준 경과 8426.435초(2시간 20분 26.435초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 962건, 최저 12/24 07:58:57 UTC), workflow_run/dispatch 각 최근 100건, OI 저장 커밋 최근 5건 직접 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 동일), 전체 schedule 16건, 보조 OI 0건. 최신 독립 [#52575148184](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52575148184) 12/30 02:29:13 KST, 직전 대비 8시간 3분 52초. 기존 다른 워크플로 schedule 2건 추가되었으나 OI 아님; 후속 복구 단계 미진입. 신규 OI 실행·저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #162677268364 단계 9/9 success, 원문 PASS/STORED 출력, 로그와 main JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 3a88d270](https://github.com/changwookseo/eth-cvd-monitor/commit/3a88d270a331dc12b9b162aa7a7bc09339510908) 변경 파일 OI JSON 하나, 해당 커밋/main blob 및 본문 동일. 기존 단발 API 파싱·저장 증거이며 별도 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 고부하 지연·누락 가능성 재확인, 본 저장소 예약 누락 근본 원인 미확정. OKX 원시 API 웹 접근 불가 및 urllib 직접 요청 DNS 오류(Temporary failure in name resolution) 이번 회차 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 수집기 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 및 검증 계약 범위·신선도 제한 확인, 실제 완성 보고서의 최신 실측 OI 반영 미검증.
- **신규 OI 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 03:50 KST
- 최신 02:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 검증 계약 51128569, OI JSON blob 2383806fd230216ce245faa3d960929fe96037ac 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 688929.9970000017 ETH, 관측 12/30 02:29:40.565 KST, 수집 02:29:40.619480 KST. 03:50:08 KST 기준 경과 4827.435초(1시간 20분 27.435초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 960건, 최저 12/24 02:57:46 UTC), workflow_run/dispatch 최근 각 100건, OI 저장 커밋 최근 5건 직접 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 직전 4/288=1.39%), 전체 schedule 14건, 보조 OI 0건. 최신 독립 [#52575148184](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52575148184) 12/30 02:29:13 KST, 직전 대비 8시간 3분 52초. 신규 실행·저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #162677268364 단계 9/9 success, 원문 PASS/STORED 출력, 로그와 main JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 3a88d270](https://github.com/changwookseo/eth-cvd-monitor/commit/3a88d270a331dc12b9b162aa7a7bc09339510908) 변경 파일 OI JSON 하나, 해당 커밋/main blob 및 본문 동일. 기존 단발 API 파싱·저장 증거이며 별도 원시 HTTP 응답은 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서 재조회(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). 예약 누락 근본 원인 미확정. OKX 원시 API 웹 접근 불가, urllib 별도 직접 요청 DNS 오류(Temporary failure in name resolution) 이번 회차 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 코드 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 및 검증 계약 범위·신선도 제한 확인. 실제 완성 보고서의 최신 실측 OI 반영 미검증.
- **신규 OI 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 02:50 KST
- 최신 01:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 검증 계약 51128569 동일. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 688929.9970000017 ETH, 관측 12/30 02:29:40.565 KST, 수집 02:29:40.619480 KST, JSON blob 2383806fd230216ce245faa3d960929fe96037ac. 02:50:06 KST 기준 경과 1225.435초(20분 25.435초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 960건, 최저 12/24 02:57:46 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 최근 5건 직접 조회. 최근 24시간 독립 OI 성공 4/288회(1.39%, 직전 3/288=1.04%), 전체 schedule 15건, 보조 OI 0건. 신규 독립 [#52575148184](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52575148184) 12/30 02:29:13 KST, 직전 12/29 18:25:21 KST 대비 29032초(8시간 3분 52초). 신규 자동 예약 실행 및 저장 PASS, 5분 연속 갱신 FAIL.
- 신규 job #162677268364 단계 9/9 success, 원문 PASS/STORED 출력, 로그와 main JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 3a88d270](https://github.com/changwookseo/eth-cvd-monitor/commit/3a88d270a331dc12b9b162aa7a7bc09339510908) 변경 파일 OI JSON 하나, 해당 커밋/main blob 및 본문 일치. 신규 단발 API 파싱·저장 증거이며 별도 원시 HTTP 응답 대조는 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)는 고부하 시 지연·누락 가능성 명시, 본 저장소 예약 누락 근본 원인 미확정. OKX 원시 API 웹 접근 불가, urllib 직접 요청 DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 수집/저장 코드 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 및 검증 계약의 범위·신선도 제한 확인, 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 단발 자동 수집·저장 검증 진척; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 01:50 KST
- 최신 00:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 7a3bbb8572c3a49cc3e94e4d30779fe3c084bd08 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 686868.7070000011 ETH, 관측 12/29 18:25:35.299 KST, 수집 18:25:35.380774 KST. 01:50:05 기준 경과 26669.701초(7시간 24분 29.701초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 959건, 최저 12/24 02:45:59 UTC), workflow_run/dispatch 최근 각 100건 및 OI 저장 커밋 최근 5건 직접 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 동일), 전체 schedule 14건, 보조 OI 0건. 최신 독립 [#52490787525](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52490787525) 12/29 18:25:21 KST, 직전 대비 7시간 23분 55초. 신규 Schedule Test 12/30 01:00:03 KST 성공이나 OI 실행 아님. 신규 OI 실행·저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #162388123607 9/9 success, 실제 PASS/STORED 출력, 로그↔JSON 13/13 필드 직접 대조 일치. [저장 커밋 5c0fa0bb](https://github.com/changwookseo/eth-cvd-monitor/commit/5c0fa0bb4b4a8c12bd75bd84054c13ea7e048c52) 변경 파일 OI JSON 하나, 해당 커밋/main blob 및 본문 동일. 과거 단발 실측 증거이며 신규 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 예약 누락 근본 원인 미확정. OKX 원시 API 웹 접근 불가 및 urllib 직접 요청 DNS 오류(Temporary failure in name resolution) 이번 회차 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 코드 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 범위·신선도 제한 직접 확인. 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 00:50 KST
- 최신 12/29 23:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 7a3bbb8572c3a49cc3e94e4d30779fe3c084bd08 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 686868.7070000011 ETH, 관측 12/29 18:25:35.299 KST, 수집 18:25:35.380774 KST. 00:50:05 기준 경과 23069.701초(6시간 24분 29.701초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 958건, 최저 12/24 01:52:42 UTC), workflow_run/dispatch 최근 각 100건, OI 저장 커밋 최근 5건 직접 조회. 24시간 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 최신 독립 [#52490787525](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52490787525) 12/29 18:25:21 KST, 직전과 7시간 23분 55초 간격. 신규 OI 실행·저장 없음; 5분 연속 갱신 FAIL.
- 기존 job #162388123607 9/9 success, 실제 PASS/STORED 출력 및 로그와 JSON 13/13 필드 직접 대조 일치. [저장 커밋 5c0fa0bb](https://github.com/changwookseo/eth-cvd-monitor/commit/5c0fa0bb4b4a8c12bd75bd84054c13ea7e048c52) 변경 파일 OI JSON 하나, 해당 커밋/main blob 동일. 기존 단발 실측 증거이며 신규 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서 재조회. 예약 누락 근본 원인 미확정. OKX 원시 API 웹 접근 불가 및 별도 urllib 직접 요청 DNS 오류(Temporary failure in name resolution) 이번 회차 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 코드 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 범위·신선도 제한 재확인. 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 23:50 KST
- 최신 22:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 7a3bbb8572c3a49cc3e94e4d30779fe3c084bd08 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 686868.7070000011 ETH, 관측 18:25:35.299 KST, 수집 18:25:35.380774 KST. 23:50:05 기준 경과 19469.701초(5시간 24분 29.701초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 958건, 최저 12/24 01:52:42 UTC), workflow_run/dispatch 최근 각 100건, OI 저장 커밋 최근 5건 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 최신 독립 [#52490787525](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52490787525) 18:25:21 KST, 직전 대비 7시간 23분 55초. 신규 OI 실행·저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #162388123607 단계 9/9 success, 실제 PASS/STORED 출력 및 로그와 JSON 13개 필드 일치 확인. [저장 커밋 5c0fa0bb](https://github.com/changwookseo/eth-cvd-monitor/commit/5c0fa0bb4b4a8c12bd75bd84054c13ea7e048c52) 변경 파일 OI JSON 하나, 해당 커밋/main blob 및 본문 동일. 기존 단발 수집의 증거이며 신규 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 조회. 예약 누락 근본 원인 미확정. OKX 원시 API 웹 접근 불가, 별도 urllib 직접 요청 DNS 오류(Temporary failure in name resolution) 이번 회차 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 수집기 결함에 대한 신규 증거가 없으므로 임의 코드 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 보고서 호출 규칙의 범위·신선도 제한 확인, 실제 완성 보고서 최신 실측 반영 미검증.
- **신규 OI 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 22:50 KST
- 21:50 최신 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 7a3bbb8572c3a49cc3e94e4d30779fe3c084bd08 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 686868.7070000011 ETH, 관측 18:25:35.299 KST, 수집 18:25:35.380774 KST. 22:50:08 기준 경과 15872.701초(4시간 24분 32.701초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 958건, 최저 12/24 01:52:42 UTC), workflow_run/dispatch 최근 각 100건, OI 저장 커밋 최근 5건 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 최신 독립 [#52490787525](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52490787525) 18:25:21 KST, 직전 대비 7시간 23분 55초. 신규 OI 실행·저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #162388123607 단계 9/9 success, 실제 PASS/STORED 출력 및 로그↔JSON 13/13 필드 직접 대조 일치. [저장 커밋 5c0fa0bb](https://github.com/changwookseo/eth-cvd-monitor/commit/5c0fa0bb4b4a8c12bd75bd84054c13ea7e048c52) 변경 파일 OI JSON 하나, 해당 커밋/main blob 및 본문 일치. 기존 단발 증거이며 신규 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서 재조회; 예약 누락의 근본 원인 미확정. OKX 원시 API 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 이번 회차 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 수집기 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 보고서 호출 규칙 범위·신선도 제한 확인, 실제 완성 보고서 최신 실측 반영 미검증.
- **신규 OI 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 21:50 KST
- 최신 20:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 7a3bbb8572c3a49cc3e94e4d30779fe3c084bd08 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 686868.7070000011 ETH, 관측 18:25:35.299 KST, 수집 18:25:35.380774 KST. 21:50:04 기준 경과 12268.701초(3시간 24분 28.701초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 958건, 최저 12/24 01:52:42 UTC), workflow_run/dispatch 각각 최근 100건, OI 저장 커밋 최근 5건 직접 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 최신 독립 [#52490787525](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52490787525) 18:25:21 KST, 직전 대비 7시간 23분 55초. 전용 workflow runs URL은 커넥터 제한으로 거절되어 전체 main event 목록에서 경로별 집계. 신규 OI 실행·저장 없음; 5분 연속 갱신 FAIL.
- 기존 job #162388123607 단계 9/9 success, 실제 PASS/STORED 로그와 JSON 13/13 필드 일치 직접 재검증. [저장 커밋 5c0fa0bb](https://github.com/changwookseo/eth-cvd-monitor/commit/5c0fa0bb4b4a8c12bd75bd84054c13ea7e048c52) JSON blob 및 main 본문 일치. 과거 단발 수집 증거이며 신규 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서상 고부하 지연/누락 가능하나 본 저장소 근본 원인 미확정. OKX 원시 API 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 수집기 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 범위 및 신선도 제한 확인. 실제 완성 보고서 최신 실측 OI 반영 미검증.
- **신규 OI 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 20:50 KST
- 최신 19:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 7a3bbb8572c3a49cc3e94e4d30779fe3c084bd08 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 686868.7070000011 ETH, 관측 18:25:35.299 KST, 수집 18:25:35.380774 KST. 20:50:05 기준 경과 8669.701초(2시간 24분 29.701초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 958건, 최저 12/24 01:52:42 UTC), workflow_run/dispatch 각 최근 100건, OI 저장 커밋 최근 5건 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 최신 독립 [#52490787525](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52490787525) 18:25:21 KST, 직전 대비 7시간 23분 55초. 신규 OI 실행·저장 없음; 5분 연속 갱신 FAIL. 다른 기존 워크플로 schedule 2건 추가 확인, OI 성공으로 계산하지 않으며 후속 복구 단계 미진입.
- 기존 job #162388123607 단계 9/9 success 및 실제 PASS/STORED 출력과 JSON 13개 필드 대조 재확인. [저장 커밋 5c0fa0bb](https://github.com/changwookseo/eth-cvd-monitor/commit/5c0fa0bb4b4a8c12bd75bd84054c13ea7e048c52) 변경 파일 OI JSON 하나, 해당 커밋/main blob 일치. 과거 단발 수집 증거이며 별도 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서상 고부하 지연/누락 가능, 본 저장소 근본 원인 미확정. OKX 원시 API 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 수집기 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 보고서 호출 규칙 범위·신선도 제한 확인, 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 19:50 KST
- 최신 18:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 7a3bbb8572c3a49cc3e94e4d30779fe3c084bd08 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 686868.7070000011 ETH, 관측 18:25:35.299 KST, 수집 18:25:35.380774 KST. 19:50:04 기준 경과 5068.701초(1시간 24분 28.701초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 956건, 최저 12/23 22:48:11 UTC), workflow_run/dispatch 각 최근 100건, OI 저장 커밋 최근 5건 직접 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 12건, 보조 OI 0건. 최신 독립 [#52490787525](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52490787525) 18:25:21 KST, 직전 대비 7시간 23분 55초. 신규 실행·저장 없음; 5분 연속 갱신 FAIL.
- 기존 job #162388123607 단계 9/9 success, PASS/STORED 원문 로그 및 저장 JSON 13/13 필드 일치 직접 재확인. [저장 커밋 5c0fa0bb](https://github.com/changwookseo/eth-cvd-monitor/commit/5c0fa0bb4b4a8c12bd75bd84054c13ea7e048c52) 변경 파일 OI JSON 하나, 해당 커밋/main blob 및 본문 일치. 기존 단발 증거이며 신규 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서상 고부하 지연/누락 가능, 본 저장소 근본 원인 미확정. OKX 원시 API 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 수집기 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 보고서 호출 규칙 범위·신선도 제한 확인, 실제 완성 보고서 실측 반영 미검증.
- **신규 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 18:50 KST
- 최신 17:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 동일. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 686868.7070000011 ETH, 관측 18:25:35.299 KST, 수집 18:25:35.380774 KST, JSON blob 7a3bbb8572c3a49cc3e94e4d30779fe3c084bd08. 18:50:04 기준 경과 1468.701초(24분 28.701초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 956건, 최저 12/23 22:48:11 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 최근 5건 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 직전 2/288=0.69%), 전체 schedule 14건, 보조 OI 0건. 신규 독립 [#52490787525](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52490787525) 18:25:21 KST, 직전 11:01:26 KST 대비 7시간 23분 55초(26635초). 신규 자동 예약 실행 및 저장 PASS, 5분 연속 갱신 FAIL.
- 신규 job #162388123607 단계 9/9 success, 실제 PASS/STORED 출력, 로그 JSON 13/13 필드 일치. [저장 커밋 5c0fa0bb](https://github.com/changwookseo/eth-cvd-monitor/commit/5c0fa0bb4b4a8c12bd75bd84054c13ea7e048c52) 변경 파일 OI JSON 하나, 해당 커밋 및 main blob/본문 동일. 신규 단발 실측 증거이며 별도 원시 HTTP 본문 대조는 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음; 공식 schedule 문서 재조회. OKX 원시 API 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 근본 원인 미확정. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 수집/저장 단계 신규 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 범위·신선도 제한 직접 확인. 완성 보고서 실측 반영 미검증.
- **신규 OI 단발 자동 수집/저장 검증 진척; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 17:50 KST
- 최신 16:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 10708a9c12a2c676161c0b694cb9d172be2e1ba0 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 666304.6390000012 ETH, 관측 11:01:38.964 KST, 수집 11:01:39.016007 KST. 17:50:05 기준 경과 24506.036초(6시간 48분 26.036초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 955건, 최저 12/23 22:15:09 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 최근 5건 조회. 최근 24시간(12/28 17:50:05~12/29 17:50:05 KST) 독립 OI 성공 2/288회(0.69%, 직전 동일), 전체 schedule 13건, 보조 OI 0건. 최신 독립 [#52429757297](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52429757297) 11:01:26 KST, 직전과 7시간 41분 13초 간격. 신규 OI 실행·저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #162185989079 단계 9/9 success, PASS/STORED 실제 출력 및 JSON 13/13 필드 일치 재확인. [저장 커밋 215a7704](https://github.com/changwookseo/eth-cvd-monitor/commit/215a77040447abea4bae766d59e104c1e057e000) 변경 파일 OI JSON 하나. 과거 단발 수집 증거이며 신규 원시 HTTP 응답은 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서상 고부하 지연/누락 가능하나 본 저장소 원인 미확정. OKX 공개 원시 API 웹 접근 실패, urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 기존 정상 실행에 신규 결함 증거 없어 임의 변경 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음(ESI3 replay 제외). 호출 규칙의 범위·신선도 제한 확인. 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 16:50 KST
- 15:50 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 10708a9c12a2c676161c0b694cb9d172be2e1ba0 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 666304.6390000012 ETH, 관측 11:01:38.964 KST, 수집 11:01:39.016007 KST. 16:50:05 기준 경과 20906.036초(5시간 48분 26.036초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 955건, 최저 12/23 22:15:09 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 최근 5건 직접 조회. 최근 24시간(12/28 16:50:05~12/29 16:50:05 KST) 독립 OI 성공 2/288회(0.69%, 직전 3/288에서 하락; 12/28 16:48:48 실행이 집계 구간 밖으로 이동), 전체 schedule 13건, 보조 OI 0건. 최신 독립 [#52429757297](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52429757297) 11:01:26 KST, 직전과 7시간 41분 13초 간격. 신규 OI 실행·저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #162185989079 9/9 단계 success, PASS/STORED 원문 로그와 main JSON 13/13 필드 일치 재검증. [저장 커밋 215a7704](https://github.com/changwookseo/eth-cvd-monitor/commit/215a77040447abea4bae766d59e104c1e057e000) 변경 파일은 OI JSON 하나. 과거 단발 수집 증거이며 신규 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서 재조회. OKX 공개 원시 API 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 근본 원인 미확정. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 코드 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 범위·신선도 제한 직접 확인, 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 복구 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 15:50 KST
- 14:50 최신 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 10708a9c12a2c676161c0b694cb9d172be2e1ba0 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 666304.6390000012 ETH, 관측 11:01:38.964 KST, 수집 11:01:39.016007 KST. 15:50:06 기준 경과 17307.036초(4시간 48분 27.036초), 300초 신선도 FAIL, 현재값 사용 금지. Binance 또는 전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 953건, 최저 12/23 21:35:50 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 최근 5건 직접 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 12건, 보조 OI 0건. 최신 독립 [#52429757297](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52429757297) 11:01:26 KST; 직전과 7시간 41분 13초 간격. 신규 실행·저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #162185989079 단계 9/9 success, 실제 PASS/STORED 로그 및 JSON 13/13 필드 일치. [저장 커밋 215a7704](https://github.com/changwookseo/eth-cvd-monitor/commit/215a77040447abea4bae766d59e104c1e057e000) 변경 파일 OI JSON 하나, 관측값 일치. 과거 단발 실측 증거이며 신규 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음; 공식 schedule 문서 재조회. OKX 공개 원시 API 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 원인 미확정. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 코드 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 범위·신선도 제한 확인; 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 14:50 KST
- 13:50 최신 원격 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 10708a9c12a2c676161c0b694cb9d172be2e1ba0 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 666304.6390000012 ETH, 관측 11:01:38.964 KST, 수집 11:01:39.016007 KST. 14:50:04 기준 경과 13705.036초(3시간 48분 25.036초), 300초 신선도 FAIL, 현재값 사용 금지. Binance 또는 전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 953건, 최저 12/23 21:35:50 UTC), workflow_run/dispatch 각 최근 100건, OI 저장 커밋 최근 5건 조회. 최근 24시간 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 최신 독립 [#52429757297](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52429757297) 11:01:26 KST; 직전과 7시간 41분 13초 간격. 신규 실행·저장 없음, 5분 연속 갱신 FAIL. 전용 workflow runs 필터 URL은 커넥터 400으로 거부되어 전체 실행 목록으로 대체 검증.
- 기존 job #162185989079 단계 9/9 success, PASS/STORED 원문 및 JSON 13/13 필드 일치 재확인. [저장 커밋 215a7704](https://github.com/changwookseo/eth-cvd-monitor/commit/215a77040447abea4bae766d59e104c1e057e000) 변경 파일 OI JSON 하나. 과거 단발 실측 증거이며 신규 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음; 공식 schedule 문서상 지연/누락 가능. OKX 공개 원시 API 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 원인 미확정. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 코드 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 범위·신선도 제한 확인; 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 13:50 KST
- 12:50 원격 최신 체크포인트 선조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 및 JSON blob 10708a9c12a2c676161c0b694cb9d172be2e1ba0 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 666304.6390000012 ETH, 관측 11:01:38.964 KST, 수집 11:01:39.016007 KST. 13:50:05 기준 경과 10106.036초(2시간 48분 26.036초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 953건, 최저 12/23 21:35:50 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 최근 5건 조회. 최근 24시간(12/28 13:50:05~12/29 13:50:05 KST) 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 최근 독립 schedule [#52429757297](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52429757297) 11:01:26 KST, 이전 03:20:13 KST와 7시간 41분 13초 간격. 신규 OI 실행/저장 없음, 5분 연속 갱신 FAIL. 다른 워크플로 성공은 OI 성공으로 계산하지 않음.
- 기존 job #162185989079 단계 9/9 success, 실제 PASS/STORED 로그 및 출력 JSON 13/13 필드 일치. [저장 커밋 215a7704](https://github.com/changwookseo/eth-cvd-monitor/commit/215a77040447abea4bae766d59e104c1e057e000) 변경 파일 OI JSON 하나, blob main 동일. 과거 단발 실측 증거이며 신규 관측이나 독립 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상; 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. OKX 원시 HTTP 웹 접근 실패 및 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 원인 미확정. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 수집기/저장 단계 결함 증거 없어 임의 코드 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 범위/신선도 제한 확인; 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 12:50 KST
- 11:50 원격 최신 체크포인트 먼저 조회. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 및 JSON blob 10708a9c12a2c676161c0b694cb9d172be2e1ba0 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 666304.6390000012 ETH, 관측 11:01:38.964 KST, 수집 11:01:39.016007 KST. 12:50:06 기준 경과 6507.036초(1시간 48분 27.036초), 300초 신선도 FAIL, 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 953건, 최저 12/23 21:35:50 UTC), workflow_run/dispatch 각각 최근 100건, OI 파일 저장 커밋 최근 5건 조회. 최근 24시간(12/28 12:50:06~12/29 12:50:06 KST) 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 최신 독립 schedule [#52429757297](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52429757297) 11:01:26 KST, 이전 03:20:13 KST와 7시간 41분 13초 간격. 신규 OI 실행/저장 없음, 5분 연속 갱신 FAIL. 12:30~12:32 다른 후보 워크플로 예약 실행은 OI 성공으로 계산하지 않으며 해당 단계 복구·검증 미진입.
- 기존 job #162185989079 단계 9/9 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 일치 재확인. [저장 커밋 215a7704](https://github.com/changwookseo/eth-cvd-monitor/commit/215a77040447abea4bae766d59e104c1e057e000)의 변경 파일은 OI JSON 하나, 저장 blob/본문 main 동일. 과거 단발 실측 증거이며 신규 관측 또는 독립 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 지연/누락 가능성 재확인. OKX 원시 HTTP 웹 접근 불가, 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 근본 원인 미확정. 신규 dispatch/Secret 쓰기 도구 미지원, 외부 Cron 관리 접근 미확보. 신규 수집기/저장 단계 결함 증거 없어 임의 코드 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 범위·신선도 제한 재확인; 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 11:50 KST
- 10:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 동일. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 666304.6390000012 ETH, 관측 11:01:38.964 KST, 수집 11:01:39.016007 KST, JSON blob 10708a9c12a2c676161c0b694cb9d172be2e1ba0. 11:50:04 기준 경과 2905.036초(48분 25.036초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 951건, 최저 12/23 17:56:32 UTC), workflow_run/dispatch 각 최근 100건 및 OI 파일 커밋 최근 5건 조회. 최근 24시간(12/28 11:50:04~12/29 11:50:04 KST) 독립 OI 성공 3/288회(1.04%, 직전 2/288=0.69%), 전체 schedule 12건, 보조 OI 0건. 신규 독립 schedule [#52429757297](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52429757297) 11:01:26 KST, 직전 03:20:13 KST 대비 7시간 41분 13초 간격. 신규 자동 실행/저장 PASS, 5분 연속 갱신 FAIL.
- 신규 job #162185989079 단계 9/9 success, 실제 PASS/STORED 로그 확인. 출력 JSON 13/13 필드 일치, [저장 커밋 215a7704](https://github.com/changwookseo/eth-cvd-monitor/commit/215a77040447abea4bae766d59e104c1e057e000)의 변경 파일은 OI JSON 하나이며 저장 blob/본문과 main 동일. 실제 단발 API 파싱 및 저장 증거, 별도 원시 HTTP 응답 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서 재조회. OKX 원시 HTTP 웹 접근 실패 및 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 근본 원인 미확정. 신규 dispatch/Secret 쓰기 도구 및 외부 Cron 관리 접근 미확보. 신규 수집기/저장 단계 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 범위·신선도 제한 확인; 완성 보고서 실측 반영 미검증.
- **신규 단발 OI 수집 진척 확인; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 10:50 KST
- 09:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 627e8b883e62f0c6bcc887f8519466b1bd0869b0 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 680015.6380000015 ETH, 관측 03:20:25.067 KST, 수집 03:20:25.163191 KST. 10:50:05 기준 경과 26979.933초(7시간 29분 39.933초); 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 950건, 최저 12/23 17:41:02 UTC), workflow_run/dispatch 각 최근 100건, OI 파일 커밋 최근 5건 조회. 최근 24시간(12/28 10:50:05~12/29 10:50:05 KST) 독립 OI 성공 2/288회(0.69%, 직전 3/288=1.04%; 이전 성공이 24시간 창을 벗어남), 전체 schedule 13건, 보조 OI 0건. 최신 독립 schedule [#52356796639](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52356796639) 03:20:13 KST, 직전 12/28 16:48:48 KST와 10시간 31분 25초 간격. 신규 OI 실행/저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #161938248848 9/9 success, 실제 PASS/STORED 로그 및 출력 13개 JSON 필드 저장값 일치 재확인. [저장 커밋 83795529](https://github.com/changwookseo/eth-cvd-monitor/commit/83795529da0b533c4ec9286225f1c801c7b9285c)의 JSON blob과 본문 main 동일. 과거 단발 실측 증거이며 신규 관측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. OKX 원시 HTTP 웹 접근 실패, 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 근본 원인 미확정. 신규 dispatch/Secret 쓰기 도구 없음, 외부 Cron 관리 접근 미확보. 수집기/저장 단계 신규 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 거래소 범위 및 신선도 제한 확인; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 09:50 KST
- 08:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 및 JSON blob 627e8b883e62f0c6bcc887f8519466b1bd0869b0 모두 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 680015.6380000015 ETH, 관측 03:20:25.067 KST, 수집 03:20:25.163191 KST. 09:50:05 기준 경과 23379.933초(6시간 29분 39.933초); 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, 독립 cron 2-59/5 * * * * 유지. main schedule 최근 100건(전체 950건, 최저 12/23 17:41:02 UTC), workflow_run/dispatch 각 최근 100건 및 OI 파일 커밋 최근 5건 직접 조회. 최근 24시간(12/28 09:50:05~12/29 09:50:05 KST) 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 신규 Schedule Test #52419747138 09:47:24 성공은 OI 수집이 아님. 최신 독립 schedule [#52356796639](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52356796639) 03:20:13 KST, 직전 12/28 16:48:48 KST와 10시간 31분 25초 간격. 신규 OI 자동 실행 및 JSON 저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #161938248848 단계 9/9 success, 실제 PASS/STORED 로그 및 JSON 13/13 필드 일치 재확인. [저장 커밋 83795529](https://github.com/changwookseo/eth-cvd-monitor/commit/83795529da0b533c4ec9286225f1c801c7b9285c) JSON blob 및 본문이 main과 동일. 과거 단발 실측 증거이며 신규 관측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~29 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)의 지연·누락 가능성 확인. OKX 원시 HTTP 웹 접근 실패 및 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 근본 원인 미확정. 신규 dispatch/Secret 쓰기 도구 및 외부 Cron 관리 접근 미확보. 수집기·저장 단계 신규 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 거래소 범위 및 신선도 제한 확인; 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 08:50 KST
- 07:50 원격 체크포인트를 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 627e8b883e62f0c6bcc887f8519466b1bd0869b0 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 680015.6380000015 ETH, 관측 03:20:25.067 KST, 수집 03:20:25.163191 KST. 08:50:05 기준 경과 19779.933초(5시간 29분 39.933초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 949건, 최저 12/23 16:41:41 UTC), workflow_run/dispatch 각각 최근 100건, OI 저장 커밋 최근 5건 직접 조회. 최근 24시간(12/28 08:50:05~12/29 08:50:05 KST) 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 08:45:44 기술지표 schedule 성공은 OI 성공으로 산입하지 않음. 최신 독립 schedule [#52356796639](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52356796639) 03:20:13 KST, 직전 12/28 16:48:48 KST와 10시간 31분 25초 간격. 신규 OI 실행/저장 없음, 5분 연속 자동 갱신 FAIL.
- 기존 job #161938248848 단계 9/9 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 일치 재확인. [저장 커밋 83795529](https://github.com/changwookseo/eth-cvd-monitor/commit/83795529da0b533c4ec9286225f1c801c7b9285c)의 JSON blob과 본문 main 동일. 과거 단발 실측 증거이며 신규 관측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 지연/누락 가능성 확인. OKX 원시 HTTP 웹 접근 실패 및 독립 urllib DNS 오류 재현. 예약 누락 근본 원인 미확정. 신규 dispatch/Secret 쓰기 도구 및 외부 Cron 관리 접근 미확보. 신규 수집기 결함 근거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 거래소 범위 및 신선도 제한 확인; 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 07:50 KST
- 06:50 원격 최신 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 627e8b883e62f0c6bcc887f8519466b1bd0869b0 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 680015.6380000015 ETH, 관측 03:20:25.067 KST, 수집 03:20:25.163191 KST. 07:50:05 KST 기준 경과 16179.933초(4시간 29분 39.933초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 948건, 최저 12/23 16:40:15 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 최근 5건 직접 조회. 최근 24시간(12/28 07:50:05~12/29 07:50:05 KST) 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 15건, 보조 OI 0건. 최신 독립 schedule [#52356796639](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52356796639) 03:20:13 KST, 직전 12/28 16:48:48 KST와 10시간 31분 25초 간격. 신규 자동 실행 및 JSON 저장 없음, 5분 연속 갱신 FAIL.
- 기존 job #161938248848 단계 9/9 success, 실제 로그 PASS/STORED, 파싱 JSON 13/13 필드 일치 재확인. [저장 커밋 83795529](https://github.com/changwookseo/eth-cvd-monitor/commit/83795529da0b533c4ec9286225f1c801c7b9285c)의 JSON blob 및 본문 main 동일. 과거 단발 실측 증거이며 신규 관측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상 및 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. OKX 원시 HTTP 웹 접근 실패, 독립 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 근본 원인 미확정. 신규 dispatch/Secret 쓰기 도구 및 외부 Cron 관리 접근 미확보. 신규 수집기 코드 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 거래소 범위 및 신선도 제한 유지; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가), 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 06:50 KST
- 05:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 627e8b883e62f0c6bcc887f8519466b1bd0869b0 동일. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 680015.6380000015 ETH, 관측 03:20:25.067 KST, 수집 03:20:25.163191 KST. 06:50:05 KST 기준 경과 12579.933초(3시간 29분 39.933초), 300초 신선도 FAIL; 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 948건, 최저 12/23 16:40:15 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 최근 5건 직접 조회. 최근 24시간(12/28 06:50:05~12/29 06:50:05 KST) 독립 OI 성공 3/288회(1.04%, 직전 4/288=1.39%), 전체 schedule 15건, 보조 OI 0건. 신규 독립 OI 실행/JSON 저장 없음. 최신 독립 schedule [#52356796639](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52356796639) 03:20:13 KST, 직전 12/28 16:48:48 KST와 10시간 31분 25초 간격. 인접 2회/5분 연속 갱신 FAIL. 05:57 기존 펀딩 및 선물 CVD 후보 workflow의 자체 schedule 실행은 목록에서 관찰되었으나 본 회차에서 해당 단계의 복구·수정·검증에 진입하지 않았고 OI 성공으로 계산하지 않음.
- 기존 job #161938248848 단계 9/9 success 및 원문 PASS/STORED, 파싱 JSON 13/13 필드 일치 재확인. [저장 커밋 83795529](https://github.com/changwookseo/eth-cvd-monitor/commit/83795529da0b533c4ec9286225f1c801c7b9285c)의 JSON blob 및 본문 main 동일. 기존 단발 실측의 증거이며 신규 관측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 지연·누락 가능성 확인. OKX 원시 HTTP 웹 접근 실패, 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락의 근본 원인 미확정. 현재 커넥터 신규 dispatch/Secret 쓰기 도구 없음; 외부 Cron 관리 접근 미확보. 수집기/저장 단계의 신규 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 거래소 범위 및 신선도 제한 재확인. 완성 보고서 최신 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재조회 불가). 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 05:50 KST
- 04:50 최신 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 627e8b883e62f0c6bcc887f8519466b1bd0869b0 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 680015.6380000015 ETH, 관측 03:20:25.067 KST, 수집 03:20:25.163191 KST. 05:50:05 KST 기준 경과 8979.933초(2시간 29분 39.933초), 300초 신선도 FAIL; 최신값으로 표시 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 946건, 최저 12/23 10:50:35 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 최근 5건 조회. 최근 24시간(12/28 05:50:05~12/29 05:50:05 KST) 독립 OI 성공 4/288회(1.39%, 직전 동일), 전체 schedule 14건, 보조 OI 0건. 최신 독립 schedule [#52356796639](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52356796639) 03:20:13 KST, 직전 12/28 16:48:48 KST와 10시간 31분 25초 간격. 신규 자동 실행 및 JSON 저장 없음; 인접 2회/5분 연속 갱신 FAIL. 개별 workflow runs 목록 URL은 커넥터 허용 범위 밖이므로 repository-wide 이벤트 목록으로 검증.
- 기존 job #161938248848 단계 9/9 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 일치 재확인. [저장 커밋 83795529](https://github.com/changwookseo/eth-cvd-monitor/commit/83795529da0b533c4ec9286225f1c801c7b9285c)의 JSON blob/내용 main과 동일. 단발 실측의 과거 증거이며 이번 회차 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 지연/누락 가능성 확인. OKX 원시 HTTP 접근 웹 실패, 독립 urllib DNS 오류 재현. 예약 누락의 근본 원인 미확정. 신규 dispatch 및 Secret 쓰기 도구 없음, 외부 Cron 관리 접근 미확보. 신규 수집기 코드 결함 증거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙에서 OKX 단일 거래소 및 신선도 제한 확인. 완성 보고서의 최신 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준이며 직접 재조회 불가. 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 04:50 KST
- 03:50 최신 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 627e8b883e62f0c6bcc887f8519466b1bd0869b0 모두 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 680015.6380000015 ETH, 관측 03:20:25.067 KST, 수집 03:20:25.163191 KST. 04:50:06 기준 경과 5380.933초, 300초 신선도 FAIL; 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 946건, 최저 12/23 10:50:35 UTC), workflow_run/dispatch 각각 최신 100건, OI 저장 커밋 5건 조회. 최근 24시간(12/28 04:50:06~12/29 04:50:06 KST) 독립 OI 성공 4/288회(1.39%, 직전 동일), 전체 schedule 15건, 보조 OI 0건. 최신 독립 schedule [#52356796639](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52356796639) 03:20:13 KST, 직전 12/28 16:48:48 KST와 10시간 31분 25초 간격. 신규 실행/JSON 저장 없음; 인접 2회 및 5분 연속 자동 갱신 FAIL.
- 기존 job #161938248848 원문 및 단계 재조회: 9/9 success, 실제 PASS/STORED 출력 및 JSON 13개 필드 일치, [저장 커밋 83795529](https://github.com/changwookseo/eth-cvd-monitor/commit/83795529da0b533c4ec9286225f1c801c7b9285c)의 JSON blob과 내용 main 동일. 기존 단발 실측 증거이며 이번 회차 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 예약 지연·누락 가능성 확인. OKX 원시 HTTP 웹 접근 실패, 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 및 외부 Cron 관리 접근 미확보. 단발 수집·저장 성공과 예약 이벤트 부족이 관측되며 근본 원인은 미확정; 임의 코드 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 단일 거래소 표기 및 신선도 제한 확인; 실제 완성 보고서의 최신 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 03:50 KST
- 02:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 유지. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 680015.6380000015 ETH, 관측 12/29 03:20:25.067 KST, 수집 03:20:25.163191 KST, JSON blob 627e8b883e62f0c6bcc887f8519466b1bd0869b0. 이전 12/28 16:49:14 관측 이후 실제 갱신. 03:50:06 기준 경과 1780.933초, 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 946건, 최저 12/23 10:50:35 UTC), workflow_run/dispatch 각 최신 100건, OI 저장 커밋 5건 조회. 최근 24시간(12/28 03:50:06~12/29 03:50:06 KST) 독립 OI 성공 4/288회(1.39%, 직전 3/288=1.04%), 전체 schedule 17건, 보조 OI 0건. 신규 독립 schedule [#52356796639](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52356796639) 03:20:13 KST success; 직전 12/28 16:48:48 KST와 10시간 31분 25초 간격. 인접 2회 및 5분 연속 자동 갱신 FAIL.
- 신규 job #161938248848 9/9 success, 실제 원문 PASS/STORED 및 파싱 JSON 13/13 필드 main 일치. [신규 저장 커밋 83795529](https://github.com/changwookseo/eth-cvd-monitor/commit/83795529da0b533c4ec9286225f1c801c7b9285c) 03:20:26 KST의 JSON blob과 본문이 main과 동일. 실제 자동 단발 수집·저장 검증 진척; 연속 갱신 입증 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 예약 지연·누락 가능성 재확인. OKX 원시 HTTP 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 현재 커넥터 신규 dispatch/Secret 쓰기 도구 없음; 외부 Cron 관리 접근 미확보. 예약 누락 원인 미확정, 수집기·저장 단계 신규 코드 결함 근거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 확인; 실제 완성 보고서 최신 실측 반영 미검증.
- **단발 OI 자동 수집 및 저장 진척 확인; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 02:50 KST
- 01:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685198.9720000012 ETH, 관측 12/28 16:49:14.586 KST, 수집 16:49:14.684902 KST. 02:50:05 기준 경과 36050.414초(10시간 50.414초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 945건, 최저 12/23 09:14:12 UTC), workflow_run/dispatch 각 최신 100건 및 OI 저장 커밋 5건 직접 조회. 최근 24시간(12/28 02:50:05~12/29 02:50:05 KST) 독립 OI 성공 3/288회(1.04%, 직전 동일), 전체 schedule 17건, 보조 OI 0건. 신규 OI 실행/저장 없음. 최신 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 12/28 16:48:48 KST, 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 2회 및 5분 연속 자동 갱신 FAIL.
- 기존 job #161581985650 직접 재조회: 9/9 success, 원문 PASS/STORED 및 출력 JSON 13개 필드 저장값과 일치. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d)의 JSON blob 및 본문 main 동일. 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)에서 예약 지연·누락 가능성 확인, 현재 근본 원인 미확정. OKX 원시 HTTP 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 현재 커넥터 신규 dispatch/Secret 쓰기 도구 없음. 외부 Cron 관리 접근 미확보. 수집기·저장 신규 코드 결함 근거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 확인; 완성 보고서의 최신 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 01:50 KST
- 00:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685198.9720000012 ETH, 관측 12/28 16:49:14.586 KST, 수집 16:49:14.684902 KST. 01:50:07 기준 경과 32452.414초(9시간 52.414초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 945건, 최저 12/23 09:14:12 UTC), workflow_run/dispatch 각 최신 100건 및 OI 저장 커밋 5건 직접 조회. 최근 24시간(12/28 01:50:07~12/29 01:50:07 KST) 독립 OI 성공 3/288회(1.04%, 직전 4/288=1.39%), 전체 schedule 17건, 보조 OI 0건. 신규 Schedule Test 01:35:18 KST success이나 OI 아님. 신규 OI 실행/저장 없음. 최신 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 12/28 16:48:48 KST, 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 2회 및 5분 연속 자동 갱신 FAIL.
- 기존 job #161581985650 직접 재조회: 9/9 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 main 일치. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d)의 JSON blob 및 본문 main 동일. 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서 재조회(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). OKX 원시 HTTP 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/Secret 쓰기 도구 및 외부 Cron 관리 접근 미확보. 예약 누락 원인 미확정; 수집 및 저장 단계의 신규 코드 결함 근거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 확인; 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-29 00:50 KST
- 12/28 23:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685198.9720000012 ETH, 관측 12/28 16:49:14.586 KST, 수집 16:49:14.684902 KST. 12/29 00:50:05 기준 경과 28850.414초(8시간 50.414초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 944건, 최저 12/23 09:13:22 UTC), workflow_run/dispatch 각 최신 100건 및 OI 저장 커밋 5건 직접 재조회. 최근 24시간(12/28 00:50:05~12/29 00:50:05 KST) 독립 OI 성공 4/288회(1.39%, 직전 동일), 전체 schedule 17건, 보조 OI 0건. 신규 OI 실행/저장 없음. 최신 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 12/28 16:48:48 KST, 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 2회 및 5분 연속 자동 갱신 FAIL.
- 기존 job #161581985650 직접 재조회: 9/9 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 main 일치. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d)의 JSON blob 및 본문 main 동일. 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서 재조회(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). OKX 원시 HTTP 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 현재 신규 dispatch/Secret 쓰기 도구 및 외부 Cron 관리 접근 미확보. 예약 누락 원인 미확정, 신규 코드 결함 근거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 단일 거래소 및 신선도 제한 확인; 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 23:50 KST
- 22:50 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685198.9720000012 ETH, 관측 16:49:14.586 KST, 수집 16:49:14.684902 KST. 23:50:05 기준 경과 25250.414초(7시간 50.414초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 944건, 최저 12/23 09:13:22 UTC), workflow_run/dispatch 각 최신 100건, OI 저장 커밋 5건 직접 재조회. 최근 24시간(12/27 23:50:05~12/28 23:50:05 KST) 독립 OI 성공 4/288회(1.39%, 직전 동일), 전체 schedule 18건, 보조 OI 0건. 신규 OI 실행/저장 없음. 최신 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 16:48:48 KST, 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 2회 및 5분 연속 자동 갱신 FAIL.
- 기존 job #161581985650 직접 재조회: 9/9 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 main 일치. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d)의 JSON blob 및 본문 main 동일. 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 별도 OKX 원시 HTTP 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 외부 Cron 관리 접근, 신규 dispatch 및 Secret 쓰기 도구 미확보. 보조 workflow_run/dispatch 경로 최근 24시간 신규 실행 없음. 근본 원인 미확정, 신규 코드 결함 근거 없어 임의 수정 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 확인; 실제 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 22:50 KST
- 21:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685198.9720000012 ETH, 관측 16:49:14.586 KST, 수집 16:49:14.684902 KST. 22:50:05 기준 경과 21650.414초(6시간 50.414초), 300초 신선도 FAIL; 현재값으로 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 944건, 최저 12/23 09:13:22 UTC), workflow_run/dispatch 각 최신 100건 및 OI 저장 커밋 5건 재조회. 최근 24시간(12/27 22:50:05~12/28 22:50:05 KST) 독립 OI 성공 4/288회(1.39%, 직전 동일), 전체 schedule 20건, 보조 OI 0건. 신규 OI 실행/저장 없음. 최신 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 16:48:48 KST, 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 2회 및 5분 연속 자동 갱신 FAIL.
- 기존 job #161581985650 직접 재조회: 9/9 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 main 일치. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d) JSON blob 및 본문 main 동일. 기존 단발 수집 증거이며 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 정각 회피 설정 유지, 근본 원인 미확정. 별도 OKX 원시 HTTP 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 현재 커넥터에 신규 dispatch 및 Secret 쓰기 도구 없음, 외부 Cron 관리 접근 미확보. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 확인; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 21:50 KST
- 20:50 최신 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e 동일. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 685198.9720000012 ETH, 관측 16:49:14.586 KST, 수집 16:49:14.684902 KST. 21:50:05 기준 경과 18050.414초(5시간 50.414초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active; main schedule 최신 100건(전체 944건, 최저 12/23 09:13:22 UTC), workflow_run/dispatch 각 최신 100건, OI 저장 커밋 5건 직접 재조회. 최근 24시간(12/27 21:50:05~12/28 21:50:05 KST) 독립 OI 성공 4/288회(1.39%, 직전 동일), 전체 schedule 20건, 보조 OI 0건. 신규 OI 실행/저장 없음. 최신 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 16:48:48 KST, 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 2회 및 5분 연속 자동 갱신 FAIL.
- 기존 job #161581985650 직접 재조회: 9/9 success, PASS/STORED 및 출력 JSON 13개 필드 main 동일. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d)의 JSON blob 및 본문 main 동일. 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 정각 회피 설정 유지, 예약 누락 원인 미확정. 별도 OKX 원시 HTTP 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소·신선도 제한 확인; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 20:50 KST
- 19:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685198.9720000012 ETH, 관측 16:49:14.586 KST, 수집 16:49:14.684902 KST. 20:50:08 기준 경과 14453.414초(4시간 53.414초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 944건, 최저 12/23 09:13:22 UTC), workflow_run/dispatch 각 최신 100건, OI 저장 커밋 5건 직접 조회. 최근 24시간(12/27 20:50:08~12/28 20:50:08 KST) 독립 OI 성공 4/288회(1.39%, 직전 동일), 전체 schedule 20건, 보조 OI 0건. 신규 OI 실행/저장 없음. 최신 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 16:48:48 KST, 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 2회 및 5분 연속 자동 갱신 FAIL.
- 기존 job #161581985650 직접 재조회: 9/9 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 main 일치. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d)의 JSON blob 및 본문 main과 동일. 기존 단발 수집/저장 증거이며 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 이미 정각 회피 설정, 예약 누락 근본 원인 미확정. OKX 원시 HTTP 웹 접근 불가 및 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 확인; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 19:50 KST
- 18:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685198.9720000012 ETH, 관측 16:49:14.586 KST, 수집 16:49:14.684902 KST. 19:50:05 기준 경과 10850.414초(3시간 50.414초), 300초 신선도 FAIL. 최신값 사용 금지; Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 944건, 최저 12/23 09:13:22 UTC), workflow_run/dispatch 최신 각 100건 및 OI 저장 커밋 5건 직접 조회. 최근 24시간(12/27 19:50:05~12/28 19:50:05 KST) 독립 OI 성공 4/288회(1.39%, 직전 동일), 전체 schedule 20건, 보조 OI 0건. 신규 OI 실행/저장 없음. 최신 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 16:48:48 KST, 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 2회 및 5분 연속 자동 갱신 FAIL. 기존 별도 Funding 및 Futures CVD Candidate 워크플로의 19:23:31/19:22:46 KST 예약 성공은 OI 성공으로 계산하지 않으며 이번 회차에서 해당 복구 단계에 진입하거나 수정하지 않음.
- 기존 job #161581985650 직접 재조회: 9/9 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 main 일치. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d)의 JSON blob 및 본문 main과 동일. 기존 단발 수집 증거이며 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 이미 정각 회피 설정; 예약 누락 근본 원인 미확정. OKX 원시 HTTP 웹 접근 불가 및 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 증거 없어 임의 수정 및 기존 실행 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 확인; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 18:50 KST
- 17:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685198.9720000012 ETH, 관측 16:49:14.586 KST, 수집 16:49:14.684902 KST. 18:50:05 기준 경과 7250.414초(2시간 50.414초), 300초 신선도 FAIL. 최신값 사용 금지; Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 942건, 최저 12/23 03:51:56 UTC), workflow_run/dispatch 최신 각 100건, OI 파일 저장 커밋 5건 직접 조회. 최근 24시간(12/27 18:50:05~12/28 18:50:05 KST) 독립 OI 성공 4/288회(1.39%, 직전 동일), 전체 schedule 18건, 보조 OI 0건. 신규 실행/저장 없음. 최신 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 16:48:48 KST, 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 2회 및 5분 연속 자동 갱신 FAIL.
- 기존 job #161581985650 직접 재조회: 9/9 success, 로그 PASS/STORED 확인 및 파싱 JSON 13/13 필드 값 main과 일치. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d)의 JSON blob 및 본문 main 동일. 신규 실측 아님.
- GitHub 공식 상태(https://www.githubstatus.com/) 12/27~28 UTC 공개 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 이미 정각 회피 설정; 예약 누락 근본 원인 미확정. OKX 원시 HTTP 웹 접근 불가, 별도 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 증거 없어 임의 수정 및 기존 실행 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 단일 거래소 및 신선도 제한 재확인; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음; OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 17:50 KST
- 16:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685198.9720000012 ETH, 관측 16:49:14.586 KST, 수집 16:49:14.684902 KST. 17:50:06 기준 경과 3651.414초(1시간 51.414초), 300초 신선도 FAIL; 최신값으로 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 942건, 최저 12/23 03:51:56 UTC), workflow_run/dispatch 각각 최신 100건 및 OI 저장 커밋 5건 직접 조회. 최근 24시간(12/27 17:50:06~12/28 17:50:06 KST) 독립 OI 4/288회(1.39%, 직전 동일; 전체 schedule 19건), 보조 OI 0건. 신규 실행/저장 없음. 최신 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 16:48:48 KST success; 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 2회 및 5분 연속 갱신 FAIL.
- 기존 job #161581985650 9/9 success, 실제 PASS/STORED 원문 및 파싱 출력 JSON 13개 필드 값 main과 대조 일치. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d)의 JSON blob 및 본문 main 동일. 기존 단발 API 수집/저장 증거이며 신규 실측 또는 별도 원시 HTTP 응답 검증 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 지연 및 누락 가능 재확인. 이미 정각 회피 설정, 근본 원인 미확정. 독립 OKX 원시 HTTP 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 근거 없어 임의 수정 및 기존 실행 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 단일 거래소 및 신선도 제한 확인; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음, OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 16:50 KST
- 15:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 유지. **신규 OKX ETH-USDT-SWAP 단일 거래소 OI 685198.9720000012 ETH**, 관측 16:49:14.586 KST, 수집 16:49:14.684902 KST, JSON blob dbb973aa8a93bbc0b2e760a4d558b05c228cfc0e. 16:50:05 기준 경과 50.414초, 300초 신선도 PASS(해당 시점 한정). Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 942건, 최저 12/23 03:51:56 UTC), workflow_run/dispatch 각 최신 100건, OI 저장 커밋 5건 조회. 최근 24시간(12/27 16:50:05~12/28 16:50:05 KST) 독립 OI 4/288회(1.39%, 직전 동일; 전체 schedule 20건), 보조 OI 0건. 신규 독립 schedule [#52250991107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52250991107) 16:48:48 KST success, 직전 09:52:41 KST와 6시간 56분 7초 간격. 인접 독립 2회 및 5분 연속 갱신 FAIL.
- 신규 job #161581985650 9/9 success. 실제 원문 PASS/STORED, 파싱 출력 JSON 13/13 필드 main 직접 대조 일치. [저장 커밋 1de20ec](https://github.com/changwookseo/eth-cvd-monitor/commit/1de20ecffd4d7181672943c5c93cfaca21a5ab2d)의 JSON blob 및 본문 main 동일. 단발 신규 API 수집/저장 증거이며 독립 원시 HTTP 응답 본문 검증은 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회, 이미 정각 회피 설정. 예약 누락 근본 원인 미확정. 별도 OKX 원시 HTTP 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 재확인; 완성 보고서 실측 반영 미검증.
- **신규 단발 OI 수집/저장 및 점검시점 신선도 확인, OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 15:50 KST
- 14:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob e25721051880ffaba032756d9ce03f14d4cd0086 그대로. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 691371.9670000006 ETH, 관측 09:52:52.928 KST, 수집 09:52:53.007709 KST. 15:50:08 기준 경과 21435.072초(5시간 57분 15.072초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 941건, 최저 12/23 03:32:03 UTC), workflow_run/dispatch 각각 최신 100건 및 OI 저장 커밋 5건 직접 조회. 최근 24시간(12/27 15:50:08~12/28 15:50:08 KST) 독립 OI 4/288회(1.39%; 전체 schedule 21건), 보조 OI 0건. 신규 OI 실행/저장 없음. 최신 독립 schedule [#52198084222](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52198084222) 09:52:41 KST success, 직전과 3시간 56분 55초 간격; 인접 2회 및 5분 연속 갱신 FAIL. 신규 Schedule Test #52236787292(15:07:02 KST) 및 RSI/MACD 예약 실행은 OI 실행이 아님. 조회된 보조 workflow_run 최신 OI 11/26 08:14:48 KST; 외부 Cron의 현재 상태나 Secret 등록 여부를 직접 입증하지는 않음.
- 기존 job #161413237589 9/9 success, 원문 PASS/STORED 및 파싱 출력 JSON 13/13 필드 main 직접 대조 일치. [저장 커밋 a007f5a](https://github.com/changwookseo/eth-cvd-monitor/commit/a007f5a1f4d5e3689cf1c0746a58db64ae0d04f0) JSON blob 및 본문 main 동일. 단발 기존 수집/저장 증거이지 신규 실측 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회; 이미 정각 회피 설정이며 예약 누락 원인 미확정. 독립 OKX 원시 HTTP 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 확인; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음, OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 14:50 KST
- 13:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob e25721051880ffaba032756d9ce03f14d4cd0086 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 691371.9670000006 ETH, 관측 09:52:52.928 KST, 수집 09:52:53.007709 KST. 14:50:05 기준 경과 17832.072초(4시간 57분 12.072초); 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 939건, 최저 12/23 02:49:14 UTC), workflow_run/dispatch 각 최신 100건 및 OI 저장 커밋 5건 조회. 최근 24시간(12/27 14:50:05~12/28 14:50:05 KST) 독립 OI 4/288회(1.39%, 직전 동일; 전체 schedule 19건), 조회된 보조 OI 0건. 신규 실행/저장 없음. 최신 독립 schedule [#52198084222](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52198084222) 09:52:41 KST success, 직전과 3시간 56분 55초 간격; 인접 2회 및 5분 연속 갱신 FAIL.
- 기존 job #161413237589 9/9 success, 원문 PASS/STORED, 출력 JSON 13/13 필드 main 직접 대조 일치, [저장 커밋 a007f5a](https://github.com/changwookseo/eth-cvd-monitor/commit/a007f5a1f4d5e3689cf1c0746a58db64ae0d04f0) JSON blob 및 본문 main 동일. 기존 단발 수집/저장 증거이지 신규 실측 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 보고 없음. 예약 누락 근본 원인 미확정. 독립 OKX 원시 HTTP 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 이번 회차 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 OKX 단일 거래소 및 신선도 제한 재확인; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음, OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 13:50 KST
- 12:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob e25721051880ffaba032756d9ce03f14d4cd0086 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 691371.9670000006 ETH, 관측 09:52:52.928 KST, 수집 09:52:53.007709 KST. 13:50:06 기준 경과 14233.072초(3시간 57분 13.072초); 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 939건, 최저 12/23 02:49:14 UTC), workflow_run/dispatch 각각 최신 100건, OI 저장 커밋 5건 직접 조회. 최근 24시간(12/27 13:50:06~12/28 13:50:06 KST) 독립 OI 4/288회(1.39%, 직전 동일; 전체 schedule 20건), 조회된 보조 OI 0건. 신규 실행/저장 없음. 최신 독립 schedule [#52198084222](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52198084222) 09:52:41 KST success, 직전과 3시간 56분 55초 간격; 인접 2회 및 5분 연속 갱신 FAIL.
- 기존 job #161413237589 9/9 success, 실제 원문 PASS/STORED 및 [저장 커밋 a007f5a](https://github.com/changwookseo/eth-cvd-monitor/commit/a007f5a1f4d5e3689cf1c0746a58db64ae0d04f0) JSON 13/13 필드 로그 일치, main과 blob/본문 동일. 단발 기존 수집/저장 증거이지 신규 실측 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 지연/누락 가능 재확인. 이미 정각 회피 설정; 저장소 근본 원인 미확정. OKX 원시 HTTP 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 확인; 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음, OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 12:50 KST
- 11:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob e25721051880ffaba032756d9ce03f14d4cd0086 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 691371.9670000006 ETH, 관측 09:52:52.928 KST, 수집 09:52:53.007709 KST. 12:50:05 기준 경과 10632.072초(2시간 57분 12.072초); 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 939건, 최저 12/23 02:49:14 UTC), workflow_run/dispatch 각각 최신 100건, OI 저장 커밋 5건 조회. 최근 24시간(12/27 12:50:05~12/28 12:50:05 KST) 독립 OI 4/288회(1.39%, 직전 동일; 전체 schedule 20건), 조회된 보조 OI 0건. 신규 실행/저장 없음. 최신 독립 schedule [#52198084222](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52198084222) 09:52:41 KST success, 직전과 3시간 56분 55초 간격; 인접 2회 및 5분 연속 갱신 FAIL. 전용 workflow runs URL 추가 조회는 커넥터 허용 경로 제한으로 실패했으나 전체 main runs 조회 성공.
- 기존 job #161413237589 9/9 success, 원문 PASS/STORED 및 [저장 커밋 a007f5a](https://github.com/changwookseo/eth-cvd-monitor/commit/a007f5a1f4d5e3689cf1c0746a58db64ae0d04f0) JSON 13/13 필드 로그 일치, main과 blob 동일. 단발 기존 수집/저장 증거이지 신규 실측 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 지연/누락 가능 재확인. 이미 정각 회피 설정; 저장소의 근본 원인 미확정. OKX 원시 HTTP 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 근거 없어 임의 수정이나 기존 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 보고서 호출 규칙의 단일 거래소 및 신선도 제한 확인. 완성 보고서 실측 반영 미검증.
- **신규 OI 진척 없음, OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 11:50 KST
- 10:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob e25721051880ffaba032756d9ce03f14d4cd0086 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 691371.9670000006 ETH, 관측 09:52:52.928 KST, 수집 09:52:53.007709 KST. 11:50:04 기준 경과 7031.072초(1시간 57분 11.072초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 939건, 최저 12/23 02:49:14 UTC), workflow_run/dispatch 각 최신 100건 및 OI 저장 커밋 5건 직접 조회. 최근 24시간(12/27 11:50:04~12/28 11:50:04 KST) 독립 OI 4/288회(1.39%, 직전 5/288; 전체 schedule 20건), 보조 OI 0건. 신규 OI 실행/JSON 저장 없음. 최신 독립 schedule [#52198084222](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52198084222) 09:52:41 KST success; 직전 독립 실행과 3시간 56분 55초 간격. 인접 2회 및 5분 연속 갱신 FAIL. 타 워크플로 신규 2건은 OI 복구 증거로 인정하지 않으며 후속 단계 검증하지 않음.
- 기존 job #161413237589 9/9 success, 실제 원문 PASS/STORED, 파싱 출력 JSON 13/13 필드 main 직접 대조 일치. [저장 커밋 a007f5a](https://github.com/changwookseo/eth-cvd-monitor/commit/a007f5a1f4d5e3689cf1c0746a58db64ae0d04f0) JSON blob 및 본문 main 동일. 기존 단발 수집/저장 증거이며 신규 실측 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)에서 고부하 시 지연/누락 가능 확인; 이미 정각 회피 schedule 사용 중이며 저장소의 근본 원인은 미확정. 독립 OKX 원시 HTTP 웹 접근 실패 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음; 호출 규칙의 단일 거래소/신선도 분기 직접 확인. 실제 완성 보고서의 최신 실측 반영 미검증.
- **신규 OI 진척 없음, OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터·수집기 변경 없음.


## 자동 복구 점검 — 2026-12-28 10:50 KST
- 09:50 최신 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 유지. **신규 OKX ETH-USDT-SWAP 단일 거래소 OI 691371.9670000006 ETH**, 관측 09:52:52.928 KST, 수집 09:52:53.007709 KST. JSON blob e25721051880ffaba032756d9ce03f14d4cd0086. 10:50:05 기준 경과 3432.072초(57분 12.072초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 937건, 최저 12/22 23:24:55 UTC), workflow_run/dispatch 각 최근 100건, OI 저장 커밋 5건 직접 조회. 최근 24시간(12/27 10:50:05~12/28 10:50:05 KST) 독립 OI 5/288회(1.74%, 직전 4/288; 전체 schedule 20건), 보조 OI 0건. 신규 독립 schedule [#52198084222](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52198084222) 09:52:41 KST success; 직전 독립 실행과 3시간 56분 55초 간격. 인접 2회 및 5분 연속 갱신 FAIL.
- 신규 job #161413237589 9/9 success, 원문 PASS/STORED 및 출력 JSON 13/13 필드 main 직접 대조 일치. [저장 커밋 a007f5a](https://github.com/changwookseo/eth-cvd-monitor/commit/a007f5a1f4d5e3689cf1c0746a58db64ae0d04f0) JSON blob과 본문 main 동일. 단발 신규 API 수집/저장 증거이며 별도 원시 HTTP 응답 검증은 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 보고 없음. 공식 schedule 문서 재조회(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). 이미 정각 회피 schedule 사용 중; 예약 누락 근본 원인 미확정. 별도 OKX 원시 HTTP 조회 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음; 호출 규칙의 단일 거래소 및 신선도 제한 재확인. 실제 완성 보고서 실측 반영 미검증.
- **신규 단발 OI 수집/저장 확인, OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 09:50 KST
- 08:50 최신 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, OI JSON blob 01b51f1d579e280272e5d830ddf4584be6636fee 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 700826.5670000007 ETH, 관측 05:56:10.417 KST, 수집 05:56:10.468729 KST. 09:50:11 기준 경과 14040.583초(3시간 54분 0.583초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 936건, 최저 12/22 22:29:45 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 5건 직접 조회. 최근 24시간(12/27 09:50:11~12/28 09:50:11 KST) 독립 OI 4/288회(1.39%, 직전 동일; 전체 schedule 21건), 보조 OI 0건. 신규 독립 예약/JSON 저장 없음. 최신 독립 schedule [#52170215985](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52170215985) 05:55:46 KST success, 이전 독립 실행과 4시간 30분 17초 간격. 인접 2회 및 5분 연속 갱신 FAIL. 신규 Schedule Test #52191371921 08:57:09 KST success는 예약 서비스 일부 동작 증거이지 OI 갱신 증거 아님.
- 기존 job #161323342682 9/9 success, 원문 출력 13개 필드 및 실제 PASS/STORED 문구 확인. [저장 커밋 e272ee3](https://github.com/changwookseo/eth-cvd-monitor/commit/e272ee351ed5cad0d3699838e545f1704c330c7d) JSON blob 및 본문 main과 동일, 로그 13개 필드 값 일치. 기존 단발 수집 증거이며 신규 실측 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27~28 UTC 공개 장애 보고 없음. 공식 schedule 문서 재조회(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). OKX 원시 HTTP 독립 조회 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 예약 누락 근본 원인 미확정. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음; 호출 규칙 단일 거래소 및 신선도 제한 재확인. 실제 완성 보고서 실측 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 08:50 KST
- 최신 07:50 원격 체크포인트 우선 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, 정본 00f6c12f 및 JSON blob 01b51f1d579e280272e5d830ddf4584be6636fee 확인. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 700826.5670000007 ETH, 관측 05:56:10.417 KST, 수집 05:56:10.468729 KST. 08:50:09 기준 경과 10438.583초(2시간 53분 58.583초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 935건, 최저 12/22 22:29:11 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 5건 직접 조회. 최근 24시간(12/27 08:50:09~12/28 08:50:09 KST) 독립 OI 4/288회(1.39%, 이전 5/288; 전체 schedule 20건), 보조 OI 0건. 신규 독립 예약/JSON 저장 없음. 최신 독립 schedule [#52170215985](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52170215985) 05:55:46 KST success, 이전 독립 실행과 4시간 30분 17초 간격. 인접 2회 및 5분 연속 갱신 FAIL. 신규 타 워크플로 #52184350760 및 #52184296360 실행 목록 확인은 OI 복구 증거 또는 후속 단계 검증으로 인정하지 않음.
- 기존 job #161323342682 9/9 success, 원문 PASS/STORED 및 출력 JSON 13/13 필드 main 직접 대조 일치. [저장 커밋 e272ee3](https://github.com/changwookseo/eth-cvd-monitor/commit/e272ee351ed5cad0d3699838e545f1704c330c7d) JSON blob 및 본문 main 동일. 기존 단발 수집/저장 증거이며 신규 실측 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서 재조회(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). 이미 정각 회피 schedule 사용 중; 예약 누락 근본 원인 미확정. 신규 코드 결함 근거 없어 임의 변경·수동 재실행 보류. 독립 OKX 원시 HTTP 조회 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 이력 접근/Secret 쓰기 도구 없음.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음; 호출 규칙 단일 거래소 및 신선도 제한 확인. 실제 완성 보고서 실측 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터·수집기 변경 없음.


## 자동 복구 점검 — 2026-12-28 07:50 KST
- 직전 06:50 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 및 JSON blob 01b51f1d579e280272e5d830ddf4584be6636fee 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 700826.5670000007 ETH, 관측 05:56:10.417 KST, 수집 05:56:10.468729 KST. 07:50:05 기준 경과 6834.583초(1시간 53분 54.583초), 300초 신선도 FAIL; 현재값으로 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 933건, 최저 12/22 19:00:35 UTC), workflow_run/dispatch 각 최근 100건 및 OI 저장 커밋 5건 재조회. 최근 24시간(12/27 07:50:05~12/28 07:50:05 KST) 독립 OI 5/288회(1.74%, 직전과 동일; 전체 schedule 19건), 보조 OI 0건. 신규 독립 예약/JSON 저장 없음. 최신 독립 schedule [#52170215985](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52170215985) 05:55:46 KST success, 이전 독립 예약과 4시간 30분 17초 간격. 인접 2회 및 5분 연속 갱신 FAIL.
- 기존 job #161323342682 9/9 success, 원문 PASS/STORED 및 출력 JSON 13/13 필드 main 일치, [저장 커밋 e272ee3](https://github.com/changwookseo/eth-cvd-monitor/commit/e272ee351ed5cad0d3699838e545f1704c330c7d) JSON blob 및 본문 main 동일. 기존 단발 수집/저장 증거이며 신규 실측 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서에서 부하 시 지연/누락 가능 재확인(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule); 이 저장소의 근본 원인은 미확정. 이미 정각 회피 schedule 사용 중이며 신규 코드 결함 근거 없어 임의 변경·수동 재실행 보류. 독립 OKX 원시 HTTP 조회 웹 접근 불가 및 urllib DNS 오류 재현. 신규 dispatch/외부 Cron 접근/Secret 쓰기 도구 없음.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음; 호출 규칙 단일 거래소 및 신선도 제한 확인. 실제 완성 보고서 실측 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준이며 직접 재확인 아님. 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터·수집기 변경 없음.


## 자동 복구 점검 — 2026-12-28 06:50 KST
- 05:50 최신 원격 체크포인트 우선 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 유지. **신규 OKX ETH-USDT-SWAP 단일 거래소 OI 700826.5670000007 ETH**, 관측 05:56:10.417 KST, 수집 05:56:10.468729 KST. JSON blob 01b51f1d579e280272e5d830ddf4584be6636fee. 06:50:04 기준 경과 3233.583초(53분 53.583초), 300초 신선도 FAIL, 현재값으로 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 933건, 최저 12/22 19:00:35 UTC), workflow_run 및 dispatch 각 최신 100건, OI 저장 커밋 5건 직접 조회. 최근 24시간(12/27 06:50:04~12/28 06:50:04 KST) 독립 OI 5/288회(1.74%, 이전 1.39%; 전체 schedule 22건), 보조 OI 0건. 신규 독립 schedule [#52170215985](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52170215985) 05:55:46 KST success. 직전 독립 실행과 간격 4시간 30분 17초, 인접 2회 및 5분 연속 갱신 FAIL.
- 신규 job #161323342682 9/9 success, 실제 원문 PASS/STORED, 로그 JSON 13/13 필드와 main JSON 일치. [저장 커밋 e272ee3](https://github.com/changwookseo/eth-cvd-monitor/commit/e272ee351ed5cad0d3699838e545f1704c330c7d) JSON blob과 본문 main 동일. 단발 신규 API 수집/원격 저장 증거 확보; 별도 원시 응답 검증은 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서 재조회. 독립 OKX 원시 HTTP 조회 웹 접근 불가 및 urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 이력 접근/Secret 쓰기 도구 없음. 예약 누락 원인 미확정; 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙 단일 거래소 및 신선도 제한 재확인; 실제 완성 보고서 실측 반영 미검증.
- **신규 단발 OI 수집/저장 확인, OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 05:50 KST
- 최신 04:50 원격 체크포인트 우선 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 64bbd832caf1da94a03b1e26835f191617db6e29 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 724032.312000001 ETH, 관측 01:25:39.458 KST, 수집 01:25:39.534438 KST. 05:50:04 KST 기준 경과 15864.542초(4시간 24분 24.542초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최신 100건(전체 932건, 최저 12/22 18:21:01 UTC), workflow_run 및 workflow_dispatch 각 최신 100건, 전체 최신 100건, OI JSON 저장 커밋 5건 직접 재조회. 최근 24시간(12/27 05:50:04~12/28 05:50:04 KST) 독립 OI 4/288회(1.39%, 전체 schedule 21건), 보조 OI 0건, 신규 OI 실행/저장 없음. 신규 Schedule Test #52164694976(05:09:33 KST) success는 예약 서비스 일부 동작 증거이며 OI 갱신 증거 아님. 최근 독립 OI 실행 간격 7시간 6분 58초, 인접 2회 및 5분 연속 갱신 FAIL.
- 기존 독립 schedule [#52137347409](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52137347409), job #161217954662 9/9 success, 원문 PASS/STORED 및 JSON 13개 필드 재확인. [저장 커밋 9d0e3fd](https://github.com/changwookseo/eth-cvd-monitor/commit/9d0e3fd89f5e78d5cbc1aed7bdcc06070d4e6597) JSON blob 및 본문 main과 일치. 기존 단발 수집 증거이며 신규 수집 아님.
- 공식 GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서 재조회. OKX 원시 HTTP 독립 조회 웹 접근 불가 및 Python urllib DNS 오류 재현. 신규 dispatch/외부 Cron 이력 접근/Secret 쓰기 도구 없음. 예약 누락 근본 원인 미확정. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 재조회, ESI2 완성 보고서 산출물 미확인. 호출 규칙의 단일 거래소 및 신선도 제한 확인; 실제 완성 보고서 실측 반영 미검증.
- 신규 OI 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 04:50 KST
- 직전 03:50 원격 체크포인트 우선 확인. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 724032.312000001 ETH, 관측 01:25:39.458 KST, 수집 01:25:39.534438 KST, JSON blob 64bbd832caf1da94a03b1e26835f191617db6e29. 04:50:04 KST 기준 경과 12264.542초(3시간 24분 24.542초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main 전체 schedule 최신 100건(전체 931건, 최저 12/22 17:43:46 UTC), workflow_run 및 dispatch 최신 100건, 전체 실행 최신 100건, OI 파일 저장 커밋 5건 직접 조회. 최근 24시간(12/27 04:50:04~12/28 04:50:04 KST) 독립 OI 4/288회(1.39%, 전체 schedule 20건), 보조 OI 0건; 이전 5건 중 1건 조회창 이탈. 신규 OI 실행/저장 없음. 최근 독립 실행 간격 7시간 6분 58초, 인접 2회 및 5분 연속 갱신 FAIL. 신규 타 워크플로 #52158074289, #52158046150 success는 OI 복구 증거 또는 후속 단계 완료로 인정하지 않음. 개별 workflow runs 목록 URL은 커넥터 제한으로 거부되어 저장소 전체 runs 필터로 검증.
- 기존 독립 schedule [#52137347409](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52137347409), job #161217954662 9/9 단계 success, 원문 PASS/STORED, 로그 파싱 13/13 필드와 main JSON 일치. [저장 커밋 9d0e3fd](https://github.com/changwookseo/eth-cvd-monitor/commit/9d0e3fd89f5e78d5cbc1aed7bdcc06070d4e6597) JSON blob 및 본문 동일. 기존 단발 수집 증거이지 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서 재조회. OKX 독립 원시 HTTP 웹 접근 불가 및 Python urllib DNS 오류 재현. 신규 dispatch/외부 Cron 실행 이력 접근/Secret 쓰기 도구 없음. 예약 누락 원인 미확정. 신규 코드 결함 근거 없어 임의 수정 및 수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 중 ESI2/report 명칭 산출물 없음. 호출 규칙의 단일 거래소·신선도 분기 재확인; 실제 완성 보고서 실측 반영 미검증.
- 신규 OI 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 03:50 KST
- 최신 02:50 원격 체크포인트를 먼저 읽고 OI 게이트만 점검. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 724032.312000001 ETH, 관측 01:25:39.458 KST, 수집 01:25:39.534438 KST, JSON blob 64bbd832caf1da94a03b1e26835f191617db6e29. 03:50:05 KST 기준 경과 8665.542초(2시간 24분 25.542초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 929건, 최저 12/22 11:54:23 UTC), workflow_run/dispatch 각 최근 100건, 전체 최근 100건 및 OI 저장 커밋 5건 직접 조회. 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%, 전체 schedule 20건), 보조 OI workflow_run/dispatch 0건. 최근 독립 실행 간격 7시간 6분 58초, 인접 2회 및 5분 연속 갱신 FAIL. 신규 기술지표 schedule #52155053159(03:49:31 KST) success는 OI 복구 증거 아님. 최근 전체 실행 100건에 Binance Spot CVD/ETH Live OI upstream 실행 없음.
- 기존 독립 schedule [#52137347409](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52137347409) job #161217954662 9/9 단계 success, 원문 PASS/STORED, 파싱 로그와 main JSON 13/13 필드 직접 비교 일치. [저장 커밋 9d0e3fd](https://github.com/changwookseo/eth-cvd-monitor/commit/9d0e3fd89f5e78d5cbc1aed7bdcc06070d4e6597) JSON blob 및 본문 main과 일치. 기존 단발 수집·저장 확인, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서 재조회. 별도 OKX 원시 HTTP 조회 웹 접근 불가 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 실행 이력 접근/Secret 쓰기 도구 없음. 예약 누락 근본 원인 미확정, 신규 코드 결함 근거 없어 임의 수정·수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 단일 거래소·신선도 분기 및 정본 00f6c12f의 과거값 최신값 사용 금지 확인, 실제 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 02:50 KST
- 최신 01:50 원격 체크포인트를 먼저 읽고 OI 게이트만 점검. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 724032.312000001 ETH, 관측 01:25:39.458 KST, 수집 01:25:39.534438 KST, JSON blob 64bbd832caf1da94a03b1e26835f191617db6e29. 02:50:26 KST 기준 경과 5086.542초(1시간 24분 46.542초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 928건, 최저 12/22 11:46:31 UTC), workflow_run/dispatch 각 최근 100건, 전체 최근 100건 및 OI 저장 커밋 5건 직접 조회. 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%, 전체 schedule 22건), 보조 OI workflow_run/dispatch 0건. 최근 독립 실행 간격 7시간 6분 58초, 인접 2회 및 5분 연속 갱신 FAIL.
- 기존 독립 schedule [#52137347409](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52137347409) job #161217954662 9/9 단계 success, 원문 PASS/STORED 확인, 파싱 로그와 main JSON 13/13 필드 직접 비교 일치. [저장 커밋 9d0e3fd](https://github.com/changwookseo/eth-cvd-monitor/commit/9d0e3fd89f5e78d5cbc1aed7bdcc06070d4e6597) JSON blob 및 본문 main과 일치. 기존 단발 수집·저장 확인, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서 재조회. 별도 OKX 원시 HTTP 조회 웹 접근 불가 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. 신규 dispatch/외부 Cron 실행 이력 접근/Secret 쓰기 도구 없음. 예약 누락 근본 원인 미확정, 신규 코드 결함 근거 없어 임의 수정·수동 재실행 보류.
- main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 단일 거래소·신선도 분기 확인, 실제 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 01:50 KST
- 최신 00:50 원격 체크포인트 먼저 읽고 OI 게이트만 재검증. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 유지. **신규 OKX ETH-USDT-SWAP 단일 거래소 OI 724032.312000001 ETH**, 관측 12/28 01:25:39.458 KST, 수집 01:25:39.534438 KST. JSON blob 64bbd832caf1da94a03b1e26835f191617db6e29. 01:50:05 KST 기준 1465.542초(24분 25.542초) 경과: 300초 신선도 FAIL, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. 신규 독립 schedule [#52137347409](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52137347409) 01:25:29 KST success, 이전 독립 실행 12/27 18:18:31 KST 대비 7시간 6분 58초 간격. main schedule 최근 100건(전체 928건, 최저 12/22 11:46:31 UTC), workflow_run/dispatch 각 최근 100건 및 전체 최근 100건, OI 저장 커밋 5건 직접 조회. 최근 24시간 독립 OI 5/288회(1.74%, 전체 schedule 22건), 보조 OI workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL. 최근 전체 실행 내 Binance Spot CVD/ETH Live OI upstream 공백 지속.
- 신규 실행 job #161217954662 9/9 단계 success, 실제 로그 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 9d0e3fd](https://github.com/changwookseo/eth-cvd-monitor/commit/9d0e3fd89f5e78d5cbc1aed7bdcc06070d4e6597) JSON blob 및 본문 main과 일치. 신규 자동 단발 수집·저장 PASS; 연속 수집 아님. API 응답은 러너 파싱 로그로 확인, 독립 원시 HTTP 본문은 웹 접근 불가 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현으로 미검증.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회: 예약 지연/누락 가능하나 근본 원인 미확정. 신규 dispatch/외부 Cron 실행 이력 접근/Secret 쓰기 도구 없음. 새 코드 결함 근거 없으므로 임의 수정·수동 재실행 보류.
- main tree 54개 비절단 및 artifacts 64건 직접 조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 호출 규칙의 단일 거래소·신선도 분기 확인, 실제 보고서 실측 반영 미검증.
- **신규 독립 자동 단발 실행 및 저장 확인. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-28 00:50 KST
- 최신 12/27 23:50 원격 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 50940a0db483bd1c6546aeff1474b7192dc98a11 직접 조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 725251.7990000009 ETH, 관측 12/27 18:18:44.562 KST, 수집 18:18:44.612905 KST. 12/28 00:50:06 KST 기준 경과 23481.438초(6시간 31분 21.438초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 927건, 최저 12/22 10:47:42 UTC), workflow_run/dispatch 각 최근 100건, 전체 최근 실행 100건 및 OI 저장 커밋 5건 직접 조회. 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 4/288회(1.39%, 전체 schedule 21건; 이전 5건 중 오래된 1건 조회 창 이탈), 보조 OI workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL. 신규 Schedule Test #52132050856(12/28 00:42:51 KST) success는 OI 증거 아님. 전체 최근 100건에 upstream Binance Spot CVD/ETH Live OI 실행 없음; 기존 보조 트리거의 upstream 실행 공백 관찰, 외부 Cron 중단 근본 원인 미확정.
- 기존 [#52087038888](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52087038888) job #161056774267 9/9 단계 성공, 원문 PASS/STORED 및 파싱 로그↔저장 커밋 [4d70030](https://github.com/changwookseo/eth-cvd-monitor/commit/4d700309790e9c496e4e65f97184c49af778ab5d) JSON 13/13 필드 프로그램 직접 대조 일치, blob main과 일치. 기존 단발 수집/저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회: 고부하 예약 지연/누락 가능하나 저장소 원인 확정 아님. 신규 dispatch, 외부 Cron 실행 이력 접근 및 Secret 쓰기 도구 없음. 신규 코드 결함 확인되지 않아 임의 변경 및 수동 재실행 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기 확인, 실제 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 23:50 KST
- 최신 22:50 원격 체크포인트 먼저 읽고 OI 게이트만 재검증. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 50940a0db483bd1c6546aeff1474b7192dc98a11 직접 조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 725251.7990000009 ETH, 관측 18:18:44.562 KST, 수집 18:18:44.612905 KST. 23:50:04 KST 기준 경과 19879.438초(5시간 31분 19.438초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 926건, 최저 12/22 10:43:07 UTC), workflow_run/dispatch 각각 최근 100건 및 OI 저장 커밋 5건 재조회. 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%, 전체 schedule 21건), 보조 OI workflow_run/dispatch 0건(조회 범위). 인접 독립 2회 및 5분 연속 갱신 FAIL. 타 워크플로 선물 CVD 후보 #52125342503(23:48:57 KST) 및 펀딩 #52125441689(23:49:47 KST) success는 OI 증거 또는 후속 복구 완료로 인정하지 않음.
- 기존 [#52087038888](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52087038888) job #161056774267 9/9 단계 성공, 원문 PASS/STORED 및 파싱 로그↔main JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 4d70030](https://github.com/changwookseo/eth-cvd-monitor/commit/4d700309790e9c496e4e65f97184c49af778ab5d) JSON blob 및 본문 main과 일치. 기존 단발 수집/저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 예약 누락 근본 원인 미확정. 신규 dispatch·외부 Cron 실행 이력 접근·Secret 쓰기 도구 없음. 신규 코드 결함 확인되지 않아 임의 수정 및 수동 재실행 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기 확인, 실제 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 22:50 KST
- 직전 21:50 원격 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 50940a0db483bd1c6546aeff1474b7192dc98a11 직접 조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 725251.7990000009 ETH, 관측 18:18:44.562 KST, 수집 18:18:44.612905 KST. 22:50:04 KST 기준 경과 16279.438초(4시간 31분 19.438초), 300초 신선도 FAIL; 현재값 사용 금지. Binance 또는 전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 924건, 최저 12/22 04:19:29 UTC), workflow_run/dispatch 각각 최근 100건 및 OI 저장 커밋 5건 재조회. 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%, 전체 schedule 20건), 보조 OI workflow_run/dispatch 0건(조회 범위). 인접 독립 2회 및 5분 연속 갱신 FAIL.
- 기존 [#52087038888](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52087038888) job #161056774267 9/9 단계 성공, 원문 PASS/STORED 및 파싱 로그↔main JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 4d70030](https://github.com/changwookseo/eth-cvd-monitor/commit/4d700309790e9c496e4e65f97184c49af778ab5d) JSON blob 및 본문 main과 일치. 단발 수집/저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 예약 누락 근본 원인 미확정. 신규 dispatch·외부 Cron 실행 이력 접근·Secret 쓰기 도구 없음. 신규 코드 결함 확인되지 않아 임의 수정 및 수동 재실행 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기 확인, 실제 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 21:50 KST
- 최신 20:50 원격 체크포인트 먼저 읽고 OI 선행 게이트만 재검증. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 50940a0db483bd1c6546aeff1474b7192dc98a11 직접 조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 725251.7990000009 ETH, 관측 18:18:44.562 KST, 수집 18:18:44.612905 KST. 21:50:05 KST 기준 경과 12680.438초(3시간 31분 20.438초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 924건, 최저 12/22 04:19:29 UTC), workflow_run/dispatch 각 최근 100건, OI 저장 커밋 5건 재조회. 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%, 전체 schedule 22건), 보조 OI workflow_run/dispatch 0건(조회 범위). 인접 독립 2회 및 5분 연속 갱신 FAIL.
- 기존 [#52087038888](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52087038888) job #161056774267 9/9 단계 성공, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 직접 프로그램 대조 일치. [저장 커밋 4d70030](https://github.com/changwookseo/eth-cvd-monitor/commit/4d700309790e9c496e4e65f97184c49af778ab5d) JSON blob 및 본문 main과 일치. 기존 단발 수집/저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 예약 누락 근본 원인 미확정. 신규 dispatch·외부 Cron 실행 이력 접근·Secret 쓰기 도구 없음. 신규 코드 결함 확인되지 않아 임의 변경 및 수동 재실행 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기 확인, 실제 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 20:50 KST
- 19:50 원격 체크포인트 먼저 읽고 OI 선행 게이트만 재검증. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 50940a0db483bd1c6546aeff1474b7192dc98a11 직접 조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 725251.7990000009 ETH, 관측 18:18:44.562 KST, 수집 18:18:44.612905 KST. 20:50:05 KST 기준 경과 9080.438초(2시간 31분 20.438초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 924건, 최저 12/22 04:19:29 UTC), workflow_run/dispatch 각 최근 100건, OI 저장 커밋 5건 재조회. 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%, 전체 schedule 22건), 보조 OI workflow_run/dispatch 0건(조회 범위). 인접 독립 2회 및 5분 연속 갱신 FAIL. 개별 workflow runs 컬렉션 추가 조회는 커넥터 허용 URL 제한으로 거부됨; 저장소 전체 실행 목록으로 확인.
- 기존 [#52087038888](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52087038888) job #161056774267 9/9 단계 성공, 로그 PASS/STORED 및 파싱 JSON 13/13 필드 직접 프로그램 대조 일치. [저장 커밋 4d70030](https://github.com/changwookseo/eth-cvd-monitor/commit/4d700309790e9c496e4e65f97184c49af778ab5d) JSON blob main과 일치. 기존 단발 수집/저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 예약 누락 근본 원인 미확정. 신규 dispatch·외부 Cron 실행 이력 접근·Secret 쓰기 도구 없음. 신규 코드 결함 확인되지 않아 임의 변경 및 수동 재실행 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기 확인, 실제 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 19:50 KST
- 18:50 원격 체크포인트 먼저 읽고 OI 선행 게이트만 검증. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 50940a0db483bd1c6546aeff1474b7192dc98a11 직접 조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 725251.7990000009 ETH, 관측 18:18:44.562 KST, 수집 18:18:44.612905 KST. 19:50:04 KST 기준 경과 5479.438초(1시간 31분 19.438초), 300초 신선도 FAIL; 현재값 사용 금지. Binance 또는 전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 924건, 최저 12/22 04:19:29 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 5건 조회. 신규 독립 OI 실행/저장 없음. 최신 독립 [#52087038888](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52087038888) 18:18:31 KST success. 최근 24시간 독립 OI 5/288회(1.74%, 전체 schedule 22건), 보조 OI workflow_run/dispatch 0건(조회 범위). 인접 독립 2회 및 5분 연속 갱신 FAIL.
- 기존 job #161056774267 9/9 단계 성공, 원문 PASS/STORED 및 파싱 로그↔main JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 4d70030](https://github.com/changwookseo/eth-cvd-monitor/commit/4d700309790e9c496e4e65f97184c49af778ab5d)의 JSON blob 및 본문 main과 일치. 기존 단발 수집/저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 예약 누락 근본 원인 미확정. 신규 dispatch·외부 Cron 실행 이력 접근·Secret 쓰기 도구 없음. 확인된 신규 코드 결함 없어 임의 수정 및 수동 재실행 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기 확인, 실제 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 18:50 KST
- 최신 17:50 원격 체크포인트 먼저 읽고 OI 선행 게이트만 검증. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 유지 확인. 신규 main JSON blob 50940a0db483bd1c6546aeff1474b7192dc98a11: OKX ETH-USDT-SWAP 단일 거래소 OI 725251.7990000009 ETH, 관측 18:18:44.562 KST, 수집 18:18:44.612905 KST. 직전 692442.3950000015 ETH 대비 +4.74%, 관측 간격 24798.381초(6시간 53분 18.381초). 18:50:05 KST 기준 경과 1880.438초(31분 20.438초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 924건, 최저 12/22 04:19:29 UTC), workflow_run/dispatch 각 최근 100건 및 OI JSON 저장 커밋 5건 조회. 신규 독립 [OI schedule #52087038888](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52087038888) 18:18:31 KST success. job #161056774267 9/9 단계 성공, 원문 PASS/STORED, 파싱 로그와 main JSON 13/13 필드 직접 프로그램 대조 일치. [저장 커밋 4d70030](https://github.com/changwookseo/eth-cvd-monitor/commit/4d700309790e9c496e4e65f97184c49af778ab5d)의 JSON blob 및 본문 main과 일치. 신규 단발 API 수집·검증·자동 저장 PASS. 최근 24시간 독립 OI 5/288회(1.74%, 전체 schedule 22건), 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 공식 장애 보고 없음. 공식 schedule 문서 재조회(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). 예약 누락 근본 원인 미확정. 신규 dispatch, 외부 Cron 실행 이력 접근 및 Secret 쓰기 도구 없음. 신규 코드 결함 확인되지 않아 임의 코드 변경 및 수동 재실행 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기 확인, 실제 보고서 반영 미검증.
- 신규 OI 단발 자동 수집/저장 진척. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 17:50 KST
- 최신 16:50 원격 체크포인트 먼저 읽고 OI 게이트만 재검증. main `eth_oi_okx_live.py`(6661e379), `.github/workflows/eth-oi-okx.yml`(ecf803ff), `eth_oi_okx_latest.json`(e9817c223dac75c7cc1770c5ed3090308d9bef66), 보고서 호출 규칙(ef73b0cf) 직접 조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692442.3950000015 ETH, 관측 11:25:26.181 KST, 수집 11:25:26.271531 KST. 17:50:05 KST 기준 경과 23078.819초(6시간 24분 38.819초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 923건, 최저 12/22 04:13:41 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #52044103361](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52044103361) 11:25:00 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 4/288회(1.39%, 직전 5회 중 오래된 1회가 조회 창에서 제외), 전체 schedule 21건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL. 신규 Schedule Test #52083045479(17:42 KST) success는 OI 실행 아님.
- 기존 job #160919500492 9/9 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 f2cf2f6](https://github.com/changwookseo/eth-cvd-monitor/commit/f2cf2f65304d5f4f99d5d14e63974a5d0961f701)의 JSON blob 및 본문 main과 동일. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 재조회. 예약 누락 근본 원인 미확정. 신규 dispatch, 외부 Cron 실행 이력 접근 및 Secret 쓰기 지원 도구 없음. 확인된 신규 코드 결함 없어 임의 변경 및 수동 재실행 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 조회, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 호출 규칙의 출처/신선도 분기는 확인했으나 실제 보고서 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 16:50 KST
- 최신 15:50 원격 체크포인트 먼저 읽고 OI 게이트만 재검증. main `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 읽음. JSON blob e9817c223dac75c7cc1770c5ed3090308d9bef66 유지. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692442.3950000015 ETH, 관측 11:25:26.181 KST, 수집 11:25:26.271531 KST. 16:50:05 KST 기준 경과 19478.819초(5시간 24분 38.819초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 922건, 최저 12/22 03:38:38 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #52044103361](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52044103361) 11:25:00 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%), 전체 schedule 21건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL. 신규 타 워크플로 schedule #52076589994(선물 CVD 후보 16:42) 및 #52076748277(펀딩 16:43) success는 OI 증거 또는 후속 복구 완료로 인정하지 않음.
- 기존 job #160919500492 9/9 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 f2cf2f6](https://github.com/changwookseo/eth-cvd-monitor/commit/f2cf2f65304d5f4f99d5d14e63974a5d0961f701)의 JSON blob 및 본문 main과 동일. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/27 UTC 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 참조. 예약 누락 근본 원인 미확정. 워크플로별 runs URL 400 제한으로 main event별 목록으로 대체. 신규 dispatch, 외부 Cron 실행 이력 접근 및 Secret 쓰기 도구 없음. 신규 코드 결함 확인되지 않아 임의 수정 및 수동 재실행 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 호출 규칙 ef73b0cf의 출처/신선도 분기 확인, 실제 보고서 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 15:50 KST
- 최신 14:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob e9817c223dac75c7cc1770c5ed3090308d9bef66 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692442.3950000015 ETH, 관측 11:25:26.181 KST, 수집 11:25:26.271531 KST. 15:50:09 KST 기준 경과 15882.819초(4시간 24분 42.819초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 920건, 최저 12/21 23:40:21 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #52044103361](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52044103361) 11:25:00 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%), 전체 schedule 20건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL. 전체 최신 schedule은 14:31 KST 기술지표 #52063155868로 이전 점검과 동일.
- 기존 job #160919500492 9/9 단계 success, 원문 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 f2cf2f6](https://github.com/changwookseo/eth-cvd-monitor/commit/f2cf2f65304d5f4f99d5d14e63974a5d0961f701) JSON blob main과 동일. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26~27 UTC 현재까지 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) 확인. 예약 누락 근본 원인 미확정. 신규 dispatch, 외부 Cron 실행 이력 접근 및 Secret 쓰기 도구 없음. 신규 코드 결함 확인되지 않아 임의 수정 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 재조회, 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기는 확인했으나 실제 보고서 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 14:50 KST
- 최신 13:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob e9817c223dac75c7cc1770c5ed3090308d9bef66 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692442.3950000015 ETH, 관측 11:25:26.181 KST, 수집 11:25:26.271531 KST. 14:50:04 KST 기준 경과 12277.819초(3시간 24분 37.819초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 920건, 최저 12/21 23:40:21 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 5건 조회. 최신 독립 [OI schedule #52044103361](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52044103361) 11:25:00 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%), 전체 schedule 22건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL. 새 schedule 1건은 기술지표 #52063155868이며 OI 아님.
- 기존 job #160919500492 전 단계 success, 실제 PASS/STORED 출력 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 f2cf2f6](https://github.com/changwookseo/eth-cvd-monitor/commit/f2cf2f65304d5f4f99d5d14e63974a5d0961f701)의 JSON blob이 main과 일치. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- 보조 트리거 원천 ETH Live OI와 Binance Spot CVD의 main 워크플로는 workflow_dispatch 방식이며 최근 main 전체 dispatch 목록 최상단은 11/25 UTC. 현재 외부 Cron 발송/실행 이력 직접 접근 및 신규 dispatch/Secret 쓰기 도구 없음; 워크플로별 runs URL은 커넥터에서 400 제한. 외부 Cron 중단 원인은 미확정. GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26~27 UTC 현재까지 장애 보고 없음. 공식 schedule 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)상 지연/누락 가능하나 이번 누락의 근본 원인은 미확정. 확인된 신규 코드 결함 없어 임의 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 비절단 54개 및 artifacts 64건 조회, 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙은 확인했으나 실제 보고서 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 13:50 KST
- 최신 12:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob e9817c223dac75c7cc1770c5ed3090308d9bef66 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692442.3950000015 ETH, 관측 11:25:26.181 KST, 수집 11:25:26.271531 KST. 13:50:06 KST 기준 경과 8679.819초(2시간 24분 39.819초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 919건, 최저 12/21 23:36:17 UTC), workflow_run/dispatch 각 최근 100건 및 OI JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #52044103361](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52044103361) 11:25:00 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%), 전체 schedule 22건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL.
- 기존 job #160919500492 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 재대조 일치. [저장 커밋 f2cf2f6](https://github.com/changwookseo/eth-cvd-monitor/commit/f2cf2f65304d5f4f99d5d14e63974a5d0961f701)의 JSON blob/본문 main과 일치. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26~27 UTC 현재까지 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows)상 예약 지연/누락 가능하나 근본 원인 미확정. 워크플로 active이고 간헐적인 schedule 성공 기록 존재. 신규 dispatch/외부 Cron 이력/Secret 쓰기 지원 도구 없음. 확인된 신규 코드 결함 없어 임의 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 직접 조회, 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기는 확인했으나 실제 보고서 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.
 

## 자동 복구 점검 — 2026-12-27 12:50 KST
- 최신 11:50 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob e9817c223dac75c7cc1770c5ed3090308d9bef66 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692442.3950000015 ETH, 관측 11:25:26.181 KST, 수집 11:25:26.271531 KST. 12:50:06 KST 기준 경과 5079.819초(1시간 24분 39.819초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 919건, 최저 12/21 23:36:17 UTC), workflow_run/dispatch 각 최근 100건 및 OI JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #52044103361](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52044103361) 11:25:00 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%), 전체 schedule 22건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL.
- 기존 job #160919500492 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 재대조 일치. [저장 커밋 f2cf2f6](https://github.com/changwookseo/eth-cvd-monitor/commit/f2cf2f65304d5f4f99d5d14e63974a5d0961f701)의 JSON blob/본문 main과 일치. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26~27 UTC 현재까지 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows)상 예약 지연/누락 가능하나 근본 원인 미확정. 신규 dispatch/외부 Cron 이력/Secret 쓰기 지원 도구 없음. 수집기/워크플로의 신규 코드 결함 확인되지 않아 임의 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 조회, 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기는 확인했으나 실제 보고서 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 11:50 KST
- 최신 10:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 변경 없음. 신규 JSON blob e9817c223dac75c7cc1770c5ed3090308d9bef66: OKX ETH-USDT-SWAP 단일 거래소 OI 692442.3950000015 ETH, 관측 11:25:26.181 KST, 수집 11:25:26.271531 KST. 직전 680150.4680000009 ETH 대비 +1.807236%, 관측 간격 12567.124초. 11:50:05 KST 기준 경과 1478.819초, 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 919건, 최저 12/21 23:36:17 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 5건 직접 조회. 신규 독립 [OI schedule #52044103361](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52044103361) 11:25:00 KST success. 최근 24시간 독립 OI 5/288회(1.74%), 전체 schedule 22건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL.
- 신규 job #160919500492 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 f2cf2f6](https://github.com/changwookseo/eth-cvd-monitor/commit/f2cf2f65304d5f4f99d5d14e63974a5d0961f701)의 JSON blob/본문 main과 일치. 신규 단발 예약 API 수집·저장 PASS, 연속 복구 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26~27 UTC 현재까지 장애 보고 없음. 공식 schedule 문서상 부하 시 지연/누락 가능하나 근본 원인 미확정. 신규 dispatch/외부 Cron 이력/Secret 쓰기 지원 도구 없음. 확인된 신규 코드 결함 없어 임의 변경 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 출처/신선도 분기는 확인했으나 실제 보고서 반영 미검증.
- 신규 OI 단발 자동 예약 수집 및 저장 PASS. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 10:50 KST
- 최신 09:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 1c1519d648312fe02db9031bd7f70afcfe748bcc 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 680150.4680000009 ETH, 관측 07:55:59.057 KST, 수집 07:55:59.145183 KST. 10:50:04 KST 기준 경과 10444.943초(2시간 54분 4.943초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 917건, 최저 12/21 22:44:10 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #52021260730](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52021260730) 07:55:46 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%), 전체 schedule 21건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL. 10:30~10:33 KST 기존 선물 CVD 후보/펀딩비 schedule success(#52038277043, #52038593192)는 후속 복구 완료로 인정하지 않음.
- 기존 job #160845932994 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 재대조 일치. [저장 커밋 34f365c](https://github.com/changwookseo/eth-cvd-monitor/commit/34f365ccfb6b0f3d47471dfece2fba14d70c44a4)의 JSON blob/본문 main과 일치. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26~27 UTC 현재까지 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows)상 부하 시 예약 지연/누락 가능하나 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 지원 도구 없음. 수집기/워크플로에서 예약 누락을 설명하는 신규 코드 결함을 확인하지 못하여 임의 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 호출 규칙의 출처/신선도 분기는 확인했으나 실제 보고서 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 09:50 KST
- 최신 08:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 1c1519d648312fe02db9031bd7f70afcfe748bcc 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 680150.4680000009 ETH, 관측 07:55:59.057 KST, 수집 07:55:59.145183 KST. 09:50:05 KST 기준 6845.943초(1시간 54분 5.943초) 경과, 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 915건, 최저 12/21 17:15:11 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #52021260730](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52021260730) 07:55:46 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%), 전체 schedule 20건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL. 최신 OI 보조 workflow_run 11/26 08:14:48 KST, 전체 workflow_dispatch 11/26 08:12:20 KST 이후 신규 없음.
- 기존 job #160845932994 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 재대조 일치. [저장 커밋 34f365c](https://github.com/changwookseo/eth-cvd-monitor/commit/34f365ccfb6b0f3d47471dfece2fba14d70c44a4)의 JSON blob/본문 main과 일치. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26~27 UTC 현재까지 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows)상 예약 지연/누락 가능하나 실제 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 지원 도구 없음. 확인된 신규 코드 결함 없어 임의 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 호출 규칙의 출처/신선도 분기는 확인했으나 실제 보고서 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 08:50 KST
- 최신 07:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 변경 없음. 신규 JSON blob 1c1519d648312fe02db9031bd7f70afcfe748bcc: OKX ETH-USDT-SWAP 단일 거래소 OI 680150.4680000009 ETH, 관측 07:55:59.057 KST, 수집 07:55:59.145183 KST. 이전 682624.7500000013 ETH 대비 -0.362466%, 관측 간격 12849.600초(3시간 34분 9.600초). 08:50:04 KST 기준 경과 3244.943초(54분 4.943초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 915건, 최저 12/21 17:15:11 UTC), workflow_run/dispatch 각 최근 100건, OI JSON 저장 커밋 5건 직접 조회. 신규 독립 [OI schedule #52021260730](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52021260730) 07:55:46 KST success. 최근 24시간 독립 OI 5/288회(1.74%), 전체 schedule 22건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL.
- 신규 job #160845932994 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 34f365c](https://github.com/changwookseo/eth-cvd-monitor/commit/34f365ccfb6b0f3d47471dfece2fba14d70c44a4)의 JSON blob/본문 main과 일치. 관측-수집 차 약 0.088초. 신규 단발 예약 API 수집·저장 PASS, 연속 복구 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26 UTC 장애 보고 없음. 예약 실행 누락 근본 원인 미확정. 신규 dispatch/외부 Cron 이력/Secret 쓰기 지원 도구 없음. 수집기 및 워크플로 검토 결과 확인된 신규 결함 없음; 임의 변경 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 조회, 최신 완성 ESI2 보고서 산출물 미확인. 호출 규칙의 OKX 출처/신선도 분기는 확인했으나 실제 보고서 반영 미검증.
- 신규 OI 단발 자동 예약 수집 및 저장 PASS. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 07:50 KST
- 최신 06:50 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 5a58ad1409fd49327d4ddf7ed6b6eda1d3ffe6b4 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 682624.7500000013 ETH, 관측 04:21:49.457 KST, 수집 04:21:49.530454 KST. 07:50:05 KST 기준 12495.543초(3시간 28분 15.543초) 경과, 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 914건, 최저 12/21 17:10:05 UTC), workflow_run/dispatch 각 최근 100건 및 OI JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #51996334610](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51996334610) 04:21:39 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 4/288회(1.39%), 전체 schedule 21건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL. 07:44:32 KST Schedule Test #52020008475 success, 07:11~07:12 KST 기존 선물 CVD 후보/펀딩비 schedule success(#52016284461, #52016375325)는 OI 또는 후속 복구 완료로 인정하지 않음.
- 기존 job #160765937405 모든 단계 success, PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 9727304](https://github.com/changwookseo/eth-cvd-monitor/commit/972730478ad85354f2751b5609cfae5da53bfb52) JSON blob/본문 main과 동일. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26 UTC 장애 보고 없음. 공식 예약 문서상 부하로 지연/누락 가능하나 실제 근본 원인 미확정. 현재 도구에 신규 dispatch/외부 Cron 이력/Secret 쓰기 기능 없음. 확인된 코드 결함 없어 임의 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 이번 회차 재현. main tree 54개 비절단 및 artifacts 64건 조회, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 06:50 KST
- 최신 05:50 원격 체크포인트 확인. 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 5a58ad1409fd49327d4ddf7ed6b6eda1d3ffe6b4 일치. OKX ETH-USDT-SWAP 단일 거래소 OI 682624.7500000013 ETH, 관측 04:21:49.457 KST, 수집 04:21:49.530454 KST. 06:50:05 KST 기준 8895.543초 경과, 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 911건, 최저 12/21 07:40:58 UTC), workflow_run/dispatch 각 최근 100건, JSON 저장 커밋 5건 조회. 최신 독립 [OI schedule #51996334610](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51996334610) 04:21:39 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 4/288회(1.39%), 전체 schedule 18건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL.
- 기존 job #160765937405 모든 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 일치. [저장 커밋 9727304](https://github.com/changwookseo/eth-cvd-monitor/commit/972730478ad85354f2751b5609cfae5da53bfb52) JSON blob 및 본문 main과 일치. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26 UTC 장애 보고 없음. 예약 누락 원인 미확정. 신규 dispatch/외부 Cron 이력/Secret 쓰기 지원 도구 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류 재현. main tree 54개 비절단 및 artifacts 64건 조회, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 05:50 KST
- 최신 04:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 5a58ad1409fd49327d4ddf7ed6b6eda1d3ffe6b4 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 682624.7500000013 ETH, 관측 12/27 04:21:49.457 KST, 수집 04:21:49.530454 KST. 05:50:05 KST 기준 경과 5295.543초(1시간 28분 15.543초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 911건, 최저 12/21 07:40:58 UTC), workflow_run 30건, dispatch 100건 및 JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #51996334610](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51996334610) 04:21:39 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI 5/288회(1.74%), 전체 schedule 20건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL.
- 기존 job #160765937405 전 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 9727304](https://github.com/changwookseo/eth-cvd-monitor/commit/972730478ad85354f2751b5609cfae5da53bfb52) JSON blob 및 본문 main과 동일. 기존 단발 수집 및 저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26 UTC 장애 보고 없음. 공식 예약 문서상 부하 시 지연/누락 가능하나 근본 원인 미확정. 신규 dispatch/외부 Cron 이력/Secret 쓰기 지원 도구 없음. 근거 없는 코드 및 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 이번 회차 재현. main tree 54개 비절단 및 artifacts 64건 조회, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 04:50 KST
- 최신 03:50 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 변경 없음. 신규 JSON blob 5a58ad1409fd49327d4ddf7ed6b6eda1d3ffe6b4: OKX ETH-USDT-SWAP 단일 거래소 OI 682624.7500000013 ETH, 관측 12/27 04:21:49.457 KST, 수집 04:21:49.530454 KST. 이전 687830.312 ETH 대비 -0.756809%, 관측 간격 15956.945초(4시간 25분 56.945초). 04:50:05 KST 기준 경과 1695.543초(28분 15.543초), 300초 신선도 FAIL, 현재값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 911건, 최저 12/21 07:40:58 UTC), workflow_run 30건, dispatch 100건, JSON 저장 커밋 5건 직접 조회. 신규 독립 [OI schedule #51996334610](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51996334610) 04:21:39 KST success. 최근 24시간 독립 OI 실행 5/288회(1.74%), 전체 schedule 22건, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL. 04:02:47 KST Schedule Test #51994044336 success는 OI 실행 아님.
- 신규 job #160765937405 모든 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 9727304](https://github.com/changwookseo/eth-cvd-monitor/commit/972730478ad85354f2751b5609cfae5da53bfb52) JSON blob 및 본문 main과 동일. 수집 당시 관측-수집 차 0.073454초. 신규 단발 예약 API 수집·저장 PASS, 연속 복구 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26 UTC 장애 보고 없음. 공식 문서의 actor 관련 예약 중단 가능성은 확인했으나 동일 워크플로의 간헐적 성공 때문에 해당 원인으로 확정할 수 없음. 예약 누락 근본 원인 미확정; 신규 dispatch/외부 Cron 이력/Secret 쓰기 지원 도구 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 조회, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 단발 예약 수집 및 저장 PASS. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 03:50 KST
- 02:50 최신 원격 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 01b7bd977f0309d3c6e79a749fcfa43d67edaacc 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 OI 687830.312 ETH, 관측 12/26 23:55:52.512 KST, 수집 23:55:52.563126 KST. 12/27 03:50:05 KST 기준 경과 14052.488초(3시간 54분 12.488초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 909건, 최저 12/21 06:26:37 UTC), workflow_run 30건, dispatch 100건, JSON 저장 커밋 5건 직접 조회. 최근 24시간 OI 4/288회(1.39%), 전체 schedule 21건, Schedule Test 3회, 보조 OI workflow_run/dispatch 0건(조회 범위). 최신 독립 [OI schedule #51964352414](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51964352414) 12/26 23:55:40 KST success 이후 신규 OI 실행/저장 없음. 독립 인접 2회 및 5분 연속 갱신 FAIL. 12/27 03:22~03:23 KST 기존 선물 CVD 후보 및 펀딩비 schedule success(#51989191866, #51989270075)는 OI 복구 또는 후속 복구 완료로 인정하지 않음.
- 기존 job #160664561403 전 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 프로그램 재대조 일치. [저장 커밋 0811208](https://github.com/changwookseo/eth-cvd-monitor/commit/0811208a2bdddfd7973e407663133b745226180b)의 JSON blob 및 본문 main과 동일. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26 UTC 장애 보고 없음. 공식 문서상 스케줄 지연/누락 가능하나 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 지원 도구 없음. 근거 없는 코드·설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 이번 회차 재현. main tree 54개 비절단 및 artifacts 64건 조회, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 02:50 KST
- 최신 01:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 01b7bd977f0309d3c6e79a749fcfa43d67edaacc 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 687830.312 ETH, 관측 12/26 23:55:52.512 KST, 수집 23:55:52.563126 KST. 12/27 02:50:05 KST 기준 10452.488초(2시간 54분 12.488초) 경과, 300초 신선도 FAIL; 현재값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 906건, 최저 12/21 01:22:39 UTC), workflow_run 30건, dispatch 100건, JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #51964352414](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51964352414) 12/26 23:55:40 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), 전체 schedule 18건, Schedule Test 3회, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL. 보조 Binance Spot CVD #396511588, ETH Live OI #398911458 및 Schedule Test #395981496도 active 상태 직접 확인.
- 기존 job #160664561403 전 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 프로그램 재대조 일치. [저장 커밋 0811208](https://github.com/changwookseo/eth-cvd-monitor/commit/0811208a2bdddfd7973e407663133b745226180b)의 JSON blob main과 동일. 기존 단발 수집·저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26 UTC 장애 보고 없음. 예약 누락 원인 미확정. 신규 dispatch/외부 Cron 이력/Secret 쓰기 지원 도구 없음. 근거 없는 코드·설정 변경 보류.
- OKX 원시 API 웹 접근 불가, Python urllib DNS 오류(Temporary failure in name resolution) 이번 회차 재현. main tree 54개 비절단 및 artifacts 64건 전체 명칭 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 01:50 KST
- 최신 00:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 01b7bd977f0309d3c6e79a749fcfa43d67edaacc 직접 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 687830.312 ETH, 관측 12/26 23:55:52.512 KST, 수집 23:55:52.563126 KST. 점검 기준 12/27 01:50:08 KST 경과 6855.488초(1시간 54분 15.488초), 300초 신선도 FAIL; 현재값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 906건, 최저 12/21 01:22:39 UTC), workflow_run 30건, dispatch 100건, JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #51964352414](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51964352414) 12/26 23:55:40 KST success 이후 신규 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), 전체 schedule 18건, Schedule Test 4회, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL. 보조 트리거 Binance Spot CVD #396511588 및 ETH Live OI #398911458와 Schedule Test #395981496도 active 상태 직접 확인; active는 실제 연속 실행의 증거 아님.
- 기존 job #160664561403 전 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 프로그램 재대조 일치. [저장 커밋 0811208](https://github.com/changwookseo/eth-cvd-monitor/commit/0811208a2bdddfd7973e407663133b745226180b)의 JSON blob 및 본문 main과 동일. 기존 단발 API 수집 및 저장 PASS, 신규 수집 아님.
- GitHub 공식 Status(https://www.githubstatus.com/) Actions 정상, 12/26 UTC 장애 보고 없음. 예약 누락 원인 미확정. 신규 dispatch/외부 Cron 이력/Secret 쓰기 지원 도구 없음. 독립 예약 및 보조 트리거 active 상태에도 실행 공백 확인; 근거 없는 코드·설정 변경 보류.
- 별도 OKX 원시 API 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 이번 회차 재현. main tree 54개 비절단 및 artifacts 64건 직접 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-27 00:50 KST
- 최신 12/26 23:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 기존 blob 일치. 신규 JSON blob 01b7bd977f0309d3c6e79a749fcfa43d67edaacc: OKX ETH-USDT-SWAP 단일 거래소 OI 687830.312 ETH, 관측 12/26 23:55:52.512 KST, 수집 23:55:52.563126 KST. 직전 685805.574 ETH 대비 +0.29524%, 관측 간격 24368.492초(6시간 46분 8.492초). 12/27 00:50:05 KST 기준 3252.488초(54분 12.488초) 경과로 300초 신선도 FAIL; 현재값으로 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 906건, 최저 12/21 01:22:39 UTC), workflow_run 30건, dispatch 100건, JSON 저장 커밋 5건 직접 조회. 신규 독립 [OI schedule #51964352414](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51964352414) 12/26 23:55:40 KST success. 최근 24시간 OI 5/288회(1.74%), 전체 schedule 20건, Schedule Test 4회, 보조 OI workflow_run/dispatch 0건(조회 범위). 독립 인접 2회 및 5분 연속 갱신 FAIL.
- 신규 job #160664561403 모든 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 0811208](https://github.com/changwookseo/eth-cvd-monitor/commit/0811208a2bdddfd7973e407663133b745226180b)의 JSON blob 및 본문 main과 동일. 관측-수집 차 0.051126초. 신규 단발 API 수집 및 저장 PASS이며 연속 복구는 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/26 UTC 장애 보고 없음. 예약 누락 근본 원인 미확정. 현재 도구에 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 기능 없음. 별도 Schedule Test 저빈도 및 동일 actor의 간헐적 성공 고려, 근거 없는 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 이번 회차 재현. main tree 54개 비절단 및 artifacts 64건 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 단발 자동 예약 수집 및 저장 PASS. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 23:50 KST
- 최신 22:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob aa977bd547db9b195589ed6d89f65cc88aad1e6c 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685805.574 ETH, 관측 17:09:44.020 KST, 수집 17:09:44.084319 KST. 점검 기준 23:50:30 KST 24045.980초(6시간 40분 45.980초) 경과, 300초 신선도 FAIL; 현재값으로 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 905건, 최저 12/21 01:19:53 UTC), workflow_run 30건, dispatch 100건, OI JSON 저장 커밋 5건 조회. 최신 독립 [OI schedule #51919836370](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51919836370) 17:09:33 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), 전체 schedule 21건, Schedule Test 5회, 보조 OI workflow_run/dispatch 0건(조회 범위). 신규 [Schedule Test #51961212829](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51961212829) 23:28:14 KST success는 OI 실행 아님. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160524239085 전 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 26d60bd](https://github.com/changwookseo/eth-cvd-monitor/commit/26d60bd1903fa3594c58d2ed1959cd17d449546a)의 JSON blob 및 본문 main과 동일. 이전 단발 성공 증거이며 이번 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/26 장애 보고 없음. 예약 누락 근본 원인 미확정. 현재 도구에 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 기능 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 22:50 KST
- 최신 21:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob aa977bd547db9b195589ed6d89f65cc88aad1e6c 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685805.574 ETH, 관측 17:09:44.020 KST, 수집 17:09:44.084319 KST. 점검 기준 22:50:05 KST 20420.980초(5시간 40분 20.980초) 경과, 300초 신선도 FAIL; 현재값으로 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. 전체 schedule 최근 100건(전체 904건, 최저 12/21 00:44:04 UTC), workflow_run 30건, dispatch 100건 및 JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #51919836370](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51919836370) 17:09:33 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), 전체 schedule 20건, Schedule Test 4회, 보조 OI workflow_run/dispatch 0건(조회 범위). 이번 신규 dispatch 기록은 research/eth-esi-3-macro 및 research/eth-esi-3-macro-shock의 별개 연구 실행이며 OI 수집으로 계산하지 않음. 독립 인접 2회 및 5분 연속 갱신 FAIL. 22:38 KST 기존 펀딩비 및 선물 CVD 후보 schedule success(#51955547215, #51955538430)는 후속 복구 완료로 인정하지 않음.
- job #160524239085 모든 단계 success, 원문 PASS/STORED와 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 26d60bd](https://github.com/changwookseo/eth-cvd-monitor/commit/26d60bd1903fa3594c58d2ed1959cd17d449546a)의 JSON blob 및 본문 main과 동일. 기존 단발 성공이며 이번 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/26 장애 보고 없음. 공식 문서상 예약 지연/누락 가능하나 원인 미확정. 워크플로별 runs API 경로 커넥터 허용 제한으로 전체 runs 조회로 대체. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 별개 연구 워크플로 변경이나 근거 없는 OI 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 직접 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 21:50 KST
- 최신 20:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob aa977bd547db9b195589ed6d89f65cc88aad1e6c 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685805.574 ETH, 관측 17:09:44.020 KST, 수집 17:09:44.084319 KST. 21:50:05 KST 기준 16820.980초(4시간 40분 20.980초) 경과, 300초 신선도 FAIL; 현재값으로 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 902건, 최저 12/20 22:15:40 UTC), workflow_run/dispatch 각 30건, JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #51919836370](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51919836370) 17:09:33 KST success 이후 신규 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), 전체 schedule 18건, Schedule Test 4회(12/25 16:08 UTC, 21:19 UTC, 12/26 01:26 UTC, 07:44 UTC), 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160524239085 모든 단계 success, 실제 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 26d60bd](https://github.com/changwookseo/eth-cvd-monitor/commit/26d60bd1903fa3594c58d2ed1959cd17d449546a)의 JSON blob 및 본문 main과 동일. 이전 단발 성공 증거이며 이번 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/26 장애 보고 없음. 예약 누락 근본 원인 미확정. 새 dispatch, 외부 Cron 이력, Secret 쓰기 도구 없음. 확인된 코드 결함 없이 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 직접 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 20:50 KST
- 19:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob aa977bd547db9b195589ed6d89f65cc88aad1e6c 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685805.574 ETH, 관측 17:09:44.020 KST, 수집 17:09:44.084319 KST. 20:50:05 KST 기준 13220.980초(3시간 40분 20.980초) 경과, 300초 신선도 FAIL; 현재값으로 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 902건, 최저 12/20 22:15:40 UTC), workflow_run/dispatch 각 30건 및 JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #51919836370](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51919836370) 17:09:33 KST success 이후 신규 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), 전체 schedule 18건, Schedule Test 3회, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160524239085 전 단계 success, 원문 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 26d60bd](https://github.com/changwookseo/eth-cvd-monitor/commit/26d60bd1903fa3594c58d2ed1959cd17d449546a)의 JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 이번 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/26 장애 보고 없음. 별도 Schedule Test 저빈도와 실제 OI 실행 공백을 고려하되 예약 누락 근본 원인 미확정. 새 dispatch 및 외부 Cron 이력, Secret 쓰기 지원 도구 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 이번 회차 재현. main tree 54개 비절단 및 artifacts 64건 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 19:50 KST
- 18:50 최신 원격 체크포인트를 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob aa977bd547db9b195589ed6d89f65cc88aad1e6c 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685805.574 ETH, 관측 17:09:44.020 KST, 수집 17:09:44.084319 KST. 19:50:05 KST 기준 9620.980초(2시간 40분 20.980초) 경과, 300초 신선도 FAIL; 현재값으로 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 902건, 최저 12/20 22:15:40 UTC), workflow_run/dispatch 각 30건 및 JSON 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #51919836370](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51919836370) 17:09:33 KST success 이후 신규 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), 전체 schedule 18건, Schedule Test 3회, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160524239085 전 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 프로그램 직접 재대조 일치. [저장 커밋 26d60bd](https://github.com/changwookseo/eth-cvd-monitor/commit/26d60bd1903fa3594c58d2ed1959cd17d449546a)의 JSON blob 및 본문 main과 동일. 기존 단발 성공이며 이번 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/26 장애 보고 없음. 공식 이벤트 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 예약 지연/누락 가능하나 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 이번 회차 재현. main tree 54개 비절단 및 artifacts 64건 직접 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 18:50 KST
- 최신 17:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob aa977bd547db9b195589ed6d89f65cc88aad1e6c 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 685805.574 ETH, 관측 17:09:44.020 KST, 수집 17:09:44.084319 KST. 18:50:05 KST 기준 6020.980초(1시간 40분 20.980초) 경과, 300초 신선도 FAIL; 현재값으로 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 902건, 최저 12/20 22:15:40 UTC), workflow_run/dispatch 각 30건 및 JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51919836370](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51919836370) 17:09:33 KST success 이후 신규 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%; 5번째 이전 실행은 24시간 창 밖으로 이동), 전체 schedule 18건, Schedule Test 3회, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160524239085 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 직접 재대조 일치. [저장 커밋 26d60bd](https://github.com/changwookseo/eth-cvd-monitor/commit/26d60bd1903fa3594c58d2ed1959cd17d449546a)의 JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 이번 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/26 장애 보고 없음. 공식 이벤트 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 예약 지연/누락 가능, 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 17:50 KST
- 최신 16:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 기존 blob 일치. 신규 JSON blob aa977bd547db9b195589ed6d89f65cc88aad1e6c: **OKX ETH-USDT-SWAP 단일 거래소 OI 685805.574 ETH**, 관측 17:09:44.020 KST, 수집 17:09:44.084319 KST, 이전 관측 10:51:35.343 KST 대비 +2.64764%, 간격 6시간 18분 8.677초. 17:50:06 KST 기준 2421.980초(40분 21.980초) 경과로 300초 신선도 FAIL; 최신 실측값으로 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 902건, 최저 12/20 22:15:40 UTC), workflow_run/dispatch 각 30건 및 JSON 커밋 5건 직접 조회. 신규 독립 [OI schedule #51919836370](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51919836370) 17:09:33 KST success. 최근 24시간 OI 5/288회(1.74%), 전체 schedule 19건, Schedule Test 4회, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- 신규 job #160524239085 전 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 직접 프로그램 대조 일치. [저장 커밋 26d60bd](https://github.com/changwookseo/eth-cvd-monitor/commit/26d60bd1903fa3594c58d2ed1959cd17d449546a) JSON blob 및 본문 main과 동일. 수집 당시 관측-수집 차 0.064319초. 실제 신규 단발 API 수집·자동 저장 증거이며 연속 복구는 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~26 UTC 장애 보고 없음. 공식 이벤트 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 예약 지연/누락 가능; 독립 Schedule Test도 저빈도였으므로 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 실측 반영 미검증.
- 신규 OI 단발 자동 예약 수집 및 저장 PASS, **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 16:50 KST
- 최신 15:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 1e4073e85169f3ab4b31e9e835abd700b78d8aa5 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 668116.238 ETH, 관측 10:51:35.343 KST, 수집 10:51:35.402546 KST. 16:50:05 KST 기준 21509.657초(5시간 58분 29.657초) 경과, 300초 신선도 FAIL; 현재 실측값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 901건, 최저 12/20 22:12:38 UTC), workflow_run/dispatch 각 30건, OI JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51880045445](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51880045445) 10:51:23 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 5회, 전체 schedule 19건, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL. 신규 [Schedule Test #51917231827](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51917231827) 16:44:30 KST success는 OI 실행 아님. 테스트 자체도 5분 예약(7-59/5) 대비 저빈도.
- job #160397018343 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 4c07862](https://github.com/changwookseo/eth-cvd-monitor/commit/4c07862a2e1541ca23181d9f6f5843e82cb53cc5)의 JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 이번 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~26 UTC 장애 보고 없음. 공식 이벤트 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 예약 지연/누락 가능; 별도 Schedule Test 공백과 비정각 스케줄을 고려해 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 15:50 KST
- 최신 14:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 1e4073e85169f3ab4b31e9e835abd700b78d8aa5 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 668116.238 ETH, 관측 10:51:35.343 KST, 수집 10:51:35.402546 KST. 점검 기준 15:50:06 KST, 17910.657초(4시간 58분 30.657초) 경과, 300초 신선도 FAIL; 현재 실측값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 900건, 최저 12/20 21:39:31 UTC), workflow_run/dispatch 각 30건, OI JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51880045445](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51880045445) 10:51:23 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 20건, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL. 15:30 KST [#51909505004](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51909505004), [#51909471771](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51909471771)는 기존 펀딩비 및 선물 CVD 후보 schedule success이며 후속 복구 완료로 인정하지 않음.
- job #160397018343 전체 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 직접 프로그램 대조 일치. [저장 커밋 4c07862](https://github.com/changwookseo/eth-cvd-monitor/commit/4c07862a2e1541ca23181d9f6f5843e82cb53cc5)의 JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~26 UTC 장애 보고 없음. 공식 이벤트 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 예약 지연/누락 가능; 별도 Schedule Test 공백 및 비정각 스케줄 고려 시 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 스케줄 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 재조회; 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 14:50 KST
- 최신 13:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 1e4073e85169f3ab4b31e9e835abd700b78d8aa5 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 668116.238 ETH, 관측 10:51:35.343 KST, 수집 10:51:35.402546 KST. 점검 기준 14:50:05 KST, 14309.657초(3시간 58분 29.657초) 경과, 300초 신선도 FAIL; 현재값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 898건, 최저 12/20 18:57:19 UTC), workflow_run/dispatch 각 30건, OI JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51880045445](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51880045445) 10:51:23 KST success 이후 OI 신규 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 18건, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL. 신규 [기술지표 schedule #51904397518](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51904397518) 14:41:40 KST success는 OI 실행 아님.
- job #160397018343 전 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 직접 프로그램 대조 일치. [저장 커밋 4c07862](https://github.com/changwookseo/eth-cvd-monitor/commit/4c07862a2e1541ca23181d9f6f5843e82cb53cc5) JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~26 UTC 장애 보고 없음. 공식 이벤트 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 예약 지연/누락 가능; 별도 Schedule Test의 공백과 비정각 스케줄을 감안해 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 스케줄 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 확인, 완성 최신 ESI2 보고서 산출물 미확인. 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 13:50 KST
- 최신 12:50 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 1e4073e85169f3ab4b31e9e835abd700b78d8aa5 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 OI 668116.238 ETH, 관측 10:51:35.343 KST, 수집 10:51:35.402546 KST. 13:50:06 기준 10710.657초(2시간 58분 30.657초) 경과, 300초 신선도 FAIL; 현재 실측값으로 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active; main schedule 최근 100건(전체 897건, 최저 12/20 18:55:15 UTC), workflow_run/dispatch 각 30건, JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51880045445](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51880045445) 10:51:23 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 18건, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160397018343 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 직접 재대조 일치. [저장 커밋 4c07862](https://github.com/changwookseo/eth-cvd-monitor/commit/4c07862a2e1541ca23181d9f6f5843e82cb53cc5)의 JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~26 UTC 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) 및 별도 Schedule Test 공백 고려 시 예약 전달 문제 가능성은 있으나 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 실제 근거 없는 스케줄 변경 보류.
- OKX 원시 API 별도 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건의 이름 전체 확인, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 12:50 KST
- 11:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 1e4073e85169f3ab4b31e9e835abd700b78d8aa5 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 OI 668116.238 ETH, 관측 10:51:35.343 KST, 수집 10:51:35.402546 KST. 12:50:22 기준 7126.657초(1시간 58분 46.657초) 경과, 300초 신선도 FAIL; 현재 실측값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 897건, 최저 12/20 18:55:15 UTC), workflow_run/dispatch 각 30건, OI JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51880045445](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51880045445) 10:51:23 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 18건, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160397018343 전체 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 4c07862](https://github.com/changwookseo/eth-cvd-monitor/commit/4c07862a2e1541ca23181d9f6f5843e82cb53cc5)의 JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 이번 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~26 UTC 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) 및 별도 Schedule Test 공백을 고려해 예약 전달 단계 문제 가능성은 있으나 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 스케줄 변경 보류.
- OKX 원시 API 독립 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 및 이름 전체 확인, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 11:50 KST
- 10:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 재조회 일치. 신규 JSON blob 1e4073e85169f3ab4b31e9e835abd700b78d8aa5. OKX ETH-USDT-SWAP 단일 거래소 OI 668116.238 ETH, 관측 10:51:35.343 KST, 수집 10:51:35.402546 KST. 직전 06:43:44.896 대비 14870.447초(4시간 7분 50.447초) 간격, OI 약 -2.1852%. 11:50:06 기준 3510.657초(58분 30.657초) 경과, 300초 신선도 FAIL; 현재 실측값 사용 금지. Binance 또는 시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 897건, 최저 12/20 18:55:15 UTC), workflow_run/dispatch 각 30건, OI JSON 커밋 5건 조회. 신규 독립 [OI schedule #51880045445](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51880045445) 10:51:23 KST success. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 18건; 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- 신규 job #160397018343 전체 단계 success; 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 4c07862](https://github.com/changwookseo/eth-cvd-monitor/commit/4c07862a2e1541ca23181d9f6f5843e82cb53cc5)의 JSON blob 및 본문 main과 동일. 수집 당시 API 내부 검증 및 저장 성공, 점검 당시 신선도 실패 구분.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~26 UTC 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 schedule 지연/누락 가능하나 이미 비정각 예약, active 상태 및 별도 Schedule Test 공백을 고려해 근본 원인 미확정. 신규 dispatch·외부 Cron 이력·Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 독립 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 조회, 최신 완성 ESI2 보고서 산출물 미확인. 실측 반영 미검증.
- 신규 단발 OI 자동 수집·저장 진척 확인. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 10:50 KST
- 09:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 74a7ae1ae10180617f6e2f14618e07bd7a019da0 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 683042.264 ETH, 관측 06:43:44.896 KST, 수집 06:43:44.976196 KST. 10:50:06 기준 14781.104초(4시간 6분 21.104초) 경과, 300초 신선도 FAIL; 현재 실측값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active; main schedule 최근 100건(전체 896건, 최저 12/20 18:15:15 UTC), workflow_run/dispatch 각 30건, JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51852358509](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51852358509) 06:43:32 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 5회, 전체 schedule 19건, 보조 workflow_run/dispatch 0건. 신규 [Schedule Test #51877355485](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51877355485) 10:26:16 KST success는 OI 실행 아님. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160307942933 전 단계 success; 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 재대조 일치, [저장 커밋 84a80c6](https://github.com/changwookseo/eth-cvd-monitor/commit/84a80c6a9cd33817048d8f00c6f37369d7765748) JSON blob 및 본문 main과 동일. 과거 단발 성공 증거이며 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~26 UTC 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) 및 별도 Schedule Test 실행 공백을 고려하면 예약 전달 단계 문제 가능성이 있으나 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력, Secret 쓰기 도구 없음. 근거 없는 스케줄 변경 보류.
- OKX 원시 API 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 재조회, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 09:50 KST
- 08:50 최신 원격 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 74a7ae1ae10180617f6e2f14618e07bd7a019da0 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 683042.264 ETH, 관측 06:43:44.896 KST, 수집 06:43:44.976196 KST. 09:50:04 기준 11179.104초(3시간 6분 19.104초) 경과, 300초 신선도 FAIL; 현재 실측값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 895건, 최저 12/20 18:12:59 UTC), workflow_run/dispatch 각 30건, JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51852358509](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51852358509) 06:43:32 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 20건, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL. 09:28 KST #51870863246 및 #51870857042는 기존 펀딩비·선물 CVD 후보 자동 예약 실행이며 후속 단계 복구 검증으로 인정하지 않음.
- job #160307942933 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 재대조 일치, [저장 커밋 84a80c6](https://github.com/changwookseo/eth-cvd-monitor/commit/84a80c6a9cd33817048d8f00c6f37369d7765748)의 JSON blob 및 본문 main과 동일. 이전 단발 성공 증거이며 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~26 UTC 장애 보고 없음. 공식 이벤트 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 schedule 지연/누락 가능. 별도 Schedule Test도 드문 실행, OI 수집 코드 실행 전 예약 단계의 문제 가능성을 지지하나 근본 원인 미확정. 마지막 dispatch 및 보조 workflow_run은 11/25 UTC 이후 신규 없음. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 별도 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 재조회, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 08:50 KST
- 07:50 최신 체크포인트 먼저 읽고 main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 74a7ae1ae10180617f6e2f14618e07bd7a019da0 재조회 일치. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 683042.264 ETH, 관측 06:43:44.896 KST, 수집 06:43:44.976196 KST. 08:50:06 기준 7581.104초(2시간 6분 21.104초) 경과, 300초 신선도 FAIL; 현재 실측값으로 사용 금지. Binance/시장 전체 OI 아님.
- 저장소 default branch main, archived=false, disabled=false, workflow #398939455 active 확인. main schedule 최근 100건(전체 893건, 최저 12/20 14:48:01 UTC), workflow_run/dispatch 각 30건, OI JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51852358509](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51852358509) 06:43:32 KST success 이후 신규 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 18건, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160307942933 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 직접 대조 일치; [저장 커밋 84a80c6](https://github.com/changwookseo/eth-cvd-monitor/commit/84a80c6a9cd33817048d8f00c6f37369d7765748)의 JSON blob 및 본문 main과 동일. 과거 단발 성공 증거이며 신규 수집 아님.
- 추가 원인 범위 확인: main 최신 workflow_dispatch 2026-11-25 23:12:20 UTC #45719511592 (Binance Spot CVD failure), 앞선 #45719440792·#45719405372 역시 failure; jobs에서 Calculate CVD 단계 실패/저장 단계 skipped 확인. 마지막 보조 OI workflow_run #45719842026 11/25 23:14:48 UTC success 이후 해당 trigger 신규 실행 미확인. 외부 Cron 이력 및 Secret 쓰기 도구 없음; 이 관찰을 외부 Cron 장애/Secret 문제의 직접 증명으로 간주하지 않음. 현물 수집기 및 기존 스케줄 변경 없음.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~25 UTC 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows)상 schedule 지연/누락 가능; 이미 active 및 비정각 예약이고 단발 성공 지속. 근본 원인 미확정, 신규 dispatch 및 외부 Cron 확인 제한으로 근거 없는 설정 변경 보류.
- 별도 OKX 원시 API 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 재조회 결과 최신 완성 ESI2 보고서 산출물 미확인. 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 07:50 KST
- 원격 06:50 체크포인트를 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 74a7ae1ae10180617f6e2f14618e07bd7a019da0 직접 재조회 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 683042.264 ETH, 관측 06:43:44.896 KST, 수집 06:43:44.976196 KST. 07:50:04 기준 3979.104초(1시간 6분 19.104초) 경과, 300초 신선도 FAIL; 현재 실측값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 893건, 최저 12/20 14:48:01 UTC), workflow_run/dispatch 각 30건, JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51852358509](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51852358509) 06:43:32 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 18건, 보조 workflow_run/dispatch 조회 범위 내 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160307942933 전 단계 success, 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 직접 대조 일치. [저장 커밋 84a80c6](https://github.com/changwookseo/eth-cvd-monitor/commit/84a80c6a9cd33817048d8f00c6f37369d7765748)의 JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 이번 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~25 UTC 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows)상 부하로 schedule 지연/누락 가능. 이미 active 및 비정각 예약이며 실제 반복적인 단발 성공이 있어 actor 비활성 단정 불가. 근본 원인 미확정. 신규 dispatch·외부 Cron 이력·Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- 별도 OKX 원시 API 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 재조회 결과 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 06:50 KST
- 원격 05:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf 변경 없음. 신규 JSON blob 74a7ae1ae10180617f6e2f14618e07bd7a019da0. OKX ETH-USDT-SWAP 단일 거래소 OI 683042.264 ETH (직전 관측 대비 -0.8815%), 관측 06:43:44.896 KST, 수집 06:43:44.976196 KST. 직전 01:48:04.556부터 4시간 55분 40.340초 간격. 06:50:05 기준 380.104초 경과, 300초 신선도 FAIL; 현재 실측값으로 사용 금지. Binance 또는 시장 전체 OI 아님.
- workflow #398939455 active. main 전체 schedule 최근 100건(전체 893건) 직접 조회, 24시간 OI 5/288회(1.74%), Schedule Test 4회, 전체 schedule 19건. 신규 독립 [OI schedule #51852358509](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51852358509) 06:43:32 KST success 및 Schedule Test #51849545006 success. 최근 24시간 보조 workflow_run/dispatch 각 30건 조회 범위 내 0건. OI 독립 인접 2회 및 5분 연속 갱신 FAIL.
- 신규 job #160307942933 전체 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 84a80c6](https://github.com/changwookseo/eth-cvd-monitor/commit/84a80c6a9cd33817048d8f00c6f37369d7765748)의 JSON blob 및 본문 main과 동일. 수집 당시 검증 성공, 점검 당시 신선도 실패를 구분.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~25 UTC 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 schedule 부하 시 지연/누락 가능하지만 이미 active 및 비정각 예약, 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- OKX 원시 API 별도 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 재조회, 최신 완성 ESI2 보고서 산출물 미확인. 보고서 실측 반영 미검증.
- 신규 단발 OI 수집·저장 진척 확인. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·등록 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 05:50 KST
- 원격 04:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 0b93b21c319d9759f243bdacae5a79304c69e2c2 직접 재조회 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 689116.518 ETH, 관측 01:48:04.556 KST, 수집 01:48:04.632634 KST. 05:50:05 기준 14520.444초(4시간 2분 0.444초) 경과, 300초 신선도 FAIL; 현재값 사용 금지. Binance/시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 891건, 최저 12/20 13:58:02 UTC), workflow_run/dispatch 각 30건, OI JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51816989489](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51816989489) 01:47:51 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 20건, 보조 workflow_run/dispatch 0건. 신규 #51843627263 및 #51843712884는 기존 선물 CVD 후보/펀딩비 예약 실행이며 OI 또는 후속 단계 복구 증거 아님. 독립 인접 2회 및 5분 연속 갱신 FAIL.
- job #160194881993 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 3c8879c](https://github.com/changwookseo/eth-cvd-monitor/commit/3c8879cf06ff512d3b92cebe6659a3ef01399488) JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~25 UTC 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 부하 시 schedule 지연/누락 가능하나 이미 active 및 비정각 설정. 여러 예약에 공백, 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- 별도 OKX 원시 API 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 재조회에서 최신 완성 ESI2 보고서 산출물 미확인. 완성 보고서 실측 반영 미검증; 기존 단일 거래소 표기·신선도 규칙 유지.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 04:50 KST
- 원격 03:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 0b93b21c319d9759f243bdacae5a79304c69e2c2 직접 재조회 모두 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 689116.518 ETH, 관측 01:48:04.556 KST, 수집 01:48:04.632634 KST. 04:50:05 기준 10920.444초(3시간 2분 0.444초) 경과, 300초 신선도 FAIL; 최신값으로 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 889건, 최저 12/20 08:32:01 UTC), workflow_run/dispatch 각 30건, OI JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51816989489](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51816989489) 01:47:51 KST success 이후 신규 OI 실행 및 JSON 갱신 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 19건, 보조 workflow_run/dispatch 0건. 신규 schedule #51838419346은 기존 기술지표 작업이며 OI 복구 증거 아님. 독립 인접 2회 및 5분 연속 갱신 FAIL. 기존 펀딩비·선물 CVD 실행은 후속 복구 증거로 인정하지 않음.
- job #160194881993 전체 단계 success, 원문 실제 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 3c8879c](https://github.com/changwookseo/eth-cvd-monitor/commit/3c8879cf06ff512d3b92cebe6659a3ef01399488) JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~25 UTC 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 schedule 부하 시 지연/누락 가능하나 이미 active 및 비정각 설정. 저장소 내 다른 예약에도 공백, 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- 별도 OKX 원시 API 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단 및 artifacts 64건 재조회에서 최신 완성 ESI2 보고서 산출물 미확인. 완성 보고서 실측 반영 미검증; 호출 규칙의 단일 거래소 표기 및 300초 신선도 요구 유지.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 재확인 아님); 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 03:50 KST
- 원격 02:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 호출 규칙 ef73b0cf, JSON blob 0b93b21c319d9759f243bdacae5a79304c69e2c2 모두 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 689116.518 ETH, 거래소 관측 01:48:04.556 KST, 수집 01:48:04.632634 KST. 03:50:06 기준 7321.444초(2시간 2분 1.444초) 경과, 300초 신선도 FAIL; 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 888건, 최저 12/20 08:27:08 UTC), workflow_run/dispatch 각 30건, OI JSON 커밋 5건 직접 조회. 최신 독립 [OI schedule #51816989489](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51816989489) 01:47:51 KST success 이후 신규 OI 실행 및 JSON 저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4회, 전체 schedule 18건, 보조 workflow_run/dispatch 0건. 독립 인접 2회 및 5분 연속 갱신 FAIL. 기존 다른 파생 워크플로 기록은 후속 복구 증거로 사용하지 않음.
- job #160194881993 전 단계 success, 원문 실제 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 3c8879c](https://github.com/changwookseo/eth-cvd-monitor/commit/3c8879cf06ff512d3b92cebe6659a3ef01399488)의 JSON blob 및 내용 main과 동일. 기존 단발 성공 증거이며 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~25 UTC 장애 보고 없음. 공식 문서(https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)상 부하 시 schedule 지연/누락 가능. 이미 active 및 비정각 예약, 누락 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력, Secret 쓰기 지원 도구 없음. 근거 없는 설정 수정 보류.
- 별도 OKX 원시 API 웹 접근 실패, Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 및 artifacts 64건 재조회에서 최신 완성 ESI2 보고서 산출물 미확인. 완성 보고서 실측 반영 미검증; 호출 규칙의 단일 거래소 표기·신선도 요구 유지.
- 신규 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·변경 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 02:50 KST
- 원격 최신 01:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 0b93b21c319d9759f243bdacae5a79304c69e2c2 직접 조회 모두 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 689116.518 ETH, 관측 01:48:04.556 KST, 수집 01:48:04.632634 KST. 02:50:05 기준 3720.444초(1시간 2분 0.444초) 경과, 300초 신선도 FAIL; 현재값으로 사용 금지. Binance 또는 시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 888건, 최저 12/20 08:27:08 UTC), workflow_run 및 workflow_dispatch 각 30건, OI JSON 커밋 5건 재조회. 최신 독립 [OI schedule #51816989489](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51816989489) 01:47:51 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4/288회, 전체 schedule 18건. 독립 인접 2회 및 5분 연속 갱신 FAIL. 보조 workflow_run/dispatch 최근 24시간 없음. 기존 펀딩/선물 CVD 실행은 후속 복구 검증으로 인정하지 않음.
- job #160194881993 전체 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 3c8879c](https://github.com/changwookseo/eth-cvd-monitor/commit/3c8879cf06ff512d3b92cebe6659a3ef01399488) JSON blob 및 본문 main과 동일. 기존 단발 성공 증거이며 이번 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~25 UTC 장애 보고 없음. 공식 문서상 schedule 부하 시 지연/누락 가능하지만 이미 active 및 비정각 예약, 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력 및 Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- 독립 OKX 원시 API 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main tree 54개 비절단, artifacts 64건 재조회에서 최신 완성 ESI2 보고서 산출물 미확인. 완성 보고서 실측 반영 미검증; 정본 호출 규칙의 단일 거래소 표기 및 신선도 요구 유지.
- 신규 OI 복구 진척 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님); 우회·노출·변경 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 01:50 KST
- 원격 00:50 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 동일. 신규 JSON blob 0b93b21c319d9759f243bdacae5a79304c69e2c2: **OKX ETH-USDT-SWAP 단일 거래소 OI 689116.518 ETH**, 관측 12/26 01:48:04.556 KST, 수집 01:48:04.632634 KST. 직전 681917.758 ETH 대비 +1.0557%, 관측 간격 26437.078초. 01:50:04 기준 119.444초 경과(300초 신선도 PASS, 해당 기준시각 한정); Binance 또는 시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 888건, 최저 12/20 08:27:08 UTC), workflow_run 및 workflow_dispatch 각 30건, OI JSON 커밋 5건 조회. 신규 독립 [OI schedule #51816989489](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51816989489) 01:47:51 KST success. 최근 24시간 OI 5/288회(1.74%), Schedule Test 4/288회, 전체 schedule 19건. 독립 인접 2회 및 5분 연속 갱신 FAIL. 보조 workflow_run/dispatch 최근 24시간 없음. 별도 펀딩/선물 CVD 기존 워크플로 실행 기록은 후속 단계 복구 증거로 인정하지 않음.
- 신규 job #160194881993 전체 단계 success. 원문 실제 PASS/STORED 및 파싱 JSON 13/13 필드 직접 대조 일치. 신규 [저장 커밋 3c8879c](https://github.com/changwookseo/eth-cvd-monitor/commit/3c8879cf06ff512d3b92cebe6659a3ef01399488) 의 JSON blob 및 본문 main과 일치. 단발 신규 수집·자동 저장 진척, 연속 실행 증거 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~25 UTC 장애 보고 없음. 이미 active 및 비정각 예약, 근본 누락 원인 미확정. 외부 Cron 이력, 신규 dispatch 및 Secret 쓰기 도구 없음. 근거 없는 설정 변경 보류.
- 독립 OKX 원시 API 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. main git tree 54개 비절단, artifacts 64건에서 최신 완성 ESI2 보고서 산출물 미확인; 완성 보고서 실측 반영 미검증. 호출 규칙은 300초 신선도 및 단일 거래소 표기 요구; 호출 규칙 존재만으로 완성 보고서 반영 PASS 처리하지 않음.
- **OI 부분 복구 진척, 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지.** CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 재확인 아님); 우회·노출·변경 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-26 00:50 KST
- 원격 12/25 23:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 83f500f5dda2c3b25f9601e4c1edbd233dcfb7af 직접 조회 모두 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 681917.758 ETH, 관측 12/25 18:27:27.478 KST, 수집 18:27:27.561557 KST. 00:50:05 기준 22957.522초(6시간 22분 37.522초) 경과, 300초 신선도 FAIL; 현재값 사용 금지. Binance 또는 시장 전체 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 886건, 최저 12/20 07:50:13 UTC), workflow_run 30건, workflow_dispatch 50건 및 OI JSON 커밋 5건 직접 조회. 최신 독립 OI schedule [#51762900913](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51762900913) 12/25 18:27:17 KST success 이후 신규 OI 실행/저장 없음. 24시간 OI 4/288회(1.39%), Schedule Test 3/288회, 전체 schedule 18건. 독립 인접 2회 및 5분 연속 갱신 FAIL. 신규 자동 실행 2건은 기존 다른 워크플로의 기록이며 OI 진척이나 후속 복구 검증으로 인정하지 않음. 최신 OI workflow_run 11/26 08:14:48 KST, 전체 workflow_dispatch 11/26 08:12:20 KST 이후 신규 없음.
- job #160022033039 모든 단계 success, 실제 PASS/STORED 로그와 main JSON 13/13 필드 프로그램 대조 일치. 저장 커밋 937bc2ee75c73d27c4aa62c55035d54aadcf47fd JSON blob 및 본문 main과 동일. 기존 단발 성공의 증거이지 신규 수집 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~25 UTC 장애 보고 없음. 공식 schedule 문서상 부하 시 지연/누락 가능하나 이미 비정각 및 active, 예약 누락 근본 원인 미확정. 신규 dispatch, 외부 Cron 이력, Secret 쓰기 도구 없음. 근거 없는 설정 수정 보류.
- OKX 원시 API 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. 원시 HTTP 응답 독립 대조 미검증. main git tree 54개 비절단 및 Actions artifacts 64건 조회에서 완성 최신 ESI2 보고서 산출물 미확인; 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(직접 재확인 아님), 우회·노출·변경 없음. 상태 문서 외 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 23:50 KST
- 원격 최신 저장 체크포인트 21:50 KST 먼저 읽음(22:50 점검 미저장). main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON 83f500f5dda2c3b25f9601e4c1edbd233dcfb7af 모두 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 681917.758 ETH, 관측 18:27:27.478 KST, 수집 18:27:27.561557 KST. 23:50:12 기준 19364.522초(5시간 22분 44.522초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance 또는 전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 884건, 최저 12/20 02:20:02 UTC), workflow_run 최근 30건, workflow_dispatch 최근 50건, OI 저장 커밋 5건 직접 조회. 최신 독립 [OI schedule #51762900913](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51762900913) 18:27:17 KST success 이후 신규 OI 실행/JSON 저장 없음. 최근 24시간 OI 4/288회(1.39%), Schedule Test 4/288회, 전체 schedule 18건. 독립 인접 2회 및 5분 연속 갱신 미충족. 최신 OI workflow_run 11/26 08:14:48 KST, 전체 workflow_dispatch 11/26 08:12:20 KST 이후 신규 없음.
- job #160022033039 전 단계 success; 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. 저장 커밋 937bc2ee75c73d27c4aa62c55035d54aadcf47fd의 JSON blob 및 본문 main과 동일. 이전 단발 성공이며 신규 수집 증거 아님.
- GitHub Status(https://www.githubstatus.com/) Actions 정상, 12/23~25 UTC 장애 보고 없음; 공식 schedule 문서상 부하 시 지연/누락 가능하지만 이미 비정각 설정과 active 상태. 원인 미확정으로 임의 설정 변경 보류. 신규 workflow_dispatch 실행, 외부 Cron 이력, Secret 쓰기 도구 없음.
- 별도 OKX 공개 API 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 본문 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회에서 최신 완성 ESI2 보고서 산출물 미확인; 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 21:50 KST
- 20:50 최신 체크포인트 먼저 읽고 main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 83f500f5dda2c3b25f9601e4c1edbd233dcfb7af 직접 재조회: 모두 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 681917.758 ETH, 거래소 관측 12/25 18:27:27.478 KST, 수집 18:27:27.561557 KST. 21:50:05 기준 12157.522초(3시간 22분 37.522초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 884건, 최저 12/20 02:20:02 UTC), workflow_run 최근 30건, workflow_dispatch 최근 50건, OI JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51762900913](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51762900913) 18:27:17 KST success 이후 신규 OI 실행/JSON 갱신 없음. 최근 24시간(12/24 21:50:05~12/25 21:50:05 KST) OI 4회/명목 288회(1.39%), Schedule Test 4회/288회, 전체 schedule 18건. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 OI workflow_run 11/26 08:14:48 KST, 전체 workflow_dispatch 최신 11/26 08:12:20 KST 이후 신규 없음.
- job #160022033039 모든 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 937bc2e](https://github.com/changwookseo/eth-cvd-monitor/commit/937bc2ee75c73d27c4aa62c55035d54aadcf47fd) JSON blob 및 본문 main과 동일. 이전 단발 성공이며 신규 수집 증거 아님.
- https://www.githubstatus.com/ 최신 검색: Actions 정상, 12/23~25 UTC 장애 보고 없음. 공식 schedule 문서 재조회. 이미 비정각 cron 및 active 상태, 저장소 다른 예약도 공백. 누락의 근본 원인 미확정으로 임의 수정 보류. 외부 Cron 이력, 신규 workflow dispatch 실행, Secret 쓰기 지원 도구 없음.
- OKX 원시 API 웹 접근 실패, Python urllib 직접 호출 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 별도 원시 HTTP 응답이 아님. main git tree 54개 비절단 및 Actions artifacts 64건 조회에서 최신 완성 ESI2 보고서 산출물 미확인; 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 20:50 KST
- 19:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 83f500f5dda2c3b25f9601e4c1edbd233dcfb7af 모두 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 681917.758 ETH, 거래소 관측 12/25 18:27:27.478 KST, 수집 18:27:27.561557 KST. 20:50:05 기준 8557.522초(2시간 22분 37.522초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 884건, 최저 12/20 02:20:02 UTC), workflow_run 최근 30건, workflow_dispatch 최근 50건 및 OI JSON 커밋 5건 직접 조회. 최신 [OI schedule #51762900913](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51762900913) 18:27:17 KST success 이후 신규 OI 실행/JSON 저장 없음. 최근 24시간(12/24 20:50:05~12/25 20:50:05 KST) OI 4회/명목 288회(1.39%), Schedule Test 4회/288회, 저장소 전체 schedule 18건(이전 체크포인트와 집계 창 이동에 따른 구성 차이). 인접 독립 schedule 2회 및 5분 연속 갱신 미충족. OI workflow_run 최신 11/26 08:14:48 KST, 전체 workflow_dispatch 최신 11/26 08:12:20 KST 이후 신규 없음.
- 추가 읽기 진단: 11/26 마지막 Binance Spot CVD dispatch #45719511592 및 ETH Spot CVD dispatch #45719440792의 jobs API에서 checkout·Python 설정 성공, 계산 단계 실패, 저장 단계 skipped 확인. 외부 호출 중단과의 인과관계나 외부 Cron 상태는 미확정. 기존 현물 코드/설정 변경 없음.
- OI job #160022033039 전 단계 success, 원문 PASS/STORED 로그와 파싱 JSON 13/13 필드 직접 프로그램 대조 일치. [저장 커밋 937bc2e](https://github.com/changwookseo/eth-cvd-monitor/commit/937bc2ee75c73d27c4aa62c55035d54aadcf47fd) JSON blob 및 본문 동일. 이전 단발 성공이지 신규 수집 증거 아님.
- https://www.githubstatus.com/ 직접 조회: Actions 정상, 12/23~25 UTC 장애 보고 없음. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 공식 문서상 부하 시 schedule 지연/누락 가능. 이미 비정각 cron 및 active 상태, 다른 예약도 공백. 예약 누락 원인 미확정으로 임의 코드/cron 수정 보류. 외부 Cron 서비스 확인, 신규 workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 접근 불가 및 Python urllib 직접 호출 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 조회에서 최신 완성 ESI2 보고서 산출물 미확인; 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 19:50 KST
- 18:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf, JSON blob 83f500f5dda2c3b25f9601e4c1edbd233dcfb7af 모두 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 681917.758 ETH, 거래소 관측 12/25 18:27:27.478 KST, 수집 18:27:27.561557 KST. 19:50:05 기준 4957.522초(1시간 22분 37.522초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main 전체 schedule 최근 100건(전체 884건), workflow_run 최근 30건, workflow_dispatch 최근 50건 및 OI JSON 저장 커밋 최근 5건 재조회. 최신 [독립 OI schedule #51762900913](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51762900913) 18:27:17 KST success 이후 신규 OI 실행/JSON 저장 없음. 최근 24시간(12/24 19:50:05~12/25 19:50:05 KST) OI 4회/명목 288회(1.39%), Schedule Test 3회/288회, 저장소 전체 schedule 18건. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 조회된 workflow_run OI 최신 11/26 08:14:48 KST, workflow_dispatch 최근 목록에 OI 없음; 외부 Cron 서비스 직접 확인 불가.
- job #160022033039 전 단계 success, 원문 PASS/STORED 로그와 파싱 JSON 13/13 필드 직접 대조 일치. [저장 커밋 937bc2e](https://github.com/changwookseo/eth-cvd-monitor/commit/937bc2ee75c73d27c4aa62c55035d54aadcf47fd) JSON blob 동일. 이전 단발 성공이며 이번 신규 수집 증거 아님.
- https://www.githubstatus.com/ 직접 조회: Actions 정상, 12/23~25 UTC 장애 보고 없음. 공식 schedule 문서의 지연·누락 가능성 확인; 이미 비정각 cron 및 active 상태이고 다른 워크플로도 공백 관측. 예약 공백의 근본 원인 미확정, 근거 없는 수정 보류. 신규 dispatch 및 Secret 쓰기 지원 도구 없음.
- OKX 원시 공개 API 웹 접근 불가 및 Python urllib 직접 호출 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 및 Actions artifacts 이름 재조회 결과 최신 완성 ESI2 보고서 산출물 미확인; 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 18:50 KST
- 17:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 변경 없음. 신규 JSON blob 83f500f5dda2c3b25f9601e4c1edbd233dcfb7af: OKX ETH-USDT-SWAP 단일 거래소 OI 681917.758 ETH, 거래소 관측 12/25 18:27:27.478 KST, 수집 18:27:27.561557 KST. 직전 654028.240 ETH 대비 +4.2643%, 관측 간격 25040.734초(6시간 57분 20.734초). 18:50:05 기준 1357.522초(22분 37.522초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 884건, 조회 최저 12/20 02:20:02 UTC), workflow_run 최근 30건, workflow_dispatch 최근 50건 및 JSON 저장 커밋 5건 직접 재조회. 신규 독립 [OI schedule #51762900913](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51762900913) 18:27:17 KST success. 최근 24시간(12/24 18:50:05~12/25 18:50:05 KST) OI 5회/명목 288회(1.74%), Schedule Test 4회/288회, 저장소 전체 schedule 19건. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 보조 workflow_run 11/26 08:14:48 KST, workflow_dispatch 11/26 08:12:20 KST 이후 신규 없음. 외부 Cron 이력 직접 확인 불가.
- 신규 job #160022033039 전 단계 success; 실제 PASS/STORED 로그와 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 937bc2e](https://github.com/changwookseo/eth-cvd-monitor/commit/937bc2ee75c73d27c4aa62c55035d54aadcf47fd) blob 동일. 수집 당시 신선도 약 0.084초. 새 단발 자동 수집·검증·JSON 저장 성공이나 지속 복구 아님.
- https://www.githubstatus.com/ 직접 조회: Actions 정상, 12/23~25 UTC 장애 보고 없음. 이미 활성화 및 비정각 cron 적용; 예약 공백 원인 미확정으로 임의 수정하지 않음. 신규 workflow dispatch 실행·Secret 쓰기 미지원.
- OKX 원시 공개 API 웹 접근 실패 및 Python urllib 직접 호출 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 조회 결과 최신 완성 ESI2 보고서 산출물 미확인; 보고서 실측 반영 미검증.
- 신규 OI 단발 수집 확인으로 부분 진척. OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 17:50 KST
- 16:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 107987aa593bf6b1c9997fa5861de7454fb53fe7, 보고서 호출 규칙 ef73b0cf 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 654028.240 ETH, 관측 12/25 11:30:06.744 KST, 수집 11:30:06.794811 KST. 17:50:05 기준 22798.256초(6시간 19분 58.256초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 883건, 최저 12/20 02:16:48 UTC), workflow_run 최근 30건, workflow_dispatch 최근 50건, JSON 저장 커밋 최근 5건 조회. 최신 [OI schedule #51709706248](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51709706248) 11:29:55 KST success 이후 신규 OI 실행/JSON 갱신 없음. 최근 24시간(12/24 17:50:05~12/25 17:50:05 KST) OI 4회/명목 288회(1.39%), Schedule Test 5회/288회, 전체 schedule 19건. 17:50:00 KST Schedule Test #51758100579 success는 OI 성공 아님. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 workflow_run 11/26 08:14:48 KST 및 workflow_dispatch 11/26 08:12:20 KST 이후 신규 없음. 외부 Cron 서비스 이력 확인 불가.
- job #159850706436 전 단계 success, PASS/STORED 원문 로그 및 파싱 JSON 13/13 필드 직접 프로그램 대조 일치. [저장 커밋 60de3d3](https://github.com/changwookseo/eth-cvd-monitor/commit/60de3d34a73c0185d9fd214ba4f5f6518574feb9) blob 및 본문 main JSON과 동일. 이전 단발 성공이며 신규 수집 증거 아님.
- https://www.githubstatus.com/ 직접 조회: Actions 정상, 12/23~25 UTC 장애 보고 없음. 기존 비정각 cron 설정 및 active 상태 유지; 저장소 내 다른 schedule도 공백 관측. 예약 누락의 근본 원인 미확정으로 임의 수정 보류. 신규 workflow dispatch 실행 및 Secret 쓰기 지원 도구 없음.
- OKX 공개 API 웹 접근 실패, Python urllib 직접 호출 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 별도 원시 HTTP 응답 대조가 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인; 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 16:50 KST
- 15:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 107987aa593bf6b1c9997fa5861de7454fb53fe7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 654028.240 ETH, 관측 12/25 11:30:06.744 KST, 수집 11:30:06.794811 KST. 16:50:27 기준 19220.256초(5시간 20분 20.256초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 882건, 최저 12/20 01:58:52 UTC), workflow_run 최근 30건, workflow_dispatch 최근 50건, JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51709706248](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51709706248) 11:29:55 KST success 이후 신규 OI 실행/JSON 갱신 없음. 최근 24시간(12/24 16:50:27~12/25 16:50:27 KST) OI 4회/명목 288회(1.39%), Schedule Test 4회/288회, 저장소 전체 schedule 20건. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 기존 다른 워크플로의 16:25~16:27 실행은 OI 성공으로 인정하지 않음; 해당 단계의 복구 작업은 수행하지 않음. 최신 보조 workflow_run 11/26 08:14:48 KST, workflow_dispatch 11/26 08:12:20 KST 이후 신규 없음. 외부 Cron 자체의 상태 확인 불가.
- job #159850706436 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 60de3d3](https://github.com/changwookseo/eth-cvd-monitor/commit/60de3d34a73c0185d9fd214ba4f5f6518574feb9) blob 및 본문과 main JSON 동일. 이전 단발 실행 증거이며 신규 수집 증거 아님.
- https://www.githubstatus.com/ Actions 정상, 12/23~25 UTC 장애 보고 없음. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 공식 문서상 schedule 지연/누락 가능. 이미 비정각 cron 및 활성 상태, 다른 예약에도 공백 존재. 근본 원인 미확정으로 임의 수정하지 않음. 외부 Cron 이력·신규 workflow dispatch 실행·Secret 쓰기 지원 도구 없음.
- OKX 공개 원시 API 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 응답 아님. main git tree 비절단 및 Actions artifacts 64건 전체 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 15:50 KST
- 14:50 최신 체크포인트 먼저 읽고 main 수집기 6661e379, 워크플로 ecf803ff, JSON 107987aa593bf6b1c9997fa5861de7454fb53fe7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. 마지막 OKX ETH-USDT-SWAP 단일 거래소 OI 654028.240 ETH, 관측 12/25 11:30:06.744 KST, 수집 11:30:06.794811 KST. 15:50:05 기준 15598.256초(4시간 19분 58.256초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 880건, 최저 12/19 23:31:10 UTC), workflow_run 최근 30건, workflow_dispatch 최근 50건, OI JSON 저장 커밋 최근 5건 직접 조회. 최신 독립 [OI schedule #51709706248](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51709706248) 11:29:55 KST success 이후 신규 OI 실행/JSON 갱신 없음. 최근 24시간(12/24 15:50:05~12/25 15:50:05 KST) OI 4회/명목 288회(1.39%), Schedule Test 4회/288회, 전체 schedule 18건. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 workflow_run 11/26 08:14:48 KST, workflow_dispatch 11/26 08:12:20 KST 이후 신규 없음. 외부 Cron 실제 상태 확인 불가.
- job #159850706436 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 60de3d3](https://github.com/changwookseo/eth-cvd-monitor/commit/60de3d34a73c0185d9fd214ba4f5f6518574feb9) blob 및 본문과 main JSON 동일. 이전 단발 실행 증거이지 신규 수집 증거 아님.
- https://www.githubstatus.com/ Actions 정상, 12/23~25 UTC 장애 보고 없음. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 공식 문서상 schedule 지연/누락 가능. 이미 비정각 cron 및 활성 상태이며 다른 예약에도 공백 존재. 수집기 결함이나 누락 근본 원인은 미확정이므로 임의 수정하지 않음. 외부 Cron 이력 및 신규 workflow dispatch 실행·Secret 쓰기 지원 도구 없음.
- OKX 공개 원시 API 웹 접근 실패 및 Python urllib DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 응답이 아님. main git tree 54개 비절단, Actions artifacts 64건 조회에서 최신 완성 ESI2 보고서 산출물 미확인; 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 14:50 KST
- 13:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 107987aa593bf6b1c9997fa5861de7454fb53fe7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 654028.240 ETH, 관측 12/25 11:30:06.744 KST, 수집 11:30:06.794811 KST. 14:50:07 기준 12000.256초(3시간 20분 0.256초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 880건, 조회 최저 12/19 23:31:10 UTC), workflow_run 최근 30건, workflow_dispatch 최근 50건, JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51709706248](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51709706248) 11:29:55 KST success 이후 신규 OI 실행/JSON 갱신 없음. 최근 24시간(12/24 14:50:07~12/25 14:50:07 KST) OI 4회/명목 288회(1.39%), Schedule Test 4회/288회, 저장소 schedule 19건. 14:48:22 KST 기술지표 schedule success는 OI 성공이 아님. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST. main workflow_dispatch 최신 목록도 11/26 08:12:20 KST 이후 신규 없음; 외부 Cron 자체의 상태나 원인은 직접 확인 불가.
- job #159850706436 전 단계 success, 실제 PASS/STORED 로그 및 파싱 JSON 13/13 필드 main JSON과 프로그램 직접 대조 일치. [저장 커밋 60de3d3](https://github.com/changwookseo/eth-cvd-monitor/commit/60de3d34a73c0185d9fd214ba4f5f6518574feb9) blob 및 본문과 main JSON 동일. 이전 단발 실행 증거이며 신규 수집 증거 아님.
- https://www.githubstatus.com/ Actions 정상, 12/23~25 UTC 장애 보고 없음. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 공식 문서상 부하 시 schedule 지연/누락 가능. 이미 비정각 cron 및 활성 상태이고 다른 워크플로에도 공백 존재; 근본 원인 미확정. 수집기/cron 임의 변경 보류. 외부 Cron 이력·workflow dispatch 실행·Secret 쓰기 지원 도구 없음.
- OKX 공개 원시 API 웹 접근 실패 및 Python urllib 직접 호출 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 별도 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Binance importer 설정에 Secret 참조만 재확인, 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 13:50 KST
- 12:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 107987aa593bf6b1c9997fa5861de7454fb53fe7, 보고서 호출 규칙 ef73b0cf 직접 조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 654028.240 ETH, 관측 12/25 11:30:06.744 KST, 수집 11:30:06.794811 KST. 13:50:05 기준 8398.256초(2시간 19분 58.256초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 879건, 조회 최저 12/19 23:28:26 UTC), workflow_run 최근 30건, JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51709706248](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51709706248) 11:29:55 KST success 이후 신규 OI 실행/JSON 갱신 없음. 최근 24시간(12/24 13:50:05~12/25 13:50:05 KST) OI 4회/명목 288회(1.39%), Schedule Test 4회/288회, 전체 schedule 18건. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST.
- job #159850706436 전 단계 success 및 원문 PASS/STORED 확인, 파싱 JSON 13/13 필드 main JSON과 프로그램 직접 대조 일치. 저장 커밋 [60de3d3](https://github.com/changwookseo/eth-cvd-monitor/commit/60de3d34a73c0185d9fd214ba4f5f6518574feb9) 로그 및 저장 이력 일치. 신규 자동 수집의 증거는 아님.
- https://www.githubstatus.com/ Actions 정상, 12/23~25 UTC 장애 보고 없음. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 공식 문서상 부하 시 schedule 지연/누락 가능. 비정각 cron 및 활성 상태, 단발 성공에도 저장소의 다른 예약도 공백; 근본 원인 미확정. 수집기/cron 임의 변경 보류. 외부 Cron 이력·workflow dispatch·Secret 쓰기 지원 도구 없음.
- OKX 공개 원시 API 웹 접근 실패 및 Python urllib 직접 호출 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 12:50 KST
- 11:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 107987aa593bf6b1c9997fa5861de7454fb53fe7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 654028.240 ETH, 거래소 관측 12/25 11:30:06.744 KST, 수집 11:30:06.794811 KST. 12:50:05 기준 4798.256초(1시간 19분 58.256초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 879건, 조회 최저 12/19 23:28:26 UTC), workflow_run 최근 30건 및 JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51709706248](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51709706248) 11:29:55 KST success 이후 신규 OI 예약 실행/JSON 갱신 없음. 최근 24시간(12/24 12:50:05~12/25 12:50:05 KST) 목록상 OI 4회/명목 288회(1.39%), Schedule Test 3회/288회, 저장소 schedule 18건. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST. 워크플로별 runs endpoint 커넥터 허용 범위 밖(400); 저장소 전체 schedule 목록으로 대조.
- job #159850706436 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 60de3d3](https://github.com/changwookseo/eth-cvd-monitor/commit/60de3d34a73c0185d9fd214ba4f5f6518574feb9) blob 및 본문과 main JSON 동일. 실행 당시 API 파싱·관측시각·저장 성공, 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~25 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하에 의한 지연/누락 및 actor 문제 가능성 확인. 비정각 cron 적용, 활성화 및 최근 단발 성공 확인; 다른 예약도 공백. 수집기 자체 오류 증거 없음. 원인 미확정으로 수집기/cron 변경 보류. 외부 Cron 이력, workflow dispatch, Secret 쓰기는 현재 커넥터 미지원.
- OKX 공개 원시 API 웹 접근 실패, Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 11:50 KST
- 10:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. 신규 JSON blob 107987aa593bf6b1c9997fa5861de7454fb53fe7. OKX ETH-USDT-SWAP 단일 거래소 OI 654028.240 ETH, 거래소 관측 12/25 11:30:06.744 KST, 수집 11:30:06.794811 KST. 직전 652728.212 ETH 대비 0.1992%, 관측 간격 16001.419초(4시간 26분 41.419초). 11:50:18 기준 1211.256초(20분 11.256초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 879건, 조회 최저 12/19 23:28:26 UTC), workflow_run 최근 30건, JSON 저장 커밋 5건 조회. 신규 독립 [OI schedule #51709706248](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51709706248) 11:29:55 KST success, 직전 #51674922213 07:03:15 KST. 최근 24시간(12/24 11:50:18~12/25 11:50:18 KST) 목록상 OI 5회/명목 288회(1.74%), Schedule Test 4회/288회, 저장소 schedule 19건. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST.
- 신규 job #159850706436 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 60de3d3](https://github.com/changwookseo/eth-cvd-monitor/commit/60de3d34a73c0185d9fd214ba4f5f6518574feb9) blob 및 본문과 main JSON 동일. 실행 당시 API 파싱·관측시각·저장 성공, 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~25 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 지연/누락 및 actor 문제 가능성 재확인. 활성화 및 비정각 cron 유지, 신규 실행도 성공했으므로 수집기 자체 실패의 근거 없음. 다른 예약도 공백. 근본 원인 미확정으로 수집기/cron 변경 보류. 외부 Cron 이력·workflow dispatch·Secret 쓰기 현재 커넥터 미지원.
- OKX 공개 원시 API 웹 접근 불가 및 Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 별도 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 단발 OI 자동 실행 및 저장 검증 진척. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 10:50 KST
- 09:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 54ba4a3f7fd0b63022c3c8e40a3e7b3af30ccba7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 652728.212 ETH, 거래소 관측 12/25 07:03:25.325 KST, 수집 07:03:25.400893 KST. 10:50:05 기준 13599.675초(3시간 46분 39.675초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 877건, 조회 최저 12/19 23:15 UTC), workflow_run 최근 30건 및 JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51674922213](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51674922213) 07:03:15 KST success 이후 신규 OI 실행/JSON 갱신 없음. 최근 24시간(12/24 10:50:05~12/25 10:50:05 KST) 목록상 OI 4회/명목 288회(1.39%), Schedule Test 3회/288회, 저장소 schedule 20건. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST. 09:55~56 다른 파생 워크플로 schedule success는 OI 성공 증거 아님; 해당 복구 단계 미진입.
- job #159736030213 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 3c625ec](https://github.com/changwookseo/eth-cvd-monitor/commit/3c625ec6be68bf918944ffffe3d5059c33725fc1) blob 및 본문과 main JSON 동일. 실행 당시 API 파싱·관측시각·저장 성공, 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~25 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 지연/누락 및 actor 문제 가능성 재확인. 비정각 cron 이미 적용, 다른 예약도 드물게 실행. 원인 미확정으로 수집기/cron 수정 보류. 외부 Cron 이력·workflow dispatch·Secret 쓰기 현재 커넥터 미지원.
- OKX 공개 원시 API 웹 접근 불가 및 Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 OI 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 09:50 KST
- 08:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 54ba4a3f7fd0b63022c3c8e40a3e7b3af30ccba7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 652728.212 ETH, 거래소 관측 12/25 07:03:25.325 KST, 수집 07:03:25.400893 KST. 09:50:05 기준 9999.675초(2시간 46분 39.675초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 875건, 조회 최저 12/19 20:32 UTC), workflow_run 최근 30건 및 JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51674922213](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51674922213) 07:03:15 KST success 이후 신규 OI 실행/JSON 갱신 없음. 최근 24시간(12/24 09:50:05~12/25 09:50:05 KST) 목록상 OI 4회/명목 288회(1.39%), Schedule Test 4회/288회, 저장소 schedule 18건. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST.
- job #159736030213 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 3c625ec](https://github.com/changwookseo/eth-cvd-monitor/commit/3c625ec6be68bf918944ffffe3d5059c33725fc1) blob 및 본문과 main JSON 동일. 실행 당시 API 파싱·관측시각·저장 성공, 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~25 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 지연/누락 및 actor 문제 가능성 재확인. 비정각 cron 적용 상태에서 별도 Schedule Test도 공백. 근본 원인 미확정으로 수집기/cron 변경 보류. 외부 Cron 이력·workflow dispatch·Secret 쓰기 현재 커넥터 미지원.
- OKX 원시 API 웹 접근 불가 및 Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 08:50 KST
- 07:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 54ba4a3f7fd0b63022c3c8e40a3e7b3af30ccba7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 652728.212 ETH, 거래소 관측 12/25 07:03:25.325 KST, 수집 07:03:25.400893 KST. 08:50:10 기준 6404.675초(1시간 46분 44.675초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 875건), workflow_run 최근 30건, JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51674922213](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51674922213) 07:03:15 KST success 이후 신규 OI 실행/JSON 갱신 없음. 최근 24시간(12/24 08:50:10~12/25 08:50:10 KST) 목록상 OI 4회/명목 288회, Schedule Test 4회/288회. 최근 24시간 저장소 schedule 목록 총 18건(다른 워크플로 포함). 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST.
- job #159736030213 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 3c625ec](https://github.com/changwookseo/eth-cvd-monitor/commit/3c625ec6be68bf918944ffffe3d5059c33725fc1) blob 및 원문과 main JSON 동일. 실행 당시 API 파싱·관측시각·저장 성공, 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 지연/누락 및 actor 문제 가능성 재확인. 비정각 cron 이미 적용, 별도 Schedule Test에도 공백. 예약 누락의 근본 원인 미확정으로 수집기/cron 변경 보류. 외부 Cron 이력·workflow dispatch·Secret 쓰기 현재 커넥터 미지원.
- OKX 원시 API 웹 접근 불가 및 Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 07:50 KST
- 06:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 변경 없음. 신규 JSON blob 54ba4a3f7fd0b63022c3c8e40a3e7b3af30ccba7. OKX ETH-USDT-SWAP 단일 거래소 OI 652728.212 ETH, 거래소 관측 12/25 07:03:25.325 KST, 수집 07:03:25.400893 KST. 직전 718296.333 ETH 대비 -9.1283%, 관측 간격 17293.559초(4시간 48분 13.559초). 07:50:05 기준 2799.675초(46분 39.675초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 875건), workflow_run 최근 30건, JSON 저장 커밋 5건 재조회. 신규 독립 [OI schedule #51674922213](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51674922213) 07:03:15 KST success, 직전 #51632399940 02:14:58 KST. 최근 24시간(12/24 07:50:05~12/25 07:50:05 KST) 조회 목록상 OI 4회/명목 288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST. 워크플로별 runs 목록 URL은 커넥터 400으로 저장소 runs 목록 사용.
- 신규 job #159736030213 모든 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [신규 저장 커밋 3c625ec](https://github.com/changwookseo/eth-cvd-monitor/commit/3c625ec6be68bf918944ffffe3d5059c33725fc1) blob 및 원문과 main JSON 동일. 실행 당시 API 파싱·관측시각·저장 성공; 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 지연/누락 및 actor 문제 가능성 재확인. 비정각 cron 이미 적용, 별도 Schedule Test에도 공백. 근본 원인 미확정으로 수집기/cron 변경 보류. 외부 Cron 이력·workflow dispatch·Secret 쓰기 현재 커넥터 미지원.
- OKX 원시 API 웹 접근 불가, Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 보고서 실측 반영 미검증.
- 신규 OI 수집 및 저장 확인, 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 06:50 KST
- 05:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 610e041603fb2a14340ed2480efd7ef2ab3cfce7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 718296.333 ETH, 거래소 관측 12/25 02:15:11.766 KST, 수집 02:15:11.835433 KST. 06:50:04 기준 16492.234초(4시간 34분 52.234초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 874건, 12/19 UTC~현재), workflow_run 최근 30건, JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51632399940](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51632399940) 02:14:58 KST success 이후 신규 OI 실행/JSON 갱신 없음. 최근 24시간(12/24 06:50:04~12/25 06:50:04 KST) 조회 목록상 OI 4회/명목 288회, Schedule Test 5회/288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 신규 Schedule Test #51672243166 06:43:38 KST success는 OI 실행 아님. 기존 다른 파생 워크플로 05:50~05:51 schedule success 메타데이터는 OI 완료 증거가 아니며 해당 복구 단계 진입하지 않음.
- job #159594680410 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 9b70060](https://github.com/changwookseo/eth-cvd-monitor/commit/9b70060f347a8d45c71dc064918a2b52dcc647c2) blob 및 내용과 main JSON 동일. 실행 당시 API 파싱·관측시각·저장 성공; 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 지연/누락 및 actor 문제 가능성 재확인. 비정각 cron 이미 적용, 별도 Schedule Test에도 공백. upstream ETH Live OI 및 Binance Spot CVD workflow active, 최신 보조 OI workflow_run 11/26 08:14:48 KST, 최신 저장소 workflow_dispatch 목록 11/26 08:12:20 KST 이후 미확인. queued/in_progress 목록은 배열이 비어 있으나 total_count가 각각 4/291로 불일치하여 대기/동시성 원인 판단 불가. 외부 Cron 이력·workflow dispatch·Secret 쓰기 미지원. 근본 원인 미확정으로 수집기/cron 변경 보류.
- OKX 원시 API 웹 접근 불가, 별도 Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단, Actions artifacts 64건 조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 OI 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 05:50 KST
- 04:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 610e041603fb2a14340ed2480efd7ef2ab3cfce7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 718296.333 ETH, 관측 12/25 02:15:11.766 KST, 수집 02:15:11.835433 KST. 05:50:05 기준 12893.234초(3시간 34분 53.234초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 871건, 12/19 UTC~현재), workflow_run 최근 30건, JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51632399940](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51632399940) 02:14:58 KST success 이후 신규 OI 자동 실행/JSON 갱신 없음. 최근 24시간(12/24 05:50:05~12/25 05:50:05 KST) 목록상 OI 4회/명목 288회, Schedule Test 3회/288회. 새 04:55 기술지표 schedule #51656846238 success는 OI 실행 아님. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST.
- job #159594680410 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 9b70060](https://github.com/changwookseo/eth-cvd-monitor/commit/9b70060f347a8d45c71dc064918a2b52dcc647c2) blob 및 원문과 main JSON 동일. 실행 당시 API 파싱·관측시각·저장 성공 확인; 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 지연/누락 및 actor 문제 가능성 재확인. 비정각 cron 이미 적용, 별도 Schedule Test에도 공백. 근본 원인 미확정으로 수집기/cron 변경 보류. 외부 Cron 이력, workflow dispatch 및 Secret 쓰기 현재 커넥터 미지원.
- OKX 원시 API 웹 접근 불가, Python urllib 별도 독립 조회 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 04:50 KST
- 03:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 610e041603fb2a14340ed2480efd7ef2ab3cfce7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 718296.333 ETH, 관측 12/25 02:15:11.766 KST, 수집 02:15:11.835433 KST. 04:50:04 기준 9292.234초(2시간 34분 52.234초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 870건, 12/19 UTC~현재), workflow_run 최근 30건, JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51632399940](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51632399940) 02:14:58 KST success 이후 신규 OI 자동 실행/JSON 갱신 없음. 최근 24시간(12/24 04:50:04~12/25 04:50:04 KST) 목록상 OI 4회/명목 288회, Schedule Test 4회/288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST.
- job #159594680410 모든 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 9b70060](https://github.com/changwookseo/eth-cvd-monitor/commit/9b70060f347a8d45c71dc064918a2b52dcc647c2) blob과 main JSON 내용 동일. 실행 당시 실제 API 파싱·관측시각·저장 성공 확인; 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하에 따른 지연/누락 및 actor 문제 가능성 재확인. 비정각 cron 이미 적용, 별도 Schedule Test에도 공백 발생. 근본 원인 미확정으로 근거 없는 수집기/cron 수정 보류. 외부 Cron 이력, workflow dispatch 및 Secret 쓰기는 현재 커넥터 미지원.
- OKX 공개 원시 API 웹 접근 불가, Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 독립 원시 HTTP 응답 대조가 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 03:50 KST
- 02:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 610e041603fb2a14340ed2480efd7ef2ab3cfce7, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 718296.333 ETH, 관측 12/25 02:15:11.766 KST, 수집 02:15:11.835433 KST. 03:50:15 기준 5703.234초(1시간 35분 3.234초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 870건, 12/19 UTC~현재), workflow_run 최근 30건, JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51632399940](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51632399940) 02:14:58 KST success 이후 신규 OI 자동 실행/JSON 갱신 없음. 최근 24시간(12/24 03:50:15~12/25 03:50:15 KST) 목록상 OI 4회/명목 288회, Schedule Test 4회/288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 OI workflow_run 11/26 08:14:48 KST.
- job #159594680410 모든 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 9b70060](https://github.com/changwookseo/eth-cvd-monitor/commit/9b70060f347a8d45c71dc064918a2b52dcc647c2) blob과 main JSON 동일. 실행 시 실제 API 파싱·관측시각·저장 성공 확인; 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하에 따른 지연/누락 및 actor 문제 가능성 재확인. 비정각 cron 이미 적용, 별도 Schedule Test에도 공백 발생. 근본 원인 미확정으로 근거 없는 수집기/cron 수정 보류. 외부 Cron 이력, workflow dispatch 및 Secret 쓰기는 현재 커넥터 미지원.
- OKX 공개 원시 API 웹 접근 불가, Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 응답 대조가 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 02:50 KST
- 01:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. 신규 JSON blob 610e041603fb2a14340ed2480efd7ef2ab3cfce7. OKX ETH-USDT-SWAP 단일 거래소 OI 718296.333 ETH, 관측 12/25 02:15:11.766 KST, 수집 02:15:11.835433 KST. 직전 699737.803 ETH 대비 +2.6522%, 관측 간격 25739.286초(7시간 8분 59.286초). 02:50:05 기준 2093.234초(34분 53.234초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 870건, 범위 12/19 UTC~현재), workflow_run 최근 30건, JSON 저장 커밋 5건 재조회. 신규 독립 [OI schedule #51632399940](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51632399940) 02:14:58 KST success, 직전 #51561972912 12/24 19:05:59 KST. 최근 24시간(12/24 02:50:05~12/25 02:50:05 KST) 조회 목록상 OI 5회/명목 288회, Schedule Test 4회/288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 OI 보조 workflow_run 11/26 08:14:48 KST.
- 신규 job #159594680410 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [신규 저장 커밋 9b70060](https://github.com/changwookseo/eth-cvd-monitor/commit/9b70060f347a8d45c71dc064918a2b52dcc647c2) blob 및 원문과 main JSON 동일. 실행 시 실제 API 파싱·관측시각·저장 성공 검증, 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 지연/누락 및 actor 문제 가능성 명시. 비정각 cron 이미 적용, 별도 Schedule Test도 공백. 근본 원인 미확정이며 수집기/cron 변경 근거 부족. 외부 Cron 직접 조회, workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 접근 불가 및 Python urllib 별도 독립 호출 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 원시 HTTP 응답 독립 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 보고서 실측 반영 미검증. 
- 신규 OI 수집 및 저장 확인, 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.



## 자동 복구 점검 — 2026-12-25 01:50 KST
- 00:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON d1e57259390e5f4317495e11f2317aed9b980b68, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 699737.803 ETH, 관측 12/24 19:06:12.480 KST, 수집 19:06:12.561424 KST. 01:50:05 기준 24232.520초(6시간 43분 52.520초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 869건, 조회 범위 12/19 UTC~현재), workflow_run 최근 30건, OI JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51561972912](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51561972912) 12/24 19:05:59 KST success 이후 신규 OI 자동 실행/JSON 저장 없음. 신규 [Schedule Test #51628301720](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51628301720) 12/25 01:49:24 KST success는 OI 실행 아님. 최근 24시간(12/24 01:50:05~12/25 01:50:05 KST) OI 4회/명목 288회, Schedule Test 5회/288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 최신 보조 workflow_run 11/26 08:14:48 KST.
- job #159359161913 모든 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 직접 대조 일치. [저장 커밋 4a364df](https://github.com/changwookseo/eth-cvd-monitor/commit/4a364df2d6e55b34a01f44598b5732d154a754b5) blob 및 내용과 main JSON 동일. 실행 시 수집·저장 성공은 확인되지만 예약 연속성 미확보.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 시 지연/누락 및 actor 계정 문제 가능성 재확인. 비정각 cron 적용 상태이며 별도 Schedule Test에도 공백. 근본 원인 미확정; 근거 없는 수집기/cron 변경 보류. 현재 커넥터 외부 Cron 직접 조회, workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 접근 불가 및 Python urllib 독립 호출 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 독립 원시 HTTP 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 보고서 실측 반영 미검증.
- 신규 OI 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-25 00:50 KST
- 12/24 23:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON d1e57259390e5f4317495e11f2317aed9b980b68, 보고서 호출 규칙 ef73b0cf 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 699737.803 ETH, 관측 12/24 19:06:12.480 KST, 수집 19:06:12.561424 KST. 12/25 00:50:05 기준 20632.520초(5시간 43분 52.520초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 868건), workflow_run 최근 30건, JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51561972912](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51561972912) 12/24 19:05:59 KST success 이후 신규 OI 자동 실행/JSON 저장 없음. job #159359161913 모든 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 4a364df](https://github.com/changwookseo/eth-cvd-monitor/commit/4a364df2d6e55b34a01f44598b5732d154a754b5) blob 및 내용과 main JSON 동일. 최근 24시간(12/24 00:50:05~12/25 00:50:05 KST) OI 4회/명목 288회, Schedule Test 4회/288회. 인접 독립 schedule 2회 및 5분 연속 갱신 미충족. 최신 보조 workflow_run 11/26 08:14:48 KST.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 시 지연/누락 및 actor 계정 문제 가능성 재확인. 비정각 cron 이미 적용, 수집기 실행 시 저장 정상이며 별도 Schedule Test에도 공백. 근본 원인 미확정; 근거 없는 수집기/cron 변경 보류. 외부 Cron 직접 조회, workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 접근 불가 및 Python urllib 독립 호출 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 독립 원시 HTTP 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 23:50 KST
- 최신 22:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON d1e57259390e5f4317495e11f2317aed9b980b68, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 699737.803 ETH, 관측 19:06:12.480 KST, 수집 19:06:12.561424 KST. 23:50:07 기준 17034.520초(4시간 43분 54.520초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 866건), 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51561972912](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51561972912) 19:05:59 KST success 이후 신규 OI 자동 실행/JSON 저장 없음. job #159359161913 모든 단계 success, 원문 PASS/STORED, 파싱 JSON 13/13 필드 직접 프로그램 대조 일치. [저장 커밋 4a364df](https://github.com/changwookseo/eth-cvd-monitor/commit/4a364df2d6e55b34a01f44598b5732d154a754b5) blob과 main JSON 동일. 최근 24시간(12/23 23:50:07~12/24 23:50:07 KST) OI 4회/명목 288회, Schedule Test 4회/288회. 인접 독립 schedule 2회 및 5분 연속 갱신 미충족. workflow별 보조 실행 목록 API 경로는 커넥터에서 400 거부되어 저장소 전체 workflow_run 최근 30건으로 대체 확인; 최신 OI 보조 실행 11/26 08:14:48 KST.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 에서 예약 부하 지연/누락 및 actor 계정 문제 가능성 재확인. OI 수집기는 실행 시 정상 저장하며 비정각 cron 적용 상태, 별도 Schedule Test에도 공백. 근본 원인 미확정; 근거 없는 수집기/cron 수정 보류. 커넥터 외부 Cron 직접 조회, workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 접근 불가 및 Python urllib 별도 호출 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 보고서 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 22:50 KST
- 최신 21:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON d1e57259390e5f4317495e11f2317aed9b980b68, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 699737.803 ETH, 관측 19:06:12.480 KST, 수집 19:06:12.561424 KST. 22:50:06 기준 13433.520초(3시간 43분 53.520초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 866건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51561972912](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51561972912) 19:05:59 KST success 이후 신규 OI 자동 실행/JSON 저장 없음. job #159359161913 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 4a364df](https://github.com/changwookseo/eth-cvd-monitor/commit/4a364df2d6e55b34a01f44598b5732d154a754b5) blob 및 내용과 main JSON 동일. 최근 24시간(12/23 22:50:06~12/24 22:50:06 KST, UTC 13:50:06~13:50:06) 조회 목록상 OI 4회/명목 288회, Schedule Test 4회/288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 시 지연/누락 및 actor 계정 문제 가능성 명시. 최신 예약 실행 자체는 성공하고 별도 Schedule Test도 공백이 있으므로 actor 또는 수집기 문제로 단정하지 않음. 비정각 cron 이미 적용. 근본 원인 미확정, 근거 없는 코드/cron 수정 보류. 현재 커넥터 외부 Cron 이력 직접 조회, workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 접근 불가 및 Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 이번 재현. 파싱 로그는 독립 원시 HTTP 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 21:50 KST
- 최신 20:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON d1e57259390e5f4317495e11f2317aed9b980b68, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 699737.803 ETH, 관측 19:06:12.480 KST, 수집 19:06:12.561424 KST. 21:50:05 기준 9832.520초(2시간 43분 52.520초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 866건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51561972912](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51561972912) 19:05:59 KST success 이후 신규 OI 자동 실행/JSON 저장 없음. job #159359161913 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 4a364df](https://github.com/changwookseo/eth-cvd-monitor/commit/4a364df2d6e55b34a01f44598b5732d154a754b5) blob 및 내용과 main JSON 동일. 최근 24시간(12/23 21:50:05~12/24 21:50:05 KST) 조회 목록상 OI 4회/명목 288회, Schedule Test 4회/288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 시 지연/누락 가능성 재확인. OI 수집기는 실행 시 정상 저장하며 비정각 cron 적용 상태, 별도 Schedule Test에도 공백 발생. 근본 원인 미확정; 근거 없는 수집기/cron 수정 보류. 현재 커넥터 외부 Cron 이력 직접 조회, workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 접근 불가, Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 20:50 KST
- 19:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON d1e57259390e5f4317495e11f2317aed9b980b68, 보고서 호출 규칙 ef73b0cf 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 699737.803 ETH, 관측 19:06:12.480 KST, 수집 19:06:12.561424 KST. 20:50:05 기준 6232.520초(1시간 43분 52.520초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 866건), workflow_run 최근 30건, JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51561972912](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51561972912) 19:05:59 KST success 이후 신규 OI 예약 실행/JSON 저장 없음. job #159359161913 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 4a364df](https://github.com/changwookseo/eth-cvd-monitor/commit/4a364df2d6e55b34a01f44598b5732d154a754b5) blob 및 내용과 main JSON 동일. 최근 24시간 조회 목록상 OI 5회/명목 288회, Schedule Test 5회/288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST.
- https://www.githubstatus.com/ 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 시 지연/누락 가능성 재확인. OI 수집기는 실행 시 정상 저장하며 비정각 cron 적용 상태, 별도 Schedule Test에도 공백 발생. 근본 원인 미확정; 근거 없는 수집기/cron 수정 보류. 현재 커넥터 외부 Cron 이력 조회, workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 접근 불가, Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 19:50 KST
- 18:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 재조회: 변경 없음. 신규 JSON d1e57259390e5f4317495e11f2317aed9b980b68. OKX ETH-USDT-SWAP 단일 거래소 OI 699737.803 ETH, 관측 19:06:12.480 KST, 수집 19:06:12.561424 KST. 직전 656286.859 ETH 대비 +6.6207%, 관측 간격 25695.165초(7시간 8분 15.165초). 19:50:05 기준 2632.520초(43분 52.520초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 866건), workflow_run 최근 30건, JSON 저장 커밋 5건 조회. 신규 독립 [OI schedule #51561972912](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51561972912) 19:05:59 KST success. job #159359161913 모든 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 4a364df](https://github.com/changwookseo/eth-cvd-monitor/commit/4a364df2d6e55b34a01f44598b5732d154a754b5) blob 및 본문과 main JSON 동일. 최근 24시간(12/23 19:50:05~12/24 19:50:05 KST) 조회 목록상 OI 5회/명목 288회, Schedule Test 5회/288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 시 지연/누락 가능성 명시. 수집기는 실행 시 정상 저장, 비정각 cron 이미 적용, 별도 Schedule Test에도 공백 발생. 근본 원인 미확정; 근거 없는 수집기/cron 수정 보류. 현재 커넥터 외부 Cron 이력 조회, workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 접근 불가 및 Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 OI 자동 실행 및 저장 검증 진척만 인정. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 18:50 KST
- 17:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 75bbf0d39136dc78dcc8cfe45f959758eb017c74, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 656286.859 ETH, 관측 11:57:57.315 KST, 수집 11:57:57.403466 KST. 18:50:05 기준 24727.685초(6시간 52분 7.685초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 865건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51496072183](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51496072183) 11:57:46 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 3회/명목 288회, Schedule Test 4회/288회. 신규 [Schedule Test #51556061445](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51556061445) 18:30:40 KST success는 OI 실행 아님. 최신 보조 workflow_run 11/26 08:14:48 KST. job 159143187078 전 단계 success, 원문 PASS/STORED, 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 51f16a0](https://github.com/changwookseo/eth-cvd-monitor/commit/51f16a011655baf89e5f28f33a3c28d42af32332) blob 및 본문과 main JSON 동일. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족.
- https://www.githubstatus.com/ Actions 정상 및 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 시 지연/누락 가능성 확인. 수집기는 실행 시 정상 저장하고 비정각 cron 적용 상태이며 독립 Schedule Test도 공백 발생. 개별 원인 미확정; 근거 없는 수집기/cron 수정 보류. 현재 커넥터 외부 Cron 이력 직접 조회, workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 직접 접근 불가 및 Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution) 재현. 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 OI 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 17:50 KST
- 16:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 75bbf0d39136dc78dcc8cfe45f959758eb017c74, 보고서 호출 규칙 ef73b0cf 직접 재조회: 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 656286.859 ETH, 관측 11:57:57.315 KST, 수집 11:57:57.403466 KST. 17:50:04 기준 21126.685초(5시간 52분 6.685초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 864건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51496072183](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51496072183) 11:57:46 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 및 Schedule Test 각각 4회/명목 288회. 최신 보조 workflow_run 11/26 08:14:48 KST. job 159143187078 모든 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 51f16a0](https://github.com/changwookseo/eth-cvd-monitor/commit/51f16a011655baf89e5f28f33a3c28d42af32332) blob 및 본문과 main JSON 동일. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족.
- 이번 목록에 기존 Funding #51541733009(17:04:15 KST)와 Futures CVD Candidate #51540879843(16:58:57 KST) 독립 schedule success가 새로 나타났으나 OI 복구 증거 아님. 이번 작업에서 두 단계 실행·수정·검증을 개시하지 않았으며 성공 표기만으로 해당 단계 복구 인정하지 않음.
- https://www.githubstatus.com/ Actions 정상 및 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 시 지연/누락 가능성 명시. OI 수집기는 실행 시 정상 저장하고 비정각 cron 적용 상태, 별도 Schedule Test에도 공백 발생. 정확한 원인 미확정; 근거 없는 수집기/cron 수정 보류. 현 커넥터 외부 Cron 이력 직접 조회, workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 직접 접근 불가, 별도 Python urllib 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 직접 확인: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 OI 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 16:50 KST
- 최신 15:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 75bbf0d39136dc78dcc8cfe45f959758eb017c74, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 656286.859 ETH, 관측 11:57:57.315 KST, 수집 11:57:57.403466 KST. 16:50:05 기준 17527.685초(4시간 52분 7.685초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 862건), workflow_run 최근 30건, JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51496072183](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51496072183) 11:57:46 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 및 Schedule Test 각각 4회/명목 288회. job 159143187078 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치, [저장 커밋 51f16a0](https://github.com/changwookseo/eth-cvd-monitor/commit/51f16a011655baf89e5f28f33a3c28d42af32332) blob 및 본문과 main JSON 동일. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족.
- 추가 진단: main workflow_dispatch 최근 30건에서 최신은 [Binance Spot CVD #45719511592](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45719511592) 11/26 08:12:20 KST failure; 최신 보조 workflow_run OI #45719842026 11/26 08:14:48 KST success. 조회 범위에서 이후 외부 dispatch 및 보조 OI 실행 없음. 외부 Cron 트리거 경로 공백과 독립 예약 공백을 구분함. 외부 Cron 서비스 이력/토큰 상태 직접 조회 불가, 정확한 원인 미확정. https://www.githubstatus.com/ Actions 정상 및 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 시 지연/누락 가능성 명시. 수집기는 실행 시 정상 저장하고 비정각 cron 이미 적용, 독립 테스트에도 공백 발생. 근거 없는 수집기/cron 변경 보류. 현 커넥터 workflow dispatch 및 Secret 쓰기 미지원.
- OKX 원시 API 웹 직접 접근 불가, 독립 Python urllib 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단, Actions artifacts 64건 이름 직접 확인: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 15:50 KST
- 최신 14:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 75bbf0d39136dc78dcc8cfe45f959758eb017c74, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 656286.859 ETH, 관측 11:57:57.315 KST, 수집 11:57:57.403466 KST. 15:50:05 기준 13927.685초(3시간 52분 7.685초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 862건), workflow_run 최근 30건, JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51496072183](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51496072183) 11:57:46 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI와 Schedule Test 각각 4회/명목 288회. 추가 [RSI MACD schedule #51521803968](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51521803968) 14:54:57 KST success는 OI 복구 진척이 아님. 보조 workflow_run 최신 11/26 08:14:48 KST. job 159143187078 전 단계 success, 원문 PASS/STORED, 파싱 JSON 13/13 필드 프로그램 대조 일치, [저장 커밋 51f16a0](https://github.com/changwookseo/eth-cvd-monitor/commit/51f16a011655baf89e5f28f33a3c28d42af32332) blob 및 본문과 main JSON 동일. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 부하 시 지연/누락 및 actor 계정 비활성화 가능성 명시. OI와 독립 Schedule Test 모두 간헐적으로 실행되고 OI는 실행 시 정상 저장; 비정각 cron 이미 적용됨. 개별 예약 누락의 원인 미확정, 근거 없는 수집기/cron 변경 보류. 외부 Cron 이력/Actions metrics 직접 조회, workflow dispatch 및 Secret 쓰기는 현 커넥터 미지원.
- OKX 원시 API 웹 직접 조회 접근 불가, 독립 Python urllib 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 직접 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- 신규 OI 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.



## 자동 복구 점검 — 2026-12-24 14:50 KST
- 최신 13:50 체크포인트 우선 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 75bbf0d39136dc78dcc8cfe45f959758eb017c74, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 656286.859 ETH, 관측 11:57:57.315 KST, 수집 11:57:57.403466 KST. 14:50:11 기준 10333.685초(2시간 52분 13.685초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 861건), workflow_run 최근 30건 및 JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51496072183](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51496072183) 11:57:46 KST success 이후 신규 OI 자동 실행/JSON 저장 없음. 최근 24시간 OI 및 Schedule Test 각각 4회/명목 288회, 인접 독립 schedule 2회 및 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST. job 159143187078 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치, [저장 커밋 51f16a0](https://github.com/changwookseo/eth-cvd-monitor/commit/51f16a011655baf89e5f28f33a3c28d42af32332) blob 및 내용과 main JSON 동일.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음; https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 및 actor 계정 비활성화 가능성 명시. 양쪽 독립 워크플로에 간헐 실행 존재, Schedule Test는 7-59/5, OI는 2-59/5 비정각 cron. 개별 원인 미확정; 근거 없는 수집기/cron 변경 보류. 외부 Cron 실행 이력/Actions metrics 직접 조회, workflow dispatch 및 Secret 쓰기는 현 커넥터 미지원. 신규 복구 진척 없음.
- OKX 원시 API 웹 직접 조회 접근 불가, 독립 Python urllib 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 직접 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 13:50 KST
- 최신 12:50 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, JSON 75bbf0d39136dc78dcc8cfe45f959758eb017c74, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 656286.859 ETH, 관측 11:57:57.315 KST, 수집 11:57:57.403466 KST. 13:50:06 기준 6728.685초(1시간 52분 8.685초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 861건), workflow_run 최근 30건 및 JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51496072183](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51496072183) 11:57:46 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 및 Schedule Test 각각 4회/명목 288회, 인접 독립 schedule 2회 및 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST. job 159143187078 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치, [저장 커밋 51f16a0](https://github.com/changwookseo/eth-cvd-monitor/commit/51f16a011655baf89e5f28f33a3c28d42af32332) blob과 main JSON 동일.
- https://www.githubstatus.com/ 12/23~24 UTC 장애 보고 없음; https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성 재확인. 독립 Schedule Test도 간헐 실행하고 OI 수집기는 실행 시 정상 저장. 이미 비정각 cron 사용 중이며 개별 예약 누락 원인 미확정, 근거 없는 코드/cron 변경 보류. 외부 Cron 실행 이력/Actions metrics 직접 조회, workflow dispatch 및 Secret 쓰기는 현 커넥터 미지원. 신규 복구 진척 없음.
- OKX 원시 API 웹 직접 조회 접근 불가, 독립 Python urllib 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 직접 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.



## 자동 복구 점검 — 2026-12-24 12:50 KST
- 최신 11:50 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 재조회, 변경 없음. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 656286.859 ETH, 관측 11:57:57.315 KST, 수집 11:57:57.403466 KST, main JSON blob 75bbf0d39136dc78dcc8cfe45f959758eb017c74. 직전 645031.905 ETH 대비 +1.7449%, 관측 공백 14974.09초(4시간 9분 34.09초). 12:50:06 기준 3128.685초(52분 8.685초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 861건), workflow_run 최근 30건, JSON 저장 커밋 5건 직접 조회. 신규 독립 [OI schedule #51496072183](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51496072183) 11:57:46 KST success, job 159143187078 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 51f16a0](https://github.com/changwookseo/eth-cvd-monitor/commit/51f16a011655baf89e5f28f33a3c28d42af32332) blob과 main JSON 일치. 최근 24시간 OI 예약 5회/명목 288회, Schedule Test 4회/288회. 독립 schedule 인접 2회 및 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST. 신규 예약 실행 및 실측 JSON 저장은 부분 진척일 뿐 정상 연속 수집 복구 아님.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성 재확인. 이미 비정각 cron이며 독립 Schedule Test도 간헐 실행. 수집기는 실행 시 정상 저장, 개별 예약 누락 원인 미확정. 근거 없는 수집기/cron 수정 보류. 외부 Cron 실행 이력/Actions metrics 직접 확인 및 workflow dispatch/Secret 쓰기 기능은 현재 커넥터에서 미지원.
- OKX 원시 API 웹 직접 조회 접근 불가, 독립 Python urllib 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 11:50 KST
- 10:50 최신 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON cd222e0538b124acde855aa851fef34b02378743, 보고서 호출 규칙 ef73b0cf 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 645031.905 ETH, 관측 07:48:23.225 KST, 수집 07:48:23.309577 KST. 11:50:07 기준 14503.775초(4시간 1분 43.775초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 860건), workflow_run 최근 30건 및 JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51456849022](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51456849022) 07:48:11 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4회/명목 288회, Schedule Test 5회/288회. 신규 [Schedule Test #51494361251](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51494361251) 11:45:59 KST success는 OI 실행 아님. 10:51~10:52 기존 다른 파생 후보 schedule 성공 2건도 OI 성공 또는 순차 복구 진척으로 산입하지 않음. 보조 workflow_run 최신 11/26 08:14:48 KST. job 159011940394 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 59bff47](https://github.com/changwookseo/eth-cvd-monitor/commit/59bff47bd05518d5da563173b08f62f636b4df47) blob과 main JSON 동일. 5분 연속 갱신 미충족.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 에서 예약 지연/누락 가능성 재확인. 독립 Schedule Test도 간헐 실행, OI collector는 실행 시 정상 저장; 개별 예약 누락 원인 미확정. 비정각 cron 이미 사용 중이며 근거 없는 수집기/cron 변경 보류. 필요 진단은 GitHub 예약 트리거/Actions metrics 및 외부 Cron 정상 실행 이력 확인(현재 커넥터 직접 dispatch/Secret 쓰기 미지원); 신규 OI 복구 진척 없음.
- OKX 원시 API 웹 직접 조회 접근 불가, 독립 Python urllib 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 이번 직접 확인 아님. Secret 우회·노출·변경 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 10:50 KST
- 09:50 최신 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, JSON cd222e0538b124acde855aa851fef34b02378743, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 OI 645031.905 ETH, 관측 07:48:23.225 KST, 수집 07:48:23.309577 KST. 10:50:04 기준 10900.775초 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, main schedule 최근 100건(전체 857건), workflow_run 최근 30건 및 JSON 저장 커밋 5건 재조회. 최신 [독립 OI schedule #51456849022](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51456849022) 07:48:11 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 및 Schedule Test 각각 4회/명목 288회; 5분 연속 갱신 미충족. job 159011940394 전 단계 success, 원문 PASS/STORED 및 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 59bff47](https://github.com/changwookseo/eth-cvd-monitor/commit/59bff47bd05518d5da563173b08f62f636b4df47) blob과 main JSON 동일. 개별 workflow runs 경로 거부되어 전체 schedule 목록으로 검증.
- https://www.githubstatus.com/ Actions 정상, 12/23~24 UTC 장애 보고 없음. 공식 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 부하 시 예약 지연/누락 가능성 명시, 개별 원인 미확정. 수집기는 실행 시 정상 저장하며 독립 테스트에도 공백 발생; 근거 없는 수집기/cron 수정 보류. 신규 복구 진척 없음.
- OKX 원시 API 웹 직접 조회 접근 불가, Python urllib 독립 호출 DNS 오류. main git tree 54개 비절단 및 Actions artifacts 64건 재조회, 최신 완성 ESI2 보고서 산출물 미확인 및 실측 반영 미검증. workflow dispatch/Secret 쓰기 미지원.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준, 이번 직접 확인 아님. Secret 우회·노출·변경 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 최초 상태 문서 저장 409 충돌 후 main 재조회 및 재시도.


## 자동 복구 점검 — 2026-12-24 09:50 KST
- 08:50 최신 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, JSON cd222e0538b124acde855aa851fef34b02378743, 보고서 호출 규칙 ef73b0cf 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 645031.905 ETH, 관측 07:48:23.225 KST, 수집 07:48:23.309577 KST. 09:50:05 기준 7301.775초(2시간 1분 41.775초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, main schedule 최근 100건(전체 857건), workflow_run 최근 30건, JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51456849022](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51456849022) 07:48:11 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI와 Schedule Test 각각 4회/명목 288회; 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST. job 159011940394 전 단계 success, 원문 PASS/STORED와 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 59bff47](https://github.com/changwookseo/eth-cvd-monitor/commit/59bff47bd05518d5da563173b08f62f636b4df47) blob과 main JSON 동일.
- GitHub 공식 https://www.githubstatus.com/ 재조회: Actions 정상, 12/23~24 UTC 장애 보고 없음. 공식 문서 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 는 부하 시 예약 지연/누락 가능성을 명시하나 개별 원인은 미확정. 수집기 실행 시 정상 저장, 비정각 cron 및 독립 테스트 공통 공백이므로 근거 없는 수집기/cron 변경 보류. 이번 신규 복구 진척 없음.
- OKX 원시 API 웹 직접 조회 접근 불가, 독립 Python urllib 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 응답 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증. 현 커넥터 workflow dispatch 및 Secret 쓰기 미지원.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 08:50 KST
- 07:50 최신 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, JSON cd222e0538b124acde855aa851fef34b02378743, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 645031.905 ETH, 관측 07:48:23.225 KST, 수집 07:48:23.309577 KST. 08:50:05 기준 3701.775초(1시간 1분 41.775초) 경과, 300초 신선도 다시 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, main schedule 최근 100건(전체 857건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51456849022](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51456849022) 07:48:11 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 및 Schedule Test 각각 4회/명목 288회; 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST. job 159011940394 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 59bff47](https://github.com/changwookseo/eth-cvd-monitor/commit/59bff47bd05518d5da563173b08f62f636b4df47) blob과 main JSON 동일.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12/23 UTC 장애 보고 없음. 정확한 예약 공백 원인 미확정; 근거 없는 수집기/cron 수정 보류. 이번 신규 복구 진척 없음.
- OKX 원시 API 웹 직접 조회 재시도 접근 불가, 독립 Python urllib 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 본문 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인; 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 07:50 KST
- 최신 06:50 체크포인트 먼저 확인. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 재조회; 변경 없음. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 645031.905 ETH, 관측 07:48:23.225 KST, 수집 07:48:23.309577 KST, JSON blob cd222e0538b124acde855aa851fef34b02378743. 직전 663473.029 ETH 대비 -2.7795%, 관측 공백 17479.841초(4시간 51분 19.841초). 07:50:06 기준 102.775초 경과, 300초 신선도 이 시점 충족; 이후 재검사 필수. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 857건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 직접 재조회. 신규 독립 [OI schedule #51456849022](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51456849022) 07:48:11 KST success, job 159011940394 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [신규 저장 커밋 59bff47](https://github.com/changwookseo/eth-cvd-monitor/commit/59bff47bd05518d5da563173b08f62f636b4df47) blob과 main JSON 동일. 최근 24시간 OI 및 Schedule Test 각각 5회/명목 288회; 5분 연속 갱신 미충족. 신규 독립 Schedule Test #51450953989 07:15:09 KST success; OI와 구분. 보조 workflow_run 최신 11/26 08:14:48 KST.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12/23 UTC 장애 보고 없음. 공통 예약 경로 공백 근본 원인 미확정; 수집기/cron 근거 없는 수정 보류. 이번 신규 자동 실행·실측 JSON 저장 및 순간 신선도는 부분 진척, 연속 수집 복구 아님.
- OKX 원시 API 웹 직접 조회 재시도 접근 불가, 독립 Python urllib 호출 DNS 오류(Temporary failure in name resolution). 파싱 로그와 독립 원시 HTTP 대조 구분. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 06:50 KST
- 최신 05:50 체크포인트 우선 확인. main 수집기 6661e379, 워크플로 ecf803ff, JSON fc012d6c5b467594dbc086ee1bb719a2c460cbb4, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 663473.029 ETH, 관측 12/24 02:57:03.384 KST, 수집 02:57:03.435092 KST. 06:50:04 기준 13980.616초(3시간 53분 0.616초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 855건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51400369683](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51400369683) 02:56:32 KST success 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 및 Schedule Test 각각 4회/명목 288회; 5분 연속 갱신 미충족. 06:35~06:36 기존 다른 파생 후보 schedule 성공 2건은 OI 성공이나 순차 복구 진척으로 산입하지 않음. 보조 workflow_run 최신 11/26 08:14:48 KST. job 158817826815 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 6afadc6](https://github.com/changwookseo/eth-cvd-monitor/commit/6afadc6689cd274859fb86ec316fcc17f36a1310) blob과 main JSON 일치.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12/23 UTC 장애 보고 없음. 공통 예약 경로 공백 원인 미확정, 근거 없는 수집기/cron 수정 보류. 직전 대비 신규 OI 복구 진척 없음.
- OKX 원시 API 웹 직접 조회 재시도 접근 불가, 별도 Python urllib 호출 DNS 오류(Temporary failure in name resolution). 파싱 로그와 독립 원시 HTTP 응답 대조 구분. main git tree 54개 비절단 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 05:50 KST
- 최신 04:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON fc012d6c5b467594dbc086ee1bb719a2c460cbb4, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 663473.029 ETH, 관측 12/24 02:57:03.384 KST, 수집 02:57:03.435092 KST. 05:50:06 기준 10382.616초(2시간 53분 2.616초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 853건), workflow_run 최근 30건, OI 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51400369683](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51400369683) 02:56:32 KST success 이후 신규 OI 실행/저장 없음. 신규 [기술지표 schedule #51424166729](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51424166729) 04:54:06 KST success는 OI 실행 아님. 최근 24시간 OI 4회/명목 288회, Schedule Test 4회/288회; 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST. job 158817826815 전체 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 6afadc6](https://github.com/changwookseo/eth-cvd-monitor/commit/6afadc6689cd274859fb86ec316fcc17f36a1310) blob과 main JSON 동일.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12/23 UTC 장애 보고 없음. 공식 문서 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 에서 고부하 예약 지연/누락 및 actor 비활성 시 예약 중단 가능성을 재확인. 실제 OI와 독립 테스트가 간헐 성공하고 비정각 cron을 이미 사용하므로 actor 중단이나 cron 문법을 원인으로 확정할 근거 없음. 공통 예약 경로 공백 원인 미확정, 근거 없는 코드/cron 수정 보류. 직전 대비 신규 OI 복구 진척 없음.
- OKX 원시 API 별도 웹 직접 조회 접근 불가, Python urllib 독립 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 별도 원시 HTTP 응답 대조 아님. main git tree 54개 비절단, Actions artifacts 64건 및 이름 재조회; 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증. 현 커넥터에서 workflow dispatch 및 Secret 쓰기 미지원.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 04:50 KST
- 최신 03:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON fc012d6c5b467594dbc086ee1bb719a2c460cbb4, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 663473.029 ETH, 관측 12/24 02:57:03.384 KST, 수집 02:57:03.435092 KST. 04:50:06 기준 6782.616초(1시간 53분 2.616초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 852건), workflow_run 최근 30건, OI 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51400369683](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51400369683) 02:56:32 KST success 이후 신규 실행/저장 없음. 최근 24시간 OI 4회/명목 288회, Schedule Test 4회/288회. 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST. job 158817826815 전체 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [저장 커밋 6afadc6](https://github.com/changwookseo/eth-cvd-monitor/commit/6afadc6689cd274859fb86ec316fcc17f36a1310) blob과 main JSON 동일.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12/23 UTC 장애 보고 없음. 개별 예약 공백 원인 미확정. 수집기 자체는 실행 시 정상 저장하며 독립 테스트도 유사 공백, 근거 없는 수집기/cron 변경 보류. 직전 대비 신규 복구 진척 없음.
- OKX 원시 API 별도 웹 조회 접근 불가, Python urllib 독립 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 별도 원시 HTTP 응답 대조 아님. main git tree 54개 비절단, Actions artifacts 64건 및 전체 이름 재조회; 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 03:50 KST
- 최신 02:50 체크포인트 우선 읽음. main 수집기 6661e379, 워크플로 ecf803ff, 보고서 호출 규칙 ef73b0cf 재조회; 변경 없음. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 663473.029 ETH, 관측 12/24 02:57:03.384 KST, 수집 02:57:03.435092 KST; JSON blob fc012d6c5b467594dbc086ee1bb719a2c460cbb4. 직전 665722.190 ETH 대비 -0.3379%, 관측 공백 24314.592초(6시간 45분 14.592초). 03:50:05 기준 3181.616초 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 852건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 재조회. 신규 독립 [OI schedule #51400369683](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51400369683) 12/24 02:56:32 KST success. 최근 24시간 OI 5회/명목 288회, Schedule Test 4회/288회(03:50:05 KST 기준); 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST. job 158817826815 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치. [신규 저장 커밋 6afadc6](https://github.com/changwookseo/eth-cvd-monitor/commit/6afadc6689cd274859fb86ec316fcc17f36a1310) blob과 main JSON 동일. 신규 자동 실행 및 저장은 진척이나 정상 연속 수집 복구는 아님.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12/23 UTC 장애 보고 없음. 개별 예약 공백 원인 미확정; 수집기가 실행 시 정상 저장하고 독립 테스트도 간헐 실행하므로 근거 없는 수집기/cron 변경 보류.
- OKX 공개 원시 API 별도 웹 직접 조회 재시도 접근 불가, Python urllib 독립 조회 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 본문 대조 아님. main git tree 54개 비절단, Actions artifacts 64건 재조회; 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 02:50 KST
- 최신 01:50 체크포인트 우선 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 2790503ba3162ce4033808d089de97c092b28720, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 665722.190 ETH, 관측 12/23 20:11:48.792 KST, 수집 20:11:48.844939 KST. 02:50:07 기준 23898.208초(6시간 38분 18.208초) 경과, 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 851건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51317801219](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51317801219) 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 4회/명목 288회, Schedule Test 5회/288회. 신규 [Schedule Test #51397206868](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51397206868) 12/24 02:41:02 KST success; OI 실행은 아니며 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST. job 158532995038 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치, [저장 커밋 77cf106](https://github.com/changwookseo/eth-cvd-monitor/commit/77cf106ab6b39e0503d01b2d00a2c7f2e648f63a) blob과 main JSON 동일.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12/23 UTC 장애 보고 없음. 개별 예약 공백 원인 미확정; 독립 테스트도 간헐 실행, 근거 없는 수집기/cron 설정 수정 보류. 직전 대비 신규 OI 복구 진척 없음.
- OKX 원시 API 별도 웹 직접 조회 접근 불가, Python urllib 재시도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 독립 원시 HTTP 본문 대조 아님. main git tree 54개 비절단, Actions artifacts 64건 및 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 01:50 KST
- 최신 00:50 체크포인트 우선 확인. main 수집기 6661e379, 워크플로 ecf803ff, JSON 2790503ba3162ce4033808d089de97c092b28720, 보고서 호출 규칙 ef73b0cf 직접 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 665722.190 ETH, 관측 12/23 20:11:48.792 KST, 수집 20:11:48.844939 KST. 01:50:05 기준 20296.208초(5시간 38분 16.208초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 850건), workflow_run 최근 30건, JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51317801219](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51317801219) 이후 신규 OI 실행/저장 없음. 최근 24시간 독립 OI schedule 및 Schedule Test 각각 4회/명목 288회, 5분 연속 갱신 미충족. 12/24 01:40~01:41 KST 기존 다른 파생 후보 워크플로 2건 자동 성공은 OI 성공 또는 순차 복구 진척으로 간주하지 않음. 보조 workflow_run 최신 11/26 08:14:48 KST. job 158532995038 전 단계 success, 실제 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치; [저장 커밋 77cf106](https://github.com/changwookseo/eth-cvd-monitor/commit/77cf106ab6b39e0503d01b2d00a2c7f2e648f63a) JSON blob과 main JSON blob 동일.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상 및 12/23 UTC 장애 보고 없음. 개별 저장소 예약 공백 원인 미확정. 직전 대비 OI 신규 복구 진척 없음. 수집기는 실행 시 정상 저장하고 비정각 cron 사용 중이므로 근거 없는 코드/예약 설정 수정 보류. 현 커넥터는 독립 workflow dispatch 및 Secret 쓰기를 제공하지 않음.
- OKX 원시 API 별도 웹 직접 조회 접근 불가, Python urllib 독립 조회도 DNS 오류(Temporary failure in name resolution). 파싱 로그는 별도 원시 HTTP 본문 대조 아님. main git tree 54개 비절단, Actions artifacts 64건 및 이름 확인: 최신 완성 ESI2 보고서 산출물 미확인; 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-24 00:50 KST
- 최신 12/23 23:50 체크포인트 우선 확인. main 수집기 6661e379, 워크플로 ecf803ff, JSON 2790503ba3162ce4033808d089de97c092b28720, 보고서 호출 규칙 ef73b0cf 직접 재조회; 모두 동일. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 665722.190 ETH, 관측 12/23 20:11:48.792 KST, 수집 20:11:48.844939 KST. 12/24 00:50:05 기준 16696.208초(4시간 38분 16.208초) 경과, 300초 신선도 미충족, 최신값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 848건), workflow_run 최근 30건, JSON 저장 커밋 5건 재조회. 최신 독립 [OI schedule #51317801219](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51317801219) 12/23 20:11:36 KST 이후 신규 실행/저장 없음. 최근 24시간 독립 OI schedule 4회/명목 288회, 독립 Schedule Test 4회/288회. 5분 연속 갱신 미충족. 보조 workflow_run 최신 11/26 08:14:48 KST. job 158532995038 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치, [저장 커밋 77cf106](https://github.com/changwookseo/eth-cvd-monitor/commit/77cf106ab6b39e0503d01b2d00a2c7f2e648f63a) JSON blob과 main JSON blob 일치.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12/23 UTC 장애 보고 없음. 공식 문서 https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule 의 예약 지연/누락 가능성은 일반 설명이며 개별 저장소 원인 입증이 아님. 직전 대비 신규 복구 진척 없음. 근거 없는 코드/예약 설정 변경 보류.
- OKX 공개 원시 HTTP API 직접 재조회: 웹 도구 접근 불가, 별도 Python urllib 호출 DNS 오류(Temporary failure in name resolution). 파싱 로그와 독립 원시 HTTP 본문 대조 구분. main git tree 54개 비절단, Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인; 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 23:50 KST
- 최신 22:50 체크포인트 먼저 읽음. main 수집기 6661e379, 워크플로 ecf803ff, JSON 2790503ba3162ce4033808d089de97c092b28720, 보고서 호출 규칙 ef73b0cf 재조회; 변경 없음. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 665722.190 ETH, 관측 20:11:48.792 KST, 수집 20:11:48.844939 KST. 23:50:06 기준 13097.208초(3시간 38분 17.208초) 경과. 300초 신선도 미충족, 현재값 사용 금지; Binance/전체 시장 OI 아님.
- workflow #398939455 active; main schedule 최근 100건(전체 848건), workflow_run 최근 30건, JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51317801219](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51317801219) 20:11:36 KST 이후 신규 실행/저장 없음. 최근 24시간 독립 OI schedule 4회/명목 288회, Schedule Test 4회/288회. 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST. job 158532995038 전 단계 success, 실제 원문 PASS/STORED 및 파싱 JSON 13/13 필드 일치, [저장 커밋 77cf106](https://github.com/changwookseo/eth-cvd-monitor/commit/77cf106ab6b39e0503d01b2d00a2c7f2e648f63a) blob과 main JSON blob 직접 대조 일치.
- GitHub 공식 https://www.githubstatus.com/ 재조회: Actions 정상, 12/23 UTC 장애 보고 없음. 정확한 예약 공백 원인은 미확정. 직전 진단 대비 신규 진척 없음; 원인 근거 없는 코드/예약 설정 변경 보류.
- OKX 원시 API https://www.okx.com/api/v5/public/open-interest?instType=SWAP&instId=ETH-USDT-SWAP 웹 직접 조회 재시도 접근 불가; 파싱 로그와 별도 원시 HTTP 응답을 구분. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인; 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록은 이전 체크포인트 기준(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 22:50 KST
- 최신 21:50 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(2790503ba3162ce4033808d089de97c092b28720), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 665722.190 ETH, 관측 20:11:48.792 KST, 수집 20:11:48.844939 KST. 22:50:05 기준 9496.208초(2시간 38분 16.208초) 경과. 신규 관측 없음, 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active, main schedule 최근 100건(전체 848건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 재조회. 최신 [OI schedule #51317801219](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51317801219) 20:11:36 KST 이후 신규 실행/저장 없음. job 158532995038 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13/13 필드 프로그램 대조 일치, [저장 커밋 77cf106](https://github.com/changwookseo/eth-cvd-monitor/commit/77cf106ab6b39e0503d01b2d00a2c7f2e648f63a) blob과 main JSON 일치. 최근 24시간 독립 OI schedule 4회 success/명목 288회; Schedule Test도 4회/288회. 보조 workflow_run 최신 11월 26일 08:14:48 KST. 연속 5분 갱신 미충족.
- 신규 진단: 최근 독립 OI schedule 10건 모두 completed/success, run_started_at~updated_at 차이 14~21초, 인접 생성 간격 중앙값 385.17분, 최소 244.17분. 동일 표본 크기의 독립 Schedule Test도 10/10 success, 실행 시작~갱신 차이 8~28초, 인접 생성 간격 중앙값 386.20분. 관측된 정상 완료 실행의 장시간 점유나 OI concurrency 중첩으로 수시간 공백을 설명할 근거 없음. 두 독립 워크플로의 공통 예약 경로 문제가 더 유력하나 정확한 원인은 미확정. GitHub 공식 https://www.githubstatus.com/ Actions 정상 및 12/23 UTC 장애 보고 없음. 공식 문서 https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule 는 부하 시 지연·누락 가능성을 명시. https://owlerter.com/github-actions-schedules (12:17 UTC 갱신, 공개 워크플로 215개) 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 22/27 시작. 공개 표본은 개별 저장소 원인 증거가 아님. 근거 없는 수집기/예약 설정 변경 보류.
- OKX 공개 원시 HTTP API 별도 웹 조회 재시도 접근 불가; 파싱 로그는 독립 원시 HTTP 본문 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 확인: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증. 신선도 제한 유지.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 21:50 KST
- 최신 20:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(2790503ba3162ce4033808d089de97c092b28720), 보고서 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 665722.190 ETH, 관측 20:11:48.792 KST, 수집 20:11:48.844939 KST. 21:50:08 기준 5899.208초(1시간 38분 19.208초) 경과. 신규 관측 없음; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 848건), workflow_run 최근 30건, OI JSON 저장 커밋 5건 직접 재조회. 최신 독립 [OI schedule #51317801219](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51317801219) 20:11:36 KST 이후 신규 실행/저장 없음. job 158532995038 전 단계 success, 실제 원문 PASS/STORED 및 파싱 출력 JSON 13/13 필드 프로그램 대조 일치; [저장 커밋 77cf106](https://github.com/changwookseo/eth-cvd-monitor/commit/77cf106ab6b39e0503d01b2d00a2c7f2e648f63a) JSON blob과 main JSON 일치. 최근 24시간(12/22 21:50:08~12/23 21:50:08 KST) 독립 OI schedule 4회 success / 명목 288회, 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST.
- 추가 비교: 동일 24시간에 독립 Schedule Test(시간 출력만 수행; cron 7-59/5)도 4회 성공/명목 288회, OI(cron 2-59/5)도 4회 성공/288회(각 1.39%); 두 워크플로 모두 비정각 설정. 다른 기존 파생 후보 schedule도 각 4회 성공하였으나 순차 복구 진척으로 인정하지 않음. 수집 로직에 의존하지 않는 테스트에서도 동일한 낮은 실행 빈도가 관측됨. 정확한 원인은 미확정. GitHub 공식 문서 https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule 에서 부하 시 지연·일부 예약 누락 가능성 명시, https://www.githubstatus.com/ Actions 정상 및 12/23 UTC 장애 보고 없음. https://owlerter.com/github-actions-schedules (11:17 UTC 갱신, 공개 표본 215개) 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 23/24 시작; 개별 저장소 원인 증거는 아님. 근거 없는 수집기 변경 보류.
- OKX 공개 원시 HTTP API 별도 웹 직접 조회 재시도 접근 불가. 파싱 로그는 독립 원시 HTTP 본문 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인; 실측 반영 미검증. 신선도 제한 유지.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 20:50 KST
- 최신 19:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(2790503ba3162ce4033808d089de97c092b28720), 보고서 호출 규칙(ef73b0cf) 재조회. **신규 OKX ETH-USDT-SWAP 단일 거래소 OI 665722.190 ETH**, 관측 20:11:48.792 KST, 수집 20:11:48.844939 KST, 이전 658197.395 ETH 대비 +1.14324%. 직전 관측과 26379.5초(7시간 19분 39.5초) 간격. 20:50:06 기준 2297.208초(38분 17.208초) 경과; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 848건), workflow_run 최근 30건, JSON 커밋 5건 조회. 신규 독립 [OI schedule #51317801219](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51317801219) 20:11:36 KST 시작, success. job 158532995038 전 단계 success, 원문 실제 PASS/STORED, 출력 JSON 13/13 필드 프로그램 대조 일치, [저장 커밋 77cf106](https://github.com/changwookseo/eth-cvd-monitor/commit/77cf106ab6b39e0503d01b2d00a2c7f2e648f63a) blob과 main JSON blob 일치. 최근 24시간 독립 OI schedule 5회 success / 명목 288회, 5분 연속 갱신 미충족. 개별 workflow 실행 목록 endpoint는 커넥터 허용 범위 밖이라 전체 schedule 목록에서 경로별 선별. 보조 workflow_run 최신 11월 26일 08:14:48 KST, 신규 없음. 수집기 자체 실행 시 정상 저장 확인, 예약 공백 원인 미확정으로 근거 없는 코드 변경 보류.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12월 23일 UTC 장애 보고 없음. https://owlerter.com/github-actions-schedules (10:17 UTC 갱신, 공개 표본 215개): 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 29/31 시작. 개별 저장소 예약 공백 원인 증거는 아님.
- OKX 공개 원시 HTTP API 별도 웹 조회 재시도 접근 불가; 파싱 로그는 별도 원시 응답 대조가 아님. main git tree 54개 비절단, Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증. 신선도 제한 유지.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 19:50 KST
- 18:50 최신 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(7965703f628fb6b0a3f0b06eb5684566df73ac2f), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 658197.395 ETH, 관측 12:52:09.292 KST, 수집 12:52:09.345345 KST. 19:50:05 기준 25075.708초(6시간 57분 55.708초) 경과. 300초 신선도 미충족, 최신값 사용 금지. Binance OI/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 847건), workflow_run 최근 30건, OI JSON 커밋 5건 재조회. 최근 24시간 독립 OI schedule 4회 success / 명목 288회; 5분 연속 갱신 미충족. 최신 [OI schedule #51241565195](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51241565195) 이후 신규 OI 실행/저장 없음. job 158279016389 실제 로그 PASS/STORED, 파싱 JSON 13/13 필드 프로그램 대조 일치, 저장 커밋 3c5338a00bec1c32e3a9e7301357f30de23c32cf와 main JSON blob 일치. 보조 workflow_run 최신 11월 26일 08:14:48 KST.
- 신규 확인: [Schedule Test #51313775509](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51313775509) 19:50:35 KST 독립 schedule 시작, 19:50:43 KST success. 이전 테스트 12:32:03 KST 이후 신규 성공이나 OI 갱신 없음. 전체 저장소 예약 중단 아님. 기존 펀딩 및 선물 CVD 후보 실행은 OI 성공이나 순차 복구 진척으로 계산하지 않음. 외부 Cron 공급 중단과 독립 OI 예약 공백의 직접 원인은 미확정. 기존 코드 실행 시 정상 저장 및 비정각 cron 확인되어 근거 없는 수정 보류.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12월 23일 UTC 보고 장애 없음. https://owlerter.com/github-actions-schedules 09:17 UTC 갱신 공개 표본 215개: 최근 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 22/23 시작(1 대기). 공개 표본은 개별 저장소 장애 원인의 직접 증거 아님.
- 별도 OKX 원시 HTTP API 웹 직접 조회 재시도 접근 불가. 실행 파싱 로그는 독립 원시 HTTP 본문 대조가 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증. 신선도 제한 유지.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 18:50 KST
- 최신 17:50 체크포인트를 먼저 읽고 main 수집기(6661e379), 워크플로(ecf803ff), JSON(7965703f628fb6b0a3f0b06eb5684566df73ac2f), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 658197.395 ETH, 관측 12:52:09.292 KST, 수집 12:52:09.345345 KST. 18:50:05 기준 21475.708초(5시간 57분 55.708초) 경과. 300초 신선도 미충족, 현재값 사용 금지. Binance OI 또는 전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 846건), workflow_run 최근 30건, OI JSON 커밋 5건 재조회. 최신 독립 [OI schedule #51241565195](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51241565195) 이후 신규 OI 실행/저장 없음. 최근 24시간 OI 독립 schedule 4회 success / 명목 288회; 5분 연속 갱신 미충족. job 158279016389 실제 로그 PASS/STORED, 출력 JSON 13/13 필드 프로그램 대조 일치; 저장 커밋 3c5338a00bec1c32e3a9e7301357f30de23c32cf의 JSON blob과 main blob 일치. 보조 workflow_run 최신 11월 26일 08:14:48 KST. 기존 다른 파생 워크플로 18:13~18:14 KST schedule 실행은 OI 성공 및 순차 복구 진입으로 계산하지 않음.
- **신규 원인 단서:** 이전 체크포인트에서 미확정이었던 11월 26일 08:12:20 KST [Binance Spot CVD #45719511592](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45719511592), job 139573994929의 실제 원문 로그를 확인. 08:14:43 KST 메시지: "Binance collection failed; previous state preserved: Page cap reached; refusing incomplete update", exit 1. 해당 실패는 페이지 수 제한으로 불완전한 수집 결과 저장을 거부한 것이 직접 원인임. 이는 이후 외부 dispatch 중단이나 OKX 독립 schedule 공백의 원인 확정을 의미하지 않음. 외부 Cron 서비스 상태·자격증명은 직접 미검증. 기존 현물 CVD 로직과 페이지 제한 변경하지 않음.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12월 23일 UTC 보고 장애 없음. https://owlerter.com/github-actions-schedules 공개 표본 215개(08:17 UTC 갱신): 최근 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 29/32 시작. 공개 통계는 개별 저장소 장애의 직접 증거 아님. 이미 비정각 cron 사용, 수집기 실행 시 정상 저장 확인되어 근거 없는 수정 보류.
- 별도 OKX 원시 HTTP API 독립 웹 조회 재시도 접근 불가. 파싱 로그는 별도 원시 본문 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증. 신선도 제한 유지.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 17:50 KST
- 최신 16:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(7965703f628fb6b0a3f0b06eb5684566df73ac2f), 보고서 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 658197.395 ETH, 관측 12:52:09.292 KST, 수집 12:52:09.345345 KST. 17:50:04 기준 17874.708초(4시간 57분 54.708초) 경과, 300초 신선도 미충족. Binance/전체 시장 OI 아님, 현재값 사용 금지.
- workflow #398939455 active. main schedule 100건(전체 844건), workflow_run 30건, 전체 main 30건, JSON 커밋 5건 재조회. 최신 독립 [OI schedule #51241565195](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51241565195) 이후 신규 실행/JSON 갱신 없음. job 158279016389 모든 단계 success, 실제 로그 PASS/STORED, 파싱 JSON 13/13 필드 main JSON과 프로그램 대조 일치, 저장 커밋 3c5338a00bec1c32e3a9e7301357f30de23c32cf의 JSON blob과 main blob 일치. 최근 24시간 OI 독립 schedule 4회 success / 명목 288회, 연속 5분 자동 갱신 미충족. Schedule Test 최신 12:32:03 KST.
- 신규 진단: main event=workflow_dispatch 최근 100건(전체 응답 total_count 2500)에서 최신 외부/수동 dispatch는 [Binance Spot CVD #45719511592](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45719511592), 11월 26일 08:12:20 KST failure; job 139573994929의 Calculate Binance CVD 단계 failure(exit 1), 저장 skipped. 실패 원인 미확정. 직후 마지막 OKX 보조 workflow_run #45719842026은 11월 26일 08:14:48 KST success. 이후 조회된 dispatch 및 보조 workflow_run 신규 실행 없음. ETH Live OI #398911458 및 Binance Spot CVD #396511588 모두 active. 외부 dispatch 공급 중단과 보조 경로 공백의 시점 일치 확인; 외부 서비스 자체 상태·자격증명 및 직접 인과관계는 미검증. 기존 현물 CVD 수정하지 않음.
- GitHub 공식 https://www.githubstatus.com/ Actions 정상, 12월 23일 UTC 보고된 장애 없음. https://owlerter.com/github-actions-schedules 공개 표본 215개(07:17 UTC 갱신): 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 34/34 시작. GitHub 공식 문서 https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 는 고부하 시 예약 실행 지연/누락 가능성을 명시하나 개별 저장소 원인은 미확정. 수집기 및 비정각 cron 근거 없는 수정 보류.
- OKX 원시 HTTP API 독립 웹 조회 재시도 접근 불가. job 파싱 출력은 독립 원시 응답 본문 대조 아님. main git tree 54개 비절단, Actions artifacts 64건 재조회 결과 최신 완성 ESI2 보고서 산출물 미확인; 실측 반영 미검증. 신선도 제한 유지.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 16:50 KST
- 최신 15:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(7965703f628fb6b0a3f0b06eb5684566df73ac2f), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 658197.395 ETH, 관측 12:52:09.292 KST, 수집 12:52:09.345345 KST. 16:50:05 기준 14275.708초(3시간 57분 55.708초) 경과; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 844건), workflow_run 최근 30건, 전체 main 최근 100건, JSON 파일 커밋 5건 직접 조회. 최신 독립 [OI schedule #51241565195](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51241565195) 이후 신규 OI 실행/JSON 갱신 없음. job 158279016389 전체 단계 success, 원문 PASS/STORED, 파싱 JSON 13/13 필드 프로그램 대조 일치, 저장 커밋 3c5338a00bec1c32e3a9e7301357f30de23c32cf는 OI JSON만 변경했고 해당 blob이 main과 일치. 최근 24시간 독립 OI schedule 4회 success / 명목 288회(1.39% 시작 확인, 개별 슬롯 누락 확정 아님); 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST. Schedule Test 최신 12:32:03 KST.
- 보조 트리거 추가 점검: ETH Live OI(#398911458), Binance Spot CVD(#396511588) 양쪽 workflow 상태는 active이나 main 전체 최근 100건(12월 18일 23:10:27 KST 이후 조회 범위)에 양쪽 실행이 나타나지 않음. workflow별 실행 목록 및 전체 workflow 목록 엔드포인트는 커넥터 제한으로 조회 불가. 보조 트리거도 현재 연속성 회복 증거 없음; 원인 미확정. 수집기 및 비정각 cron의 근거 없는 수정 보류.
- https://www.githubstatus.com/ Actions 정상, 12월 23일 UTC 보고된 장애 없음. https://owlerter.com/github-actions-schedules 12월 23일 07:17 UTC 갱신 공개 표본 215개: 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 34/34 시작. 공개 표본은 해당 저장소 장애의 직접 증거 아님.
- OKX 원시 HTTP API 독립 웹 조회 재시도 접근 불가. job 파싱 출력은 독립 원시 HTTP 본문 대조 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실측 반영 미검증. 호출 규칙 신선도 제한 유지.
- 추가 실질 복구 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 15:50 KST
- 최신 14:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(7965703f628fb6b0a3f0b06eb5684566df73ac2f), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 658197.395 ETH, 관측 12:52:09.292 KST, 수집 12:52:09.345345 KST. 15:50:05 기준 10675.708초(2시간 57분 55.708초) 경과; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 844건), workflow_run 최근 30건, JSON 파일 커밋 5건 재조회. 최신 [OI schedule #51241565195](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51241565195) 이후 신규 OI 실행/JSON 갱신 없음. job 158279016389 전체 단계 success, 원문 PASS/STORED, 출력 JSON 13/13 필드 프로그램 대조 일치, 저장 커밋 3c5338a00bec1c32e3a9e7301357f30de23c32cf는 OI JSON만 변경했고 해당 blob이 main과 일치. 최근 24시간 독립 OI schedule 4회 success / 명목 288회(1.39% 시작 확인, 개별 슬롯 누락 확정 아님); 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST, Schedule Test 최신 12:32:03 KST. 직전 14:50:32 KST 기술지표 schedule #51259933067은 success로 종결 확인; 저장소 전체 예약 중단은 아님.
- https://www.githubstatus.com/ Actions 정상, 12월 23일 보고된 장애 없음. https://owlerter.com/github-actions-schedules 12월 23일 05:17 UTC 갱신 공개 표본 215개: 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 44/44 시작. 공개 표본은 저장소 개별 장애의 직접 증거 아님. 실행 시 수집·저장 정상, 이미 비정각 cron이므로 근거 없는 코드/예약 설정 수정 보류. 정확한 원인 미확정.
- OKX 원시 HTTP API 독립 웹 조회 재시도 접근 불가; job 파싱 출력은 독립 원시 HTTP 본문 대조 아님. main git tree 54개 비절단, Actions artifacts 64건 재조회 결과 최신 완성 ESI2 보고서 산출물 미확인; 실측 반영 미검증. 호출 규칙의 신선도 제한 유지.
- 실질 추가 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 14:50 KST
- 최신 13:50 체크포인트를 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(7965703f628fb6b0a3f0b06eb5684566df73ac2f), 보고서 호출 규칙(ef73b0cf), Schedule Test(92e9a17c) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 658197.395 ETH, 관측 12:52:09.292 KST, 수집 12:52:09.345345 KST. 14:50:05 기준 7075.708초(1시간 57분 55.708초) 경과; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 843건), workflow_run 최근 30건, 전체 main 최근 30건, JSON 커밋 5건 직접 재조회. [OI schedule #51241565195](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51241565195) 이후 신규 OI 실행·JSON 갱신 없음. job 158279016389 전체 단계 success, 원문 PASS/STORED 및 출력 JSON 13/13 필드 프로그램 대조 일치, 저장 커밋 3c5338a00bec1c32e3a9e7301357f30de23c32cf와 main의 JSON blob 일치. 최근 24시간 독립 OI schedule 4회 success / 명목 288회(1.39% 시작 확인, 개별 슬롯 누락 확정 아님), 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST. 독립 Schedule Test 최신 12:32:03 KST. 추가 조회에서 main 기술지표 schedule #51259933067 14:50:32 KST 시작(조회시 결론 미정) 확인: 저장소 전체 예약 중단은 아님. OI와 Schedule Test 최근 실행 actor/triggering_actor 모두 changwookseo로 확인, 계정 정지 증거 없음(계정 상태 자체 직접 검증은 아님).
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 12월 23일 04:17 UTC 갱신 공개 표본 215개, 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 54/57 시작(3 대기). 공개 통계는 저장소 개별 장애의 직접 증거 아님. 실행 시 수집·저장이 정상이며 이미 비정각 cron이므로 근거 없는 수집기 및 예약 설정 수정 보류. 정확한 예약 공백 원인 미확정.
- OKX 원시 HTTP API 독립 웹 조회 재시도 접근 불가. 원문 job 파싱 출력은 독립 원시 HTTP 본문 대조가 아님. main git tree 54개 비절단 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인; 실측 반영 미검증. 보고서 신선도 제한 유지.
- 실질적인 추가 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 13:50 KST
- 최신 12:50 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(7965703f628fb6b0a3f0b06eb5684566df73ac2f), 보고서 호출 규칙(ef73b0cf), 검증 계약(51128569), Schedule Test(92e9a17c) 직접 재조회.
- 신규 독립 [schedule #51241565195](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51241565195) 12:51:56 KST success. OKX ETH-USDT-SWAP 단일 거래소 OI 658197.395 ETH, 관측 12:52:09.292 KST, 수집 12:52:09.345345 KST, 직전 641026.050 ETH 대비 +2.6787%. Binance/전체 시장 OI 아님. 13:50:05 기준 3475.708초(57분 55.708초) 경과; 300초 신선도 미충족, 현재값 사용 금지. 두 관측 사이 14650.253초(4시간 4분 10.253초) 공백.
- job 158279016389 전체 단계 success, 실제 원문 PASS/STORED 및 출력 JSON 13/13 필드 main JSON과 프로그램 대조 일치. [저장 커밋 3c5338a](https://github.com/changwookseo/eth-cvd-monitor/commit/3c5338a00bec1c32e3a9e7301357f30de23c32cf)는 OI JSON만 변경하며 커밋 시점 blob과 main blob 일치. workflow #398939455 active. main schedule 최근 100건(전체 843건), workflow_run 30건, 전체 main 30건, JSON 커밋 5건 확인. 최근 24시간 독립 OI schedule 4회 success / 명목 288회(1.39% 시작 확인, 개별 슬롯 누락 확정 아님), 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST. Schedule Test 최신 12:32:03 KST.
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 12월 23일 03:17 UTC 갱신 공개 표본 215개, 24시간 지연 중앙값 6분, 15분 초과 14%, 최근 3시간 47/53 시작(6 대기). 해당 저장소 장애의 직접 증거는 아님. 실행 자체 정상이고 예약 간격만 크게 벌어져 수집기 수정 보류. 정확한 원인 미확정.
- OKX 원시 HTTP API 독립 웹 조회 재시도 접근 불가; job 파싱 출력은 독립 원시 HTTP 응답 대조가 아님. main git tree 54개 비절단 및 Actions artifacts 64건 확인: 최신 완성 ESI2 보고서 산출물 미확인; 실제 실측 반영 미검증. 보고서 정본·호출 규칙·신선도 제한 유지.
- OI 전체 게이트 미통과; 기존 펀딩비/선물 CVD 워크플로의 목록상 자동 실행은 이번 순차 복구 진입 또는 전체 게이트 통과로 인정하지 않음. 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 12:50 KST
- 최신 11:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(09e05c64dcb02d80a103f6f96582a4ca79f50413), 보고서 호출 규칙(ef73b0cf), Schedule Test(92e9a17c) 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 641026.050 ETH, 관측 08:47:59.039 KST, 수집 08:47:59.117549 KST. 12:50:05 기준 14525.961초(4시간 2분 5.961초) 경과; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 842건), main workflow_run 최근 30건, main 및 전체 최근 30건, OI JSON 커밋 5건 직접 조회. 최신 독립 [#51201279627](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51201279627) 이후 신규 OI 실행 및 JSON 갱신 없음. job 158144704124 모든 단계 success, 원문 PASS/STORED 및 파싱 JSON 13개 필드 프로그램 대조 13/13 일치; 저장 커밋 ff2ce8bfbfbb328855eca8e1f62489b2087d0dc6의 JSON blob도 main과 일치. 최근 24시간 OI 독립 schedule 4회 success / 명목 288회(1.39% 시작 확인, 개별 슬롯 누락 확정 아님), 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST.
- 신규 독립 [Schedule Test #51238493820](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51238493820) 12:32:03 KST success, 최근 24시간 5회로 증가. 그러나 OI는 해당 시각에도 갱신되지 않음. main 전체 예약 중단은 아니며 OI 예약 실행 공백의 정확한 원인은 미확정. GitHub 공식 문서상 부하 시 예약 지연 및 누락 가능(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows); 이미 비정각 cron이며 수집/저장 성공 기록이 있어 근거 없는 수집기 변경 보류.
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 12월 23일 02:17 UTC 공개 표본 215개, 24시간 지연 중앙값 6분, 15분 초과 14%, 최근 3시간 85/88 시작(3 대기). 공개 표본은 저장소 개별 장애의 직접 증거 아님.
- 정확한 OKX 원시 HTTP API 독립 웹 조회 재시도 접근 불가; 원문 job 파싱 결과는 독립 원시 HTTP 응답 대조가 아님. main 전체 git tree 비절단 확인 및 Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실제 실측 반영 미검증. 보고서 호출 규칙 신선도 제한 유지.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 11:50 KST
- 최신 10:50 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(09e05c64dcb02d80a103f6f96582a4ca79f50413), 보고서 호출 규칙(ef73b0cf), Schedule Test(92e9a17c) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 641026.050 ETH, 관측 08:47:59.039 KST, 수집 08:47:59.117549 KST. 11:50:06 기준 10926.961초(3시간 2분 6.961초) 경과; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 841건), main workflow_run 최근 30건, 저장소 전체 최근 30건, JSON 커밋 5건 직접 조회. 최신 독립 [#51201279627](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51201279627) 이후 신규 OI 자동 실행 및 JSON 갱신 없음. job 158144704124 전체 단계 success, 원문 PASS/STORED, 파싱 JSON 13개 필드 프로그램 대조 일치; 저장 커밋 ff2ce8bfbfbb328855eca8e1f62489b2087d0dc6의 JSON blob도 main과 일치. 최근 24시간 독립 schedule 4회 success / 명목 288회(1.39% 시작 확인, 개별 슬롯 누락 확정 아님), 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST.
- **추가 원인 범위 검증:** 최근 OI 독립 schedule 20건(12월 19일 07:43:52~23일 08:47:46 KST) 각각과 조회 범위 내 단순 echo/date Schedule Test 최근접 실행 시각의 절대차를 계산: 18/20건(90%)이 10분 이내, 중앙값 3분 8초, 최대 39분 34초. 최근 24시간 독립 테스트 역시 4회. 두 워크플로의 예약 실행 집중 현상을 수치로 확인했으며 OI API 또는 코드 단독 원인으로 보기 어렵다는 추가 근거. 인과관계 및 정확한 예약 장애 원인은 미확정. 실행 시 수집·저장이 성공하고 이미 비정각 cron과 보조 트리거가 있으므로 근거 없는 수정 보류.
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 공개 표본은 12월 23일 01:17 UTC 갱신 그대로(215개, 24시간 지연 중앙값 6분, 15분 초과 14%, 최근 3시간 70/71 시작). 직전과 동일한 공개 표본이며 저장소 개별 장애의 직접 증거 아님. https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax 최소 예약 간격 5분.
- 정확한 OKX 원시 HTTP API 독립 웹 조회 재시도 접근 불가; 원문 job의 파싱 JSON은 독립 원시 HTTP 본문 대조가 아님. main 전체 git tree 비절단 확인, Actions artifacts 64건 재조회: 최신 완성 ESI2 보고서 산출물 미확인, 실제 실측 반영 미검증. 호출 규칙의 신선도 제한 유지.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 10:50 KST
- 09:50 최신 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(09e05c64dcb02d80a103f6f96582a4ca79f50413), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 641026.050 ETH, 관측 08:47:59.039 KST, 수집 08:47:59.117549 KST. 10:50:07 기준 7327.961초(2시간 2분 7.961초) 경과; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. 저장소 및 main schedule 최근 100건(전체 839건), workflow_run 최근 30건, 전체 최근 30건, JSON 파일 커밋 5건 직접 조회. 최신 독립 [#51201279627](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51201279627) 08:47:46 KST success 이후 신규 실행 및 JSON 갱신 없음. job 158144704124 모든 단계 success, 원문 PASS/STORED, 파싱 JSON 13개 필드 프로그램 대조 일치. 저장 커밋 ff2ce8bfbfbb328855eca8e1f62489b2087d0dc6의 JSON blob도 main과 동일. 최근 24시간 독립 schedule 4회 success / 명목 288회(1.39% 시작 확인, 개별 슬롯 누락 확정 아님), 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST.
- 추가 대조: main의 별도 [Schedule Test](https://github.com/changwookseo/eth-cvd-monitor/blob/main/.github/workflows/schedule-test.yml)는 cron '7-59/5 * * * *', echo/date만 실행하는 독립 테스트임에도 최근 24시간 schedule 4건만 확인(최근 [#51197196902](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51197196902) 08:24:55 KST success). OI와 동일하게 장시간 예약 공백이 발생하여 OI 수집 코드나 API 자체만의 문제일 가능성은 낮아짐. 정확한 플랫폼/저장소 예약 장애 원인은 미확정. 별도 테스트 및 OI 워크플로 수정 보류.
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 12월 23일 01:17 UTC 표본 215개, 24시간 지연 중앙값 6분, 15분 초과 14%, 최근 3시간 70/71 시작. https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax 최소 예약 간격 5분. 공개 통계는 해당 저장소 장애 원인의 직접 증거 아님.
- 정확한 OKX 원시 HTTP API 독립 웹 조회 재시도 접근 실패. job 파싱 출력은 원시 HTTP 본문 대조가 아님. main 전체 git tree 비절단 확인 및 Actions artifacts 64건 이름 재조회: 최신 완성 ESI2 보고서 산출물 미확인; 실제 최신 실측 반영 미검증. 보고서 정본의 신선도 제한 유지.
- 실질적인 수집 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 09:50 KST
- 최신 08:50 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(09e05c64dcb02d80a103f6f96582a4ca79f50413), 보고서 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 641026.050 ETH, 관측 08:47:59.039 KST, 수집 08:47:59.117549 KST. 09:50:06 기준 3726.961초(1시간 2분 6.961초) 경과; 직전 시점 신선도 충족에서 다시 300초 기준 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 839건), workflow_run 최근 30건, 저장소 전체 최근 30건 및 OI 파일 커밋 5건 재조회. 최신 독립 [#51201279627](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51201279627) 08:47:46 KST success 이후 신규 실행·JSON 갱신 없음. job 158144704124 모든 단계 success, 원문 PASS/STORED 및 파싱 JSON 13개 필드 프로그램 대조 일치; 저장 커밋 ff2ce8bfbfbb328855eca8e1f62489b2087d0dc6의 JSON blob도 main과 일치. 최근 24시간 독립 schedule 4건 success(명목 288회 대비 1.39% 시작 확인; 개별 슬롯 누락 확정 아님); 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST. 최근 연구 브랜치 dispatch #51212230539(09:50:02 KST) 등은 main 보조 실행으로 인정하지 않음.
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 12월 22일 23:17 UTC 공개 표본 215개, 24시간 지연 중앙값 6분, 15분 초과 14%, 최근 3시간 21/21 시작. 본 저장소 OI 장시간 공백 원인 미확정. 이미 비정각 cron 및 보조 트리거 존재, 실행 시 수집·저장 성공으로 근거 없는 변경 보류.
- 정확한 OKX 원시 HTTP API 독립 웹 조회 재시도 접근 실패. job 파싱 출력은 독립 원시 HTTP 본문 대조 아님. Actions artifacts 64건 이름상 ESI2 완성 보고서 미확인. 추가로 main 전체 git tree(비절단) 보고서/ESI2 관련 경로 확인: 정본·호출 규칙·검증 계약·상태 문서만 확인, 최신 완성 보고서 산출물 확인되지 않음. 실제 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 08:50 KST
- 최신 07:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(09e05c64dcb02d80a103f6f96582a4ca79f50413), 보고서 호출 규칙(ef73b0cf) 직접 재조회. **신규 OKX ETH-USDT-SWAP 단일 거래소 OI 641026.050 ETH**, 관측 08:47:59.039 KST, 수집 08:47:59.117549 KST. 08:50:04 기준 124.961초 경과로 300초 신선도 기준 이번 시점 충족. Binance/전체 시장 OI 아님. 직전 04:00:48.799 관측과 17230.240초(4시간 47분 10.240초) 공백, 5분 연속 갱신 미충족.
- workflow #398939455 active. 저장소 schedule 최근 100건(전체 839건), 전체 최근 30건, workflow_run 최근 30건, OI 파일 커밋 5건 조회. 신규 main 독립 [#51201279627](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51201279627) 08:47:46 KST success, job 158144704124 전 단계 success. 원문 PASS/STORED와 파싱 JSON 13개 필드 전부 main JSON과 프로그램 대조 일치; [저장 커밋 ff2ce8b](https://github.com/changwookseo/eth-cvd-monitor/commit/ff2ce8bfbfbb328855eca8e1f62489b2087d0dc6) 기준 JSON blob도 main과 동일. 최근 24시간 독립 schedule 4회 success(명목 288회 대비 1.39% 시작 확인, 개별 슬롯 누락 확정 아님). 보조 workflow_run 최신은 11월 26일 08:14:48 KST. 
- 추가 확인: 저장소 전체 최신 ETH Live OI dispatch #51201674043(08:50:02 KST), #51200798083(08:45:03 KST)은 **research/eth-esi-3** 브랜치 연구 수집/보고서 실행이며 main Binance Cron importer 실행 아님. main OKX 보조 workflow_run은 branches:[main]으로 제한되어 위 연구 실행을 보조 수집 성공으로 인정하지 않음. 연구 브랜치와 기존 스케줄 변경 및 Secret 우회 없음.
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 12월 22일 22:17 UTC 표본 215개, 최근 24시간 지연 중앙값 6분, 15분 초과 14%, 최근 3시간 14/14 시작. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 및 schedule 공식 문서상 지연/누락 가능; 본 저장소 공백 원인 미확정. 이미 비정각 cron이며 수집 및 저장 성공으로 근거 없는 변경 보류.
- 정확한 OKX 원시 HTTP API 별도 웹 조회 재시도 접근 실패; 파싱 job 로그는 독립 원시 본문 교차검증 아님. Actions artifacts 64건 이름상 ESI2/보고서 미확인; 연구 보고서는 ESI2 정본 산출물 아님. 완성 ESI2 보고서 최신 실측 반영 미검증.
- 신규 실측 수집·저장·시점 신선도 충족 확인은 진척이나 **OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 상태 문서만 갱신하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 07:50 KST
- 최신 06:50 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(46f3b91e0909b505d21e36df56d16e80ae3acffb), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 687835.663 ETH, 관측 04:00:48.799 KST, 수집 04:00:48.862632 KST. 07:50:05 기준 13756.201초(3시간 49분 16.201초) 경과; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 837건), workflow_run 최근 30건, OI 파일 커밋 최근 5건 재조회. 최신 독립 [#51143175412](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51143175412) 04:00:35 KST success 이후 신규 OI 실행 및 JSON 갱신 없음. job 157943974945 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13개 필드 프로그램 대조 전부 일치. 마지막 저장 커밋 e46535a87452fa3ebd95805a958632f9bde3a4c4. 최근 24시간 독립 schedule 4건 success(명목 288회 대비 1.39% 시작 확인; 개별 슬롯 누락 확정 아님), 인접 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST. 신규 저장소 전체 목록상 07:29 선물 CVD 후보 및 펀딩비 예약 실행 성공 기록이 존재하나 OI 실행이 아니며 해당 단계 복구 검증이나 진입으로 간주하지 않음.
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 12월 22일 21:17 UTC 공개 표본 215개, 최근 24시간 지연 중앙값 6분, 15분 초과 14%, 최근 3시간 10/10 시작. 해당 저장소 OI 장시간 예약 공백 원인 미확정. 이미 비정각 cron 및 보조 트리거 존재, 실행 시 수집·저장 정상으로 근거 없는 수집기/예약 변경 보류.
- 정확한 OKX 원시 HTTP API 독립 웹 조회 재시도 접근 실패. job 파싱 출력은 독립 원시 응답 대조 아님. Actions artifacts 총 64건 이름상 ESI2/보고서 미확인; 완성 보고서 최신 실측 반영 미검증. 보고서 정본의 신선도 제한 유지.
- 실질 복구 진척 없음. 상태 문서만 갱신. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 06:50 KST
- 05:50 최신 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(46f3b91e0909b505d21e36df56d16e80ae3acffb), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 687835.663 ETH, 관측 04:00:48.799 KST, 수집 04:00:48.862632 KST. 06:50:06 기준 10157.201초(2시간 49분 17.201초) 경과; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- workflow #398939455 active. main schedule 최근 100건(전체 835건), workflow_run 최근 30건, OI 파일 커밋 최근 5건 재조회. 최신 독립 [#51143175412](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51143175412) 04:00:35 KST success 이후 신규 OI 실행·JSON 갱신 없음. job 157943974945 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13개 필드 프로그램 대조 모두 일치. 마지막 저장 커밋 e46535a87452fa3ebd95805a958632f9bde3a4c4. 최근 24시간 독립 schedule 4건 success(명목 288회 대비 1.39% 시작 확인; 개별 슬롯 누락 확정 아님); 인접 5분 연속 갱신 미충족. 보조 workflow_run 최신 11월 26일 08:14:48 KST.
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 12월 22일 20:17 UTC 공개 표본 215개, 최근 24시간 지연 중앙값 6분(직전 7분), 15분 초과 14%, 최근 3시간 6/6 시작. 저장소 OI 공백 원인은 미확정. 공식 문서상 schedule 지연·누락 가능하나 본 저장소의 원인 확정 근거 아님. 비정각 cron 유지, 실행 시 수집·저장 정상으로 근거 없는 수정 보류.
- OKX 원시 HTTP API 독립 웹 조회 재시도 접근 실패. job 파싱 출력은 독립 원시 응답 대조 아님. Actions artifacts 총 64건 이름상 ESI2/보고서 미확인; 완성 보고서 실측 반영 미검증. 보고서 정본의 신선도 제한 유지.
- 실질 복구 진척 없음. 상태 문서만 갱신. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 05:50 KST
- 최신 04:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(46f3b91e0909b505d21e36df56d16e80ae3acffb), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 687835.663 ETH, 관측 04:00:48.799 KST, 수집 04:00:48.862632 KST. 05:50:05 기준 6556.201초(1시간 49분 16.201초) 경과; 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- OI workflow #398939455 active. main schedule 최근 100건(전체 835건), workflow_run 최근 30건, OI 파일 커밋 최근 5건 직접 조회. 최신 독립 [#51143175412](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51143175412) 04:00:35 KST success 이후 신규 OI 실행 및 JSON 갱신 없음. job 157943974945 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13개 필드 프로그램 대조 모두 일치. 마지막 저장 커밋 e46535a87452fa3ebd95805a958632f9bde3a4c4. 최근 24시간 독립 schedule 4건 success(명목 288회 대비 1.39% 시작 확인, 개별 슬롯 누락 확정 아님); 5분 연속 갱신 미충족. 보조 OI workflow_run 최신 11월 26일 08:14:48 KST. 신규 RSI MACD 예약 실행 #51160559631 05:21:52 KST success, 저장소 전체 예약 중단 아님; 기술지표 변경 없음.
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 12월 22일 19:17 UTC 공개 표본 215개, 최근 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 7/7 시작. 본 저장소의 OI 장시간 공백 원인 미확정. 이미 비정각 cron이고 실행 시 수집 및 저장 정상; 근거 없는 변경 보류.
- 정확한 OKX 원시 HTTP API 독립 웹 조회 재시도 접근 실패. job 파싱 출력은 독립 원시 응답 대조 아님. Actions artifacts 총 64건, 이름상 ESI2/보고서 미확인; 완성 보고서 최신 실측 반영 미검증. 보고서 정본의 신선도 제한 유지.
- 실질 복구 진척 없음. 상태 문서만 갱신. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 04:50 KST
- 최신 03:50 체크포인트를 먼저 읽고 main 수집기(6661e379), 워크플로(ecf803ff), JSON(46f3b91e0909b505d21e36df56d16e80ae3acffb), 보고서 호출 규칙(ef73b0cf) 직접 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 687835.663 ETH, 관측 12월 23일 04:00:48.799 KST, 수집 04:00:48.862632 KST. 04:50:05 기준 2956.201초(49분 16.201초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- OI workflow #398939455 active. main 최근 30건, schedule 최근 100건(전체 834건), workflow_run 최근 30건, OI 파일 커밋 최근 5건 직접 조회. 신규 독립 [#51143175412](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51143175412) 04:00:35 KST success. job 157943974945 전 단계 success, 실제 원문 PASS/STORED, 파싱 JSON 13개 필드 프로그램 대조 전부 일치; [저장 커밋 e46535a](https://github.com/changwookseo/eth-cvd-monitor/commit/e46535a87452fa3ebd95805a958632f9bde3a4c4)의 변경 파일은 OI JSON 하나이며 관측시각 및 수치 일치. 이전 독립 실행 #51050851540와 관측 간격 7시간 6분 15.212초, 5분 연속 갱신 미충족. 최근 24시간 독립 schedule 4건 success(명목 288회 대비 1.39% 시작 확인; 개별 슬롯 누락 확정 아님). 보조 workflow_run 최신 11월 26일 08:14:48 KST로 동일.
- https://www.githubstatus.com/ Actions 정상. https://owlerter.com/github-actions-schedules 12월 22일 18:17 UTC 공개 표본 215개, 최근 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 10/11 시작. 저장소 OI 공백 원인 미확정. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 공식 설명상 schedule 지연/누락 가능. 비정각 cron 유지.
- 정확한 OKX 원시 HTTP API 별도 웹 접근 실패, 별도 실행환경 curl DNS 해석 실패. 실행 로그는 파싱 결과로 독립 원시 응답 대조 아님. Actions artifacts 64건 이름상 ESI2/보고서 미확인, 완성 보고서 실측 반영 미검증. 보고서 정본 신선도 제한 유지.
- 신규 실제 자동 실행/저장 확인은 진척이나 연속성 복구 아님. 실행 시 수집·저장 정상이고 예약 공백 원인 미확정으로 근거 없는 수집기/예약 설정 수정 보류, 상태 문서만 갱신. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 03:50 KST
- 최신 02:50 체크포인트를 먼저 읽고 main 수집기(6661e379), 워크플로(ecf803ff), JSON(77f91b349ef4819de8c5c6e44d8beb6a6985cef2), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692120.234 ETH, 관측 12월 22일 20:54:33.587 KST, 수집 20:54:33.665234 KST. 03:50:05 기준 24931.413초(6시간 55분 31.413초) 경과, 300초 신선도 미충족; 현재값 사용 금지. Binance/전체 시장 OI 아님.
- OI workflow #398939455 active. main 전체 최근 30건, schedule 최근 100건(전체 833건), workflow_run 최근 30건, OI 파일 커밋 5건 재조회. 최신 독립 [#51050851540](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51050851540) 이후 OI 신규 실행·JSON 갱신 없음. job 157622296098 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13개 필드 프로그램 대조 모두 일치. 마지막 저장 커밋 78d3ed749d267faada1392c8f3f32c2f2c46f7f1. 최근 24시간 독립 schedule 3건 success(명목 288회 대비 1.04% 시작 확인; 개별 슬롯 누락 확정 아님), 인접 5분 연속 갱신 미충족. 보조 OI workflow_run 최신 11월 26일 08:14:48 KST. 신규 [Schedule Test #51134689971](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51134689971) 03:21:01 KST success; 저장소 전체 예약 정지 아님. 최근 OI schedule actor changwookseo, 동일 actor의 Schedule Test 실행 확인; actor 비활성화로 단정할 근거 없음.
- https://www.githubstatus.com/ Actions 정상, 일부 PR Code Scanning/Quality 장애는 12월 23일 01:43 KST 해결 표시. https://owlerter.com/github-actions-schedules 12월 22일 17:17 UTC 표본 215개, 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 11/11 시작. 해당 저장소 OI 공백 원인 미확정. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 공식 문서상 예약 지연/누락 및 actor 비활성화 가능; 이미 비정각 cron, 최근 동일 actor 정상 실행이 있어 근거 없는 cron 변경 보류.
- 정확한 OKX 원시 HTTP API 별도 웹 조회 재시도 접근 실패. job 파싱 출력은 독립 원시 응답 대조 아님. Actions artifacts 64건 이름상 ESI2/보고서 미확인; 완성 보고서 최신 실측 반영 미검증. 호출 규칙 신선도 제한 유지. 일반 jobs REST 조회는 커넥터 거절(400), 전용 run jobs 조회로 대체 성공.
- 실질 복구 진척 없음. 상태 문서만 갱신; 실행 시 수집·저장 정상으로 확인되어 근거 없는 수집기/예약 변경 보류. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 02:50 KST
- 최신 01:50 체크포인트를 먼저 읽고 main 수집기(6661e379), 워크플로(ecf803ff), JSON(77f91b349ef4819de8c5c6e44d8beb6a6985cef2), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692120.234 ETH, 관측 12월 22일 20:54:33.587 KST, 수집 20:54:33.665234 KST. 02:50:05 기준 21331.413초(5시간 55분 31.413초) 경과, 300초 신선도 미충족, 현재값 사용 금지. Binance/전체 시장 OI 아님.
- OI workflow #398939455 active. main 전체 최근 30건, schedule 최근 100건(전체 832건), workflow_run 최근 30건 및 OI 파일 커밋 5건 조회. 최신 독립 [#51050851540](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51050851540) 이후 신규 OI 실행 및 JSON 갱신 없음. job 157622296098 모든 단계 success, 원문 PASS/STORED 및 JSON 13개 필드의 로그 값 일치 확인. 마지막 저장 커밋 78d3ed749d267faada1392c8f3f32c2f2c46f7f1. 최근 24시간 독립 schedule 4건 success(명목 288회 대비 1.39% 시작 확인; 개별 슬롯 누락 확정 아님); 인접 5분 연속 갱신 미충족. 보조 OI workflow_run 최신 11월 26일 08:14:48 KST.
- 신규 관찰: 저장소 전체 예약 목록에 02:42:38 KST 선물 CVD 후보 #51126337663 및 02:43:46 KST 펀딩비 후보 #51126585417 schedule success 추가. OI 신규 실행은 없음. 저장소 전체 예약 정지 아님. 다른 항목의 단순 목록상 성공은 복구 검증 또는 단계 진입으로 간주하지 않음.
- https://www.githubstatus.com/ 조회 시 Actions 정상. https://owlerter.com/github-actions-schedules 12월 22일 16:17 UTC 공개 표본 215개, 최근 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 11/11 시작. 본 저장소의 장시간 공백 원인 미확정. 정확한 OKX 원시 HTTP API 별도 웹 조회 접근 실패. Actions artifacts 64건 이름상 ESI2/보고서 미확인; 완성 보고서 최신 실측 반영 미검증. 호출 규칙의 신선도 제한 유지.
- 실질 복구 진척 없음. 이미 비정각 cron 및 보조 트리거가 존재하고 실행 시 수집/저장 성공하므로 근거 없는 수집기/예약 설정 변경 보류. 상태 문서만 갱신. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(이번 직접 확인 아님); Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 01:50 KST
- 최신 00:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(77f91b349ef4819de8c5c6e44d8beb6a6985cef2), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692120.234 ETH, 관측 12월 22일 20:54:33.587 KST, 수집 20:54:33.665234 KST; 01:50:05 기준 17731.413초(4시간 55분 31.413초) 경과, 300초 신선도 미충족, 현재값 사용 금지. Binance/시장 전체 OI 아님.
- OI workflow #398939455 active. main 전체 최근 30건, schedule 최근 100건(전체 830건), workflow_run 최근 30건, OI 파일 커밋 최근 5건 재조회. 최신 독립 [#51050851540](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51050851540) 이후 신규 OI 실행/JSON 갱신 없음. job 157622296098 모든 단계 success, 실제 PASS/STORED 및 파싱 JSON 13개 필드 프로그램 대조 일치. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/78d3ed749d267faada1392c8f3f32c2f2c46f7f1) diff와 main 값 및 관측시각 일치. 최근 24시간 독립 schedule 4건 success, 명목 288회 대비 1.39% 시작 확인(개별 슬롯 누락 확정 아님). 인접 5분 연속 갱신 미충족. 최신 보조 workflow_run 11월 26일 08:14:48 KST. 워크플로별 runs 하위 엔드포인트는 커넥터 허용 범위 밖(400); 저장소 전체 runs 조회로 대체.
- 공개 상태 추가 변화: https://www.githubstatus.com/ 12월 22일 16:30 UTC(23일 01:30 KST) 일부 PR Code Scanning/Quality 실행 누락 조사, 16:31 UTC 완화 및 모니터링. 본 OI schedule 공백과 연관성 미확정. https://owlerter.com/github-actions-schedules 12월 22일 15:17 UTC 공개 표본 215개, 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 10건 중 9건 시작, 1 대기. 해당 저장소의 장시간 공백과는 구분.
- 정확한 OKX 원시 HTTP API 별도 웹 접근 재시도 실패. job 파싱 출력은 독립 원시 응답 대조가 아님. Actions artifacts 64건 이름상 ESI2/보고서 미확인; 완성 보고서의 최신 실측 반영 미검증. 호출 규칙의 신선도 제한 유지.
- 실질 복구 진척 없음. 실행 시 수집/저장 성공 및 기존 비정각 cron/보조 트리거가 확인되어 근거 없는 수정 보류. 상태 문서만 갱신. OI 전체 게이트 미통과, 펀딩비·선물 CVD 순차 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 이전 체크포인트 유지(직접 신규 확인 아님); Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-23 00:50 KST
- 최신 12월 22일 23:50 체크포인트를 먼저 읽고 main 수집기(6661e379), 워크플로(ecf803ff), JSON(77f91b349ef4819de8c5c6e44d8beb6a6985cef2), 보고서 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692120.234 ETH, 관측 12월 22일 20:54:33.587 KST, 수집 20:54:33.665234 KST. 00:50:06 기준 14132.413초(3시간 55분 32.413초) 경과; 300초 신선도 미충족, 현재값으로 사용 금지. Binance/시장 전체 OI 아님.
- OI workflow #398939455 active. main 전체 최근 20건, schedule 최근 100건(전체 830건), workflow_run 최근 30건, OI 파일 커밋 5건 조회. 최신 독립 [#51050851540](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51050851540) 이후 신규 OI 실행/JSON 갱신 없음. job 157622296098 전 단계 success, 원문 PASS/STORED 및 파싱 JSON 13개 필드 프로그램 대조 모두 일치. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/78d3ed749d267faada1392c8f3f32c2f2c46f7f1) REST 커밋 diff 및 파일 Blob SHA main 일치; 해당 커밋 ref로 Contents 직접 조회는 404이므로 동일 본문 직접 재조회 성공으로 표현하지 않음. 최근 24시간 독립 schedule 4건 success, 명목 288회 대비 1.39% 시작 확인(개별 슬롯 누락 확정 아님). 인접 5분 연속 갱신 미충족.
- 추가 원인 범위 확인: main workflow_dispatch 최근 20건에서 최신 외부 호출 기록은 11월 26일 08:12:20 KST Binance Spot CVD [#45719511592](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45719511592), 직전 ETH Spot CVD [#45719440792](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45719440792) 08:11:48 KST 모두 계산 단계 failure/저장 skipped. 후자 job 원문 Kraken API 과다 요청으로 이전 상태 보존 확인. 보조 OKX OI workflow_run 최신 11월 26일 08:14:48 KST. 이후 외부 dispatch/보조 호출 부재가 조회 범위에서 확인되어 기존 외부 예약 경로의 실제 동작 확인 필요. 중단 원인 또는 Secret 상태의 신규 직접 확인은 아님. 현물 코드/데이터 변경하지 않음.
- https://www.githubstatus.com/ Actions 정상, 12월 21~22일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 14:17 UTC 공개 표본 215개, 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 17/17 시작. 본 저장소 원인 미확정. 정확한 OKX 원시 HTTP API 독립 웹 접근 실패; job 파싱 출력은 독립 원시 응답 대조가 아님. Actions artifacts 총 64건 이름상 ESI2/보고서 미확인; 완성 보고서의 최신 실측 반영 미검증.
- 실질 복구 진척 없음. 상태 문서만 갱신; 이미 비정각 cron 및 보조 트리거가 있고 실행 시 수집/저장 성공하므로 근거 없는 코드/예약 변경 보류. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 23:50 KST
- 최신 22:50 체크포인트를 먼저 읽고 main 수집기(6661e379), 워크플로(ecf803ff), JSON(77f91b349ef4819de8c5c6e44d8beb6a6985cef2), 보고서 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692120.234 ETH, 관측 20:54:33.587 KST, 수집 20:54:33.665234 KST. 23:50:05 기준 10531.413초(2시간 55분 31.413초) 경과; 300초 신선도 미충족, 최신값 사용 금지. Binance/전체 시장 OI 아님.
- OI workflow #398939455 active. main 전체 최근 20건, schedule 최근 100건(전체 830건), workflow_run 최근 10건, OI 파일 커밋 5건 직접 조회. 최신 독립 [#51050851540](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51050851540) 이후 신규 실행/JSON 갱신 없음. job 157622296098 전체 단계 success, 원문 PASS/STORED 및 파싱 JSON 13개 필드 프로그램 대조 모두 일치. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/78d3ed749d267faada1392c8f3f32c2f2c46f7f1)의 JSON 및 Blob main 일치. 최근 24시간 독립 schedule 4건 success, 명목 288회 대비 1.39% 시작 확인(개별 슬롯 누락 확정 아님); 인접 5분 연속 갱신 미충족. 보조 OI 실행 최신 11월 26일 08:14:48 KST.
- 추가 관찰: 최근 독립 OI 4회는 모두 별도 Schedule Test 성공 시작 후 약 4~8분 내 시작되었고 양쪽 모두 수시간 공백을 보임. 시간상 동반 발생일 뿐 인과 확정 아님. OI 코드가 실행될 때 수집 및 저장은 성공하므로 예약/외부 트리거 불안정성이 우선 병목. https://www.githubstatus.com/ Actions 정상, 12월 21~22일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 13:17 UTC 공개 표본 215개, 24시간 지연 중앙값 7분(직전 6분), 15분 초과 14%, 최근 3시간 18/18 시작. 본 저장소 원인 미확정.
- 정확한 OKX 단일 상품 원시 HTTP API 웹 직접 조회 접근 실패; job 파싱 결과를 독립 원시 응답 대조로 간주하지 않음. Actions artifacts 64건 조회, 이름상 ESI2/보고서 없음. 호출 규칙의 신선도 조건 유지, 완성 보고서 최신 실측 반영 미검증. 승인된 기존 외부 Cron 복구 또는 신뢰 가능한 예약 환경 필요하나 Secret 변경/우회 금지 및 실제 연속 검증 없이 게이트 완화하지 않음.
- 실질 복구 진척 없음. 상태 문서만 갱신, 불필요한 수집기/cron 변경 보류. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지, Secret 우회·노출·변경 없음. 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 22:50 KST
- 최신 21:50 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(77f91b349ef4819de8c5c6e44d8beb6a6985cef2), 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 692120.234 ETH, 관측 20:54:33.587 KST, 수집 20:54:33.665234 KST. 22:50:05 기준 6931.413초(1시간 55분 31.413초) 경과, 300초 신선도 미충족; 최신값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main schedule 최근 100건(전체 830건), workflow_run 최근 10건, OI 파일 커밋 최근 5건 조회. OI workflow #398939455 active. 최신 독립 [#51050851540](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51050851540) 이후 신규 OI 실행/JSON 갱신 없음. job 157622296098 모든 단계 success; 실제 PASS/STORED, 파싱 JSON 13개 필드 프로그램 대조 일치. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/78d3ed749d267faada1392c8f3f32c2f2c46f7f1) 파일 내용과 Blob main 일치. 최근 24시간 독립 schedule 4건 성공, 명목 288회 대비 1.39% 시작 확인(개별 슬롯 누락 확정 아님); 인접 5분 연속 갱신 미충족. 최신 보조 OI 실행 11월 26일 08:14:48 KST.
- https://www.githubstatus.com/ Actions 정상, 12월 21~22일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 12:17 UTC 공개 표본 215개, 24시간 지연 중앙값 6분(직전 7분), 15분 초과 14%, 최근 3시간 22/27 시작, 5 대기. 신규 외부 근거: https://www.loopwerk.io/articles/2026/github-actions-schedule-reliability/ (12월 9일 게시, 작성자가 인용한 GitHub 지원 답변에 따르면 2026년 5월 말부터 예약 서비스 플랫폼 측 지연/누락 문제 및 개선 진행). 이는 제3자 전달 사례이며 이 저장소의 정확한 원인 확정은 아님. 공식 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 에서도 예약 지연/누락 가능성 확인. 워크플로는 이미 비정각 cron이며 간헐적으로 독립 실행 성공하므로 원인 미확정 상태에서 cron 변경 보류.
- 정확한 OKX 원시 API 별도 웹 직접 조회 접근 실패, 실행환경 curl DNS 해석 실패. job 파싱 결과를 독립 원시 HTTP 대조로 인정하지 않음. Actions artifacts 총 64건 이름상 ESI2/보고서 미확인; main 루트·docs·workflows 목록에서 보고서 전용 생성 워크플로 확인되지 않음. 완성 보고서 최신 실측 반영 미검증.
- 실질적 복구 진척 없음. 수집기 자체는 실행 시 성공하는 증거가 있으므로 불필요한 수정 보류. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 21:50 KST
- 최신 20:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), 보고서 호출 규칙(ef73b0cf) 재조회. 신규 독립 [schedule #51050851540](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51050851540) 20:54:23 KST success; job 157622296098 전 단계 success. 실행 원문 파싱 JSON 13개 필드와 main JSON 프로그램 대조 일치, 실제 PASS/STORED 확인. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/78d3ed749d267faada1392c8f3f32c2f2c46f7f1)의 내용 및 Blob 77f91b349ef4819de8c5c6e44d8beb6a6985cef2 main 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 692120.234 ETH, 관측 20:54:33.587 KST, 수집 20:54:33.665234 KST. 직전 666021.704 ETH 대비 +26098.530 ETH (+3.919%), 관측 간격 27292.670초(7시간 34분 52.670초). 21:50:05 기준 경과 3331.413초(55분 31.413초), 300초 신선도 미충족; 현재 실측값으로 사용 금지. Binance/전체 시장 OI 아님. 최근 24시간 조회된 독립 schedule 4건 success, 명목 288회 대비 1.39% 시작 확인(개별 슬롯 누락 확정 아님); 인접 5분 연속 성공 미충족. 보조 workflow_run 최신 OI는 11월 26일 08:14:48 KST. OI workflow active.
- https://www.githubstatus.com/ Actions 정상, 12월 21~22일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 11:17 UTC 공개 표본 214개, 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 23/24 시작, 1 대기. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성; 이 저장소의 수시간 공백 원인 미확정. 별도 정확한 OKX 원시 API 웹 직접 조회 접근 실패; job 파싱 결과를 원시 HTTP 독립 대조로 간주하지 않음. Actions artifacts 총 64건 조회 결과 이름상 ESI2/보고서 미확인, 완성 보고서의 최신 실측 반영 미검증.
- 신규 OI 수집·저장 성공이나 연속성/신선도 미복구. 이미 비정각 cron과 보조 트리거가 존재하고 실행 시 수집·저장 성공하여 근거 없는 코드/cron 수정 보류. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 20:50 KST
- 최신 19:50 체크포인트 먼저 읽고 main 수집기(6661e379), 워크플로(ecf803ff), JSON(a10c01e39fc2727b0fbd89bccd3353a96b53b873), 보고서 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 666021.704 ETH, 관측 13:19:40.917 KST, 수집 13:19:40.969704 KST. 20:50:05 기준 27024.083초(7시간 30분 24.083초) 경과, 300초 신선도 미충족; 최신값 사용 금지. Binance 또는 전체 시장 OI 아님.
- OI workflow #398939455 active. main schedule 최근 50건, workflow_run 최근 10건, OI 파일 커밋 최근 5건 직접 조회. 최신 독립 [#50970976951](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50970976951) 이후 OI 실행 및 JSON 갱신 없음. job 157356026817 전 단계 success, 원문 JSON 13개 필드 프로그램 대조 일치, 실제 PASS/STORED 및 push 3e3f2df 확인. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/3e3f2df312d83d6767b7359562524eae670f165f) 파일과 main 내용 및 Blob 일치. 최근 24시간 독립 schedule 3건 success, 명목 288회 대비 1.04% 시작 확인(개별 슬롯 누락 확정 아님); 인접 5분 연속 성공 미충족. 마지막 보조 OI 실행 11월 26일 08:14:48 KST.
- 신규 관찰: 별도 [Schedule Test #51049363040](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51049363040) 20:46:31 KST schedule success; OI 신규 실행은 없음. 저장소 전체 예약 정지 아님. Actions artifacts 목록(총 64건) 재조회에서 이름상 ESI2/보고서 산출물 미확인. 호출 규칙은 오래된 OI 사용 금지 유지; 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ Actions 정상, 12월 21~22일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 10:17 UTC 표본 214개, 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 29/31 시작, 2 대기. 본 저장소 원인 미확정. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성 확인. 정확한 OKX 단일 상품 원시 API 별도 웹 직접 조회 접근 실패; 기존 job 파싱 출력은 원시 HTTP 본문 독립 대조가 아님.
- 실질 복구 진척 없음. 이미 비정각 cron 및 보조 트리거가 있고 실제 OI 실행 시 수집/저장 정상이라 근거 없는 수집기·예약 변경 보류. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 19:50 KST
- 최신 18:50 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(a10c01e39fc2727b0fbd89bccd3353a96b53b873), 보고서 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 마지막 OI 666021.704 ETH, 관측 13:19:40.917 KST, 수집 13:19:40.969704 KST. 19:50:05 기준 23424.083초(6시간 30분 24.083초) 경과, 300초 신선도 미충족, 최신값 사용 금지. Binance 또는 전체 시장 OI 아님.
- OI workflow #398939455 active; main 전체 최근 20건, schedule 50건, workflow_run 10건, OI 파일 커밋 최근 5건 조회. 최신 독립 [#50970976951](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50970976951) 이후 OI 실행 및 저장 갱신 없음. job 157356026817 단계 모두 success, 원문 13개 JSON 필드 일치, PASS/STORED 직접 대조, [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/3e3f2df312d83d6767b7359562524eae670f165f)의 Blob main 일치. 최근 24시간 독립 schedule 3건 성공, 명목 288회 대비 1.04% 시작 확인(개별 슬롯 누락 확정 아님), 인접 5분 연속 성공 미충족. 개별 workflow runs 목록 endpoint는 커넥터에서 거부되어 저장소 전체 schedule 목록으로 대체.
- 신규 관찰: 기존 선물 CVD 후보 [#51037087193](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51037087193) 19:43:07 KST 및 펀딩비 후보 [#51037981044](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/51037981044) 19:47:42 KST schedule success. 저장소 전체 예약 정지 아님. 이 두 항목의 복구 검증이나 수정은 수행하지 않음.
- https://www.githubstatus.com/ Actions 정상, 12월 21~22일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 09:17 UTC 표본 214개, 24시간 지연 중앙값 7분, 15분 초과 14%, 최근 3시간 22/23 시작, 1 대기. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성 명시. 본 저장소 원인 미확정. 별도 OKX 정확한 상품 원시 API 웹 접근 실패; 완성 보고서 최신 실측 반영 미검증. 오래된 값의 보고서 사용 금지 유지.
- 실질 복구 진척 없음. 이미 비정각 예약 및 보조 트리거가 있고 성공한 OI 실행은 수집/저장까지 정상이라 근거 없는 코드/cron 변경 보류. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입; 전체 복구 미완료; 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 18:50 KST
- 최신 17:50 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON(a10c01e39fc2727b0fbd89bccd3353a96b53b873), 보고서 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 666021.704 ETH, 관측 13:19:40.917 KST, 수집 13:19:40.969704 KST. 18:50:05 기준 19824.083초(5시간 30분 24.083초) 경과; 300초 신선도 미충족, 최신값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 최근 전체 20건, schedule 50건, workflow_run 10건, 개별 OI workflow #398939455 active 확인. 최신 독립 schedule [#50970976951](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50970976951) 이후 신규 OI 실행/JSON 갱신 없음. job 157356026817 모든 단계 success; 원문 13개 JSON 필드 프로그램 대조, 실제 PASS/STORED 및 3e3f2df push 확인; [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/3e3f2df312d83d6767b7359562524eae670f165f)의 내용과 Blob이 main과 일치. 최근 24시간 독립 schedule 3건 성공, 명목 288회 대비 1.04% 시작 확인(개별 슬롯 누락 확정 아님), 인접 5분 연속 자동 갱신 미충족. 마지막 보조 OI 실행 11월 26일 08:14:48 KST.
- https://www.githubstatus.com/ Actions 정상, 12월 21~22일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 08:17 UTC 표본 214개: 24시간 지연 중앙값 7분, 15분 초과 14%(직전 동일), 최근 3시간 29/32 시작, 3 대기. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 공식 문서상 고부하로 예약이 지연 또는 누락될 수 있어 5분 cron 정의 자체가 실시간 신선도 보장이 아님. 본 저장소의 원인은 미확정.
- 별도 OKX 직접 HTTP 조회: 정확한 단일 상품 URL 및 app.okx.com 동일 경로는 웹 접근 실패, instType=SWAP 전체 상품 URL은 application/json 응답 표시되나 ETH-USDT-SWAP 원문 행과 관측시각이 노출되지 않아 교차검증 미성립. 독립 실행환경의 정확한 URL 직접 요청도 DNS 해석 실패. 완성 보고서 실측 반영은 여전히 미검증; 호출 규칙만 확인. GitHub 예약 외 신뢰할 수 있는 실행 환경 또는 승인된 기존 외부 트리거의 정상화가 필요한 것으로 판단하나 새로운 자격증명/우회 경로는 사용하지 않음.
- 실질 복구 진척 없음. 수집기·예약 설정 변경 보류(이미 비정각 cron/보조 트리거 있음). OI 전체 게이트 미통과, 펀딩비·선물 CVD 순차 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 17:50 KST
- 최신 16:50 체크포인트 우선 읽음. main 수집기(6661e379), 워크플로(ecf803ff), OI JSON(a10c01e39fc2727b0fbd89bccd3353a96b53b873), 보고서 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 666021.704 ETH, 관측 13:19:40.917 KST, 수집 13:19:40.969704 KST. 17:50:05 기준 16224.083초(4시간 30분 24.083초) 경과; 300초 신선도 미충족, 현재 실측값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 전체 최근 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 조회. 최신 독립 schedule [#50970976951](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50970976951) 이후 신규 OI 실행 및 JSON 갱신 없음. job 157356026817 수집·검증·저장 모두 success, 원문 13개 JSON 필드·PASS/STORED·3e3f2df push 확인. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/3e3f2df312d83d6767b7359562524eae670f165f)의 JSON 내용 및 Blob이 main과 일치. 최근 24시간 조회 독립 schedule 3건 success, 명목 288회 대비 1.04% 시작 확인(개별 슬롯 누락 확정 아님); 인접 5분 연속 성공 미충족. 마지막 보조 OI 실행 11월 26일 08:14:48 KST.
- 신규 진단: 저장소 Actions artifacts 목록 2페이지 64건 모두 조회. ESI3 날짜 재생, 기존 OI 실패 및 파동/백테스트 산출물만 확인되며 최신 완성 ETH ESI 2.0 보고서 산출물은 확인되지 않음. 외부 생성 환경이나 만료/삭제된 산출물의 부재를 단정하지 않음. 전체 workflow 목록 endpoint 조회는 커넥터에서 거부되었으나 개별 OI workflow active 및 실행 목록 조회는 성공. 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ Actions 정상, 12월 21~22일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 07:17 UTC 표본 214개: 24시간 지연 중앙값 7분, 15분 초과 14%(직전 동일), 최근 3시간 34/34 시작. 공개 표본은 본 저장소의 5분 예약 실행 빈도에 직접 적용 불가. 별도 OKX 원시 HTTP API 직접 웹 조회 접근 실패. 예약 공백 원인 미확정.
- 직전 대비 OI 실질 복구 진척 없음. 기존 비정각 cron 및 보조 트리거 존재; 원인 미확정으로 수집기·예약 설정 변경 보류. OI 전체 게이트 미통과, 펀딩비·선물 CVD 순차 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 16:50 KST
- 최신 15:50 체크포인트 우선 읽음. main 수집기(6661e379), 워크플로(ecf803ff), OI JSON(a10c01e39fc2727b0fbd89bccd3353a96b53b873), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 666021.704 ETH, 관측 13:19:40.917 KST, 수집 13:19:40.969704 KST. 16:50:06 기준 12625.083초(3시간 30분 25.083초) 경과, 300초 신선도 미충족, 현재 실측값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 조회. 최신 독립 schedule [#50970976951](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50970976951) 이후 신규 OI 실행 및 JSON 갱신 없음. job 157356026817 수집·검증·저장 단계 success, 원문 13개 JSON 필드·PASS/STORED·3e3f2df push 재확인. 저장 커밋 [3e3f2df](https://github.com/changwookseo/eth-cvd-monitor/commit/3e3f2df312d83d6767b7359562524eae670f165f)의 JSON 내용 및 Blob이 main과 일치. 최근 24시간 조회 OI 독립 schedule은 3건 success(12월 21일 16:40 실행은 현재 24시간 범위 밖), 명목 288회 대비 1.04% 시작 확인(개별 슬롯 누락 확정 아님); 인접 5분 연속 성공 미충족.
- 추가 진단: 저장소 기본 브랜치 main, archived=false, disabled=false 확인. 마지막 OI 독립 실행의 actor 및 triggering_actor 모두 동일한 저장소 소유자. 해당 사실만으로 계정 상태나 예약 공백 원인을 단정할 수 없음. main 루트 및 docs 파일 목록 직접 조회: 보고서 호출 규칙과 정본 문서는 있으나 해당 경로에 완성 보고서 산출물 또는 전용 실행기가 확인되지 않음(하위 전체 경로/외부 생성 환경 부재 단정 아님). 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ Actions 정상, 12월 21~22일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 06:17 UTC 표본 214개: 24시간 지연 중앙값 7분, 15분 초과 14%(직전 17%), 최근 3시간 40/46 시작, 6 대기. 일별 공개 표본을 본 저장소 5분 예약에 직접 적용 불가. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 는 예약 고부하 지연/누락 및 actor 계정 문제 가능성을 설명하나 본 저장소 원인 미확정. 별도 OKX 원시 HTTP API 직접 웹 조회 접근 실패.
- 직전 대비 OI 실질 복구 진척 없음. 기존 비정각 cron 및 보조 트리거 존재, 원인 미확정으로 수집기·예약 설정 변경 보류. OI 전체 게이트 미통과, 펀딩비·선물 CVD 순차 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 15:50 KST
- 최신 14:50 체크포인트 먼저 읽음. main 수집기(6661e379), 워크플로(ecf803ff), OI JSON(a10c01e39fc2727b0fbd89bccd3353a96b53b873), 보고서 호출 규칙(ef73b0cf) 직접 조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 666021.704 ETH, 관측 13:19:40.917 KST, 수집 13:19:40.969704 KST. 15:50:05 기준 9024.083초(2시간 30분 24.083초) 경과; 300초 신선도 미충족, 최신값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 조회. 최신 독립 schedule [#50970976951](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50970976951) 이후 신규 OI 실행 및 JSON 갱신 없음. job 157356026817 수집·검증·저장 단계 success, 원문 PASS/STORED 및 3e3f2df push, 관측/수집시각·ETH OI·계약수·USD 일치 확인. 저장 커밋 [3e3f2df](https://github.com/changwookseo/eth-cvd-monitor/commit/3e3f2df312d83d6767b7359562524eae670f165f) JSON 내용 및 Blob은 main과 일치. 인접 5분 독립 예약 연속 성공 미충족. 최근 24시간 조회 OI schedule 4건 success, 명목상 288회 대비 확인 빈도 1.39%(개별 슬롯의 누락 확정 아님). 마지막 보조 OI 실행 11월 26일 08:14:48 KST. 새로 확인한 기술지표 [#50991629959](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50991629959) 15:35:02 KST schedule success는 저장소 전체 예약 중단이 아님을 보여주나 OI 복구 근거가 아님.
- https://www.githubstatus.com/ Actions 정상 및 12월 21~22일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 재조회: 여전히 12월 22일 05:17 UTC 표본 214개, 24시간 지연 중앙값 7분·15분 초과 17%, 최근 3시간 44/44 시작. 공개 표본을 이 저장소의 5분 예약에 직접 적용 불가. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 공식 문서상 고부하 시 예약 지연/누락 가능하나 이 저장소 원인은 미확정. 별도 OKX 원시 HTTP API 직접 웹 조회 실패. 완성 보고서 최신 실측 반영 미검증.
- 직전 대비 OI 실질 복구 진척 없음. 이미 비정각 cron 및 보조 트리거 존재, 원인 미확정으로 수집기·예약 설정 변경 보류. OI 전체 게이트 미통과, 펀딩비·선물 CVD 순차 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 14:50 KST
- 최신 13:50 체크포인트 우선 읽음. main 수집기(6661e379), 워크플로(ecf803ff), OI JSON(a10c01e39fc2727b0fbd89bccd3353a96b53b873), 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 666021.704 ETH, 관측 13:19:40.917 KST, 수집 13:19:40.969704 KST. 14:50:05 기준 5424.083초(1시간 30분 24.083초) 경과, 300초 신선도 미충족, 최신 실측값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 전체 최근 실행 20건 및 schedule 50건, OI workflow #398939455 active 직접 조회. 최신 독립 schedule [#50970976951](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50970976951) 이후 신규 OI 실행·JSON 갱신 없음. job 157356026817 원문에서 13개 JSON 필드, 실제 PASS/STORED 및 3e3f2df push 재확인; main JSON과 저장 커밋 [3e3f2df](https://github.com/changwookseo/eth-cvd-monitor/commit/3e3f2df312d83d6767b7359562524eae670f165f)의 내용 및 Blob 일치. 독립 인접 5분 연속 성공 미충족. 최근 24시간(12월 21일 14:50:05~22일 14:50:05 KST) 조회된 OI schedule 4건 모두 success; 명목상 288회 대비 시작 확인 비율 1.39%. Schedule Test도 동일 기간 4건 성공. 개별 예약 누락 확정 수치가 아닌 관측 실행 빈도이며 원인 미확정.
- https://www.githubstatus.com/ Actions 정상 및 12월 21~22일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 직접 조회 12월 22일 05:17 UTC 표본 214개, 24시간 지연 중앙값 7분·15분 초과 17% 유지, 최근 3시간 44/44 시작. 해당 공개 표본을 이 저장소의 5분 예약에 직접 적용할 수 없음. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule 공식 문서 참조. 별도 OKX 원시 HTTP API 직접 웹 조회 실패, 완성 보고서 최신 실측 반영 미검증.
- 원인 미확정이며 기존 비정각 cron과 보조 트리거 존재, 수집기·예약 설정 추가 변경 보류. 직전 대비 실질 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 13:50 KST
- 최신 12:50 체크포인트 먼저 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON 및 보고서 호출 규칙(ef73b0cf) 재조회. 신규 독립 schedule [#50970976951](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50970976951) (13:19:29 KST) success. job 157356026817의 API 수집·신선도 검사·저장 단계 success. 실제 원문 PASS/STORED 및 push 3e3f2df 확인; stdout JSON 13개 전체 필드와 main JSON 값 일치. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/3e3f2df312d83d6767b7359562524eae670f165f)은 eth_oi_okx_latest.json만 변경, 해당 커밋과 main JSON 전체 내용/Blob(a10c01e39fc2727b0fbd89bccd3353a96b53b873) 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 666021.704 ETH, 관측 13:19:40.917 KST, 수집 13:19:40.969704 KST. 직전 665977.241 ETH 대비 +44.463 ETH(+0.00668%), 관측 간격 16744.381초(4시간 39분 4.381초). 13:50:05 기준 1824.083초 경과(30분 24.083초), 300초 신선도 미충족, 현재 실측값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 조회. 독립 예약 신규 성공 1건이나 인접 5분 연속 성공 미충족. Schedule Test #50970101681(13:13:41 KST) 역시 성공. 최신 보조 OI 실행은 11월 26일 08:14:48 KST. 수시간 예약 공백 원인 미확정.
- https://www.githubstatus.com/ Actions 정상, 12월 21~22일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 03:17 UTC 공개 표본 214개: 24시간 지연 중앙값 7분, 15분 초과 17%, 최근 3시간 47/53 시작, 6 대기. 주로 일별 표본으로 본 저장소의 5분 예약에 직접 적용 불가. 별도 OKX 원시 HTTP API 직접 웹 조회 접근 실패. 완성 보고서 최신 실측 반영 미검증. 원인 미확정으로 수집기·예약 설정 변경 보류.
- OI 신규 자동 수집·저장 부분 성공, 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 12:50 KST
- 최신 11:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON, 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 665977.241 ETH, 관측 08:40:36.536 KST, 수집 08:40:36.597099 KST, blob 227b92f18e74a0df57fe4a8d073ef05e68255b06 동일. 12:50:05 기준 14968.464초(4시간 9분 28.464초) 경과; 300초 신선도 미충족, 최신 실측값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 재조회. 최신 독립 schedule [#50927394330](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50927394330) 이후 신규 OI 실행/JSON 갱신 없음. job 157210849090 수집·검증·저장 단계 success, 원문 stdout JSON 전체 필드 파싱 및 main JSON 일치, 실제 PASS/STORED 출력과 df5afb2 push 확인. 저장 커밋 df5afb25c5b4f00f3e705fe1bba3749b45912d34의 JSON 내용과 Blob도 main과 일치. 인접 독립 5분 예약 연속 성공 미충족. 마지막 보조 OI 실행 11월 26일 08:14:48 KST. 새로 조회된 기존 후보 선물 CVD #50964058460(12:33:00 KST), 펀딩비 #50964908123(12:38:38 KST)은 독립 schedule success이나 OI 증거 또는 순차 복구 완료로 인정하지 않음; 저장소 전체 예약 중단이 아님.
- https://www.githubstatus.com/ Actions 정상, 12월 21~22일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 22일 02:17 UTC 공개 표본 214개: 최근 24시간 지연 중앙값 7분(직전 8분), 15분 초과 비율 17%, 최근 3시간 84/87 시작, 3 대기. 이 표본은 본 저장소의 5분 예약에 직접 적용 불가. 별도 OKX 원시 API 직접 웹 조회 접근 실패. 완성 보고서 최신 실측 반영 미검증. 예약 실행 공백 원인 미확정으로 수집기·예약 설정 변경 보류.
- 직전 대비 OI 실질 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 11:50 KST
- 최신 10:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON, 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 665977.241 ETH, 관측 08:40:36.536 KST, 수집 08:40:36.597099 KST, blob 227b92f18e74a0df57fe4a8d073ef05e68255b06 동일. 11:50:05 기준 11368.464초(3시간 9분 28.464초) 경과. 300초 신선도 미충족; 최신 실측값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 재조회. 최신 독립 schedule [#50927394330](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50927394330) 이후 신규 OI 실행/JSON 갱신 없음. job 157210849090 수집·검증·저장 단계 success, 원문 stdout JSON 전체 필드 파싱 후 main JSON 일치, 실제 PASS/STORED 출력과 df5afb2 push 확인. 저장 커밋 df5afb25c5b4f00f3e705fe1bba3749b45912d34와 main JSON 전체/Blob 일치. 08:42~11:47 KST 명목상 5분 예약 슬롯 38개 동안 신규 실행이 조회되지 않음(실행 누락 확정 아님, 지연 가능). 인접 독립 5분 예약 연속 성공 미충족. 마지막 보조 실행 11월 26일 08:14:48 KST.
- https://www.githubstatus.com/ Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 22일 01:17 UTC 공개 표본 214개: 최근 24시간 지연 중앙값 8분, 15분 초과 비율 17%(직전 15%), 최근 3시간 68/70 시작, 2 대기. 주로 일별 표본으로 본 저장소 5분 예약에 직접 적용 불가. 별도 OKX 원시 API 직접 웹 조회 접근 실패. 완성 보고서 최신 실측 반영 미검증. 예약 실행 장시간 공백 원인 미확정, 수집기·예약 설정 변경 보류.
- 직전 대비 실질 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 10:50 KST
- 최신 09:50 체크포인트 우선 확인. main 수집기(6661e379), 워크플로(ecf803ff), JSON 및 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 665977.241 ETH, 관측 08:40:36.536 KST, 수집 08:40:36.597099 KST, blob 227b92f18e74a0df57fe4a8d073ef05e68255b06 동일. 10:50:04 기준 7767.464초(2시간 9분 27.464초) 경과; 300초 신선도 미충족; 현재 실측값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 재조회. 최신 독립 schedule [#50927394330](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50927394330) 이후 신규 OI 실행/JSON 갱신 없음. job 157210849090 모든 단계 success; 실제 원문 PASS/STORED 및 관측·수집시각, ETH OI·계약수·USD, 저장 커밋 df5afb25c5b4f00f3e705fe1bba3749b45912d34 확인; 해당 커밋과 main의 JSON 전체 내용/Blob 일치. 인접 5분 독립 자동 갱신 미충족. 보조 트리거 최신 실행 11월 26일 08:14:48 KST.
- https://www.githubstatus.com/ Actions 정상 표시(12월 21일 UTC 공개 장애 없음). https://owlerter.com/github-actions-schedules 12월 22일 00:17 UTC 공개 표본 215개: 24시간 지연 중앙값 8분, 15분 초과 15%(직전 20%), 최근 3시간 35/63 시작, 28 대기. 이 표본은 본 저장소의 5분 실행에 직접 적용 불가. 별도 OKX 원시 API 직접 조회는 웹 접근 불가 및 독립 실행환경 DNS 해석 실패로 미검증. 완성 보고서 최신 실측 반영 미검증. 정확한 수시간 예약 공백 원인은 미확정; 수집기·예약 설정 변경 보류.
- 직전 대비 실질 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지, Secret 우회·노출·변경 없음. 상태 문서만 수정, 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 09:50 KST
- 최신 08:50 체크포인트 먼저 확인. main의 수집기(6661e379), 워크플로(ecf803ff), JSON 및 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 665977.241 ETH, 관측 08:40:36.536 KST, 수집 08:40:36.597099 KST, blob 227b92f18e74a0df57fe4a8d073ef05e68255b06 동일. 09:50:05 기준 4168.464초(1시간 9분 28.464초) 경과; 300초 신선도 미충족; 최신 실측값으로 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 조회. 최신 독립 schedule [#50927394330](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50927394330) 이후 신규 OI 실행/JSON 저장 없음. job 157210849090의 모든 단계 success; 원문 stdout JSON 전체 필드를 파싱하여 main JSON과 일치함을 확인, 실제 PASS/STORED 출력 확인, 저장 커밋 df5afb25c5b4f00f3e705fe1bba3749b45912d34와 main 내용/Blob 일치. 인접 5분 독립 예약 연속 성공 미충족. 마지막 보조 실행 11월 26일 08:14:48 KST.
- 추가 확인: Schedule Test의 실제 cron은 7-59/5 * * * *이며 OI는 2-59/5 * * * *로 동일한 분 집합(7~57분, OI에 2분 추가)을 공유함. 두 워크플로가 비정각에 설정되어 있음에도 수시간 공백이 관찰됨. 최신 OI 실행 actor와 triggering_actor는 저장소 소유 계정으로 동일; 계정 이상을 입증하지 못함. 정확한 원인 미확정으로 수집기·예약 설정 변경 보류.
- https://www.githubstatus.com/ Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 21일 23:17 UTC 공개 표본 215개, 최근 24시간 지연 중앙값 8분·15분 초과 20% 유지, 최근 3시간 21/21 시작. 주로 일별 표본이므로 이 저장소 5분 실행에 직접 적용 불가. 별도 OKX 원시 API 웹 직접 조회 접근 실패. 완성 보고서 최신 실측 반영 미검증; 오래된 JSON을 현재값으로 대체하지 않음.
- 직전 회차 대비 실질 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 08:50 KST
- 최신 07:50 체크포인트 먼저 읽고 main의 수집기(6661e379), 워크플로(ecf803ff), JSON, 보고서 호출 규칙(ef73b0cf) 직접 재조회. 신규 독립 schedule [#50927394330](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50927394330) (08:40:21 KST) success; job 157210849090의 수집·신선도·저장 단계 모두 success. 원문 로그의 실제 PASS/STORED 및 관측·수집시각·ETH OI·계약수·USD 값, main push df5afb2 확인. main 및 저장 커밋 [df5afb2](https://github.com/changwookseo/eth-cvd-monitor/commit/df5afb25c5b4f00f3e705fe1bba3749b45912d34) JSON 내용과 blob 227b92f18e74a0df57fe4a8d073ef05e68255b06 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 665977.241 ETH, 관측 08:40:36.536 KST, 수집 08:40:36.597099 KST. 직전 696788.177 ETH 대비 -30810.936 ETH(-4.422%), 관측 간격 23111.724초(6시간 25분 11.724초). 08:50:05 기준 568.464초 경과, 300초 신선도 미충족; 현재 실측값 사용 금지. Binance 또는 전체 시장 OI 아님.
- main 전체 최근 실행 20건 및 schedule 50건 직접 조회; OI workflow #398939455 active. 신규 OI 독립 예약 실행 1건 확인하였으나 직전 #50855593340과 인접 5분 연속 성공 미충족. Schedule Test #50926718241도 08:36:17 KST에 실행. 기존 펀딩비 후보 #50919113968 등의 자동 실행은 OI 성공 또는 순차 복구 완료 증거가 아님. 수시간 공백 원인 미확정.
- https://www.githubstatus.com/ Actions 정상, 12월 21일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 직접 조회 12월 21일 22:17 UTC 표본 215개, 최근 24시간 지연 중앙값 8분·15분 초과 20%, 최근 3시간 14/14 시작. 해당 표본은 본 저장소 5분 예약에 직접 적용할 수 없음. 별도 OKX 원시 API 웹 직접 조회 접근 실패. 완성 보고서의 최신 실측 반영 미검증. 이미 비정각 cron 및 보조 트리거가 존재하며 원인 미확정으로 수집기·예약 설정 변경 보류.
- 신규 자동 수집·JSON 갱신 부분 성공이나 OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-22 07:50 KST
- 최신 06:50 체크포인트 먼저 읽음. main 수집기(6661e379), 워크플로(ecf803ff), OI JSON, 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 696788.177 ETH, 관측 02:15:24.812 KST, 수집 02:15:24.892922 KST, blob bf260113439988504c302e128d131d6e265eb0a0 동일. 07:50:05 기준 20080.188초(5시간 34분 40.188초) 경과; 300초 신선도 미충족, 현재 실측값 사용 금지.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 조회. 최신 독립 schedule [#50855593340](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50855593340) 이후 신규 OI 실행 및 JSON 갱신 없음. job 156963582550 수집·검증·저장 success, 실제 원문 PASS/STORED 및 관측·수집시각·ETH OI·계약수·USD와 f390b4d push 확인. main과 저장 커밋 f390b4d302d812a607b5738cface1786c909b537 JSON 및 blob 일치. 인접 5분 독립 예약 연속 성공 미충족; 최신 보조 실행 11월 26일 08:14:48 KST. 별도 신규 예약 실행 [#50917482031](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50917482031) 07:44:10 KST는 기존 선물 CVD 후보 워크플로이며 OI 성공이나 선물 CVD 순차 복구 완료의 증거로 인정하지 않음. 저장소 내 일부 예약 실행은 발생하므로 전체 예약 중단으로 단정하지 않음.
- GitHub 공식 상태 https://www.githubstatus.com/ Actions 정상, 12월 21일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 21일 21:17 UTC 표본 215개, 24시간 지연 중앙값 8분·15분 초과 20% 동일, 최근 3시간 10/10 시작. 주로 일별 표본으로 본 저장소 5분 예약에 직접 적용 불가. 별도 OKX 원시 API 직접 웹 조회 접근 실패. 완성 보고서 최신 실측 반영 미검증. 정확한 예약 공백 원인 미확정으로 수집기 및 예약 설정 변경 보류.
- 직전 대비 OI 실질 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-22 06:50 KST
- 최신 05:50 체크포인트 먼저 읽음. main 수집기(6661e379), 워크플로(ecf803ff), OI JSON, 보고서 호출 규칙(ef73b0cf) 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 696788.177 ETH, 관측 02:15:24.812 KST, 수집 02:15:24.892922 KST, blob bf260113439988504c302e128d131d6e265eb0a0 동일. 06:50:05 기준 16480.188초(4시간 34분 40.188초) 경과; 300초 신선도 미충족, 현재 실측값 사용 금지.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 조회. 최신 독립 schedule [#50855593340](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50855593340) 이후 신규 실행 및 JSON 갱신 없음. job 156963582550 수집·검증·저장 단계 success, 실제 원문 PASS/STORED, 관측·수집시각·ETH OI·계약수·USD 및 f390b4d push 확인; main 및 저장 커밋 f390b4d302d812a607b5738cface1786c909b537 JSON/Blob 일치. 인접 5분 독립 예약 연속 성공 미충족; 최신 보조 실행은 11월 26일 08:14:48 KST.
- GitHub 공식 상태 https://www.githubstatus.com/ Actions 정상, 12월 21일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 21일 20:17 UTC 표본 215개, 24시간 지연 중앙값 8분·15분 초과 20% 동일. 최근 3시간 6/6 실행(주로 일별 표본으로 본 저장소 5분 예약과 직접 비교 불가). 공식 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 문서상 예약 actor 계정 상태도 가능한 원인이나 현재 actor 계정 이상 증거 없음; 간헐적인 성공이 확인되어 원인으로 확정하거나 cron을 임의로 변경하지 않음. 별도 OKX 원시 API 직접 웹 조회 접근 실패. 완성 보고서 최신 실측 반영 미검증.
- 직전 회차 대비 실질적 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지; Secret 우회·노출·변경 없음. 상태 문서만 수정하며 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-22 05:50 KST
- 최신 04:50 체크포인트 먼저 확인. main의 eth_oi_okx_live.py(6661e379), .github/workflows/eth-oi-okx.yml(ecf803ff), eth_oi_okx_latest.json 및 보고서 호출 규칙(ef73b0cf) 직접 조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 696788.177 ETH, 관측 02:15:24.812 KST, 수집 02:15:24.892922 KST, blob bf260113439988504c302e128d131d6e265eb0a0 동일. 05:50:04 기준 12879.188초(3시간 34분 39.188초) 경과, 300초 신선도 미충족; 현재 실측값 사용 금지.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 조회. 최신 독립 schedule [#50855593340](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50855593340) 이후 신규 실행 및 JSON 갱신 없음. 해당 job 156963582550 수집·신선도·저장 단계 success, 실제 원문 PASS/STORED 및 f390b4d push 확인; 관측·수집시각·ETH OI·계약수·USD 값이 main 및 해당 저장 커밋 JSON/Blob과 일치. 인접 5분 독립 예약 연속 성공 미충족. 최신 보조 workflow_run은 11월 26일 08:14:48 KST. 원인 미확정으로 추가 코드/예약 설정 변경 보류.
- https://www.githubstatus.com/ Actions 정상, 12월 21일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 21일 19:17 UTC 직접 조회: 215개 공개 워크플로 표본 24시간 지연 중앙값 8분, 15분 초과 20% 동일; 최근 3시간 예정 7/7 실행, 단 주로 일별 표본으로 본 저장소 5분 예약과 직접 비교 불가. OKX 원시 API 별도 웹 직접 조회 접근 실패. 완성 보고서 최신 실측 반영 미검증; 보고서 규칙상 오래된 JSON 사용 금지.
- 직전 회차 대비 실질적 복구 진척 없음. OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지, Secret 우회·노출·변경 없음. 상태 문서만 수정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-22 04:50 KST
- 최신 03:50 체크포인트 우선 확인 후 main 수집기(6661e379), 워크플로(ecf803ff), JSON 및 보고서 호출 규칙(ef73b0cf) 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 696788.177 ETH, 관측 02:15:24.812 KST, 수집 02:15:24.892922 KST, blob bf260113439988504c302e128d131d6e265eb0a0. 04:50:04 기준 9279.188초(2시간 34분 39.188초) 경과, 300초 신선도 미충족; 현재 실측값 사용 금지.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow #398939455 active 직접 조회. 최신 독립 schedule [#50855593340](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50855593340) 이후 신규 OI 실행/저장 없음. 해당 job 156963582550 실제 PASS/STORED 및 모든 수집·검증·저장 단계 success, 관측·수집시각·ETH OI·계약수·USD 수치와 main/저장 커밋 f390b4d302d812a607b5738cface1786c909b537 JSON/Blob 일치 재확인. 인접 5분 독립 schedule 연속 성공 미충족. 최신 OI 보조 workflow_run은 11월 26일 08:14:48 KST.
- 신규 원인 구분: 최근 독립 OI schedule 12건 모두 첫 시도 success, REST 실행 메타데이터상 created_at과 run_started_at이 모두 동일 초(차이 0초), updated_at까지 16~36초. 수시간 공백은 이들 기록된 실행의 장시간 수행이나 실행 생성 후 장시간 대기만으로 설명되지 않음. 실제 job 대기 전체 또는 생성 전 스케줄러 지연/누락의 정확한 원인은 이 수치만으로 확정 불가. 기존 비정각 cron 및 보조 트리거 유지; 근거 없는 변경 보류.
- https://www.githubstatus.com/ Actions 정상 및 12월 21일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 직접 조회 12월 21일 18:17 UTC 공개 표본 215개 워크플로, 최근 24시간 지연 중앙값 8분, 15분 초과 20% 동일. 주로 일별 표본이며 이 저장소 5분 예약에 직접 적용 불가. 별도 OKX 원시 HTTP 직접 웹 조회 접근 실패. 완성 보고서 최신 실측 반영 미검증; 오래된 JSON으로 대체하지 않음.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지, Secret 우회·노출·변경 없음. 상태 문서만 수정, 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-22 03:50 KST
- 최신 02:50 체크포인트 우선 확인 후 main의 OI 수집기·워크플로·JSON·보고서 호출 규칙 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 696788.177 ETH, 관측 02:15:24.812 KST, 수집 02:15:24.892922 KST, blob bf260113439988504c302e128d131d6e265eb0a0 동일. 03:50:05 기준 5680.188초(1시간 34분 40.188초) 경과; 300초 신선도 미충족, 현재 실측값 사용 금지.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건, OI workflow #398939455 active 직접 재조회. 최신 독립 schedule [#50855593340](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50855593340) 이후 신규 OI 실행/저장 없음. 기존 job 156963582550 원문 로그의 실제 PASS/STORED, 관측·수집시각·ETH OI·계약수·USD 수치와 main 및 저장 커밋 f390b4d302d812a607b5738cface1786c909b537 JSON/Blob 일치 재확인. 인접 5분 독립 예약 연속 성공 미충족. 최신 보조 workflow_run은 여전히 11월 26일 08:14:48 KST.
- 신규 정량 진단: 12월 21일 03:50:05 KST~12월 22일 03:50:05 KST 조회된 독립 OI schedule 실행 5건 모두 success; 설정상 24시간 288회 대비 실행 시작 수 1.74% (5/288). 이는 실행 목록에서 확인된 빈도 비율이며 개별 예약 누락 또는 지연 횟수를 확정하는 값은 아님. 저장소 메타데이터 default_branch=main, archived=false, disabled=false, private=false 확인. OI workflow active와 함께 확인했으므로 비기본 브랜치/보관/비활성 상태는 현재 관측된 설명이 아님. 예약 공백의 정확한 원인 미확정.
- https://www.githubstatus.com/ Actions 정상 및 12월 21일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 직접 조회 12월 21일 17:17 UTC 공개 표본 215개 워크플로, 24시간 지연 중앙값 8분, 15분 초과 20% 유지. 해당 표본은 주로 일별 실행이라 이 저장소의 5분 예약에 직접 적용 불가. 별도 OKX 원시 HTTP 웹 요청 접근 실패; 완성 보고서의 최신 실측 반영 미검증. 근거 없는 수집기·예약 변경 보류.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. CRONJOB_API_KEY 미등록 체크포인트 유지, Secret 우회·노출·변경 없음. 상태 문서만 수정, 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-22 02:50 KST
- 직전 01:50 체크포인트 먼저 확인. main의 OI 수집기·워크플로·JSON·보고서 호출 규칙 직접 재조회. 신규 독립 schedule [#50855593340](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50855593340) (02:15:11 KST) success; job 156963582550 수집·신선도·저장 단계 모두 success. 실제 job 원문 PASS/STORED 및 관측·수집시각·ETH OI·계약수·USD 수치가 main과 저장 커밋 [f390b4d](https://github.com/changwookseo/eth-cvd-monitor/commit/f390b4d302d812a607b5738cface1786c909b537) JSON 내용과 일치, blob bf260113439988504c302e128d131d6e265eb0a0 일치. OKX ETH-USDT-SWAP 단일 거래소 OI 696788.177 ETH, 관측 02:15:24.812 KST, 수집 02:15:24.892922 KST. 직전 702067.503 ETH 대비 -5279.326 ETH (-0.752%), 관측 간격 34455.690초. 02:50:04 기준 2079.188초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 저장소 main 최근 전체 실행 20건, schedule 50건, workflow_run 10건 및 OI workflow active 직접 조회. schedule 50건 중 OI 12건 success이나 최근 두 독립 실행 간격 9시간 34분 13초로 인접 5분 연속 갱신 미충족. 신규 Schedule Test #50854577929 (02:10:05 KST)도 success, OI와 함께 수시간 실행 공백. 최근 보조 workflow_run은 여전히 11월 26일 08:14:48 KST. 다른 후보 실행을 순차 복구 완료로 인정하지 않음.
- https://www.githubstatus.com/ Actions 정상 및 12월 21일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 직접 조회 12월 21일 16:17 UTC 표본 215개 공개 워크플로, 최근 24시간 중앙값 8분, 15분 초과 20% 유지. 저장소 장시간 예약 지연 원인 미확정. 별도 OKX 원시 HTTP 웹 직접 요청 실패, 완성 보고서 최신 실측 반영 미검증(현재 JSON 신선도 미충족으로 사용 금지). 이미 비정각 cron 및 보조 트리거 존재; 추가 수집기·예약 변경은 근거 부족으로 보류.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료. CRONJOB_API_KEY 미등록 체크포인트 유지, Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-22 01:50 KST
- 직전 00:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 702067.503 ETH, 관측 12월 21일 16:41:09.122 KST, blob 6c1a80ad01e1a2c3436f3d630a8031e910f8b5a0 동일. 01:50:06 기준 32936.878초(9시간 8분 56.878초) 경과; 300초 신선도 미충족, 현재값 사용 금지.
- 저장소 main 최근 전체 실행 20건, schedule 50건, workflow_run 10건, workflow_dispatch 20건 조회 성공. OI workflow active, 최신 독립 schedule [#50753301809](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50753301809) 이후 신규 OI 없음. 기존 job 156614947252 원문 로그의 관측·수집시각·ETH OI·계약수·USD 수치와 main JSON 일치 및 실제 PASS/STORED 확인. 최근 schedule 50건 내 OI 12건 success이나 인접 5분 독립 자동 갱신 미충족. 신규 다른 후보 실행은 OI 증거 또는 순차 복구 완료로 인정하지 않음.
- 보조 트리거 원인 추가 조사: 조회 범위의 마지막 dispatch인 Binance Spot CVD [#45719511592](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45719511592) (11월 26일 08:12 KST)의 실제 job 139573994929 로그에서 'Page cap reached; refusing incomplete update' 및 이전 상태 보존을 확인. ETH Spot CVD [#45719440792](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45719440792)의 실제 job 139573757058 로그에서는 Kraken 'EGeneral:Too many requests'와 이전 상태 보존 확인. 두 실행의 저장 단계 skipped. 마지막 OI 보조 workflow_run [#45719842026](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45719842026)은 당시 upstream 실패에도 success. 따라서 해당 과거 수집 실패와 이후 외부 dispatch 부재는 별개 문제이며, 현재 현물 수집 상태나 외부 Cron 중단 원인을 단정하지 않음. 현물 코드·데이터 수정하지 않음.
- https://www.githubstatus.com/ Actions 정상, 12월 21일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 직접 조회 12월 21일 15:17 UTC 공개 표본 215개 워크플로, 24시간 지연 중앙값 8분(직전 9분), 15분 초과 20% 동일. 해당 저장소 장시간 실행 공백 원인은 미확정. 별도 OKX 원시 HTTP 웹 조회 실패, 완성 보고서 최신 실측 반영 미검증. 이미 비정각 cron 및 보조 트리거 설정되어 있어 불필요한 수집기·예약 설정 변경 보류. 커넥터에 workflow_dispatch 실행 및 Secret 쓰기 수단 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-22 00:50 KST
- 12월 21일 23:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 702067.503 ETH, 관측 12월 21일 16:41:09.122 KST, blob 6c1a80ad01e1a2c3436f3d630a8031e910f8b5a0 동일. 00:50:05 기준 29335.878초(8시간 8분 55.878초) 경과, 300초 신선도 미충족; 현재값 사용 금지.
- main 전체 최근 실행 20건, schedule 50건, workflow_run 10건 및 workflow_dispatch 50건 직접 조회. OI 전용 workflow #398939455 active; 전용 runs 목록은 커넥터 거절. 최신 OI 독립 schedule [#50753301809](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50753301809) 이후 신규 OI 없음. job 156614947252의 수집·신선도·저장 success 및 실제 출력 PASS/STORED, 관측·수집시각·ETH OI·계약수·USD 값과 저장 커밋 005aed67df90839a5a19f521d44484e163d67076 및 main JSON blob 일치 재확인. 최신 다른 후보 실행은 OI 증거 또는 순차 복구 완료로 인정하지 않음.
- 신규 정량 진단: 최근 schedule 50건 내 OI 12건 success, 인접 실행 11개 간격 최소 168.87분, 중앙값 249.30분, 최대 378.32분. 11개 OI 실행은 별도 Schedule Test(7-59/5, echo/date만 실행)의 직전 실행 후 124~585초 내 시작. 서로 다른 단순 테스트와 수집기의 수시간 실행 공백이 함께 나타나므로 수집 코드 자체만의 오류라는 증거는 없음; 플랫폼 또는 저장소 예약 제약의 정확한 원인은 미확정. workflow_dispatch 최근 50건의 가장 최신 실행은 11월 26일 08:12:20 KST Binance Spot CVD 실패 #45719511592; workflow_run 최신 OKX OI 보조 실행은 11월 26일 08:14:48 KST #45719842026. 조회 범위 내 최근 외부 dispatch 및 보조 트리거 부재 확인, 외부 Cron 서비스 원인 및 현물 CVD 자체 수집 상태는 이 결과만으로 단정하지 않음.
- https://www.githubstatus.com/ Actions 정상 표시, 12월 21일 UTC 공개 장애 없음. https://owlerter.com/github-actions-schedules 최신 검색 결과 12월 21일 13:17 UTC 공개 표본(215개 워크플로) 24시간 지연 중앙값 9분, 15분 초과 20%; 직접 열린 페이지는 10:17 UTC 스냅샷(8분/20%)으로 시점 차이. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 예약 지연·누락 가능성 명시. 별도 OKX 원시 HTTP 웹 접근 실패; 완성 보고서의 최신 실측 반영 미검증. 5분 연속 독립 schedule 미충족. 기존 비정각 cron 및 보조 트리거 유지; 실패 원인이 확정되지 않아 수집기·워크플로 수정 보류. 현재 커넥터에 workflow_dispatch 실행 및 Secret 쓰기 수단 없음.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 23:50 KST
- 22:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 702067.503 ETH, 관측 16:41:09.122 KST, blob 6c1a80ad01e1a2c3436f3d630a8031e910f8b5a0 동일. 23:50:05 기준 25735.878초(7시간 8분 55.878초) 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 이번 회차에는 저장소 main 최근 전체 실행 20건과 schedule 50건을 API로 직접 조회 성공(https://api.github.com/repos/changwookseo/eth-cvd-monitor/actions/runs?branch=main&event=schedule&per_page=50). 후자에서 OKX OI 12건 모두 success, 최신 #50753301809 (16:40:58 KST), 직전 #50707060740 (10:22:39 KST), 6시간 18분 19초 간격. 최근 10개 커밋별 schedule 조회도 동일 결론. 전용 워크플로 #398939455 state=active 확인. 전용 runs 목록 URL은 커넥터 거절, 저장소 전체 최근 범위만 검증. workflow_run 최근 10건 별도 조회에서 최신 OKX OI 보조 실행은 11월 26일 08:14:48 KST; 현재 보조 실행 연속성 미확인. 최근 전체 실행에서 Schedule Test도 OI와 비슷하게 간헐적 실행; 원인 확정 아님.
- 최신 기존 [#50753301809](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50753301809) job 156614947252의 수집·신선도·저장 success 및 원문 PASS/STORED 재확인. 관측·수집시각·ETH OI·계약수·USD 값 모두 main JSON과 일치. 신규 JSON 갱신과 인접 5분 독립 자동 갱신 없음(조회 범위). 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 최신 실측 반영 미검증.
- https://www.githubstatus.com/ 12월 21일 공개 장애 없음, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 21일 07:17 UTC 공개 표본 24시간 지연 중앙값 8분, 15분 초과 20% 재확인. 이미 비정각 cron 및 보조 트리거가 설정된 상태이며, 해당 저장소 원인 미확정으로 불필요한 코드/예약 변경 보류.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 22:50 KST
- 21:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 702067.503 ETH, 관측 16:41:09.122 KST, 22:50:05 기준 22135.878초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50753301809 success 재확인, 신규 JSON 갱신 없음. 전체 실행 목록, 인접 5분 연속 갱신, 이번 회차 원문 로그 대조 및 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://www.githubstatus.com/ 12월 21일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 21일 07:17 UTC 공개 표본 24시간 지연 중앙값 8분, 15분 초과 20% (직전 7분/16%). 해당 저장소 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 21:50 KST
- 20:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 702067.503 ETH, 관측 16:41:09.122 KST, blob 6c1a80ad01e1a2c3436f3d630a8031e910f8b5a0 동일. 21:50:08 기준 18538.878초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50753301809 success 재확인, 신규 OI JSON 갱신 없음. 전체 실행 목록, 인접 5분 연속 갱신, 이번 회차 원문 로그 대조 및 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://www.githubstatus.com/?date=22082019 12월 21일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 21일 03:17 UTC 공개 표본 24시간 지연 중앙값 7분, 15분 초과 16%. 저장소 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 20:50 KST
- 19:50 최신 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 702067.503 ETH, 관측 16:41:09.122 KST, blob 6c1a80ad01e1a2c3436f3d630a8031e910f8b5a0 동일. 20:50:05 기준 14935.878초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50753301809 success 재확인, 신규 OI JSON 갱신 없음. 전체 실행 목록, 인접 5분 연속 갱신, 이번 회차 원문 로그 대조 및 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 다른 후보 실행은 순차 복구 근거 아님.
- https://www.githubstatus.com/ 12월 21일 공개 장애 없음. https://owlerter.com/github-actions-schedules 12월 21일 03:17 UTC 공개 표본 24시간 지연 중앙값 7분, 15분 초과 16% 재확인. 해당 저장소 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 19:50 KST
- 18:50 최신 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 702067.503 ETH, 관측 16:41:09.122 KST, blob 6c1a80ad01e1a2c3436f3d630a8031e910f8b5a0 동일. 19:50:06 기준 11336.878초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50753301809 success 재확인, 신규 OI JSON 갱신 없음. 전체 실행 목록, 인접 5분 연속 갱신, 이번 회차 원문 로그 대조 및 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 다른 후보 실행은 순차 복구 근거 아님.
- https://www.githubstatus.com/ 12월 21일 공개 장애 없음, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 21일 03:17 UTC 공개 표본 24시간 지연 중앙값 7분, 15분 초과 16% 재확인. 해당 저장소 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 18:50 KST
- 17:50 최신 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 702067.503 ETH, 관측 16:41:09.122 KST, blob 6c1a80ad01e1a2c3436f3d630a8031e910f8b5a0 동일. 18:50:05 기준 7735.878초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50753301809 success 재확인, 신규 OI JSON 갱신 없음. 전체 실행 목록, 인접 5분 연속 갱신, 이번 회차 원문 로그 대조 및 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 다른 후보 실행은 순차 복구 근거 아님.
- https://owlerter.com/github-actions-schedules 12월 21일 03:17 UTC 공개 표본 24시간 지연 중앙값 7분, 15분 초과 16%. https://github.com/orgs/community/discussions/216069 12월 20일 타 비공개 저장소 예약 미실행 사례 확인. 해당 저장소 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 17:50 KST
- 16:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 702067.503 ETH, 관측 16:41:09.122 KST, blob 6c1a80ad01e1a2c3436f3d630a8031e910f8b5a0 동일. 17:50:05 기준 4135.878초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50753301809 success 재확인, 신규 OI JSON 갱신 없음. 전체 실행 목록, 인접 5분 연속 갱신, 이번 회차 원문 로그 대조 및 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 다른 후보 실행은 순차 복구 근거 아님.
- https://owlerter.com/github-actions-schedules 12월 21일 00:17 UTC 공개 표본 24시간 지연 중앙값 6분, 15분 초과 11%. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 예약 지연 및 누락 가능성 명시. 해당 저장소 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 16:50 KST
- 15:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50753301809](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50753301809) success, job 156614947252 수집·신선도·저장 success. 원문 로그 PASS/STORED 및 관측·수집시각·OI·계약·USD 값 main JSON 일치. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/005aed67df90839a5a19f521d44484e163d67076) JSON blob 6c1a80ad01e1a2c3436f3d630a8031e910f8b5a0 main과 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 702067.503 ETH, 관측 16:41:09.122 KST, 수집 16:41:09.201920 KST. 직전 대비 +14025.304 ETH, 관측 간격 22696.157초, 16:50:05 기준 535.878초 경과, 300초 신선도 미충족; 현재값 사용 금지. 최근 10개 커밋별 schedule 조회, 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ 12월 21일 공개 장애 없음, Actions 정상 표시. 해당 저장소 지연 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 다른 후보 실행은 순차 복구 근거 아님. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 15:50 KST
- 14:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 688042.199 ETH, 관측 10:22:52.965 KST, blob a3fa36ce6a0ec38aa851bcdf3ffc2fa119f5243c 동일. 15:50:05 기준 19632.035초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50707060740 success 재확인, 신규 OI JSON 갱신 없음. 펀딩 및 선물 CVD 후보 실행은 OI 증거 또는 순차 복구 완료로 인정하지 않음. 전체 실행 목록, 인접 5분 연속 갱신, 이번 회차 원문 로그 대조 및 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://www.githubstatus.com/?when=aug2026 및 https://owlerter.com/github-actions-schedules 재검색: 12월 7일 장애 해결 기록 및 12월 20일 20:17 UTC 공개 표본 24시간 지연 중앙값 6분, 15분 초과 13% 확인. 해당 저장소 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 14:50 KST
- 13:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 688042.199 ETH, 관측 10:22:52.965 KST, blob a3fa36ce6a0ec38aa851bcdf3ffc2fa119f5243c 동일. 14:50:05 기준 16032.035초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50707060740 success 재확인, 신규 OI JSON 갱신 없음. 신규 기술지표 실행은 OI 증거 아님. 전체 실행 목록, 인접 5분 연속 갱신, 이번 회차 원문 로그 대조 및 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://www.githubstatus.com/?when=aug2026 및 https://github.com/orgs/community/discussions/215675 재검색: 12월 7일 장애 해결 및 12월 15일 타 저장소 장시간 예약 지연 사례 확인. 현재 저장소 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 13:50 KST
- 12:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 688042.199 ETH, 관측 10:22:52.965 KST, blob a3fa36ce6a0ec38aa851bcdf3ffc2fa119f5243c 동일. 13:50:06 기준 12433.035초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50707060740 success 재확인, 신규 JSON 갱신 없음. 전체 실행 목록 및 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 다른 후보 실행은 순차 복구 근거 아님.
- https://owlerter.com/github-actions-schedules 12월 20일 20:17 UTC 공개 표본 24시간 지연 중앙값 6분, 15분 초과 13%. https://www.githubstatus.com// 12월 16~17일 장애 해결 기록 확인. 현재 저장소 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 12:50 KST
- 11:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 688042.199 ETH, 관측 10:22:52.965 KST, blob a3fa36ce6a0ec38aa851bcdf3ffc2fa119f5243c 동일. 12:50:05 기준 8832.035초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50707060740 및 #50687290230 success 재확인, 신규 JSON 갱신 없음. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX API 웹 접근 실패. 다른 후보 실행은 순차 복구 근거 아님.
- https://www.githubstatus.com/?when=aug2026 및 https://www.githubstatus.com/%3Fdate%3D22082019 재검색: 12월 7일·10일 장애 해결 기록 확인, 현재 저장소 원인 미확정. 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 11:50 KST
- 10:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 688042.199 ETH, 관측 10:22:52.965 KST, blob a3fa36ce6a0ec38aa851bcdf3ffc2fa119f5243c 동일. 5232.035초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50707060740 및 #50687290230 success 재확인, 신규 OI JSON 갱신 없음. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 다른 후보 실행은 순차 복구 근거 아님.
- https://www.githubstatus.com// 12월 7일·10일 장애 해결 기록 및 https://owlerter.com/github-actions-schedules 12월 20일 14:17 UTC 공개 표본 24시간 지연 중앙값 5분, 15분 초과 13% 재확인. 현재 저장소 원인 미확정; 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 10:50 KST
- 09:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 최근 10개 커밋별 schedule 조회에서 신규 독립 [#50707060740](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50707060740) success, job 156468862701 수집·신선도·저장 success. 원문 로그 PASS/STORED 및 관측·수집시각·OI·계약·USD 값 main JSON 일치. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/12cbe909caf56214798b6380c4bb8b6c28334e86) JSON blob a3fa36ce6a0ec38aa851bcdf3ffc2fa119f5243c (main a3fa36ce6a0ec38aa851bcdf3ffc2fa119f5243c).
- OKX ETH-USDT-SWAP 단일 거래소 OI 688042.199 ETH, 관측 10:22:52.965 KST, 수집 10:22:53.015967 KST. 직전 대비 +1911.316 ETH, 관측 간격 11220.654초, 10:50:05 기준 1632.035초 경과, 300초 신선도 미충족; 현재값 사용 금지. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://www.githubstatus.com/?when=aug2026 12월 7일 장애 해결 기록 및 https://owlerter.com/github-actions-schedules 12월 20일 14:17 UTC 공개 표본 24시간 지연 중앙값 5분, 15분 초과 13% 재확인. 해당 저장소 원인 미확정. 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 다른 후보 실행은 순차 복구 근거 아님. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 09:50 KST
- 08:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 686130.883 ETH, 관측 07:15:52.311 KST, blob 195892ecb62159c2de6bf8e2748bbcf2c5225795 동일. 09:50:05 기준 9252.689초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50687290230 success 재확인, 신규 OI JSON 갱신 없음. 신규 펀딩/CVD 후보 실행은 OI 증거 또는 순차 복구 검증으로 인정하지 않음. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://github.com/orgs/community/discussions/215675 (12월 15일) 타 저장소 13~19시간 예약 지연 사례 확인; https://owlerter.com/github-actions-schedules 12월 20일 14:17 UTC 공개 표본 24시간 지연 중앙값 5분, 15분 초과 13%. 해당 저장소 원인 미확정. 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 08:50 KST
- 07:50 최신 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 686130.883 ETH, 관측 07:15:52.311 KST, blob 195892ecb62159c2de6bf8e2748bbcf2c5225795 동일. 08:50:05 기준 5652.689초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50687290230 success 재확인, 신규 JSON 갱신 없음. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?when=aug2026 및 https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/ 재검색: 12월 7일 장애 및 12월 9일 공개 과거 concurrency 장애 분석 확인. 해당 저장소 원인 미확정. 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 07:50 KST
- 06:50 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50687290230](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50687290230) success, job 156406176240 수집·신선도·저장 success. 원문 로그의 실제 PASS/STORED, 관측·수집시각·OI·계약·USD 값과 main JSON 일치, [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/8b35c7c17044e1422062ec2818c565f70294406e) diff 확인, blob 195892ecb62159c2de6bf8e2748bbcf2c5225795.
- OKX ETH-USDT-SWAP 단일 거래소 OI 686130.883 ETH, 관측 07:15:52.311 KST, 수집 07:15:52.363437 KST. 직전 대비 -11975.480 ETH, 관측 간격 3시간 18분 19.627초. 07:50:05 기준 2052.689초 경과, 300초 신선도 미충족; 현재값 사용 금지. 최근 10개 커밋별 schedule 조회에서 이전 #50666330329 및 신규 실행 확인, 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com// 12월 10일 및 7일 장애 해결 기록, https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 예약 지연·누락 가능성 재확인. 저장소 지연 원인 미확정, 이미 비정각 예약 및 보조 트리거 존재하여 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 다른 후보 실행은 복구 검증으로 인정하지 않음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 06:50 KST
- 05:50 최신 체크포인트 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 698106.363 ETH, 관측 03:57:32.684 KST, blob 72c8318a4a3a2fe64052de96f9146a2d017b5538 동일. 06:50:05 기준 10352.316초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50666330329 success 재확인, 신규 OI JSON 갱신 없음. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 다른 후보 실행은 OI 증거 아님. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?when=aug2026 및 https://www.loopwerk.io/articles/2026/github-actions-schedule-reliability/ 재검색: 12월 7일 장애 해결 기록 및 플랫폼 예약 지연 사례 확인, 현재 저장소 원인 미확정. 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 05:50 KST
- 04:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 698106.363 ETH, 관측 03:57:32.684 KST, blob 72c8318a4a3a2fe64052de96f9146a2d017b5538 동일. 05:50:05 기준 6752.316초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 [#50666330329](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50666330329) success 재확인, 신규 JSON 갱신 없음. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 다른 후보 실행은 OI 증거 아님.
- https://owlerter.com/github-actions-schedules 재검색: 12월 20일 12:17 UTC 기준 공개 표본 24시간 지연 중앙값 5분, 15분 초과 13%. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 예약 지연·누락 가능성 확인. 저장소 원인 미확정, 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 04:50 KST
- 03:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50666330329](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50666330329) success, job 156340213449 수집·신선도·저장 success. 원문 로그 PASS/STORED 및 JSON 필드 일치, [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/a00111671b385704a729a6e37e18d53038224ed9) blob 72c8318a4a3a2fe64052de96f9146a2d017b5538 main과 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 698106.363 ETH, 관측 03:57:32.684 KST, 수집 03:57:32.770629 KST. 직전 대비 -918.809 ETH, 관측 간격 4시간 9분 8.876초. 04:50:05 기준 3152.316초 경과, 300초 신선도 미충족; 현재값 사용 금지. 최근 10개 커밋별 schedule 조회, 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 다른 기존 펀딩/CVD 후보 실행은 이번 복구 단계의 검증으로 인정하지 않음. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://blog.github.com/news-insights/company-news/github-availability-report-november-2026/ (12월 9일) 과거 Actions concurrency 잠금 장애 확인, https://www.githubstatus.com/?when=aug2026 12월 7일 장애 해결 기록 확인. 현재 저장소 지연 원인 미확정, 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 03:50 KST
- 02:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 699025.172 ETH, 관측 12월 20일 23:48:23.808 KST, blob 1da17d508a99da7021843af24d90d0570963bf66 동일. 03:50:05 기준 14501.192초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50639574750 success 재확인, 신규 OI JSON 갱신 없음. 다른 후보 및 기술지표 실행 성공은 OI 증거 아님. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://owlerter.com/github-actions-schedules 12월 20일 12:17 UTC 기준 24시간 지연 중앙값 5분, 15분 초과 13%. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 예약 지연·누락 가능성 재확인. 해당 저장소 원인 미확정, 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 02:50 KST
- 01:50 최신 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 699025.172 ETH, 관측 12월 20일 23:48:23.808 KST, blob 1da17d508a99da7021843af24d90d0570963bf66 동일. 02:50:05 기준 10901.192초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50639574750 success 재확인, 신규 OI JSON 갱신 없음. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 다른 후보 실행은 OI 증거 아님.
- https://owlerter.com/github-actions-schedules 재검색: 12월 20일 08:17 UTC 기준 24시간 지연 중앙값 5분, 15분 초과 13%. https://www.loopwerk.io/articles/2026/github-actions-schedule-reliability/ 에서 플랫폼 예약 지연 관련 지원 답변 사례 확인(제3자 보고, 해당 저장소 원인 입증 아님). 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 01:50 KST
- 00:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 699025.172 ETH, 관측 12월 20일 23:48:23.808 KST, blob 1da17d508a99da7021843af24d90d0570963bf66 동일. 01:50:05 기준 7301.192초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50639574750 success 재확인, 신규 JSON 갱신 없음. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 다른 후보 실행은 OI 증거 아님.
- https://www.githubstatus.com/history 및 https://owlerter.com/github-actions-schedules 재검색: 12월 20일 08:17 UTC 기준 외부 24시간 지연 중앙값 5분, 15분 초과 13%. 저장소 지연 원인 미확정, 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-21 00:50 KST
- 23:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 699025.172 ETH, 관측 12월 20일 23:48:23.808 KST, blob 1da17d508a99da7021843af24d90d0570963bf66 동일. 00:50:05 기준 3701.192초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50639574750 success 재확인, 신규 JSON 갱신 없음. 전체 실행 목록 및 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://www.githubstatus.com/history 및 https://owlerter.com/github-actions-schedules 재검색: 12월 20일 04:17 UTC 기준 외부 24시간 지연 중앙값 5분, 15분 초과 13%. 저장소 지연 원인 미확정, 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 23:50 KST
- 22:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50639574750](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50639574750) success, job 156256482801 수집·신선도·저장 success, 원문 로그 PASS/STORED 및 JSON 주요 필드 일치. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/7495a665238fad1dfd86ceaf9375df3856efc7de) diff 확인, main blob 1da17d508a99da7021843af24d90d0570963bf66.
- OKX ETH-USDT-SWAP 단일 거래소 OI 699025.172 ETH, 관측 23:48:23.808 KST, 수집 23:48:23.871322 KST. 직전 대비 -32559.060 ETH (-4.45%), 관측 간격 6시간 16분 1.901초. 23:50:05 기준 101.192초 경과, 300초 신선도 충족. 최근 10개 커밋별 schedule 조회에서 인접 5분 연속 갱신 미입증; 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 및 https://owlerter.com/github-actions-schedules 재검색: 12월 20일 04:17 UTC 기준 외부 24시간 지연 중앙값 5분, 15분 초과 13%. 저장소 지연 원인 미확정으로 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 22:50 KST
- 21:50 최신 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 731584.232 ETH, 관측 17:32:21.907 KST, blob 548aaf9ac2213b86d1ea18a5eef63dee60b1e22b 동일. 22:50:05 기준 19063.093초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회 성공, 기존 #50602296614 success 재확인. 신규 OI 실행 및 JSON 갱신 미확인. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 다른 후보 워크플로 성공은 OI 증거 아님.
- https://owlerter.com/github-actions-schedules 12월 20일 04:17 UTC 기준 24시간 지연 중앙값 5분, 15분 초과 13%. https://github.com/orgs/community/discussions/215675 12월 15일 장시간 지연 사례 및 https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 공식 지연·누락 가능성 확인. 해당 저장소 원인 미확정, 이미 비정각 예약이므로 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 21:50 KST
- 20:50 최신 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 731584.232 ETH, 관측 17:32:21.907 KST, blob 548aaf9ac2213b86d1ea18a5eef63dee60b1e22b 동일. 21:50:05 기준 15463.093초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회 성공, 기존 #50602296614 success 재확인. 신규 OI 실행 및 JSON 갱신 미확인. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://owlerter.com/github-actions-schedules 12월 20일 04:17 UTC 기준 최근 24시간 지연 중앙값 5분, 15분 초과 13%. https://www.githubstatus.com/history 12월 18일 push/LFS 장애와 현재 지연 인과관계 미확인. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연·누락 가능성 재확인. 이미 비정각 예약 및 간헐적 성공이 있어 원인 미확정 상태에서 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 20:50 KST
- 19:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 731584.232 ETH, 관측 17:32:21.907 KST, blob 548aaf9ac2213b86d1ea18a5eef63dee60b1e22b 동일. 20:50:06 기준 11864.093초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회 성공, 기존 #50602296614 success 재확인. 신규 OI 실행 및 JSON 갱신 미확인. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 예약 지연·누락 가능성, https://owlerter.com/github-actions-schedules 12월 20일 02:17 UTC 기준 24시간 지연 중앙값 5분 재확인. https://github.com/orgs/community/discussions/215889 12월 18일 유사 사례는 참고만 함. 원인 미확정, 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 19:50 KST
- 18:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 731584.232 ETH, 관측 17:32:21.907 KST, blob 548aaf9ac2213b86d1ea18a5eef63dee60b1e22b 동일. 19:50:05 기준 8263.093초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회: #50602296614 success 재확인, 신규 OI 실행 및 JSON 갱신 미확인. 전체 실행 목록 및 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 기존 펀딩비·선물 CVD 후보 성공은 OI 게이트 증거 아님.
- https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 예약 지연 및 누락 가능성 재확인. https://owlerter.com/github-actions-schedules 12월 20일 02:17 UTC 기준 24시간 지연 중앙값 5분. https://www.githubstatus.com/ 공개 장애 기록 검색, 해당 저장소 지연 원인 미확정. 이미 비정각 예약이며 간헐적 성공이 있어 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 18:50 KST
- 17:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 731584.232 ETH, 관측 17:32:21.907 KST, blob 548aaf9ac2213b86d1ea18a5eef63dee60b1e22b 동일. 18:50:05 기준 4663.093초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50602296614 success 재확인, 신규 OI 실행 및 JSON 갱신 미확인. 전체 실행 목록 및 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 기존 펀딩비·선물 CVD 후보 성공은 OI 게이트 증거 아님.
- https://www.githubstatus.com/history 재검색: 12월 18일 push/LFS 장애와 현재 지연 인과관계 미확인. https://owlerter.com/github-actions-schedules 12월 20일 02:17 UTC 기준 24시간 지연 중앙값 5분. 이미 비정각 예약이며 간헐적 성공이 있어 원인 미확정 상태에서 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 17:50 KST
- 16:50 체크포인트 먼저 확인, main 수집기·워크플로·보고서 호출 규칙 재조회. 신규 독립 schedule [#50602296614](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50602296614) success, job 156139788687 수집·신선도·저장 단계 success 및 STORED 원문 확인. 로그 주요 필드 대조 PASS, [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/5ca6c388f5feb832386f8fda0ad7698b315fdd63) JSON blob 548aaf9ac2213b86d1ea18a5eef63dee60b1e22b.
- OKX ETH-USDT-SWAP 단일 거래소 OI 731584.232 ETH, 관측 17:32:21.907 KST, 직전 대비 +14592.098 ETH, 관측 간격 22324.653초, 17:50:05 기준 1063.093초 경과로 300초 신선도 미충족. 최근 10개 커밋별 schedule 조회에서 인접 5분 연속 성공 미입증, 전체 실행 목록 미검증. 기존 펀딩비 및 선물 CVD 후보 실행 success는 OI 게이트 통과 증거 아님. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 재검색: 12월 18일 push/LFS 장애 복구 기록과 현재 지연 인과관계 미확인. 원인 미확정으로 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 16:50 KST
- 15:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 716992.134 ETH, 관측 11:20:17.254 KST, blob 263c4f2dc8db0ca71b65266efe16c64784a372c8 동일. 16:50:05 기준 19787.746초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회: 기존 #50569753833 success 재확인, 신규 OI 실행 및 JSON 갱신 미확인. 선물 CVD 후보 #50598450144 conclusion=null은 OI 성공 증거 아님. 전체 실행 목록, 인접 5분 연속 갱신, 별도 OKX 원시 응답 및 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 재검색: 12월 18일 push/LFS 장애 복구 기록과 현재 지연 인과관계 미확인. 원인 미확정으로 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 15:50 KST
- 14:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 716992.134 ETH, 관측 11:20:17.254 KST, blob 263c4f2dc8db0ca71b65266efe16c64784a372c8 동일. 15:50:05 기준 16187.746초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회: 기존 #50569753833 success 재확인, 신규 OI 실행 및 JSON 갱신 미확인. 전체 실행 목록 및 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패. 신규 로그 대조 대상 없음.
- https://www.githubstatus.com/history 재검색: 12월 18일 push/LFS 장애 복구 기록, 현재 지연 인과관계 미확인. 지연 원인 미확정으로 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 14:50 KST
- 13:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 716992.134 ETH, 관측 11:20:17.254 KST, blob 263c4f2dc8db0ca71b65266efe16c64784a372c8 동일. 14:50:05 기준 12587.746초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50569753833 success 재확인, 신규 OI 실행 및 JSON 갱신 미확인. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://www.githubstatus.com/history 재검색: 12월 18일 장애와 현재 지연 인과관계 미확인. https://owlerter.com/github-actions-schedules 12월 19일 20:17 UTC 기준 24시간 지연 중앙값 5분. 원인 미확정으로 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 13:50 KST
- 12:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 716992.134 ETH, 관측 11:20:17.254 KST, blob 263c4f2dc8db0ca71b65266efe16c64784a372c8 동일. 13:50:05 기준 8987.746초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50569753833 success 재확인, 신규 기술지표 #50582587023 success는 OI 성공 아님. 신규 OI 실행 및 JSON 갱신 미확인. 전체 실행 목록, 인접 5분 연속 갱신, 완성 보고서 실측 반영 미검증. 별도 OKX 원시 API 웹 접근 실패.
- https://www.githubstatus.com/ 및 https://www.githubstatus.com/history 재조회: 공개 Actions 정상 표시, 12월 18일 push/LFS 장애 복구 기록과 현재 지연 인과관계 미확인. 원인 미확정으로 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 12:50 KST
- 11:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 716992.134 ETH, 관측 11:20:17.254 KST, blob 263c4f2dc8db0ca71b65266efe16c64784a372c8 동일. 12:50:05 기준 5387.746초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50569753833 및 #50554089963 success 재확인, 신규 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 후보 펀딩비·선물 CVD 실행은 선행 게이트 통과 증거로 사용하지 않음.
- https://www.githubstatus.com/?today= 공개 상태 Actions 정상, 12월 18일 push/LFS 장애 복구 기록과 현재 지연 인과관계 미확인. https://owlerter.com/github-actions-schedules 12월 19일 17:17 UTC 기준 24시간 지연 중앙값 5분. https://docs.github.com/en/actions/how-to/troubleshoot-workflows 예약 지연/누락 가능성 확인. 이미 비정각 예약이며 간헐적 성공이 있어 원인 미확정 상태에서 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 11:50 KST
- 10:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50569753833](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50569753833) success, job 156038698789 수집·신선도·저장 단계 success. 원문 로그 PASS/STORED 및 관측·수집시각·OI·계약·USD 값 확인. [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/db9d6122413f09029d4ac58911c6ddecf1ef86d4)과 main JSON blob/내용 일치 PASS.
- OKX ETH-USDT-SWAP 단일 거래소 OI 716992.134 ETH, 관측 2026-12-20T02:20:17.254000+00:00, 수집 2026-12-20T02:20:17.337401+00:00, blob 263c4f2dc8db0ca71b65266efe16c64784a372c8. 직전 대비 +836.996 ETH (+0.12%), 관측 간격 10135.530초. 11:50:05 기준 1787.746초 경과, 300초 신선도 미충족; 현재값 사용 금지. 최근 10개 커밋별 schedule 조회에서 인접 5분 연속 성공 미입증; 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 12월 18일 push/LFS 장애 복구 기록, 현재 지연과 인과관계 미확인. https://owlerter.com/github-actions-schedules 12월 19일 13:17 UTC 기준 24시간 지연 중앙값 5분. 지연 원인 미확정; 근거 없는 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 10:50 KST
- 09:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 716155.138 ETH, 관측 08:31:21.724 KST, blob 7d52cb93597f5375d24a6baad88497656c177ea8 동일. 10:50:08 기준 8326.276초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50554089963 및 #50536582113 success 재확인, 신규 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 공개 장애 이력 재검색: 12월 18일 push/LFS 장애 복구 기록, 이번 지연과 인과관계 미확인. https://owlerter.com/github-actions-schedules 12월 19일 13:17 UTC 기준 24시간 지연 중앙값 5분. 저장소 지연 원인 미확정; 근거 없는 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 09:50 KST
- 08:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 716155.138 ETH, 관측 08:31:21.724 KST, blob 7d52cb93597f5375d24a6baad88497656c177ea8 동일. 09:50:05 기준 4723.276초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50554089963 및 #50536582113 success 재확인, 신규 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 공개 장애 이력 재검색; https://owlerter.com/github-actions-schedules 12월 19일 17:17 UTC 기준 24시간 지연 중앙값 5분. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연/누락 가능성 확인. 저장소 지연 원인 미확정; 근거 없는 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 08:50 KST
- 07:50 체크포인트 먼저 확인 후 main 수집기·워크플로·보고서 호출 규칙·JSON 재조회. 신규 독립 schedule [#50554089963](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50554089963) success, job 155989473402 수집·신선도·저장 success. 원문 로그 JSON 및 PASS/STORED 확인, [저장 커밋](https://github.com/changwookseo/eth-cvd-monitor/commit/5b495bea72030cf863e7dcc02db4599381da8fd0)의 JSON과 main blob 7d52cb93597f5375d24a6baad88497656c177ea8 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 716155.138 ETH, 관측 08:31:21.724 KST, 수집 08:31:21.799235 KST. 직전 대비 -13792.452 ETH (-1.89%), 관측 간격 2시간 56분 16.488초. 08:50:05 기준 1123.276초 경과, 300초 신선도 미충족; 현재값 사용 금지. 최근 10개 커밋별 schedule 조회에서 인접 5분 연속 성공 미입증; 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ Actions 정상, 12월 19일 신규 장애 미보고. https://owlerter.com/github-actions-schedules 12월 19일 17:17 UTC 기준 24시간 지연 중앙값 5분(일일 주기 중심 표본). 저장소 지연 원인 미확정, 근거 없는 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 07:50 KST
- 06:50 최신 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 729947.590 ETH, 관측 05:35:05.236 KST, blob 9e255b1940ad016a6dbcccfcec573436f0c719b3 동일. 07:50:05 기준 8099.764초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50536582113 success 재확인, 신규 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 공개 장애 이력 및 https://owlerter.com/github-actions-schedules 재검색: 12월 19일 13:17 UTC 기준 24시간 지연 중앙값 5분. GitHub 공식 문서 https://docs.github.com/en/actions/how-to/troubleshoot-workflows 에서 예약 지연/누락 가능성 확인, 본 저장소 원인은 미확정. 이미 비정각 예약이므로 근거 없는 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 06:50 KST
- 05:50 최신 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 729947.590 ETH, 관측 05:35:05.236 KST, blob 9e255b1940ad016a6dbcccfcec573436f0c719b3 동일. 06:50:05 기준 4499.764초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50536582113 및 #50518692364 success 재확인, 신규 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ Actions 정상 표시, 12월 19일 신규 장애 미보고. https://owlerter.com/github-actions-schedules 12월 19일 13:17 UTC 기준 24시간 지연 중앙값 5분. 저장소 지연 원인 미확정; 근거 없는 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 05:50 KST
- 04:50 체크포인트 먼저 확인. main 수집기·워크플로·보고서 호출 규칙 및 JSON 재조회. 신규 독립 schedule [#50536582113](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50536582113) success, job 155934741268 수집·신선도·저장 success, 원문 PASS/STORED 및 관측시각·수집시각·OI·계약·USD 일치. 저장 커밋 [c2be489](https://github.com/changwookseo/eth-cvd-monitor/commit/c2be4894f29de04c36ae635bfedc957c0b5b9a50), main JSON blob/내용 대조 PASS.
- OKX ETH-USDT-SWAP 단일 거래소 OI 729947.590 ETH, 관측 05:35:05.236 KST, 수집 05:35:05.289224 KST, blob 9e255b1940ad016a6dbcccfcec573436f0c719b3. 직전 대비 +2750.558 ETH (+0.38%), 관측 간격 2시간 54분 6.955초. 05:50:05 기준 899.764초 경과, 300초 신선도 미충족. 최근 10개 커밋별 schedule 조회에서 인접 5분 연속 성공 미입증; 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ Actions 정상 표시, 12월 19일 신규 장애 미보고. https://owlerter.com/github-actions-schedules 12월 19일 13:17 UTC 기준 24시간 지연 중앙값 5분(일일 주기 중심 표본). 저장소 지연 원인 미확정, 근거 없는 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 04:50 KST
- 03:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 727197.032 ETH, 관측 02:40:58.281 KST, blob a6fb272d9b74f8adad66aca18ed77f380b5cbc92 동일. 7746.719초 경과, 300초 신선도 미충족.
- 최근 10개 커밋별 schedule 조회에서 #50518692364 success 재확인, 신규 OI 실행 미확인. 전체 실행 목록, 5분 연속 갱신, 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증.
- https://owlerter.com/github-actions-schedules 12월 19일 13:17 UTC 기준 24시간 지연 중앙값 5분. https://www.githubstatus.com/ 공개 검색 재수행. 지연 원인 미확정으로 코드 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 및 보호 대상 변경 없음. 전체 복구 미완료.

## 자동 복구 점검 — 2026-12-20 03:50 KST
- 02:50 최신 체크포인트 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 727197.032 ETH, 관측 02:40:58.281 KST, blob a6fb272d9b74f8adad66aca18ed77f380b5cbc92 동일. 03:50:06 기준 4147.719초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 #50518692364 success 재확인, 신규 OI 실행 미확인. 신규 기술지표 실행 #50522619536은 OI 성공이 아님. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?today= Actions 정상 표시; https://owlerter.com/github-actions-schedules 12월 19일 13:17 UTC 기준 24시간 지연 중앙값 5분. 저장소 지연 원인 미확정; 근거 없는 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 02:50 KST
- 01:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50518692364](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50518692364) success, job 155878922908 수집·신선도·저장 success. 원문 로그 JSON 필드 및 PASS/STORED 확인, 저장 커밋 [68884a7](https://github.com/changwookseo/eth-cvd-monitor/commit/68884a71a9348a2f3f435cfcef32b2f9f53d88f8) JSON과 main blob/내용 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 727197.032 ETH, 관측 12월 20일 02:40:58.281 KST, 수집 02:40:58.359126 KST, blob a6fb272d9b74f8adad66aca18ed77f380b5cbc92. 직전 대비 -7570.699 ETH (-1.03%), 관측 간격 4시간 29분 7.782초. 02:50:05 기준 546.719초 경과, 300초 신선도 미충족; 현재값 사용 금지. 최근 10개 커밋별 schedule 조회 범위에서 인접 5분 연속 성공 미입증; 전체 실행 목록 미검증. 기존 펀딩 및 CVD 후보 예약 성공은 별도 관측이며 해당 단계 복구 승인 아님. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ Actions 정상, 12월 19일 신규 장애 미보고. https://owlerter.com/github-actions-schedules 12월 19일 13:17 UTC 기준 24시간 지연 중앙값 5분(일일 주기 중심 표본으로 본 저장소 5분 주기와 직접 비교 불가). 지연 원인 미확정, 근거 없는 코드/예약 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 01:50 KST
- 00:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 734767.731 ETH, 관측 12월 19일 22:11:50.499 KST, blob 7ad43b85219a3bfa60448839e0f77a6abe8c4eba 동일. 13094.501초 경과(01:50:05 기준), 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50491514142 success 재확인; 신규 OI 실행 미확인. 다른 워크플로 성공은 OI 성공으로 간주하지 않음. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ Actions 정상, 12월 19일 신규 장애 미보고. https://owlerter.com/github-actions-schedules 12월 19일 13:17 UTC 기준 24시간 지연 중앙값 5분. 저장소 원인 미확정, 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-20 00:50 KST
- 23:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 734767.731 ETH, 관측 12월 19일 22:11:50.499 KST, blob 7ad43b85219a3bfa60448839e0f77a6abe8c4eba 동일. 9494.501초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50491514142 success 재확인; 신규 OI 실행 미확인. 다른 워크플로 성공은 OI 성공으로 간주하지 않음. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?today= Actions 정상 표시; https://owlerter.com/github-actions-schedules 12월 19일 06:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 원인 미확정, 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 23:50 KST
- 22:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 734767.731 ETH, 관측 22:11:50.499 KST, blob 7ad43b85219a3bfa60448839e0f77a6abe8c4eba 동일. 5894.501초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50491514142 success 재확인, 신규 OI 실행 미확인. 다른 워크플로 성공은 OI 성공으로 간주하지 않음. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?today= Actions 정상 표시; https://owlerter.com/github-actions-schedules 12월 19일 06:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 원인 미확정; 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 22:50 KST
- 21:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50491514142](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50491514142) success, job 155794953503 수집·신선도·저장 success, 원문 PASS/STORED 및 JSON 필드 일치. 저장 커밋 [ba2aaeb](https://github.com/changwookseo/eth-cvd-monitor/commit/ba2aaeb7cc1501e02ad894c9263a89f6fcf6cdcb), main과 저장 blob/내용 일치 PASS.
- OKX ETH-USDT-SWAP 단일 거래소 OI 734767.731 ETH, 관측 22:11:50.499 KST, 수집 22:11:50.551408 KST, blob 7ad43b85219a3bfa60448839e0f77a6abe8c4eba. 직전 대비 -5400.898 ETH (-0.73%), 관측 간격 6시간 7분 49.269초. 22:50:05 기준 2294.501초 경과, 300초 신선도 미충족. 최근 10개 커밋별 schedule 조회 범위에서 인접 5분 연속 성공 미입증; 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?today= Actions 정상 표시, https://owlerter.com/github-actions-schedules 12월 19일 06:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 원인 미확정, 기존 cron 정각 회피 설정 유지. 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 다른 워크플로 성공은 OI 성공으로 간주하지 않음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 21:50 KST
- 20:50 최신 체크포인트 먼저 확인. main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 740168.629 ETH, 관측 16:04:01.230 KST, blob c96826fde1890f446a46908ced74178974b5f1a5 동일. 21:50:07 기준 20765.770초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 기존 OI #50457688536 success 재확인, 신규 OI 실행 미확인. 다른 워크플로의 성공은 OI 성공으로 간주하지 않음. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?today= Actions 정상 표시; https://owlerter.com/github-actions-schedules 12월 19일 06:17 UTC 기준 최근 24시간 지연 중앙값 6분. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연·누락 및 actor 문제 가능성 명시. 저장소 원인 미확정; 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 20:50 KST
- 19:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 740168.629 ETH, 관측 16:04:01.230 KST, blob c96826fde1890f446a46908ced74178974b5f1a5 동일. 20:50:06 기준 17164.770초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50457688536 success 재확인, 신규 독립 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 이전 로그 대조는 16:50 체크포인트 참조. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?today= Actions 정상 표시; https://owlerter.com/github-actions-schedules 12월 19일 06:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 지연 원인 미확정; 정각 회피 설정 유지, 근거 없는 수정 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 19:50 KST
- 18:50 최신 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 740168.629 ETH, 관측 16:04:01.230 KST, blob c96826fde1890f446a46908ced74178974b5f1a5 동일. 19:50:05 기준 13563.770초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50457688536 success 재확인; 신규 독립 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 이전 로그 대조는 16:50 체크포인트 참조. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?today= Actions 정상 표시; https://owlerter.com/github-actions-schedules 12월 19일 06:17 UTC 기준 최근 24시간 지연 중앙값 6분. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 예약 지연·누락 가능 명시. 저장소 원인 미확정; 이미 정각 회피 설정으로 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 18:50 KST
- 17:50 최신 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 740168.629 ETH, 관측 16:04:01.230 KST, blob c96826fde1890f446a46908ced74178974b5f1a5 동일. 18:50:04 기준 9962.770초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50457688536 success 재확인; 신규 독립 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 이전 로그 대조는 16:50 체크포인트 참조. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ 12월 19일 신규 장애 미보고, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 19일 06:17 UTC 기준 최근 24시간 지연 중앙값 6분. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연·누락 가능 명시. 저장소 원인 미확정; 이미 정각 회피 설정으로 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 17:50 KST
- 16:50 최신 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 740168.629 ETH, 관측 16:04:01.230 KST, blob c96826fde1890f446a46908ced74178974b5f1a5 동일. 17:50:04 기준 6362.770초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50457688536 success 재확인; 신규 독립 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 이전 로그 대조는 16:50 체크포인트 참조. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?today= Actions 정상 표시; https://owlerter.com/github-actions-schedules 12월 19일 06:17 UTC 기준 최근 24시간 지연 중앙값 6분, 당시 약 4분. 저장소 지연 원인 미확정; 이미 정각 회피 설정이므로 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 16:50 KST
- 15:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 최근 10개 커밋별 schedule 조회에서 신규 독립 [#50457688536](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50457688536) success, job 155689840779 수집·신선도·저장 단계 success, 원문 PASS/STORED 확인. 저장 커밋 [0ae54c6](https://github.com/changwookseo/eth-cvd-monitor/commit/0ae54c6f332d8cd494a802a77669e8dfbef62caa) JSON blob c96826fde1890f446a46908ced74178974b5f1a5, main blob c96826fde1890f446a46908ced74178974b5f1a5와 일치 여부 PASS; 로그 관측·수집시각·OI·계약수·USD 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 740168.629 ETH, 관측 16:04:01.230 KST, 수집 16:04:01.328387 KST. 직전 대비 +22680.226 ETH (+3.16%), 관측 간격 5시간 19분 28.049초. 16:50:06 기준 2764.770초 경과, 300초 신선도 미충족; 현재값 사용 금지. 인접 5분 독립 연속 갱신 및 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?today= 검색본 Actions 정상 표시; https://owlerter.com/github-actions-schedules 12월 19일 03:17 UTC 기준 24시간 지연 중앙값 6분. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 예약 지연·누락 가능 명시. 저장소 지연 원인 미확정; 이미 정각 회피 설정으로 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 15:50 KST
- 14:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 717488.403 ETH, 관측 10:44:33.181 KST, blob 2916d7bba1b45b6c7fa070416709a74377e6b616 동일. 15:50:05 기준 18331.819초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50427168875 success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 이전 로그 대조는 10:50 체크포인트 참조. 다른 지표 실행은 OI 증거로 인정하지 않음.
- https://www.githubstatus.com/?when=aug2026 검색본 12월 19일 신규 장애 미보고, Actions 정상 표시. https://pulsewatch.us/service/github-actions 05:13 UTC 정상 표시(단일 지역 접근성 확인). https://owlerter.com/github-actions-schedules 03:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 수시간 지연 원인 미확정; 이미 정각 회피 설정으로 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 14:50 KST
- 13:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 717488.403 ETH, 관측 10:44:33.181 KST, blob 2916d7bba1b45b6c7fa070416709a74377e6b616 동일. 14:50:05 기준 14731.819초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50427168875 success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 기술지표·펀딩·선물 CVD 후보 실행은 OI 증거로 인정하지 않음. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 이전 로그 대조는 10:50 체크포인트 참조.
- https://www.githubstatus.com/?when=aug2026 검색본 12월 19일 신규 장애 미보고, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 19일 03:17 UTC 기준 24시간 지연 중앙값 6분, 당시 약 5분 지연(직전과 동일). 공식 문서상 예약 지연·누락 가능하나 저장소 원인 미확정. 이미 정각 회피 설정이므로 근거 없는 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 13:50 KST
- 12:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 717488.403 ETH, 관측 10:44:33.181 KST, blob 2916d7bba1b45b6c7fa070416709a74377e6b616 동일. 13:50:05 기준 11131.819초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50427168875 success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 이전 로그 대조는 10:50 체크포인트 참조. 후속 후보 실행은 OI 게이트 통과로 인정하지 않음.
- https://owlerter.com/github-actions-schedules 12월 19일 03:17 UTC 기준 24시간 지연 중앙값 6분, 현재 약 5분. https://www.githubstatus.com/history 검색본 최신 표시 장애는 12월 17일로 시차 가능. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 에서 예약 지연·누락 가능 재확인. 저장소 수시간 지연 원인 미확정; 이미 정각 회피 설정이므로 근거 없는 cron 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 12:50 KST
- 11:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 717488.403 ETH, 관측 10:44:33.181 KST, blob 2916d7bba1b45b6c7fa070416709a74377e6b616 동일. 12:50:05 기준 7531.819초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50427168875 및 #50404101851 success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 이전 로그 대조는 10:50 체크포인트 참조.
- https://www.githubstatus.com/?when=aug2026 재조회: 12월 19일 신규 장애 미보고, Actions 정상 표시. https://owlerter.com/github-actions-schedules 는 12월 19일 01:17 UTC 기준 24시간 지연 중앙값 6분으로 이전 조회와 동일. https://github.com/orgs/community/discussions/215889 에 12월 18일 다른 비공개 저장소의 예약 누락·수시간 지연 사례가 있으나 본 저장소 원인 입증 아님. 공식 문서상 예약 지연·누락 가능; 이미 정각 회피 설정이므로 근거 없는 cron 변경 보류.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 11:50 KST
- 10:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 717488.403 ETH, 관측 10:44:33.181 KST, blob 2916d7bba1b45b6c7fa070416709a74377e6b616 동일. 11:50:04 기준 3930.819초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50427168875 및 #50404101851 success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 이전 로그 대조는 10:50 체크포인트 참조.
- https://www.githubstatus.com/history 및 https://owlerter.com/github-actions-schedules 재조회. 후자 12월 19일 01:17 UTC 기준 최근 24시간 지연 중앙값 6분, 현재 약 12분 지연. 저장소 수시간 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 10:50 KST
- 09:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 최근 10개 커밋별 schedule 조회에서 신규 독립 [#50427168875](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50427168875) completed/success, job 155591480647 수집·신선도·저장 단계 success, 원문 PASS/STORED 확인. 저장 커밋 [d83a279](https://github.com/changwookseo/eth-cvd-monitor/commit/d83a279c2831f9bed2675c04b954b58d511374f3)의 JSON과 main blob 2916d7bba1b45b6c7fa070416709a74377e6b616 일치; 로그 관측·수집시각·OI·계약수·USD 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 717488.403 ETH, 관측 10:44:33.181 KST, 수집 10:44:33.260684 KST. 직전 대비 -9765.470 ETH (-1.34%), 관측 간격 3시간 00분 28.921초. 10:50:08 기준 334.819초 경과, 300초 신선도 미충족; 현재값 사용 금지. 인접 5분 독립 연속 갱신 및 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/?today= 재조회: 12월 18일 19:55~20:13 UTC Git push/LFS 장애 복구, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 18일 22:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 09:50 KST
- 08:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 727253.873 ETH, 관측 07:44:04.260 KST, blob 63ac5fcbdae8af98ed7153c31d357d004c0c94d8 동일. 09:50:05 기준 7560.740초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50404101851 및 #50367193945 success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 이전 로그 대조는 07:50 체크포인트 참조.
- https://www.githubstatus.com/?today= 공식 페이지에서 12월 18일 19:55~20:13 UTC Git push/LFS 장애 및 롤백 완료를 직접 확인, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 18일 22:17 UTC 기준 최근 24시간 예약 지연 중앙값 6분. 저장소의 수시간 지연 원인은 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 08:50 KST
- 07:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 727253.873 ETH, 관측 07:44:04.260 KST, blob 63ac5fcbdae8af98ed7153c31d357d004c0c94d8 동일. 08:50:06 기준 3961.740초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50404101851 및 #50367193945 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 이전 로그 대조는 07:50 체크포인트 참조.
- https://www.githubstatus.com/history 및 https://openuptime.app/services/github 재조회: 12월 18일 19:55~20:13 UTC Git push/LFS 장애 기록은 후자에서 재확인. https://pulsewatch.us/service/github-actions 는 12월 18일 22:23 UTC 정상 표시. 저장소 예약 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 07:50 KST
- 06:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50404101851](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50404101851) completed/success, job 155513732860 수집·신선도·저장 단계 success 및 원문 PASS/STORED 확인. 저장 커밋 [51614879](https://github.com/changwookseo/eth-cvd-monitor/commit/51614879a493acae5d81184c6b67aeb52e59aca4) JSON과 main blob 63ac5fcbdae8af98ed7153c31d357d004c0c94d8 일치, 로그 관측·수집시각·OI·계약수·USD 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 727253.873 ETH, 관측 07:44:04.260 KST, 수집 07:44:04.311166 KST. 직전 대비 -8045.955 ETH (-1.09%), 관측 간격 3시간 39분 59.473초. 07:50:06 기준 361.740초 경과, 300초 신선도 미충족; 현재값 사용 금지. 최근 10개 커밋별 schedule 조회에서 인접 5분 독립 연속 갱신 미입증; 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 검색본은 12월 17일 장애 복구를 표시하나 https://openuptime.app/services/github 에는 12월 18일 19:55~20:13 UTC Git push/LFS 장애 및 롤백 기록이 있음. 공식 검색본과 시차가 있어 현재 상태 및 저장소 예약 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 06:50 KST
- 05:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 735299.828 ETH, 관측 04:04:04.787 KST, blob 4cbe23183eee303f82cb79a12f2def5d862722eb 동일. 06:50:05 기준 9960.213초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회 완료, #50367193945 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 이전 로그 대조는 04:50 체크포인트 참조.
- https://www.githubstatus.com/history 및 https://www.githubstatus.com/ 재조회: 12월 18일 신규 장애 미보고, Actions 정상 표시. 저장소 예약 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 05:50 KST
- 04:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 735299.828 ETH, 관측 04:04:04.787 KST, blob 4cbe23183eee303f82cb79a12f2def5d862722eb 동일. 05:50:05 기준 6360.213초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50367193945 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 기존 로그 대조는 직전 체크포인트 참조.
- https://www.githubstatus.com/history 조회 결과 12월 17일 DB 장애 복구 기록 확인. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 는 예약 지연·누락 가능성을 명시하나 해당 저장소 원인은 미확정. 상태 페이지 검색본은 전일 크롤링으로 최신 상태 단정 불가.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 04:50 KST
- 03:50 체크포인트 먼저 확인, main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50367193945](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50367193945) success (커밋별 event=schedule 조회), job 155384309345 수집·신선도·저장 단계 success 및 원문 PASS/STORED 확인. 저장 커밋 [13131475](https://github.com/changwookseo/eth-cvd-monitor/commit/13131475a241e789ae49e807ef30e7a120858b9d) JSON과 main blob 4cbe23183eee303f82cb79a12f2def5d862722eb 일치, 로그 관측·수집시각·OI·계약수·USD 일치.
- OKX ETH-USDT-SWAP 단일 거래소 OI 735299.828 ETH, 관측 04:04:04.787 KST, 수집 04:04:04.845462 KST. 직전 대비 -13347.184 ETH, 관측 간격 4시간 47분 32.937초. 04:50:05 기준 2760.213초 경과, 300초 신선도 미충족; 현재값 사용 금지. 최근 10개 커밋별 schedule 조회에서 인접 5분 독립 연속 갱신 미입증; 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ 12월 18일 신규 장애 미보고, Actions 정상 표시. 저장소 예약 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 03:50 KST
- 02:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 748647.012 ETH, 관측 12월 18일 23:16:31.850 KST, blob 3c0ee4d395c20866bd5dd545e7af400e9f42b05e 동일. 03:50:05 기준 16413.15초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50313415498 completed/success 재확인. 신규 OI 독립 실행 미확인; 다른 워크플로 성공은 OI 증거로 인정하지 않음. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 재조회: 12월 17일 DB 장애 복구, 18일 신규 장애 기록 미확인. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 02:50 KST
- 01:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 748647.012 ETH, 관측 12월 18일 23:16:31.850 KST, blob 3c0ee4d395c20866bd5dd545e7af400e9f42b05e 동일. 02:50:05 기준 12813.15초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50313415498 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 이전 로그 대조는 이전 체크포인트 참조.
- https://www.githubstatus.com/history 재조회: 12월 17일 DB 장애 복구, 18일 신규 장애 기록 미확인. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 01:50 KST
- 00:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 748647.012 ETH, 관측 12월 18일 23:16:31.850 KST. 01:50:06 기준 9214.15초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50313415498 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 이전 로그 대조는 이전 체크포인트 참조.
- https://www.githubstatus.com/history 재조회: 12월 17일 DB 장애 복구, 18일 신규 장애 기록 미확인. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-19 00:50 KST
- 23:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 748647.012 ETH, 관측 12월 18일 23:16:31.850 KST, blob 3c0ee4d395c20866bd5dd545e7af400e9f42b05e 동일. 00:50:05 기준 5613.15초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회 및 #50313415498 job 단계 success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 기존 로그 대조 결과는 이전 체크포인트 참조.
- https://www.githubstatus.com/history 재조회: 12월 17일 DB 장애 복구, 18일 신규 장애 기록 미확인. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 23:50 KST
- 22:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50313415498](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50313415498) success, job 155197213318 수집·신선도·저장 단계 success, 원문 PASS/STORED 및 main push a1d415b70716d4d1b65a66355da5cd6a47252adb 확인. OKX ETH-USDT-SWAP 단일 거래소 OI 748647.012 ETH, 관측 23:16:31.850 KST, 수집 23:16:31.932562 KST, main 및 저장 커밋 JSON blob 3c0ee4d395c20866bd5dd545e7af400e9f42b05e 일치, 로그 값·시각·계약수·USD 일치. 직전 대비 -5883.863 ETH; 관측 간격 6시간 52분 12.521초. 23:50:05 기준 2013.15초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회 완료; 인접 5분 독립 연속 갱신 및 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 다른 후보 실행은 OI 증거로 인정하지 않음.
- https://www.githubstatus.com/history 12월 17일 DB 장애 복구 확인, 18일 신규 장애 기록 미확인. https://owlerter.com/github-actions-schedules 12월 18일 08:17 UTC 기준 24시간 지연 중앙값 6분; 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 22:50 KST
- 최신 21:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 754530.875 ETH, 관측 16:24:19.329 KST, blob cb1ed0ae9b4245191ddf7c622bc26ee722e5b7ab 동일. 22:50:04 기준 23144.671초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50247805486 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록·인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 다른 후보 워크플로 실행은 OI 증거로 인정하지 않음.
- https://www.githubstatus.com/ 12월 18일 신규 장애 미보고, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 18일 08:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 21:50 KST
- 20:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 754530.875 ETH, 관측 16:24:19.329 KST, blob cb1ed0ae9b4245191ddf7c622bc26ee722e5b7ab 동일. 21:50:05 기준 19545.671초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50247805486 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록·인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ 12월 18일 신규 장애 미보고, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 18일 08:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 20:50 KST
- 최신 19:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 754530.875 ETH, 관측 16:24:19.329 KST, blob cb1ed0ae9b4245191ddf7c622bc26ee722e5b7ab 동일. 20:50:04 기준 15944.671초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50247805486 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 12월 17일 장애 복구 확인. https://owlerter.com/github-actions-schedules 12월 18일 08:17 UTC 기준 24시간 지연 중앙값 6분. https://www.loopwerk.io/articles/2026/github-actions-schedule-reliability/ 에서 수 시간 지연 및 누락에 관한 지원 답변 인용 사례 확인(제3자 보고이며 해당 저장소 원인 확정 아님).
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 19:50 KST
- 최신 18:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 754530.875 ETH, 관측 16:24:19.329 KST, blob cb1ed0ae9b4245191ddf7c622bc26ee722e5b7ab 동일. 19:50:05 기준 12345.671초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50247805486 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 12월 17일 장애 복구 확인. https://owlerter.com/github-actions-schedules 12월 18일 06:17 UTC 기준 24시간 지연 중앙값 6분. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연·누락 가능성 확인; 저장소 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 18:50 KST
- 최신 17:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 754530.875 ETH, 관측 16:24:19.329 KST, blob cb1ed0ae9b4245191ddf7c622bc26ee722e5b7ab 동일. 18:50:05 기준 8745.671초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50247805486 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ 12월 18일 신규 장애 미보고, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 18일 02:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 17:50 KST
- 최신 16:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 754530.875 ETH, 관측 16:24:19.329 KST, blob cb1ed0ae9b4245191ddf7c622bc26ee722e5b7ab 동일. 17:50:05 기준 5145.671초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50247805486 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ 12월 18일 신규 장애 미보고, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 18일 02:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 16:50 KST
- 최신 15:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50247805486](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50247805486) success, job 154975553444 수집·신선도·저장 단계 success, 원문 PASS/STORED 및 main push 93ae5d2a482d87fb5533872a9669241c19e1e38c 확인. OKX ETH-USDT-SWAP 단일 거래소 OI 754530.875 ETH, 관측 16:24:19.329 KST, 수집 16:24:19.409253 KST, main 및 저장 커밋 JSON blob cb1ed0ae9b4245191ddf7c622bc26ee722e5b7ab 일치, 로그 값·시각·계약수·USD 일치. 직전 대비 +22083.111 ETH; 관측 간격 5시간 37분 0.113초. 16:50:05 기준 1545.671초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회 완료; 인접 5분 독립 연속 갱신 및 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. 기존 Funding/CVD 후보 워크플로의 자동 실행은 관측되나 이번 회차 복구·검증 단계로 진입하지 않음.
- https://www.githubstatus.com/ 12월 18일 신규 장애 미보고, Actions 정상 표시. https://owlerter.com/github-actions-schedules 12월 18일 02:17 UTC 기준 24시간 지연 중앙값 6분. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 15:50 KST
- 최신 14:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 732447.764 ETH, 관측 10:47:19.216 KST, blob 8ab9d72307338da161f469d9fde6cd94cc98cc95 동일. 15:50:06 기준 18166.784초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50204031704 success 재확인, 신규 독립 OI 실행 미확인. 다른 기존 워크플로 실행은 OI 게이트 증거로 인정하지 않음. 전체 실행 목록·인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/ 공식 상태에서 12월 18일 신규 장애 미보고, Actions 정상 표시. https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 예약 지연·누락 가능성 및 https://owlerter.com/github-actions-schedules 12월 17일 20:17 UTC 기준 24시간 지연 중앙값 6분 확인. 저장소 지연 원인은 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 14:50 KST
- 최신 12:50 체크포인트 먼저 조회. main 수집기·워크플로·JSON·보고서 호출 규칙 재확인. OKX ETH-USDT-SWAP 단일 거래소 OI 732447.764 ETH, 관측 10:47:19.216 KST, blob 8ab9d72307338da161f469d9fde6cd94cc98cc95 동일. 14:50:05 기준 14565.784초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50204031704 success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패. 완성 보고서 실측 반영 미검증.
- https://www.githubstatus.com/history 및 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 재조회. 12월 17일 DB 장애는 복구됨; 예약 지연·누락 가능성은 공식 문서에 명시되나 저장소 원인은 미확정. https://owlerter.com/github-actions-schedules 12월 17일 20:17 UTC 기준 24시간 지연 중앙값 6분.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 12:50 KST
- 최신 11:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 732447.764 ETH, 관측 10:47:19.216 KST. 12:50:04 기준 7364.784초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50204031704 및 #50174584536 success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패. 완성 보고서 실측 반영 미검증.
- GitHub 공식 장애 이력 https://www.githubstatus.com/history 및 공식 문제 해결 문서 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 재조회. 예약 이벤트 지연·누락 가능성은 공식 문서에 명시되나 해당 저장소 원인은 미확정. 외부 모니터 https://owlerter.com/github-actions-schedules 12월 17일 20:17 UTC 기준 24시간 지연 중앙값 6분.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 11:50 KST
- 최신 10:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 마지막 저장값 732447.764 ETH, 관측 10:47:19.216 KST, blob 8ab9d72307338da161f469d9fde6cd94cc98cc95 동일. 11:50:05 기준 3765.784초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50204031704 및 #50174584536 success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패. 완성 보고서 실측 반영 미검증. https://www.githubstatus.com/history 및 https://owlerter.com/github-actions-schedules (12월 17일 20:17 UTC, 24시간 지연 중앙값 6분) 재조회, 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 10:50 KST
- 최신 08:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50204031704](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50204031704) success, job 154832025365 수집·신선도·저장 단계 success, 원문 PASS/STORED 및 main push 8069af667be941f3bb02e8fa45181d542b41c742 확인. OKX ETH-USDT-SWAP 단일 거래소 OI 732447.764 ETH, 관측 10:47:19.216 KST, 수집 10:47:19.325436 KST, main 및 저장 커밋 JSON blob 8ab9d72307338da161f469d9fde6cd94cc98cc95 일치. 로그 값·시각·계약수·USD 일치. 10:50:05 기준 약 166초 경과, 300초 신선도 충족.
- 최근 10개 커밋별 schedule 조회에서 직전 #50174584536 및 신규 성공 확인. 관측 간격 3시간 10분 26.486초, 인접 5분 독립 연속 갱신 미입증; 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. https://www.githubstatus.com/history 및 https://owlerter.com/github-actions-schedules 재조회, 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 08:50 KST
- 최신 07:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 759480.017 ETH, 관측 07:36:52.730 KST, blob 58e4d56b2b426df7d20fa9d8a85dc447eae69dba 동일. 08:50:05 기준 약 4392초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50174584536 및 #50130357521 completed/success 재확인. 신규 독립 OI 실행 미확인; 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패. 완성 보고서 실측 반영 미검증. https://www.githubstatus.com/history 및 https://owlerter.com/github-actions-schedules 재조회, 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 07:50 KST
- 최신 저장 05:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50174584536](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50174584536) success, job 154731229146 수집·신선도·저장 단계 success, 원문 STORED 및 main push 54e59af259ccb707aa0d745c1c3fc1c78349abe8 확인. OKX ETH-USDT-SWAP 단일 거래소 OI 759480.017 ETH, 관측 07:36:52.730 KST, 수집 07:36:52.843148 KST, main 및 저장 커밋 JSON blob 58e4d56b2b426df7d20fa9d8a85dc447eae69dba 일치. 07:50:05 기준 약 792초 경과로 300초 신선도 미충족, 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 직전 #50130357521 및 신규 성공 확인. 관측 간격 3시간 48분 38.887초, 인접 5분 독립 연속 갱신 미입증; 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패, 완성 보고서 실측 반영 미검증. https://owlerter.com/github-actions-schedules (12월 17일 20:17 UTC) 최근 24시간 일반 지연 중앙값 6분; https://www.githubstatus.com/history 기존 DB 장애 기록 재확인. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 05:50 KST
- 최신 04:50 체크포인트 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 763103.4 ETH, 관측 03:48:13.843 KST, blob 6a804bc4681e63958c36c78b5f009668175a97f0 동일. 05:50:15 기준 약 7321초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50130357521 completed/success 재확인, 신규 독립 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패. 완성 보고서 실측 반영 미검증.
- GitHub 공식 장애 이력 https://www.githubstatus.com/history 에 12월 17일 15:58~16:06 UTC 일시적 DB 인프라 장애 및 복구 기록 확인. 이전 상태 페이지의 무장애 표시와 달리 공식 이력에 기록됨. 해당 저장소의 장시간 예약 지연 원인으로 확정 불가. https://github.com/orgs/community/discussions/215675 에 플랫폼 예약 지연 유사 사례 존재.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 04:50 KST
- 최신 03:50 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 763103.4 ETH, 관측 03:48:13.843 KST, blob 6a804bc4681e63958c36c78b5f009668175a97f0 동일. 점검 기준 3712초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50130357521 completed/success 재확인, 신규 독립 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패. 완성 보고서 실측 반영 미검증. https://owlerter.com/github-actions-schedules (12월 17일 17:17 UTC) 최근 24시간 지연 중앙값 6분; https://www.githubstatus.com/ 12월 17일 장애 보고 없음. https://github.com/orgs/community/discussions/215675 에 유사 수시간 지연 사례 존재하나 해당 저장소 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 03:50 KST
- 최신 02:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 신규 독립 schedule [#50130357521](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50130357521) success, job 154575709948 수집·신선도·저장 단계 success, 원문 PASS/STORED 확인. OKX ETH-USDT-SWAP 단일 거래소 OI 763103.4 ETH, 관측 03:48:13.843 KST, 수집 03:48:13.931282 KST, 점검 기준 약 115초 경과로 300초 신선도 충족. 로그와 main 및 저장 커밋 545fd580c1160935e14c4df43133204d94e55416의 JSON 값·시각·USD·계약수 일치, blob 6a804bc4681e63958c36c78b5f009668175a97f0 동일.
- 최근 10개 커밋별 schedule 조회에서 직전 #50068203715와 신규 실행 확인. 관측 간격 약 4시간 57분 35초로 인접 5분 연속 갱신 미입증; 전체 실행 목록 미검증. 기존 펀딩·선물 CVD 워크플로 자동 실행도 목록에 나타났으나 이번 복구 단계로 진입하거나 변경하지 않음. 별도 OKX 원시 API 웹 접근 실패. 완성 보고서 실측 반영 미검증. 외부 https://owlerter.com/github-actions-schedules (12월 17일 14:17 UTC) 최근 24시간 지연 중앙값 6분; https://www.githubstatus.com/ 12월 17일 장애 보고 없음. 저장소 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. CRONJOB_API_KEY Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 02:50 KST
- 최신 01:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 737207.543 ETH, 관측 2026-12-17 22:50:38.415 KST, blob 30fc8962fb7e9d318ab378e579217cff2b5bd6dc 동일. 약 14367초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50068203715 completed/success 재확인, 신규 독립 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패. 외부 예약 관측 https://owlerter.com/github-actions-schedules (12월 17일 11:17 UTC) 최근 24시간 지연 중앙값 6분; 저장소 지연 원인 미확정. 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 01:50 KST
- 최신 00:50 체크포인트를 먼저 읽고 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 737207.543 ETH, 관측 2026-12-17 22:50:38.415 KST, 약 10768초 경과; 300초 신선도 미충족, 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50068203715 completed/success 재확인, 신규 독립 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패. GitHub 공식 상태 https://www.githubstatus.com/?when=aug2026 에서 12월 17일 장애 보고 없음 및 Actions operational 확인; 저장소 지연 원인 미확정. 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-18 00:50 KST
- 최신 23:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 737207.543 ETH, 관측 2026-12-17 22:50:38.415 KST, blob 30fc8962fb7e9d318ab378e579217cff2b5bd6dc 동일. 약 7167초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #50068203715 success 재확인, 신규 독립 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 접근 실패. GitHub 공식 문제 해결 문서 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 에 예약 지연·누락 가능성 명시. 외부 관측 https://owlerter.com/github-actions-schedules (12월 17일 09:17 UTC) 최근 24시간 일반 예약 지연 중앙값 6분, 해당 저장소의 원인 확정 불가. 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 원인 미확정으로 수집 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 23:50 KST
- 최신 22:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 독립 schedule #50068203715 completed/success, job 154356439992 수집·신선도·저장 단계 success. 원문 로그 PASS/STORED 및 main push 1d259508dd3eee2cc0a4ee44012bcc9c5684b1e9 확인. OKX ETH-USDT-SWAP 단일 거래소 OI 737207.543 ETH, 관측 22:50:38.415 KST, 수집 22:50:38.471923 KST, main blob 30fc8962fb7e9d318ab378e579217cff2b5bd6dc, 저장 커밋 blob 30fc8962fb7e9d318ab378e579217cff2b5bd6dc. 로그와 main 값 일치. 이전 관측과 7시간 8분 18초 간격, 점검 기준 약 3567초 경과로 300초 신선도 미충족.
- 최근 10개 커밋별 schedule 조회에서 신규 인접 5분 독립 연속 성공 미입증. 전체 실행 목록 미검증. 별도 OKX 원시 API 웹 접근 실패. GitHub 공식 상태 https://www.githubstatus.com/ 12월 17일 장애 보고 없음, 저장소 지연 원인 미확정. 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 22:50 KST
- 최신 21:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693731.316 ETH, 관측 15:42:19.914 KST, blob e510f65abbcc99ff8743ca522dbb680d3e11888d 동일. 약 25665초 경과, 300초 신선도 미충족; 현재값 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 신규 독립 OI [#50068203715](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/50068203715) 확인. job 154356439992 queued, conclusion null, 로그·단계 미생성. 기존 #49994230146 success 재확인. 신규 실행 성공·저장 및 인접 5분 연속 갱신 미검증; 전체 실행 목록 미조회. 별도 OKX 원시 API 웹 접근 실패. GitHub 공식 상태 https://www.githubstatus.com/ 에서 12월 16일 Docker 관련 장애가 21:48 UTC 해결된 기록 확인; 이번 예약 지연 원인으로 단정 불가. 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 신규 실행 대기 중이므로 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 21:50 KST
- 최신 저장 19:50 체크포인트와 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693731.316 ETH, 관측 15:42:19.914 KST, blob e510f65abbcc99ff8743ca522dbb680d3e11888d 동일. 약 22065초 경과, 300초 신선도 미충족. 현재값으로 사용 금지.
- 최근 10개 커밋별 schedule 조회에서 #49994230146 success 재확인, 신규 독립 OI 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 OKX 원시 API 웹 직접 접근 실패. GitHub 공식 문서 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 및 12월 14일 유사 사례 https://github.com/orgs/community/discussions/215554 확인; 해당 저장소 원인 확정 불가. 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 19:50 KST
- 최신 18:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693731.316 ETH, 관측 15:42:19.914 KST, blob e510f65abbcc99ff8743ca522dbb680d3e11888d 동일. 약 14865초 경과, 300초 신선도 미충족.
- 최근 10개 커밋별 schedule 조회에서 #49994230146 success 재확인, 신규 OI 독립 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 원시 API 웹 접근 실패. 공식 GitHub 문제 해결 문서 https://docs.github.com/en/actions/how-tos/troubleshoot-workflows 및 OKX API 명세 https://app.okx.com/docs-v5/en/ 확인. 예약 지연 원인 미확정. 완성 보고서 실측 반영 미검증; 오래된 OI는 현재값으로 사용하지 않음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 수집 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 18:50 KST
- 최신 17:50 체크포인트와 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693731.316 ETH, 관측 15:42:19.914 KST, blob e510f65abbcc99ff8743ca522dbb680d3e11888d 동일. 약 11265초 경과, 300초 신선도 미충족.
- 최근 10개 커밋별 schedule 조회에서 #49994230146 success 재확인, 신규 OI 독립 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미검증. 별도 원시 API 웹 접근 실패. 공식 GitHub 예약 지연/누락 문서 https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 및 OKX API 명세 https://app.okx.com/docs-v5/en/ 재확인. 완성 보고서 실측 반영 미검증. 오래된 OI는 현재값으로 사용하지 않음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 예약 지연 원인 미확정으로 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 17:50 KST
- 최신 16:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693731.316 ETH, 관측 15:42:19.914 KST, blob e510f65abbcc99ff8743ca522dbb680d3e11888d 동일. 약 7665초 경과, 300초 신선도 미충족.
- 최근 10개 커밋별 schedule 조회에서 OKX #49994230146 success 재확인, 신규 독립 OI 실행 미확인. 전체 실행 목록 및 5분 연속 갱신 미검증. 별도 원시 API 웹 접근 실패. 공식 GitHub 예약 지연/누락 문서 https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows 및 OKX API 명세 https://app.okx.com/docs-v5/en/ 재확인. 보고서 호출 규칙의 오래된 값 배제 확인, 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 예약 지연 원인 미확정으로 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 16:50 KST
- 최신 15:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693731.316 ETH, 관측 15:42:19.914 KST, blob e510f65abbcc99ff8743ca522dbb680d3e11888d 동일. 약 4065초 경과, 300초 신선도 미충족.
- 최근 8개 커밋별 schedule 조회: #49994230146 success 재확인, 신규 OKX OI 독립 예약 실행 미확인. 전체 실행 목록 및 인접 5분 연속 갱신 미입증. 별도 공개 API 직접 호출 DNS 해석 실패. 공식 GitHub 예약 지연/누락 문서 및 OKX OI API 문서 재확인. 보고서 호출 규칙의 오래된 값 배제 및 단일 거래소 표기 확인, 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 지연 원인 미확정으로 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 15:50 KST
- 최신 14:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 693731.316 ETH, 관측 15:42:19.914 KST, 수집 15:42:20.001204 KST, main blob e510f65abbcc99ff8743ca522dbb680d3e11888d. 약 465초 경과, 300초 신선도 미충족. 직전 관측과 5시간 57분 18초 간격.
- 최근 4개 커밋별 schedule 조회: 신규 독립 #49994230146 success, job 154104907604 수집·신선도·저장 단계 success. 원문 로그의 OI·관측시각 및 PASS/STORED, 958c7c9 main push 확인. 저장 커밋 JSON blob e510f65abbcc99ff8743ca522dbb680d3e11888d 확인. 전체 실행 목록 및 인접 5분 독립 연속 성공 미검증. OKX 공식 API 문서 https://app.okx.com/docs-v5/en/ 재확인, 별도 원시 API 접근 실패. 완성 보고서 실측 반영 미검증. 기존 Funding/CVD 후보 실행은 OI 성공으로 간주하지 않음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. 지연 원인 미확정으로 코드 변경 없음. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 14:50 KST
- 최신 13:50 체크포인트와 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 685803.931 ETH, 관측 09:45:01.736 KST, blob b37ca540fe133234a19e1db07ba7d5f60818538c 동일. 약 305분 경과, 300초 신선도 미충족.
- 최근 6개 커밋별 schedule 조회에서 OKX #49944225976 및 #49940268324 success 반환. 후자의 관측시각·저장 여부 및 인접 5분 연속 성공 미검증. 전체 실행 목록 미조회. OKX 공식 API 문서 https://app.okx.com/docs-v5/en/ 확인, 별도 원시 API 접근 실패. 완성 보고서 실측 반영 미검증. 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 13:50 KST
- 최신 11:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 685803.931 ETH, 관측 09:45:01.736 KST, blob b37ca540fe133234a19e1db07ba7d5f60818538c 동일. 약 245분 경과, 300초 신선도 미충족.
- 최근 10개 커밋별 schedule 조회에서 #49944225976 및 #49877162942 success 재확인, 신규 독립 실행 미확인. 전체 실행 목록 미조회. 5분 연속 갱신 미입증. OKX 공식 API 문서 확인(https://my.okx.com/docs-v5/en/), 별도 공개 API 원시 응답 접근 실패. 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 11:50 KST
- main 상태 문서 및 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 685803.931 ETH, 관측 09:45:01.736 KST, 수집 09:45:01.791914 KST, blob b37ca540fe133234a19e1db07ba7d5f60818538c. 약 125분 경과, 300초 신선도 미충족.
- 최근 10개 커밋별 schedule 조회에서 독립 #49944225976 success 및 직전 #49877162942 success 확인. 저장 관측 간격 5시간 52분 31초, 5분 연속 갱신 미입증. job 153939735815 수집·신선도·저장 단계 success, 원문 로그에서 c341e38 main push 및 STORED 확인. 저장 커밋 c341e3835377da4af4ca4baae8dbc4468c44f754 JSON blob과 main 일치. 전체 실행 목록은 미조회. 별도 OKX 원시 API 직접 조회 실패, 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-17 01:50 KST
- main 상태 문서 및 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 680926.654 ETH, 관측 12-16 16:59:14.158 KST, blob 1c4b21d258af50f9796881b87edad8791accc34e. 약 531분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 100건 조회: 최신 독립 [#49748745584](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/49748745584) success, 직전 #49596384771 대비 14시간 59분 58초. job 153254675383 수집·신선도·저장 단계 success. 5분 연속 갱신 미입증. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-16 05:50 KST
- 최신 12-15 17:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 684921.963 ETH, 관측 01:59:23.077 KST, 수집 01:59:23.131228 KST, blob aa98f7376ad0998152f7b1d9272b6f9adc159b62. 약 230분 54초 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 신규 독립 [#49596384771](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/49596384771) success, 직전 #49419497744 대비 17시간 31분 43초. 보조 #45719842026 동일. job 152727439031 원문 로그에서 OI·계약·USD·관측/수집시각 및 실제 PASS/STORED 확인. 저장 커밋 f469ecaa0023691986a28cb9a1a8a3b7cbe04aa7 JSON blob과 main 및 로그 일치. 5분 연속 갱신 미입증. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-15 17:50 KST
- 13:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 656063.795 ETH, 관측 08:27:33.767 KST, blob 2b761c616f24747fd3f97347d485692c7c91ed8b 동일. 약 562분 31초 경과, 300초 신선도 미충족.
- 워크플로 ID 398939455 active. 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 독립 #49419497744 success, 직전 #49220510576 대비 17시간 52분 17초, 보조 #45719842026 동일. 신규 연속 갱신 미입증. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-15 13:50 KST
- 12:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 656063.795 ETH, 관측 08:27:33.767 KST, blob 2b761c616f24747fd3f97347d485692c7c91ed8b 동일. 약 322분 31초 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 재조회. 최신 독립 #49419497744 success, 직전 대비 17시간 52분 17초, 최신 보조 #45719842026 동일. 신규 연속 갱신 미입증. 이전 로그-JSON 대조 유지. 별도 원시 API 및 완성 보고서 실측 반영 이번 회차 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-15 12:50 KST
- 11:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 656063.795 ETH, 관측 08:27:33.767 KST, blob 2b761c616f24747fd3f97347d485692c7c91ed8b 동일. 약 262분 31초 경과, 300초 신선도 미충족.
- schedule/workflow_run/workflow_dispatch 최근 100건씩 재조회. 독립 #49419497744 success, 직전 대비 17시간 52분 17초, 보조 #45719842026 동일. 신규 연속 갱신 없음. GitHub 공식 문서(https://docs.github.com/en/actions/how-tos/troubleshoot-workflows)는 예약 이벤트 지연·누락 가능성을 명시하나 본 저장소 원인으로 확정할 수 없음. 이전 로그-JSON 일치 검증 유지; 별도 원시 API 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-15 11:50 KST
- 08:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 656063.795 ETH, 관측 08:27:33.767 KST, blob 2b761c616f24747fd3f97347d485692c7c91ed8b 동일. 약 202분 30초 경과, 300초 신선도 미충족.
- schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 독립 #49419497744 success, 직전 대비 17시간 52분 17초, 보조 #45719842026 동일. 신규 연속 갱신 없음. 신규 검증: job 152115853578 원문 로그의 OI·계약·USD·관측/수집시각 및 실제 PASS/STORED 확인. 저장 커밋 e9426c3 JSON blob과 main blob 및 로그 일치. 별도 OKX 원시 API 호출은 DNS 해석 실패. 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-15 08:50 KST
- main 수집기·워크플로·JSON 직접 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 656063.795 ETH, 관측 08:27:33.767 KST, 수집 08:27:33.819923 KST, blob 2b761c616f24747fd3f97347d485692c7c91ed8b. 약 22분 31초 경과, 300초 신선도 미충족.
- schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 신규 독립 #49419497744 success, 직전 #49220510576 대비 17시간 52분 17초. 보조 #45719842026 동일. 5분 연속 갱신 미입증. 신규 원문 로그·별도 원시 API·완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 21:50 KST
- 최신 20:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 690940.141 ETH, 관측 14:35:17.617 KST, 약 435분 경과, 300초 신선도 미충족. 신규 JSON 갱신 없음.
- schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 최신 독립 #49220510576 success, 직전 #49124662123 대비 14시간 37분 11초. 최신 보조 #45719842026 동일. ESI3 Binance live collection dispatch는 별도이며 대체하지 않음. 5분 연속 갱신 미입증. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 20:50 KST
- 최신 19:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 690940.141 ETH, 관측 14:35:17.617 KST, blob 08f76ac8c278376cc79acb166ca6fd32884fe23a 동일. 약 375분 경과, 300초 신선도 미충족.
- schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 최신 독립 #49220510576 success, 직전 #49124662123 대비 14시간 37분 11초. 최신 보조 #45719842026 동일, 최근 dispatch에 ETH Live OI 없음. 신규 5분 연속 갱신 미입증. 이전 로그-저장 대조 유지. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 19:50 KST
- 최신 18:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 690940.141 ETH, 관측 14:35:17.617 KST, blob 08f76ac8c278376cc79acb166ca6fd32884fe23a 동일. 약 315분 경과, 300초 신선도 미충족.
- schedule/workflow_run/workflow_dispatch 최근 100건씩 재조회. 최신 독립 #49220510576 success, 직전 #49124662123 대비 14시간 37분 11초. 최신 보조 #45719842026 동일, 최근 dispatch에 ETH Live OI 없음. 신규 연속 갱신 미입증. 이전 로그-저장 일치 검증 유지. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 18:50 KST
- 최신 저장 14:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 690940.141 ETH, 관측 14:35:17.617 KST, blob 08f76ac8c278376cc79acb166ca6fd32884fe23a 동일. 약 255분 경과, 300초 신선도 미충족.
- schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 최신 독립 #49220510576 success, 직전 대비 14시간 37분 11초. 최신 보조 #45719842026 동일, 최근 dispatch에 ETH Live OI 없음. 신규 연속 갱신 미입증.
- 신규 검증: job 151420817299 원문 로그의 OI·계약·USD·관측/수집시각 및 PASS/STORED, 1c1b752 main push 확인. 저장 커밋 JSON과 main blob 및 로그 일치. 별도 원시 HTTP 응답과 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 14:50 KST
- 최신 저장 12:50 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 690940.141 ETH, 관측 14:35:17.617 KST, 수집 14:35:17.671534 KST, blob 08f76ac8c278376cc79acb166ca6fd32884fe23a. 약 14분 46초 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 신규 독립 [#49220510576](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/49220510576) success, 직전 #49124662123 대비 14시간 37분 11초. 최신 보조 #45719842026 동일, 최근 dispatch에 ETH Live OI 없음. 5분 연속 갱신 미입증. 신규 job 원문 로그 대조, 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 12:50 KST
- 최신 11:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 706276.603 ETH, 관측 12-13 23:58:05.726 KST, blob f079cad66da91c99c31478dbc6b8bedcf250019b 동일. 약 772분 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 최신 독립 #49124662123 success, 직전 #49051177834 대비 13시간 30분 25초. 최신 보조 #45719842026 동일. 최근 dispatch에 ETH Live OI 및 OKX OI 없음. 신규 연속 갱신 미입증. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 11:50 KST
- 최신 10:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 706276.603 ETH, 관측 12-13 23:58:05.726 KST, blob f079cad66da91c99c31478dbc6b8bedcf250019b 동일. 약 712분 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 최신 독립 #49124662123 success, 직전 #49051177834 대비 13시간 30분 25초. 최신 보조 #45719842026 동일. 최근 dispatch의 ESI3 Binance live collection은 ETH Live OI와 구분하며 대체 트리거로 변경하지 않음. 신규 연속 갱신 미입증. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 10:50 KST
- 최신 09:50 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 706276.603 ETH, 관측 12-13 23:58:05.726 KST, blob f079cad66da91c99c31478dbc6b8bedcf250019b 동일. 약 652분 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 재조회. 최신 독립 #49124662123 success, 직전 #49051177834 대비 13시간 30분 25초. 최신 보조 #45719842026 동일, 최근 dispatch 목록에 ETH Live OI 없음. 신규 연속 갱신 미입증. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 09:50 KST
- 최신 저장 06:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 706276.603 ETH, 관측 12-13 23:58:05.726 KST, blob f079cad66da91c99c31478dbc6b8bedcf250019b 동일. 약 592분 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 최신 독립 #49124662123 success, 직전 #49051177834 대비 13시간 30분 25초. 최신 보조 #45719842026 동일, 최근 dispatch 목록에 ETH Live OI 없음. 신규 연속 갱신 미입증. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 추가 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 단계 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 06:50 KST
- 최신 저장 03:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 706276.603 ETH, 관측 12-13 23:58:05.726 KST, blob f079cad66da91c99c31478dbc6b8bedcf250019b 동일. 약 412분 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 최신 독립 #49124662123 success, 직전 대비 13시간 30분 25초. 최신 보조 #45719842026 동일, 최근 dispatch 목록에 ETH Live OI 없음. 신규 연속 갱신 미입증. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 03:50 KST
- 최신 02:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 706276.603 ETH, 관측 12-13 23:58:05.726 KST, blob f079cad66da91c99c31478dbc6b8bedcf250019b 동일. 03:50:08 기준 232분 2초 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 재조회. 최신 독립 #49124662123 success, 직전 #49051177834 대비 13시간 30분 25초. 최신 보조 #45719842026 동일, 최근 dispatch 목록에 ETH Live OI 없음. 신규 연속 갱신 미입증. 이전 로그-저장 대조 유지. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 추가 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 02:50 KST
- 최신 01:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 706276.603 ETH, 관측 12-13 23:58:05.726 KST, blob f079cad66da91c99c31478dbc6b8bedcf250019b 동일. 02:50:05 기준 약 172분 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 최신 독립 #49124662123 success, 직전 #49051177834 대비 13시간 30분 25초. 최신 보조 #45719842026 동일, 최근 dispatch 목록에 ETH Live OI 없음. 신규 5분 연속 갱신 미입증. 이전 로그-저장 대조 결과 유지. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-14 01:50 KST
- 최신 저장 12-13 23:50 체크포인트를 먼저 읽고 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 706276.603 ETH, 관측 12-13 23:58:05.726 KST, 수집 23:58:05.801183 KST, blob f079cad66da91c99c31478dbc6b8bedcf250019b. 01:50:04 기준 약 111분 58초 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. 최신 독립 [#49124662123](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/49124662123) success, 직전 #49051177834 대비 13시간 30분 25초. 최신 보조 #45719842026 동일, 최근 dispatch 목록에 ETH Live OI 없음. 신규 5분 연속 갱신 미입증.
- 신규 검증: job 151113590512의 원문 로그에서 관측·수집시각, OI 및 계약 수치가 main JSON과 일치하고 실제 PASS/STORED 및 46a3134 main push 확인. 저장 커밋 blob f079cad66da91c99c31478dbc6b8bedcf250019b. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 추가 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-13 23:50 KST
- 최신 22:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 710418.367 ETH, 관측 21:50:49.033 KST, blob ce061d2efb676710f07af0d669e5ce4c4dea0f12 동일. 23:50:04 기준 119분 15초 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run/workflow_dispatch 최근 100건씩 조회. OKX OI 최신 독립 #49051177834, 보조 #45719842026 동일. 최근 dispatch 100건에 ETH Live OI 없음. 신규 연속 갱신 미입증. 다른 워크플로의 실행은 OI 성공으로 인정하지 않음. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 추가 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음.

## 자동 복구 점검 — 2026-12-13 22:50 KST
- 21:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. 수정 직후 push 실행 [#49111700279](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/49111700279) success, job 151072726465 수집·신선도·저장 단계 success 및 원문 STORED/main push 확인. 저장 커밋 49450989cd2c2baf4ad5bec95f15498dc25082a2. OKX ETH-USDT-SWAP 단일 거래소 OI 710418.367 ETH, 관측 21:50:49.033 KST, 수집 21:50:49.088637 KST, blob ce061d2efb676710f07af0d669e5ce4c4dea0f12. 이전 대비 +31095.793 ETH. 22:50:06 기준 약 59분 17초 경과, 300초 신선도 미충족.
- 전체 schedule/workflow_run 최근 100건씩 조회: 최신 독립 #49051177834 및 보조 #45719842026 동일. 수정 후 push 성공은 자동 예약/보조 실행 성공으로 간주하지 않음. workflow_dispatch 최근 100건에 ETH Live OI 없음; ESI3 등 별도 실행을 대체 트리거로 임의 변경하지 않음. 5분 연속 저장 미검증, 독립 예약 지연 원인 미확정. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 완료 알림 금지. Secret 우회·노출·변경 없음. 이번 회차 상태 문서 외 코드·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-13 21:50 KST
- 20:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. 수정 전 OKX ETH-USDT-SWAP 단일 거래소 OI 679322.574 ETH, 관측 10:27:39.080 KST, 21:50:05 기준 682분 26초 경과. 독립 schedule 최신 #49051177834 success, 직전 #48957570424 대비 16시간 2분 9초; 보조 workflow_run 최신 #45719842026 (11-26 KST). 독립 5분 연속 및 신선도 미충족.
- 신규 진척: 전체 workflow_dispatch 목록에서 기존 ETH Live OI의 21:35/40/45/50 KST 5분 간격 실행 확인 (#49110191333, #49110667710, #49111156339, #49111640987). 실행 success 자체는 Binance 실측 성공을 의미하지 않음. 기존 OKX 보조 트리거의 Binance Spot CVD 실행이 끊긴 상황에서 이미 작동하는 ETH Live OI 완료 이벤트를 OKX 공개 API 독립 수집의 추가 보조 트리거로 연결. 기존 schedule 및 Spot CVD 트리거 유지. 변경 커밋 773b11e0287616c7580cb65f7daaa091676d42a2, main 재조회 확인=true. Binance importer/Secret/자격증명은 변경·우회·노출하지 않음. 보조 트리거는 Binance 데이터가 아닌 OKX 공개 API만 사용.
- 수정 후 자동 실행 및 연속 저장은 아직 미검증. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 독립 schedule 지연 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 완료 알림 금지. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-13 20:50 KST
- 최신 저장 17:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 679322.574 ETH, 관측 10:27:39.080 KST, blob a71e45ea520241c1f8729bfcf6b8db70fac40d20 동일. 20:50:05 기준 622분 26초 경과, 300초 신선도 미충족.
- 워크플로별 runs URL은 HTTP 400으로 거부되었으나 전체 schedule 및 workflow_run 최근 100건씩 조회 성공. 최신 독립 #49051177834 success, 직전 #48957570424 대비 16시간 2분 9초; 최신 보조 #45719842026 동일. 신규 실행 및 연속 갱신 없음. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-13 17:50 KST
- 최신 16:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 679322.574 ETH, 관측 10:27:39.080 KST, blob a71e45ea520241c1f8729bfcf6b8db70fac40d20 동일. 17:50:06 기준 442분 27초 경과, 300초 신선도 미충족.
- 워크플로 active 확인. 전체 schedule 및 workflow_run 최근 100건씩 조회. 최신 독립 #49051177834 success, 직전 대비 16시간 2분 9초; 최신 보조 #45719842026 동일. 신규 실행 및 연속 갱신 없음. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-13 16:50 KST
- 최신 15:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 679322.574 ETH, 관측 10:27:39.080 KST, blob a71e45ea520241c1f8729bfcf6b8db70fac40d20 동일. 16:50:05 기준 382분 26초 경과, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 최근 100건씩 재조회. 최신 독립 #49051177834 success, 직전 대비 16시간 2분 9초; 최신 보조 #45719842026 동일. 신규 실행·연속 갱신 없음. 별도 원시 API 응답 및 완성 보고서 실측 반영 이번 회차 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-13 15:50 KST
- 최신 14:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 679322.574 ETH, 관측 10:27:39.080 KST, blob a71e45ea520241c1f8729bfcf6b8db70fac40d20 동일. 15:50:05 기준 322분 26초 경과, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 최근 100건씩 조회. 최신 독립 #49051177834 success, 직전 대비 16시간 2분 9초; 최신 보조 #45719842026 동일. 신규 실행·5분 연속 갱신 미확인. 별도 원시 API 응답 및 완성 보고서 실측 반영 이번 회차 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-13 14:50 KST
- 최신 저장 12:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 679322.574 ETH, 관측 10:27:39.080 KST, blob a71e45ea520241c1f8729bfcf6b8db70fac40d20 동일. 14:50:05 기준 262분 26초 경과, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 최근 100건씩 재조회 성공. 최신 독립 #49051177834 success, 직전 대비 16시간 2분 9초; 최신 보조 #45719842026 동일. 신규 실행 및 5분 연속 갱신 미확인. 이전 로그-저장 일치 검증 유지. 별도 원시 API 응답 및 완성 보고서 실측 반영 이번 회차 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-13 12:50 KST
- 최신 11:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 679322.574 ETH, 관측 10:27:39.080 KST, blob a71e45ea520241c1f8729bfcf6b8db70fac40d20 동일. 12:50:05 기준 142분 26초 경과, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 최근 100건씩 조회. 최신 독립 #49051177834 success, 직전 대비 16시간 2분 9초; 최신 보조 #45719842026 동일. 신규 실행·5분 연속 갱신 미확인.
- 신규 검증: job 150880371518의 원문 로그에서 OI·계약·USD·관측 및 수집시각, 실제 PASS/STORED, c6136a9 main push 확인. 해당 커밋 JSON과 main blob 및 로그 수치 일치. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-13 11:50 KST
- 최신 저장 03:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 679322.574 ETH, 관측 10:27:39.080 KST, 수집 10:27:39.156051 KST, blob a71e45ea520241c1f8729bfcf6b8db70fac40d20. 직전 대비 +16442.827 ETH. 약 82분 25초 경과, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 최근 100건씩 조회. 신규 독립 [#49051177834](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/49051177834) success (10:27:32 KST), 직전 #48957570424 대비 16시간 2분 9초. 최신 보조 #45719842026 동일. 5분 연속 실행 미입증. 별도 원시 API 응답, 신규 job 로그↔저장 커밋 및 완성 보고서 실측 반영 미검증. 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-13 03:50 KST
- 최신 02:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 662879.747 ETH, 관측 12-12 18:25:37.831 KST. 03:50:05 기준 약 564분 27초 경과, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 각각 최근 100건 조회. 최신 독립 #48957570424 success, 직전 #48842185321 대비 15시간 26분 40초. 최신 보조 #45719842026 동일. 신규 실행 및 연속 갱신 미확인. 원시 API 및 완성 보고서 실측 반영 이번 회차 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-13 02:50 KST
- 최신 저장 12-12 22:50 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 662879.747 ETH, 관측 12-12 18:25:37.831 KST, blob e8a5514a706811e1da597d957e801e10a89f5dde 동일. 02:50:04 기준 약 504분 26초 경과, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 각각 최근 100건 조회. 최신 독립 #48957570424 success, 직전 #48842185321 대비 15시간 26분 40초. 최신 보조 #45719842026 동일. workflow active. 신규 실행 및 5분 연속 갱신 미확인. 별도 원시 API 응답 및 완성 보고서 실측 반영 이번 회차 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-12 22:50 KST
- 최신 21:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 662879.747 ETH, 관측 18:25:37.831 KST. 22:50:05 기준 약 264분 27초 경과, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 각각 최근 100건 재조회. 최신 독립 #48957570424 success, 직전 #48842185321 대비 15시간 26분 40초. 최신 보조 #45719842026 동일. 신규 실행 및 5분 연속 갱신 미확인. 별도 원시 API 응답 및 완성 보고서 실측 반영 이번 회차 미검증. 지연 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-12 21:50 KST
- 최신 20:50 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 662879.747 ETH, 관측 18:25:37.831 KST, blob e8a5514a706811e1da597d957e801e10a89f5dde 동일. 21:50:06 기준 약 204분 28초 경과, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 각각 최근 100건 조회. 최신 독립 #48957570424 success, 직전 #48842185321 대비 15시간 26분 40초. 최신 보조 #45719842026 동일. 신규 실행·5분 연속 갱신 미확인. 워크플로별 runs URL은 커넥터에서 거부되어 전체 실행 목록으로 검증. 별도 원시 API 응답 및 완성 보고서 실측 반영 이번 회차 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-12 20:50 KST
- 최신 19:50 체크포인트 및 main 수집기·워크플로·JSON·보고서 호출 규칙 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 662879.747 ETH, 관측 18:25:37.831 KST, blob e8a5514a706811e1da597d957e801e10a89f5dde 동일. 20:50:04 기준 약 144분 26초 경과, 300초 신선도 미충족.
- 전체 schedule 최근 30건 및 workflow_run 최근 100건 조회. 최신 독립 #48957570424 success, 직전 #48842185321 대비 15시간 26분 40초. 최신 보조 #45719842026 동일. workflow active. 신규 실행·5분 연속 갱신 미확인. 다른 예약 워크플로도 긴 실행 간격을 보이나 원인 확정 불가. 별도 원시 API 응답 및 완성 보고서 실측 반영 이번 회차 미검증. 호출 규칙상 오래된 OI는 최신값으로 표시 금지. 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-12 19:50 KST
- 최신 18:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 662879.747 ETH, 관측 18:25:37.831 KST, blob e8a5514a706811e1da597d957e801e10a89f5dde 동일. 약 84분 27초 경과, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 최근 100건씩 재조회. 최신 독립 #48957570424 success, 직전 #48842185321 대비 15시간 26분 40초. 최신 보조 #45719842026 동일. 신규 실행 및 5분 연속 갱신 미확인. 별도 원시 API 응답 및 완성 보고서 실측 반영 이번 회차 미검증. 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-12 18:50 KST
- 최신 저장 16:50 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 662879.747 ETH, 관측 18:25:37.831 KST, 수집 18:25:37.884043 KST, blob e8a5514a706811e1da597d957e801e10a89f5dde. 약 24분 26초 경과, 300초 신선도 미충족.
- 독립 schedule #48957570424 success (18:25:23 KST), 직전 #48842185321 대비 15시간 26분 40초. 최신 보조 #45719842026 동일. workflow active. job 150579039583 수집·검증·저장 단계 success 및 원문 로그 실제 STORED, 54bfcd3 push 확인. 5분 연속 실행 미입증. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 단계 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-12 16:50 KST
- 최신 14:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 659580.539 ETH, 관측 02:58:50.895 KST, blob 96156f0baa56b1fec3b4a4c0f6b75107dda51fdf 동일. 약 13시간 51분 지연, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 최근 100건씩 직접 재조회. 최신 독립 #48842185321 success, 직전 #48694371364 대비 16시간 44초. 최신 보조 #45719842026 동일. 신규 실행 및 5분 연속 갱신 미확인. 수집기 및 예약 설정 유지. 별도 원시 API 및 완성 보고서 실측 반영 이번 회차 미검증. 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-12 14:50 KST
- 최신 06:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 659580.539 ETH, 관측 02:58:50.895 KST, blob 96156f0baa56b1fec3b4a4c0f6b75107dda51fdf 동일. 약 11시간 51분 지연, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 최근 100건씩 재조회. 최신 독립 #48842185321 success, 직전 #48694371364 대비 16시간 44초. 보조 #45719842026 동일. 신규 실행 및 5분 연속 갱신 미확인. 별도 원시 OKX API 요청은 DNS 해석 실패(curl 6). 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-12 06:50 KST
- 최신 저장 04:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 659580.539 ETH, 관측 02:58:50.895 KST, blob 96156f0baa56b1fec3b4a4c0f6b75107dda51fdf 동일. 약 3시간 51분 지연, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 각각 최근 100건 재조회. 최신 독립 #48842185321 success, 직전 #48694371364 대비 16시간 44초. 최신 보조 #45719842026 동일. 신규 실행 및 5분 연속 갱신 미확인. 신규 검증: job 150184877995 원문 로그의 OI/계약/USD/관측시각 및 실제 PASS/STORED, e3a603b push 확인; 해당 커밋 JSON과 main blob 일치. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-12 04:50 KST
- 최신 12-11 18:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 659580.539 ETH, 관측 12-12 02:58:50.895 KST, 수집 02:58:50.977980 KST, blob 96156f0baa56b1fec3b4a4c0f6b75107dda51fdf, 내부 VERIFIED. 직전 대비 +16977.406 ETH. 약 1시간 51분 지연, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 각각 최근 100건 조회. 신규 독립 #48842185321 success (02:58:43 KST), 직전 #48694371364 대비 16시간 44초. 최신 보조 #45719842026 동일. 5분 연속 실행 미입증. 별도 원시 API 응답, 신규 실행 원문 로그와 저장 커밋 대조 및 완성 보고서 실측 반영 미검증. 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-11 18:50 KST
- 최신 13:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 642603.133 ETH, 관측 10:58:07.933 KST, blob bbdbd821a6661cf4e62cc0f45ecec6cd8a4611b4 동일. 약 7시간 52분 지연, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 각각 최근 100건 재조회. 최신 독립 #48694371364 success, 직전 #48505214933 대비 17시간 27분 41초. 최신 보조 #45719842026 동일. 신규 실행 및 5분 연속 갱신 미확인. 신규 검증 진척: job 149677629688 원문 로그에서 실제 STORED 및 b556936 push 확인, 해당 저장 커밋 JSON blob과 main 일치. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-11 13:50 KST
- 최신 05:50 체크포인트 및 main 수집기·워크플로·JSON 직접 조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 642603.133 ETH, 관측 10:58:07.933 KST, 수집 10:58:08.016357 KST, blob bbdbd821a6661cf4e62cc0f45ecec6cd8a4611b4, 내부 VERIFIED. 저장 커밋 b55693676bbf5f132e2a0acff7fbb097b8e28ae0 확인. 직전 대비 -29950.970 ETH. 약 2시간 52분 경과로 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 각각 최근 100건 조회. 신규 독립 #48694371364 success (10:57:59 KST), 직전 #48505214933 대비 17시간 27분 41초. 보조 최신 #45719842026 동일. workflow active. 5분 연속 실행 미입증. 별도 원시 API 응답, 신규 로그 대조 및 완성 보고서 실측 반영 미검증. 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-11 05:50 KST
- 최신 04:50 체크포인트, main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 672554.103 ETH, 관측 12-10 17:30:26.646 KST, blob 871d2d651c409b96a581a72ea7f49c7df68fe121 동일. 약 12시간 19분 지연, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 각각 최근 100건 조회. 최신 독립 #48505214933 success, 직전 #48385331182 대비 13시간 6분 44초. 최신 보조 #45719842026 동일. workflow active. 신규 실행·5분 연속 갱신 미확인. 별도 OKX 원시 HTTP 요청은 DNS 해석 실패(curl 6). 완성 보고서 실측 반영 미검증. 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-11 04:50 KST
- 최신 01:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX 단일 ETH-USDT-SWAP OI 672554.103 ETH, 관측 12-10 17:30:26.646 KST, blob 871d2d651c409b96a581a72ea7f49c7df68fe121 동일. 약 11시간 19분 지연, 300초 신선도 미충족.
- 전체 schedule 및 workflow_run 각각 최근 100건 조회. 최신 독립 #48505214933 success, 직전 #48385331182 대비 13시간 6분 44초. 최신 보조 #45719842026 동일. 신규 실행 및 5분 연속 갱신 미확인. 워크플로별 목록 조회는 400 제한으로 전체 목록 필터링 사용. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-11 01:50 KST
- 최신 12-10 21:50 체크포인트, main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 672554.103 ETH, 관측 12-10 17:30:26.646 KST, blob 871d2d651c409b96a581a72ea7f49c7df68fe121 동일. 약 8시간 19분 경과, 300초 신선도 미충족.
- workflow 398939455 active. 전체 schedule 최근 100건 및 workflow_run 최근 100건 직접 조회. 최신 독립 #48505214933 success, 직전 #48385331182 대비 13시간 6분 44초. 최신 보조 #45719842026 (11-26 08:14:48 KST). 신규 실행 및 5분 연속 갱신 미확인. 별도 원시 API 응답과 완성 보고서 실측 반영 미검증. 이전 로그-저장 일치 검증 유지. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 보호 대상 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-10 21:50 KST
- 최신 20:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 672554.103 ETH, 관측 17:30:26.646 KST, 수집 17:30:26.707 KST, blob 871d2d651c409b96a581a72ea7f49c7df68fe121 동일. 약 259분 38초 경과, 300초 신선도 미충족.
- 전체 schedule 최근 100건에서 신규 독립 실행 없음. 최신 #48505214933 success, 직전 #48385331182 대비 13시간 6분 44초. 5분 연속 독립 실행 미입증. 신규 검증 진척: job 149009256235 원문 로그에서 관측·수집시각, OI/계약/USD 및 실제 PASS/STORED 확인. 저장 커밋 ef0959d JSON과 main blob 및 수치 일치. 별도 원시 HTTP 응답과 완성 보고서 실측 반영 미검증. 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-10 20:50 KST
- main 수집 코드, 워크플로, JSON 및 최근 전체 schedule 100건을 직접 조회. OKX 단일 ETH-USDT-SWAP OI 672554.103 ETH, 관측 17:30:26.646 KST, 수집 17:30:26.707 KST, 20:50 기준 약 119분 38초 경과. 300초 신선도 미충족.
- 독립 schedule 최근 성공 #48505214933 (17:30:18 KST), 이전 #48385331182 (전날 기준 UTC 19:23:34, KST 12/10 04:23:34). 간격 13시간 6분 44초. 5분 연속 실행 미충족. 코드 및 예약 설정 유지. 원시 API 별도 대조, 로그-저장 SHA 대조, 완성 보고서 반영 미검증.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입. Secret 우회·노출·수정 없음. 기존 보호 대상 변경 없음. 완료 알림 금지.


## 자동 복구 점검 — 2026-12-10 04:50 KST
- 최신 02:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 666134.638 ETH, 관측 04:23:41.682 KST, 수집 04:23:41.770576 KST, 내부 VERIFIED, blob 32d3b061d82f648d06ca15562d2f53e3be82cec9. 직전 대비 -6434.126 ETH. 약 26분 23초 경과로 300초 신선도 미충족.
- 전체 schedule 최근 100건에서 신규 독립 [#48385331182](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/48385331182) success (04:23:34 KST), 직전 #48236584226 대비 13시간 52분 44초. workflow active. 5분 연속 예약 미충족. 원시 API 직접 대조, 최신 로그와 저장 SHA 대조, 완성 보고서 실측 반영 및 지연 원인 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-10 02:50 KST
- main 수집기·워크플로·JSON 및 최근 schedule 100건 재조회. OKX 단일 거래소 OI 672568.764 ETH, 관측 12-09 14:30:57.835 KST, blob cb489740560620c6d25ee9b10d58f0568424dcf6 동일. 약 12시간 19분 지연. 최신 독립 #48236584226 success, 직전 #48159313715 success, 간격 8시간 35분 15초. 5분 연속 실행 및 300초 신선도 미충족. 원인 미확정, 원시 API·최신 로그 대조·보고서 실측 반영 미검증. OI 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 및 기존 코드·데이터 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-09 23:50 KST
- 최신 15:50 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 672568.764 ETH, 관측 14:30:57.835 KST, blob cb489740560620c6d25ee9b10d58f0568424dcf6 동일. 약 9시간 19분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 100건에서 최신 독립 #48236584226 success, 직전 #48159313715 success, 간격 8시간 35분 15초. 신규 독립 실행 미확인. workflow active. 보조 workflow_run 최근 20건 중 최신 OKX #45719842026 (11-26 08:14:48 KST). 5분 연속 갱신 미입증. 지연 원인 미확정.
- 별도 원시 API 응답, 최신 실행 로그와 저장 SHA 대조, 완성 보고서 실측 반영 미검증. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 완료 알림 금지. Secret 우회·노출·변경 없음. 상태 문서 외 변경 없음.

## 자동 복구 점검 — 2026-12-09 15:50 KST
- main 최신 JSON 신규 갱신 확인: OKX ETH-USDT-SWAP 단일 거래소 OI 672568.764 ETH, 관측 14:30:57.835 KST, 수집 14:30:57.916646 KST, 내부 VERIFIED, blob cb489740560620c6d25ee9b10d58f0568424dcf6. 직전 655215.161 ETH 대비 +17353.603 ETH. 현재 약 79분 경과, 300초 신선도 미충족.
- 독립 schedule 성공 #48236584226 (14:30:50 KST), 직전 #48159313715 (05:55:35 KST), 간격 8시간 35분 15초. 최근 100건 전체 및 schedule 목록 확인. 5분 연속 독립 예약 미입증. 수집 코드 및 예약 설정 유지.
- 별도 원시 API 응답, 실행 로그와 저장 SHA 대조, 완성 보고서 실측 반영 미검증. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 완료 알림 금지. Secret 우회·노출·수정 없음. 상태 문서 외 변경 없음.

## 자동 복구 점검 — 2026-12-09 11:56 KST
- 최신 저장 12-08 17:15 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 655215.161 ETH, 관측 12-09 05:55:47.593 KST, blob 330978c21549734775db52f8b92565d05cce309e. 약 6시간 경과, 300초 신선도 미충족.
- 전체 schedule 최근 100건에서 최신 독립 #48159313715 success, 직전 #48021986910 success, 간격 12시간 14분 8초. 신규 독립 실행 미확인. 5분 예약 및 보조 트리거 유지. 별도 원시 HTTP 응답과 완성 보고서 실측 반영 미검증, 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-08 17:15 KST
- 최신 11:22 저장 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 647779.578 ETH, 관측 08:46:46.872 KST, blob dff6f04f2824094b5a59e548aca31985b85ead7a 동일. 약 8시간 29분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 100건에서 최신 독립 #47947599291 success, 직전 #47795495551 대비 13시간 47분 28초. 신규 독립 실행 미확인. workflow active, 보조 workflow_run 최근 20건의 최신 OKX #45719842026 (11-26 08:14:48 KST). 5분 연속 갱신 미입증.
- 신규 검증 진척: job 147077025297 원문 로그에서 관측·수집시각, OI 값, 실제 PASS 및 STORED 확인. 저장 커밋 470a1e7의 JSON과 main blob 및 수치 일치. 별도 원시 HTTP 응답과 완성 보고서 실측 반영은 미검증. 예약 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-08 11:22 KST
- 최신 08:25 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 647779.578 ETH, 관측 08:46:46.872 KST, 수집 08:46:46.925662 KST, blob dff6f04f2824094b5a59e548aca31985b85ead7a. 신규 갱신 확인, 현재 약 2시간 36분 경과로 300초 신선도 미충족.
- 전체 schedule 최근 100건에서 정확한 OI 워크플로 경로로 필터: 신규 독립 [#47947599291](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/47947599291) success (08:46:35 KST), 직전 #47795495551 대비 13시간 47분 28초. job 147077025297 API 수집·신선도 검사·커밋 단계 success. 5분 연속 독립 실행 미입증. 다른 OKX 펀딩 워크플로 실행 제외. 별도 원시 HTTP 응답, 신규 원문 로그 대조 및 완성 보고서 실측 반영 미검증. 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-08 08:25 KST
- 최신 07:25 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 713952.173 ETH, 관측 12-07 18:59:15.976 KST, blob cbd5723b5e9a55e5d900a4647d69392dfbc25360 동일. 약 13시간 26분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 100건에서 최신 OKX #47795495551 success, 직전 #47728000991 success, 간격 8시간 42분 5초. 신규 독립 실행 미확인. 전용 workflow active. 보조 workflow_run 최근 20건에서 최신 OKX #45719842026 (11-26 08:14:48 KST) 이후 신규 실행 미확인. 최근 dispatch 20건은 ESI3 등 다른 워크플로이며 OKX 실행으로 인정하지 않음. 예약 지연 원인 미확정. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-08 07:25 KST
- 최신 저장 05:31 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 713952.173 ETH, 관측 12-07 18:59:15.976 KST, blob cbd5723b5e9a55e5d900a4647d69392dfbc25360 동일. 약 12시간 26분 경과, 300초 신선도 미충족.
- 전용 workflow ID 398939455 상태 active 확인. 전체 schedule 최근 100건에서 최신 OKX #47795495551 success, 직전 #47728000991 success, 간격 8시간 42분 5초. 신규 독립 실행 미확인. 전체 workflow_run 최근 20건에서 최신 OKX 보조 실행 #45719842026 success (11-26 08:14:48 KST); 보조 트리거도 최근 갱신 증거 없음. 원인 미확정. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-08 05:31 KST
- main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 713952.173 ETH, 관측 2026-12-07 18:59:15.976 KST, blob cbd5723b5e9a55e5d900a4647d69392dfbc25360. 약 10시간 32분 경과, 300초 기준 미충족. 신규 JSON 없음.
- 전체 schedule 최근 100건 중 OKX 경로 필터: 최신 #47795495551 success (12/07 18:59:07 KST), 직전 #47728000991 (10:17:02 KST), 간격 8시간 42분 5초. 독립 5분 연속 실행 미입증. 전용 workflow runs URL은 커넥터에서 거부되어 전체 schedule 목록으로 확인.
- 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 상태 문서 외 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 완료 알림 금지.

## 자동 복구 점검 — 2026-12-08 04:21 KST
- 최신 12-07 23:53 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 713952.173 ETH, 관측 12-07 18:59:15.976 KST, blob cbd5723b5e9a55e5d900a4647d69392dfbc25360 동일. 약 562분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건의 OKX 실행: #47795495551 2026-12-07T09:59:07Z success; #47728000991 2026-12-07T01:17:02Z success; #47690048783 2026-12-06T19:12:55Z success; #47641294461 2026-12-06T10:58:47Z success; #47599838639 2026-12-06T02:45:28Z success. 5분 연속 독립 예약 미입증. 전체 실행 최근 20건은 다른 워크플로의 workflow_dispatch이며 OKX 실행으로 인정하지 않음. 전용 실행 목록 URL은 커넥터 400 거부. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-07 23:53 KST
- 직전 22:53 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 713952.173 ETH, 관측 18:59:15.976 KST, blob cbd5723b5e9a55e5d900a4647d69392dfbc25360 동일. 약 294분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건 직접 재조회: 최신 독립 OKX #47795495551 success 이후 신규 독립 실행 미확인. 직전 간격 8시간 42분 5초 유지. 다른 워크플로 성공 제외. 5분 예약 및 보조 트리거 유지. 기존 로그·저장 대조 증거 유지, 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-07 22:53 KST
- 직전 21:33 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 713952.173 ETH, 관측 18:59:15.976 KST, blob cbd5723b5e9a55e5d900a4647d69392dfbc25360 동일. 약 234분 경과, 300초 신선도 미충족.
- 독립 예약 #47795495551의 job 146548103206 원문 로그 직접 조회: 관측·수집시각, OI/계약/USD, PASS 및 STORED 출력 확인. 저장 커밋 9ee572a의 JSON 내용 및 blob이 main과 일치. 직전 기록의 독립 실행 간격 8시간 42분 5초 유지; 이번 회차 신규 전체 예약 목록 미조회, 5분 연속 실행 미입증. 별도 원시 HTTP 응답 및 완성 보고서 실측 반영 미검증. 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-07 21:33 KST
- main 수집기·워크플로·JSON 재조회: OKX ETH-USDT-SWAP 단일 거래소 OI 713952.173 ETH, USD 1072855930.3671008, 관측 18:59:15.976 KST, 수집 18:59:16.034384 KST, blob cbd5723b5e9a55e5d900a4647d69392dfbc25360. 300초 신선도 미충족(약 154분).
- 전체 schedule 최근 20건에서 신규 독립 [#47795495551](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/47795495551) success (09:59:07 UTC), 직전 #47728000991 (01:17:02 UTC) 대비 8시간 42분 5초. 5분 연속 실행 미입증. 신규 원문 로그 대조, 별도 원시 API 및 완성 보고서 실측 반영 미검증. 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입. Secret 및 기존 코드·데이터·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-07 11:12 KST
- 최신 12-06 22:02 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 684121.907 ETH, USD 981776507.5166311, 관측 10:17:09.132 KST, 수집 10:17:09.217560 KST, blob 2a77353198b06c97050bdb143b3c7daab6548e0f. 약 55분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건에서 신규 독립 #47690048783 (12-06 19:12:55 UTC), #47728000991 (12-07 01:17:02 UTC) success 확인. 간격 6시간 4분 7초로 인접 5분 연속 실행 미입증. 최신 job 146330618998 원문 로그의 OI/계약/USD/관측·수집시각 및 실제 PASS/STORED 확인. 저장 커밋 b89d0c5263d6148c46daf35831fa967914a33de4의 JSON blob과 main 일치. 직전 저장 575226e5bc13d2ce6822f028e53c9ef70ee48f8a의 OI 696801.239 ETH 확인. 독립 원시 API 응답 및 완성 보고서 실측 반영 미검증, 예약 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-06 22:02 KST
- 최신 17:04 저장 체크포인트 및 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 694845.960 ETH, USD 980636103.3480012, 관측 19:58:55.320 KST, 수집 19:58:55.405136 KST, blob b52d9b05e02eddfdb031b034a80943a629f1b2e5. 약 123분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건에서 신규 독립 [#47641294461](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/47641294461) success (10:58:47 UTC), 직전 #47599838639 대비 8시간 13분 19초. job 146056074891 원문 로그 및 실제 저장 출력 확인, 저장 커밋 ee4c625 JSON blob b52d9b05e02eddfdb031b034a80943a629f1b2e5 확인. 인접 5분 독립 실행 미입증. 별도 원시 API 응답 및 완성 보고서 실측 반영 미검증, 예약 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입. 기존 예약 실행은 별개이며 복구 완료로 인정하지 않음. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-06 17:04 KST
- 최신 15:54 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 647176.435 ETH, USD 883240511.4306008, 관측 11:45:37.023 KST 동일. 약 318분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건 직접 조회: 최신 OKX 독립 #47599838639 success 이후 신규 OKX 독립 실행 미확인. 직전 간격 5시간 9분 22초. 기술지표 신규 #47622298517 success는 OKX 실행 아님. 전용 실행 목록 HTTP 400 거부, 전체 목록으로 확인. 5분 cron 및 보조 트리거 유지. 별도 원시 API 및 완성 보고서 실측 반영 미검증, 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 및 Secret 변경 없음. 전체 복구 미완료.

## 자동 복구 점검 — 2026-12-06 15:54 KST
- 최신 12:06 저장 체크포인트 확인 후 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 647176.435 ETH, USD 883240511.4306008, 관측 11:45:37.023 KST, blob 4e746f29c611a5326a2412f94497e0cefc9768c2 동일. 약 248분 31초 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건 직접 조회: 최신 독립 OKX #47599838639 success 이후 신규 독립 실행 미확인. 직전 간격 5시간 9분 22초 유지. 5분 cron 및 보조 workflow_run 설정 유지. 기존 로그/저장 대조 증거 유지; 별도 원시 API 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정, 코드 임의 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 전체 복구 미완료.

## 자동 복구 점검 — 2026-12-06 12:06 KST
- 10:05 최신 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 647176.435 ETH, USD 883240511.4306008, 관측 11:45:37.023 KST, 수집 11:45:37.083282 KST, blob 4e746f29c611a5326a2412f94497e0cefc9768c2. 약 20분 39초 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건에서 신규 독립 #47599838639 success (02:45:28 UTC), 직전 #47572115046 대비 5시간 9분 22초. job 145925272499 원문 로그의 관측·수집시각, OI/계약/USD 및 실제 PASS/STORED 출력과 main JSON 일치. 저장 커밋 ccfa77a blob 대조 일치. 인접 5분 독립 실행 미입증. 별도 원시 API 및 완성 보고서 실측 반영 미검증, 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-06 10:05 KST
- 최신 저장 05:25 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 641081.497 ETH, USD 859049205.98, 관측 06:36:14.552 KST, 수집 06:36:14.629696 KST, blob b3736e51290949d7b10ed5908c9b4b4ed9621447. 약 209분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건에서 독립 #47572115046 success (12-05 21:36:06 UTC), 이전 #47526761178 대비 7시간 50분 16초. job 145837075294 원문 로그의 관측·수집시각, OI/계약/USD, 실제 PASS 및 STORED 출력과 main JSON 일치. 저장 커밋 c44abb1 blob 일치. 인접 5분 독립 실행 미입증. 별도 원시 API 및 완성 보고서 실측 반영 미검증, 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-06 05:25 KST
- 01:07 최신 저장 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 691288.650 ETH, USD 894541338.8730011, 관측 12-05 22:45:58.169 KST, blob 9de6c83e1fb60b81277711711617d953f89fbc03 동일. 약 399분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건 직접 조회: 최신 독립 OKX #47526761178 success 이후 신규 실행 미확인. 직전 독립 실행과 9시간 10분 22초 간격 유지. 5분 예약 및 보조 트리거 설정 유지. 원시 API 별도 응답 및 완성 보고서 실측 반영 미검증, 예약 지연 원인 미확정. 코드 임의 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-06 01:07 KST
- 최신 12-05 20:41 저장 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 691288.650 ETH, USD 894541338.8730011, 관측 12-05 22:45:58.169 KST, 수집 22:45:58.242698 KST, blob 9de6c83e1fb60b81277711711617d953f89fbc03. 점검 시 약 141분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건에서 신규 독립 [#47526761178](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/47526761178) success (13:45:50 UTC), 직전 #47479466941 (04:35:28 UTC) 대비 9시간 10분 22초 간격. job 145694907863 원문 로그의 OI/계약/USD/관측·수집시각 및 실제 PASS/STORED 출력 확인. 저장 커밋 ef5e31e JSON blob과 main 일치. 독립 5분 연속 실행 미입증. 별도 원시 API 직접 응답 및 완성 보고서 실측 반영 미검증, 지연 근본 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-05 20:41 KST
- 최신 18:09 저장 체크포인트 확인 후 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 689196.627 ETH, USD 969286136.21, 관측 13:35:35.602 KST, blob 350f895d987483106a86a5df4251e839e42e82de 동일. 약 425분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건 직접 조회: 최신 OKX 독립 실행 #47479466941 (04:35:28 UTC) success 이후 신규 OKX 독립 실행 미확인. 독립 5분 cron 및 Binance Spot CVD 완료 기반 보조 트리거 설정 유지. 기술지표 및 schedule-test도 장시간 간격 관측; 근본 원인 미확정. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 기존 로그 대조 증거 유지.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-05 18:09 KST
- 최신 15:15 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 689196.627 ETH, USD 969286136.21, 관측 13:35:35.602 KST, blob 350f895d987483106a86a5df4251e839e42e82de 동일. 약 274분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건에서 최신 OKX 독립 실행 #47479466941 (04:35:28 UTC) 이후 신규 OKX 독립 실행 미확인. job 145546702608 원문 로그의 OI/계약/USD/관측·수집시각 및 PASS/STORED 확인, 저장 커밋 1363855의 JSON blob과 main 일치. 독립 5분 연속 실행 미입증. 별도 원시 API 및 완성 보고서 실측 반영 미검증, 예약 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-05 15:15 KST
- 13:09 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 689196.627 ETH, USD 969286136.21, 관측 13:35:35.602 KST, 수집 13:35:35.669809 KST, blob 350f895d987483106a86a5df4251e839e42e82de. 약 100분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건에서 신규 독립 OKX 실행 #47479466941 success (04:35:28 UTC), 이전 #47445867978 (전일 23:20:02 UTC) 대비 5시간 15분 간격. 독립 5분 cron 및 보조 workflow_run 유지. 전용 실행 목록 URL은 커넥터에서 거부되어 전체 목록으로 확인. 신규 원문 로그·별도 원시 API·보고서 실측 반영 미검증, 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 및 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-05 13:09 KST
- 최신 저장 05:34 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 695682.972 ETH, USD 967771539.18, 관측 08:20:09.231 KST, blob 32b6c2644c9f9ffca646530e102db6aeccfe33ce. 약 289분 경과, 300초 신선도 미충족. 독립 5분 schedule 및 보조 workflow_run 유지.
- 전체 schedule 최근 20건에서 최신 OKX OI #47445867978 (12-04 23:20:02 UTC) success, 이전 #47373271032 (16:12:10 UTC) 대비 7시간 8분 간격. 최신 job 145435050546 원문 로그의 OI/계약/USD/관측·수집시각, PASS 및 STORED 확인. 저장 커밋 0c8374f6e0774dc515bd92a59cf0d16500d08e6b JSON과 main blob 일치. 별도 원시 OKX HTTP 호출 DNS 실패(curl 6). 인접 독립 2회 연속 성공, 보고서 실측 반영 및 예약 지연 근본 원인 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-05 05:34 KST
- 12-04 21:20 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 724276.472 ETH, USD 1131088080.79, 관측 12-05 01:12:18.188 KST, blob 5b090236fda1b1864b6b2574e4b3cee56500df01. 약 262분 경과, 300초 신선도 미충족.
- 전체 schedule 최근 20건에서 신규 독립 OKX 실행 [#47373271032](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/47373271032) success (12-04 16:12:10 UTC), 직전 #47288218298 (07:19:04 UTC) 대비 약 8시간 53분 간격. 독립 5분 예약 및 보조 workflow_run 설정 유지, 인접 2회 연속 성공 미입증. 별도 원시 API, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 장애 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-04 21:20 KST
- 17:05 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 708691.276 ETH, 관측 16:19:12.391 KST, blob 283da5b0e5f429ab535246335cabd937ef771920 동일. 약 302분 경과, 300초 신선도 미충족.
- Actions 전체 schedule 최근 20건 직접 조회: OKX 독립 성공 #47288218298 (12-04 07:19:04 UTC), #47092418714 (12-03 11:05:00 UTC), #46845525223 (12-02 08:53:21 UTC), #46632220975 (12-01 11:00:33 UTC). 전용 워크플로 state=active, 5분 cron 유지. JSON 경로 최근 5개 커밋 조회에서도 최신 c54525d67d142a8c7a9c7dad9115d3bfced6213b 이후 갱신 없음. 인접 5분 실행 미입증, 다른 워크플로 성공 제외. 별도 원시 API 및 보고서 실측 반영 미검증. 장애 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-04 17:05 KST
- 04:29 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 708691.276 ETH, 관측 12-04 16:19:12.391 KST, 수집 16:19:12.449376 KST, blob 283da5b0e5f429ab535246335cabd937ef771920. 직전 12-03 20:05 관측 대비 갱신 확인. 점검 시 약 46분 경과, 300초 신선도 미충족. 독립 5분 schedule 및 보조 workflow_run 유지.
- 최근 6개 커밋 schedule 조회에서 신규 [OKX OI #47288218298](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/47288218298) success 확인. job 144889995404 수집·신선도·저장 단계 성공, 원문 로그의 OI/계약/USD/관측·수집시각 및 STORED 확인. 저장 커밋 c54525d67d142a8c7a9c7dad9115d3bfced6213b JSON과 main blob 일치. 기존 #47092418714와 약 20시간 간격으로 인접 5분 예약 2회 연속 성공은 미입증. 다른 워크플로 성공 제외. 전체 실행 목록, 별도 원시 API 직접 응답 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 장애 원인 미확정으로 수집 코드 및 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-04 04:29 KST
- 최신 03:51 체크포인트를 먼저 확인하고 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 792923.631 ETH, 관측 12-03 20:05:08.082 KST, blob 242ac494aed55f397a6f9c90c74a6762c5e73c3e 동일. 약 505분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 유지.
- 최근 15개 커밋 schedule 조회에서 기존 OKX OI #47092418714 success만 확인. 다른 워크플로 성공은 제외. 조회 범위 외 실행 부재 단정 불가. OKX 원시 API 및 Actions 전용 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6). 독립 인접 2회 연속 성공 및 완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 임의 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-04 03:51 KST
- 최신 02:37 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 792923.631 ETH, 관측 12-03 20:05:08.082 KST, blob 242ac494aed55f397a6f9c90c74a6762c5e73c3e 동일. 약 466분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 유지.
- 최근 12개 커밋 schedule 조회에서 기존 OKX OI #47092418714 success만 확인. RSI MACD #47151187365, Funding #47104489571, Futures CVD Candidate #47099753910 제외. 조회 범위 외 실행 부재 단정 불가. OKX 원시 API 및 Actions 전용 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6). 독립 인접 2회 연속 성공 및 완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 임의 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-04 02:37 KST
- 최신 01:12 체크포인트 확인 후 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 792923.631 ETH, 관측 12-03 20:05:08.082 KST, blob 242ac494aed55f397a6f9c90c74a6762c5e73c3e 동일. 약 393분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 유지.
- 최근 10개 커밋의 schedule 조회에서 신규 OKX OI 성공 미확인. RSI MACD #47151187365, Funding #47104489571, Futures CVD Candidate #47099753910은 OI 증거 제외. 전체 실행 부재 단정 불가. OKX 원시 API 및 Actions 전용 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6). 기존 독립 예약 #47092418714 성공 증거 유지. 인접 2회 연속 성공 및 완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 임의 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-04 01:12 KST
- 00:45 체크포인트 먼저 확인. main 수집기·워크플로·JSON 재조회: OKX ETH-USDT-SWAP 단일 거래소 OI 792923.631 ETH, 관측 12-03 20:05:08.082 KST, blob 242ac494aed55f397a6f9c90c74a6762c5e73c3e 동일. 약 307분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- 최근 8개 커밋의 schedule 조회에서 추가 OKX OI 성공 미확인. Funding #47104489571 및 Futures CVD Candidate #47099753910은 OI 증거 제외. 전체 실행 부재 단정 불가. OKX 원시 API 및 Actions 전용 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6). 기존 독립 예약 #47092418714 성공 증거 유지, 인접 2회 연속 성공 및 완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 임의 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-04 00:45 KST
- 12-03 23:48 체크포인트 먼저 확인. main 수집기·워크플로·JSON 직접 재조회: OKX ETH-USDT-SWAP 단일 거래소 OI 792923.631 ETH, 관측 12-03 20:05:08.082 KST, blob 242ac494aed55f397a6f9c90c74a6762c5e73c3e 동일. 약 280분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- 최근 8개 커밋의 schedule 조회에서 기존 OKX OI #47092418714 성공만 확인. Funding #47104489571 및 Futures CVD Candidate #47099753910은 OI 증거 제외. 전체 실행 부재 단정 불가. OKX 원시 API 및 Actions 전용 목록 직접 HTTP 재시도 DNS 실패(curl 6). 독립 인접 2회 연속 성공 및 완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 임의 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 23:48 KST
- 23:07 체크포인트 먼저 확인 후 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 792923.631 ETH, 관측 20:05:08.082 KST, blob 242ac494aed55f397a6f9c90c74a6762c5e73c3e 동일. 약 224분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- 최근 6개 커밋의 schedule 조회에서 추가 OKX OI 실행 미확인. 다른 펀딩/CVD 후보 실행은 OI 증거에서 제외. 조회 범위 외 실행 부재는 단정하지 않음. OKX 원시 API 및 Actions 전용 목록 직접 HTTP 재시도 DNS 실패(curl 6). 기존 독립 예약 1회 성공 증거 유지, 인접 2회 연속 성공 및 완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 임의 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 23:07 KST
- 21:29 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 792923.631 ETH, 관측 20:05:08.082 KST, blob 242ac494aed55f397a6f9c90c74a6762c5e73c3e 동일. 약 182분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 유지.
- 최근 6개 커밋의 schedule 조회에서 기존 OKX OI #47092418714 성공만 확인. 다른 펀딩/CVD 후보 실행은 제외. 전체 실행 부재를 단정하지 않음. OKX 원시 API 및 Actions 전용 목록 직접 HTTP 재시도 DNS 실패(curl 6). 독립 인접 2회 연속 성공 및 완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 임의 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 복구 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 21:29 KST
- 21:11 체크포인트를 먼저 확인하고 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 792923.631 ETH, 관측 20:05:08.082 KST, blob 242ac494aed55f397a6f9c90c74a6762c5e73c3e 동일. 약 84분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- 최근 커밋 646ac00, be70c39, 6831f72, 6f0af9d의 schedule 조회에서 추가 OKX OI 실행은 확인되지 않음. 다른 펀딩 및 CVD 후보 실행은 OI 증거에서 제외하며 해당 단계에 진입하지 않음. OKX 원시 API 및 Actions 전용 목록 직접 HTTP 재시도 DNS 실패(curl 6). 직전 독립 예약 1회 성공 증거 유지, 인접 2회 연속 성공 및 완성 보고서 실측 반영 미검증. 전체 실행 부재를 단정하지 않음.
- OI 전체 게이트 미통과, 전체 복구 미완료. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 21:11 KST
- 최신 19:15 체크포인트 및 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 792923.631 ETH, 관측 12-03 20:05:08.082 KST, 수집 20:05:08.161189 KST, blob 242ac494aed55f397a6f9c90c74a6762c5e73c3e. 직전 12-02 관측 대비 갱신 확인. 점검 시 약 66분 경과, 300초 신선도 미충족.
- 독립 schedule [#47092418714](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/47092418714) success, job 144204553626의 수집·신선도 검사·저장 단계 success 및 원문 로그 확인. 로그의 JSON 전체 필드와 저장 커밋 6f0af9d4b297fc2f38bcda3e3ebbd9412212de0f 및 main JSON 일치, 실제 push 및 STORED 확인. 독립 예약 1회 성공 검증 진척. 인접 2회 연속 성공 미검증. 별도 OKX 원시 API 및 Actions 전용 목록 직접 HTTP DNS 실패(curl 6), 보고서 실측 반영 미검증. 다른 선물 CVD 후보 실행은 OI 성공으로 인정하지 않음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 완료 알림 금지. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 19:15 KST
- 최신 18:45 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, 약 1522분 경과, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 유지.
- 직전 상태 커밋의 schedule 조회에서 Schedule Test #47081479612 success 확인. OKX 전용 실행이 아니므로 OI 성공 증거에서 제외. OKX 원시 API 및 Actions 전용 목록 직접 HTTP DNS 실패(curl 6). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 18:45 KST
- 최신 17:24 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, 약 1492분 경과, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 Actions 전용 schedule 목록 직접 HTTP DNS 실패(curl 6). 직전 상태 커밋 schedule 조회 빈 목록(전체 실행 부재 증거 아님). 연속 예약·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 17:24 KST
- main 수집기·워크플로·JSON 재조회: OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, 약 1410분 경과, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 유지.
- OKX API 및 Actions schedule 직접 조회 DNS 실패(curl 6). 직전 커밋 schedule 조회 빈 목록(전체 실행 부재 증거 아님). 연속 예약·로그 대조·보고서 실측 반영 미검증. OI 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 및 기존 코드·보고서·백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 16:18 KST
- 최신 16:06 체크포인트와 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, 약 1345분 경과, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 Actions 전용 schedule 목록 직접 HTTP 재시도 DNS 실패(curl 6). 직전 커밋 schedule 조회 결과: {"result":{"workflow_runs":[]}}. 단일 커밋 조회로 전체 실행 부재를 단정하지 않음. 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정, OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 16:06 KST
- 14:17 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, 약 1333분 경과. 300초 신선도 미충족, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 Actions 전용 schedule 목록 직접 HTTP DNS 실패(curl 6). 직전 상태 커밋 schedule 조회 빈 목록(전체 실행 부재 증거 아님). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 14:17 KST
- 최신 13:12 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 1223분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 DNS 실패(curl 6). 커넥터의 직전 상태 커밋 schedule 조회 결과: {"result":{"workflow_runs":[]}}. 단일 커밋 조회로 전체 예약 실행 부재를 단정하지 않음. 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 13:12 KST
- 12:35 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 1159분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 Actions 전용 schedule 목록 직접 HTTP 재시도 DNS 실패(curl 6). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드 및 보고서·백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 12:35 KST
- 11:26 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 1122분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 Actions 전용 schedule 목록 직접 HTTP 재시도 DNS 실패(curl 6). 저장 커밋 38db3bf의 schedule 조회 빈 목록(전체 실행 부재 증거 아님). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 11:26 KST
- 10:25 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 1052분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 10:25 KST
- 최신 09:27 체크포인트 및 main 수집기·워크플로·JSON 직접 조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 992분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 09:27 KST
- 08:18 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 934분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 08:18 KST
- 07:43 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 865분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 07:43 KST
- 06:56 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 830분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API와 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 DNS 실패(curl 6). 최근 커밋 48c2c46, 3ed3546, 83de975의 schedule 조회는 빈 목록이며 전체 실행 부재를 입증하지 않음. 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 06:56 KST
- 05:56 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 783분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6, HTTP 000). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 05:56 KST
- 04:35 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 723분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API와 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 04:35 KST
- 03:51 체크포인트와 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 642분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API와 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 DNS 실패(curl 6, HTTP 000). 독립 예약 연속 실행·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 03:51 KST
- 최신 02:19 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 597분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 DNS 실패(curl 6). 독립 예약 연속성·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 02:19 KST
- 최신 01:44 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 506분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 DNS 실패(curl 6). 독립 예약 연속성·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 01:44 KST
- 최신 00:30 체크포인트와 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 471분 경과, 300초 신선도 미충족. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API와 GitHub Actions schedule 목록 직접 HTTP 조회 DNS 실패(curl 6). 커넥터의 commit별 event=schedule 조회(d66ba96, 38db3bf, 8753e6d)는 모두 빈 목록; 전체 예약 실행 부재의 증거는 아님. 독립 예약 연속성·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-03 00:30 KST
- 최신 23:14 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 397분 경과, 300초 신선도 미충족, 신규 갱신 없음. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6, HTTP 000). 커넥터 실행 목록은 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 23:14 KST
- 최신 22:14 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 320분 경과, 300초 신선도 미충족, 신규 갱신 없음. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6). 커넥터 실행 목록은 PR 한정. 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 22:14 KST
- 최신 20:30 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 261분 경과, 300초 신선도 미충족, 신규 갱신 없음. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 실패(curl 6, HTTP 000). 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 20:30 KST
- 20:00 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 17:53:30.520 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 157분 경과, 300초 신선도 미충족, 신규 저장 없음. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions schedule 직접 HTTP 재시도 DNS 실패(curl 6, HTTP 000). 커넥터 실행 목록은 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 20:00 KST
- 최신 18:15 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 17:53:30.520 KST, 수집 17:53:30.577 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe 동일. 약 127분 경과, 300초 신선도 미충족, 신규 저장 없음. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6, HTTP 000). 커넥터 실행 목록은 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 18:15 KST
- 최신 저장 체크포인트 16:24 및 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 683153.677 ETH, 관측 12-02 17:53:30.520 KST, 수집 17:53:30.577 KST, blob dc3c3533a1ec01467baf9e32c9f293abceada9fe. 저장 커밋 38db3bfcc965c9b2a71e6ed9798754113372e614의 JSON과 main 일치. 직전 저장 커밋 fddbbee8594c055fc995926ccaa2e25f8be33d1e의 12-01 20:00:41 관측 이후 신규 저장 확인. 약 22분 경과로 300초 신선도 미충족, 5분 연속 갱신 미입증.
- 독립 schedule 및 보조 workflow_run 설정 유지. OKX 원시 API와 GitHub Actions schedule 직접 HTTP 조회 DNS 실패(curl 6). 실행 이벤트·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-02 16:24 KST
- 최신 15:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 1223분 경과, 300초 신선도 미충족. 독립 cron 및 보조 workflow_run 설정 유지.
- OKX 원시 API와 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 커넥터 실행 목록은 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정, 신규 진척 없음. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 15:50 KST
- 14:19 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 1189분 경과, 300초 신선도 미충족. 독립 cron 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 14:19 KST
- 최신 13:41 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 1098분 경과, 300초 신선도 미충족, 신규 갱신 없음. 독립 cron 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 13:41 KST
- 12:38 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 1060분 경과, 300초 신선도 미충족, 신규 저장 없음. 독립 cron 및 보조 workflow_run 설정 유지.
- OKX 원시 API와 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 12:38 KST
- 최신 11:39 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027, 약 997분 경과, 300초 신선도 미충족, 신규 갱신 없음. 독립 cron 및 보조 workflow_run 설정 유지.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6, HTTP 000). 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정. OI 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 11:39 KST
- 10:26 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 938분 경과, 300초 신선도 미충족. 독립 cron 및 보조 workflow_run 유지.
- OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 실제 예약 연속성·로그 대조·보고서 실측 반영 미검증. 장애 원인 미확정. OI 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 및 기존 코드·보고서·백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-02 10:26 KST
- 09:30 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 865분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6, HTTP 000). 커넥터 실행 목록은 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 09:30 KST
- 최신 08:44 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 809분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6, HTTP 000). 커넥터 실행 목록은 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정. 네트워크 오류는 일시적일 수 있으므로 재검증 유지.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 08:44 KST
- 07:33 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 764분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 07:33 KST
- 최신 07:02 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 693분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API와 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 커넥터 실행 목록은 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 07:02 KST
- 최신 06:08 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 661분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 06:08 KST
- 최신 05:07 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 608분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 05:07 KST
- 최신 03:52 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 547분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 커넥터 실행 목록은 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 03:52 KST
- 최신 02:18 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 472분 경과, 300초 신선도 미충족, 신규 저장 없음.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·실행 로그·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 수집 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 02:18 KST
- 최신 저장 체크포인트 00:45 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 378분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-02 00:45 KST
- 직전 23:44 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 12-01 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 285분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 23:44 KST
- 최신 22:44 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 223분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 22:44 KST
- 최신 21:55 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 164분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API와 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 실제 장애 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 21:55 KST
- 최신 20:52 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 20:00:41.133 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027 동일. 약 115분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 20:52 KST
- 최신 19:50 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 739593.168 ETH, 관측 20:00:41.133 KST, 수집 20:00:41.225214 KST, blob 3ec95ba9e6ac5cb483cdaae4c38d744bc58a6027. 신규 저장 커밋 [fddbbee](https://github.com/changwookseo/eth-cvd-monitor/commit/fddbbee8594c055fc995926ccaa2e25f8be33d1e) diff와 main JSON 일치. 직전 저장 대비 약 12시간 43분 간격, 현재 약 51분 경과로 300초 신선도 미충족. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 DNS 해석 실패(curl 6). 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 신규 저장 1건은 복구 완료 증거가 아님. 장애 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 19:50 KST
- 최신 18:43 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 07:17:33.931 KST, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102 동일. 19:50:56 기준 약 753분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 커넥터 실행 목록 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. DNS 오류는 실제 Actions 장애 원인으로 확정할 수 없음. 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 18:43 KST
- 17:18 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 07:17:33.931 KST, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102 동일. 약 685분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 커넥터 실행 목록 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 17:18 KST
- 16:17 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 07:17:33.931 KST, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102 동일. 약 601분 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 16:17 KST
- 15:42 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 07:17:33.931 KST, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102 동일. 16:17:56 기준 약 540분 22초 경과, 300초 신선도 미충족. 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 HTTP 재시도 모두 DNS 해석 실패(curl 6). 커넥터 실행 목록은 PR 한정. 독립 예약 연속성·로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 15:42 KST
- 15:05 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 07:17:33.931 KST, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102 동일. 15:42:08 기준 약 504분 34초 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패(curl 6). 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 15:05 KST
- 13:32 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 07:17:33.931 KST, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102 동일. 약 467분 44초 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API와 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패. 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 13:32 KST
- 12:32 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 07:17:33.931 KST, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102 동일. 약 374분 48초 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패. 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 12:32 KST
- 최신 11:42 체크포인트와 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 07:17:33.931 KST, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102 동일. 약 314분 26초 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패. 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 11:42 KST
- 최신 저장 08:16 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 07:17:33.931 KST, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102 동일. 점검 기준 약 264분 42초 경과, 300초 신선도 미충족, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API와 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패. 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 08:16 KST
- 최신 07:18 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 2026-11-30T22:17:33.931000+00:00, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102. 점검 기준 3527.1초 경과, 300초 신선도 미충족. 직전 blob과 동일, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패. 독립 예약 연속성·실행 로그 대조·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 07:18 KST
- 최신 07:01 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693452.861 ETH, 관측 2026-11-30T22:17:33.931000+00:00 (UTC), 수집 2026-11-30T22:17:33.993259+00:00, blob 8644ae03e6cd6b5c173d0982c82bc0f0443be102. 직전 blob 대비 신규 갱신 확인, 점검 기준 49.1초 경과로 300초 신선도 충족. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 별도 OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 호출은 모두 DNS 해석 실패. 이번 신규 저장의 실행 유형·독립 예약 연속성·원문 로그 대조·완성 보고서 실측 반영은 미검증. 신규 JSON 한 건만으로 전체 게이트 통과 불가.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 수집 코드 및 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-12-01 07:01 KST
- 최신 05:23 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693792.519 ETH, 관측 11-30 17:54:52.619 KST, blob f82918c78ddcc1820c49b03be9b50f01718f6af2 동일. 약 787분 경과, 300초 신선도 실패, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패. 커넥터 실행 조회는 PR 한정. 독립 예약 연속성·최신 로그·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-01 05:23 KST
- 최신 04:21 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693792.519 ETH, 관측 11-30 17:54:52.619 KST, blob f82918c78ddcc1820c49b03be9b50f01718f6af2 동일. 약 689분 경과, 300초 신선도 실패, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패. 커넥터 실행 조회는 PR 한정. 독립 예약 연속성·최신 로그·완성 보고서 실측 반영 미검증. 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-01 04:21 KST
- 최신 03:27 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693792.519 ETH, 관측 11-30 17:54:52.619 KST, blob f82918c78ddcc1820c49b03be9b50f01718f6af2 동일. 약 626분 경과, 300초 신선도 실패, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패. 커넥터 실행 조회는 PR 한정. 독립 예약 연속성·최신 로그·완성 보고서 실측 반영 미검증. 장애 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-01 03:27 KST
- 최신 03:03 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693792.519 ETH, 관측 11-30 17:54:52.619 KST, blob f82918c78ddcc1820c49b03be9b50f01718f6af2 동일. 약 573분 경과, 300초 신선도 실패, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 HTTP 재시도 모두 DNS 해석 실패. 커넥터 실행 목록은 PR 한정이며 독립 예약 연속성·최신 로그·완성 보고서 실측 반영 미검증. 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-01 03:03 KST
- 최신 01:15 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693792.519 ETH, 관측 11-30 17:54:52.619 KST, blob f82918c78ddcc1820c49b03be9b50f01718f6af2 동일. 약 548분 경과, 300초 신선도 실패, 신규 저장 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 직접 OKX 원시 API 및 GitHub Actions schedule 목록 HTTP 조회 모두 DNS 해석 실패. 커넥터는 PR 관련 실행 조회만 지원하여 독립 예약 연속성 및 최신 로그 미검증. 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-01 01:15 KST
- 최신 저장 11-30 21:02 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693792.519 ETH, 관측 11-30 17:54:52.619 KST, blob f82918c78ddcc1820c49b03be9b50f01718f6af2 동일. 약 441분 경과, 300초 신선도 실패, 신규 JSON 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 커넥터의 commit workflow 조회는 PR 실행 한정으로 독립 예약 연속성 미검증. 별도 원시 API, 최신 실행 로그 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-30 21:02 KST
- 최신 저장 18:07 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 693792.519 ETH, 관측 17:54:52.619 KST, blob f82918c78ddcc1820c49b03be9b50f01718f6af2 동일. 약 188분 경과, 300초 신선도 실패, 신규 JSON 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 커넥터의 commit workflow 조회는 PR 실행 한정으로 독립 예약 연속성 미검증. 이번 회차 별도 원시 API, 최신 실행 로그 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-30 18:07 KST
- 최신 17:00 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 693792.519 ETH, 관측 17:54:52.619 KST, 수집 17:54:52.672 KST, blob f82918c78ddcc1820c49b03be9b50f01718f6af2. 저장 커밋 8c5f9e644b878943249778e761227cee49a2d213의 JSON과 동일. 직전 대비 +19481.624 ETH (+2.89%), 약 12분 26초 경과로 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 저장 커밋의 workflow 조회 결과 빈 목록(PR 한정), 독립 예약 연속성 및 최신 실행 로그 미검증. 별도 OKX 공개 API 직접 호출은 DNS 해석 실패. 완성 보고서 실측 반영 미검증. 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-30 17:00 KST
- 최신 저장 14:15 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 674310.895 ETH, 관측 09:25:35.699 KST, blob 4aad7dd0fea85c2f29495c2cc58e2b203e77da91 동일. 약 455분 경과, 300초 신선도 실패. 신규 JSON 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 커넥터의 실행 조회는 PR 실행에 한정되어 독립 예약 연속성 미검증. 별도 원시 API, 최신 실행 로그 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-30 14:15 KST
- 최신 저장 13:08 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 674310.895 ETH, 관측 09:25:35.699 KST, blob 4aad7dd0fea85c2f29495c2cc58e2b203e77da91 동일. 약 290분 경과, 300초 신선도 실패, 신규 JSON 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 현재 커넥터의 commit workflow 조회는 PR 실행 한정으로 독립 예약 연속성 미검증. 별도 원시 API, 최신 실행 로그 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-30 13:08 KST
- 최신 11:44 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 674310.895 ETH, 관측 09:25:35.699 KST, blob 4aad7dd0fea85c2f29495c2cc58e2b203e77da91 동일. 약 223분 경과, 300초 신선도 실패, 신규 JSON 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 커넥터의 실행 목록 조회는 PR 관련 실행에 한정되어 독립 예약 연속성 미검증. 별도 원시 API, 최신 실행 로그 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-30 11:44 KST
- 최신 10:52 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 674310.895 ETH, 관측 09:25:35.699 KST, blob 4aad7dd0fea85c2f29495c2cc58e2b203e77da91 동일. 약 138분 경과, 300초 신선도 실패, 신규 JSON 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 독립 예약 목록 조회 기능 제한으로 연속성 미검증. 별도 원시 API, 최신 실행 로그 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-30 10:52 KST
- 최신 09:49 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 674310.895 ETH, 관측 09:25:35.699 KST, blob 4aad7dd0fea85c2f29495c2cc58e2b203e77da91 동일. 약 87분 경과, 300초 신선도 실패, 신규 JSON 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 커넥터의 실행 조회는 PR 관련 실행에 한정되어 독립 예약 연속성 미검증. 별도 원시 API, 최신 실행 로그 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 수집 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-30 09:49 KST
- 09:03 체크포인트 및 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 674310.895 ETH, 관측 09:25:35.699 KST, blob 4aad7dd0fea85c2f29495c2cc58e2b203e77da91. 저장 커밋 e560533a7f0abd525c270934d812ec09a2ca4e11의 JSON과 동일. 직전 대비 -22458.417 ETH (-3.22%), 약 24분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 독립 예약 목록 조회 제한으로 5분 연속 실행 미검증. 별도 원시 API, 실행 로그 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-30 09:03 KST
- 최신 06:43 저장 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 696769.312 ETH, 관측 03:11:30.088 KST, blob efb8c980b27e36c94b563058be7936f796fbe78c 동일. 약 352분 경과, 300초 신선도 실패, 신규 JSON 없음. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 커넥터의 commit workflow 조회는 PR 실행에 한정되어 신규 독립 예약 실행 및 연속성 미검증. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-30 06:43 KST
- 최신 저장 체크포인트 02:23 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 696769.312 ETH, 관측 2026-11-29T18:11:30.088000+00:00 (03:11:30 KST), blob efb8c980b27e36c94b563058be7936f796fbe78c. 직전 저장 체크포인트 대비 신규 JSON 확인, 약 211.7분 경과로 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 신규 독립 예약 목록 조회는 커넥터 지원 범위 제한으로 미검증. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 신규 JSON만으로 예약 연속성 인정하지 않음. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-30 02:23 KST
- 최신 저장 체크포인트 11-29 23:42 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 705876.108 ETH, 관측 11-29 18:25:43.964 KST, blob af81124551cf1f9d294e8edb5c5d7a8d2a967036 동일. 약 478분 경과, 300초 신선도 실패, 신규 JSON 없음.
- 독립 cron 및 보조 workflow_run 유지. 커넥터의 commit workflow 조회는 PR 실행에 한정되어 신규 독립 예약 목록 및 연속성 미검증. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-29 23:42 KST
- 최신 22:50 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 705876.108 ETH, 관측 18:25:43.964 KST, blob af81124551cf1f9d294e8edb5c5d7a8d2a967036 동일. 약 316분 경과, 300초 신선도 실패, 신규 JSON 없음.
- 독립 cron 및 보조 workflow_run 설정 유지. 독립 예약 목록 조회 도구 미지원으로 신규 실행 및 5분 연속성 미검증. 별도 원시 API와 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-29 22:50 KST
- 최신 21:38 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 705876.108 ETH, 관측 18:25:43.964 KST, blob af81124551cf1f9d294e8edb5c5d7a8d2a967036 동일. 약 265분 경과, 300초 신선도 실패, 신규 JSON 없음.
- 독립 cron 및 보조 workflow_run 설정 유지. 현재 커넥터의 commit workflow 조회는 PR 실행으로 제한되어 신규 독립 예약 목록 미검증. 직전 확인 간격 약 472분. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-29 21:38 KST
- 최신 20:05 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 705876.108 ETH, 관측 18:25:43.964 KST, blob af81124551cf1f9d294e8edb5c5d7a8d2a967036 동일. 약 192분 경과, 300초 신선도 실패. 신규 JSON 없음.
- 독립 cron 및 보조 workflow_run 설정 유지. 이번 커넥터에는 독립 예약 목록 조회 기능이 없어 신규 실행 목록 미검증; 직전 확인 간격 약 472분. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-29 20:05 KST
- 최신 18:31 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 705876.108 ETH, 관측 18:25:43.964 KST, blob af81124551cf1f9d294e8edb5c5d7a8d2a967036 동일. 약 100분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- schedule 및 workflow_run 각 최근 100건 재조회: 최신 독립 예약 #46247347739 및 이전 #46211728208 success, 약 472분 간격; 최신 보조 #45719842026 동일. 전체 최근 100건에서 Binance Spot CVD 실행이 확인되지 않음(조회 범위 한정). 보조 트리거의 상류 실행 부재 가능성은 있으나 원인 미확정. ESI3 실행을 ESI2 OI 성공으로 간주하지 않음. 신규 JSON 및 5분 연속 예약 미충족. 별도 원시 API 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-29 18:31 KST
- 최신 17:31 체크포인트 및 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 705876.108 ETH, 관측 18:25:43.964 KST, 수집 18:25:44.039679 KST, blob af81124551cf1f9d294e8edb5c5d7a8d2a967036. 직전 대비 +11575.599 ETH (+1.667%). 18:31:17 기준 약 333초 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- schedule 및 workflow_run 각 최근 100건 조회. 신규 독립 예약 #46247347739 success (18:25:36 KST), 이전 #46211728208 대비 472분 9초 간격. job 141297361023 수집·검증·저장 success, 원문 로그 OI 및 관측·수집시각 main JSON과 일치, STORED 및 push 81d1187 확인. 최신 보조 #45719842026 동일. 5분 연속 예약 미충족. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-29 17:31 KST
- 최신 15:51 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 694300.509 ETH, 관측 10:33:35.500 KST, 약 418분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건에서 OI main 최신 #46211728208 및 이전 #46186392430 success, 약 307분 간격. 신규 JSON 갱신 없음, 5분 연속 예약 미충족. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-29 15:51 KST
- 최신 11:14 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 694300.509 ETH, 관측 10:33:35.500 KST, blob 925edafdd549f4d9403fa16c7f545522aaa96f8d 동일. 약 318분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 신규 독립 예약 목록 조회는 커넥터 지원 범위 제한으로 미검증; 직전 확인 간격 약 307분. 신규 JSON 갱신 없음. 별도 원시 API 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-29 11:14 KST
- 10:38 체크포인트와 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 694300.509 ETH, 관측 10:33:35.500 KST, blob 925edafdd549f4d9403fa16c7f545522aaa96f8d 동일. 약 41분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 독립 cron 및 보조 workflow_run 설정 유지. 신규 예약 실행 목록은 이번 커넥터에서 직접 조회하지 못함. 직전 확인된 예약 간격 약 307분; 신규 JSON 갱신 없음. 원시 API 독립 대조 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경하지 않음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-29 10:38 KST
- 최신 저장 체크포인트 11-28 21:21 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 694300.509 ETH, 관측 10:33:35.500 KST, 수집 10:33:35.580295 KST, blob 925edafdd549f4d9403fa16c7f545522aaa96f8d. 직전 확인값 693763.868 대비 +536.641 ETH (+0.077%). 점검시각 10:38:28 기준 약 292.5초 경과. Binance/전체 시장 OI 아님.
- schedule 및 workflow_run 최근 100건씩 조회. 신규 독립 예약 #46211728208 success (10:33:27 KST), 이전 #46186392430 대비 약 307분 간격. job 141186726280 수집·신선도·저장 success, 원문 로그 push 95aeafa 및 STORED 확인. 최신 보조 #45719842026 동일. 5분 연속 예약 미충족. 별도 원시 API 대조 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 21:21 KST
- 19:27 체크포인트 및 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 693541.742 ETH, 관측 21:21:08.622 KST, 수집 21:21:08.674 KST, blob f0b34ca86f9b36efa70b96fd7cbc3f26151e61c8. 이전 대비 +12588.582 ETH (+1.85%). Binance/전체 시장 OI 아님.
- schedule 및 workflow_run 각 최근 100건 조회. 신규 독립 예약 #46144201311 success (21:20:53 KST), 이전 #46103455360 대비 약 527분 간격. job 140976543697 수집·신선도·저장 success, 원문 로그와 JSON 관측·수집시각 및 OI 일치, STORED 및 커밋 0d7a591 확인. 최신 보조 #45719842026 동일. 5분 연속 예약 미충족, 예약 지연 원인 미확정. 별도 원시 API 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 19:27 KST
- 18:22 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 680953.160 ETH, 관측 12:33:55.075 KST, blob 13314ac66b3287f83b6b411a060f9cc867461220 동일. 약 414분 경과, 300초 신선도 실패.
- main schedule 및 workflow_run 각각 최근 100건 조회. 최신 독립 예약 #46103455360 및 이전 #46071862212 success, 약 353분 간격. 최신 보조 #45719842026 동일. 신규 실행·JSON 갱신 없음(조회 범위). 독립 cron 및 보조 트리거 유지. 예약 지연 원인 미확정, 별도 원시 API 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 18:22 KST
- 최신 저장 체크포인트 15:31 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 680953.160 ETH, 관측 12:33:55.075 KST, blob 13314ac66b3287f83b6b411a060f9cc867461220 동일. 약 349분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 및 workflow_run 각 최근 100건 재조회. 최신 독립 예약 #46103455360 및 이전 #46071862212 success, 약 353분 간격; 최신 보조 실행 #45719842026 동일. 신규 갱신 및 5분 연속 예약 미충족. 수집기·트리거 설정 유지. 예약 지연 원인 미확정, 별도 원시 API 및 완성 보고서 실측 반영 미검증. 이전 로그 대조는 13:28 체크포인트 참조.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 15:31 KST
- 최신 저장 체크포인트 13:28 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 680953.160 ETH, 관측 12:33:55.075 KST, blob 13314ac66b3287f83b6b411a060f9cc867461220 동일. 약 177분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 및 workflow_run 각 최근 100건 재조회. 최신 독립 예약 #46103455360 및 이전 #46071862212 success, 약 353분 간격; 최신 보조 실행 #45719842026 동일. 신규 JSON 및 5분 연속 예약 미충족. 독립 cron 및 보조 트리거 유지. 예약 지연 원인 미확정, 별도 원시 API 대조 및 완성 보고서 실측 반영 미검증. 이전 로그 대조는 13:28 체크포인트 참조.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 13:28 KST
- 최신 저장 체크포인트 08:27 및 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 680953.160 ETH, 관측 12:33:55.075 KST, 수집 12:33:55.149 KST, blob 13314ac66b3287f83b6b411a060f9cc867461220. 직전 675161.913 ETH 대비 +5791.247 ETH (+0.86%). 약 54분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 및 workflow_run 각 최근 100건 조회. 신규 독립 예약 [#46103455360](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/46103455360) success (12:33:48 KST), 이전 #46071862212 대비 약 353분 간격. job 140850850929 수집·검증·저장 success, 로그 STORED 및 커밋 0c9a4f1 확인. 최신 보조 실행 #45719842026 동일. 5분 연속 예약 미충족. 원시 API 독립 대조 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 08:27 KST
- 최신 07:31 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 675161.913 ETH, 관측 06:40:58.914 KST, blob 4e87d23ce7aa08b85a4687c1364feb9886bb7ae9 동일. 약 106분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건 중 정확한 OI 이름·main 기준 22건, 최신 #46071862212 및 이전 #46001107675 동일(약 537분 간격). workflow_run 최근 100건 중 OI 25건, 최신 #45719842026 동일. 신규 갱신 및 5분 연속 예약 미충족. 독립 cron과 보조 트리거 설정 유지. 예약 지연 원인 미확정; 별도 원시 API 대조 및 완성 보고서 실측 반영 미검증. 이전 실행 로그 대조는 07:31 체크포인트 참조.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 07:31 KST
- 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 675161.913 ETH, 관측 06:40:58.914 KST, 수집 06:40:58.999 KST, blob 4e87d23ce7aa08b85a4687c1364feb9886bb7ae9. 약 51분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 신규 독립 예약 #46071862212 (06:40:53 KST) success, 이전 #46001107675 대비 약 537분 간격. job 140750453437 수집·검증·저장 success, 원문 로그 관측·수집시각 및 OI와 main JSON 일치, STORED 확인. 최근 schedule 및 workflow_run 각 100건 조회, 최신 OI 보조 실행 #45719842026 동일. 5분 연속 예약 미충족, 원인 미확정, 별도 원시 API 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 및 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 06:30 KST
- 최신 저장 체크포인트 02:49 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 682273.363 ETH, 관측 11-27 21:44:07.523 KST, blob e3a41a386905dd7cf3db1e1eeba90bef585fd3ba 동일. 약 527분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건 중 정확한 OI 이름·main 기준 21건, 최신 #46001107675 및 이전 #45932814872 동일(약 571분 간격), 신규 JSON 및 5분 연속 예약 미충족. 전체 workflow_run 최근 100건 중 OI 25건, 최신 #45719842026 (11-26 08:14:48 KST) 동일. 독립 cron 및 보조 트리거 설정 유지. 예약 지연 원인 미확정으로 코드 변경 없음. 별도 원시 API 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 02:49 KST
- 01:41 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 682273.363 ETH, 관측 11-27 21:44:07.523 KST, blob e3a41a386905dd7cf3db1e1eeba90bef585fd3ba 동일. 약 306분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건 중 정확한 OI 이름·main·경로 21건 모두 success. 최신 #46001107675 및 이전 #45932814872 동일, 약 571분 간격. 신규 JSON 및 5분 연속 예약 미충족. 추가로 workflow_run 최근 30건 조회: 최신 OI 보조 실행 #45719842026 (11-26 08:14:48 KST) success, 이후 보조 실행은 조회 범위에서 없음. 기존 보조 트리거는 Binance Spot CVD 완료에 의존하므로 해당 경로의 중단도 조사 대상이나 원인 확정 아님. 별도 원시 API 대조 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 01:41 KST
- 00:59 최신 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 682273.363 ETH, 관측 11-27 21:44:07.523 KST, blob e3a41a386905dd7cf3db1e1eeba90bef585fd3ba 동일. 약 237분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건에서 정확한 OI 이름 및 main 기준 21건 모두 success. 최신 #46001107675, 이전 #45932814872 동일, 약 571분 간격. 신규 JSON 및 5분 연속 예약 미충족. 독립 cron과 보조 workflow_run 설정 유지. 예약 지연 원인 미확정, 별도 원시 API 대조 및 완성 보고서 실측 반영 미검증. 이전 로그 대조는 00:59 체크포인트 참조.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 코드·현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-28 00:59 KST
- 최신 11-27 21:43 체크포인트와 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 682273.363 ETH, 관측 11-27 21:44:07.523 KST, 수집 21:44:07.579 KST, blob e3a41a386905dd7cf3db1e1eeba90bef585fd3ba. 약 196분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건에서 정확한 OI 이름 및 main 기준 21건 모두 success. 신규 [#46001107675](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/46001107675) (21:44:01 KST), 이전 #45932814872 (12:12:37 KST), 약 571분 간격. 신규 job 140512671749 수집·검증·저장 단계 success, 원문 로그의 OI 및 관측·수집시각과 main JSON 일치, 실제 push 44a2c2f 및 STORED 확인. 5분 연속 예약 미충족.
- 별도 원시 API 독립 대조 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-27 21:43 KST
- 최신 20:15 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 657719.512 ETH, 관측 12:12:42.641 KST, blob 681aa3257c8aadce2deb7e40058d95519327ccff 동일. 약 570분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건에서 정확한 이름·main·워크플로 경로로 필터링: 독립 OI 예약 21건 모두 success, 최신 #45932814872 및 이전 #45891290153 동일, 약 404분 간격. 신규 JSON 및 5분 연속 예약 미충족. 원시 API 독립 대조 및 완성 보고서 실측 반영 미검증. 기존 로그 대조는 13:09 체크포인트에 한정. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-27 20:15 KST
- 최신 17:41 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 657719.512 ETH, 관측 12:12:42.641 KST, blob 681aa3257c8aadce2deb7e40058d95519327ccff 동일. 약 483분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전용 workflow runs URL은 커넥터 거부; 전체 schedule 최근 100건에서 정확한 이름 ETH OKX Live OI 및 main 필터로 21건 모두 success 확인. 최신 #45932814872 및 이전 #45891290153 동일, 약 404분 간격. 신규 갱신 및 5분 연속 예약 미충족. 원시 API 독립 대조, 신규 로그 대조 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-27 17:41 KST
- 16:07 체크포인트와 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 657719.512 ETH, 관측 12:12:42.641 KST, blob 681aa3257c8aadce2deb7e40058d95519327ccff 동일. 약 329분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건에서 정확한 워크플로 이름 ETH OKX Live OI 및 main으로 필터링: 21건 모두 success. 최신 #45932814872, 이전 #45891290153, 약 404분 간격. 5분 연속 갱신 실패. OKX 이름만으로 필터링하면 별도 Funding #45944780754 및 Futures CVD Candidate #45942953681도 포함되므로 제외 (job 메타데이터로 확인). 이 실행들은 OI 게이트 통과 증거가 아니며 이번 회차 해당 단계의 복구 작업은 수행하지 않음.
- 원시 API 독립 대조 및 완성 보고서 실측 반영 미검증. 예약 지연 원인 미확정으로 코드 변경 없음. OI 전체 게이트 미통과, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-27 16:07 KST
- 최신 13:09 체크포인트와 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 657719.512 ETH, 관측 12:12:42.641 KST, blob 681aa3257c8aadce2deb7e40058d95519327ccff 동일. 약 235분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건 조회: OKX main 독립 예약 23건 모두 success, 최신 #45932814872 및 이전 #45891290153 동일, 약 404분 간격. 신규 갱신 없음, 5분 연속 실행 미충족. 독립 cron 및 보조 workflow_run 유지. 원시 API 독립 대조 및 완성 보고서 실측 반영 이번 회차 미검증. 이전 실행 로그 대조는 13:09 체크포인트 참조.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. 예약 지연 원인 미확정으로 코드 수정 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-27 13:09 KST
- 11:27 체크포인트 및 main 수집기·워크플로·JSON 재조회. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 657719.512 ETH, 관측 12:12:42.641 KST, 수집 12:12:42.725056 KST, blob 681aa3257c8aadce2deb7e40058d95519327ccff. 약 57분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건 조회: OKX 독립 예약 22건 모두 success. 신규 #45932814872 (12:12:37 KST), 이전 #45891290153 (05:28:30 KST), 약 404분 간격. 5분 연속 갱신 미충족. 신규 job 140289094432 수집·검증·저장 성공, 원문 로그의 관측·수집시각 및 OI 값과 main JSON 일치, 실제 push 9788a59 및 STORED 메시지 확인. 독립 cron 및 보조 workflow_run 유지. 원시 API 독립 대조 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. 예약 지연 근본 원인 미확정으로 코드 수정 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-27 11:27 KST
- 09:30 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 652501.901 ETH, 관측 05:28:35.510 KST, blob 9aea597e01da12c242f1d9c0eda9ce1c91ea2ba6 동일. 약 359분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건 직접 조회: OKX 독립 예약 21건 모두 success, 최신 #45891290153 및 이전 #45810598827 동일, 약 542분 간격. 신규 독립 예약 및 5분 연속 갱신 미충족. 독립 cron 및 보조 workflow_run 설정 유지. 이번 회차 원시 API 독립 대조, 신규 실행 로그 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. 예약 지연 원인 미확정으로 코드 수정 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-27 09:30 KST
- 최신 저장 체크포인트 02:28 확인 후 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 652501.901 ETH, 관측 05:28:35.510 KST, 수집 05:28:35.593680 KST, blob 9aea597e01da12c242f1d9c0eda9ce1c91ea2ba6. 약 242분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건 조회: OKX 독립 예약 21건 모두 success, 최신 #45891290153 (05:28:30 KST), 이전 #45810598827 (11-26 20:26:25 KST), 542분 간격. 5분 연속 갱신 실패. 독립 cron 2-59/5 및 보조 workflow_run 설정 유지. 이번 회차 원시 API 독립 대조, 최신 로그 대조 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. 예약 지연 원인 미확정으로 코드 수정 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-27 02:28 KST
- 최신 00:18 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 657628.323 ETH, 관측 11-26 20:26:30.618 KST, blob 72c74b94aa040cca893aa90a879b2a6dcf418dbb 동일. 약 362분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건 직접 조회: OKX 독립 예약 21건 모두 success이나 최신 #45810598827 및 이전 #45742688000 약 538분 간격, 신규 독립 예약 없음. 5분 연속 갱신 미충족. 이번 회차 원시 HTTP 독립 대조, 신규 로그 대조 및 완성 보고서 실측 반영 미검증. 기존 로그 대조 증거는 23:59 체크포인트에 한정.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 미완료. 예약 지연 원인 미확정으로 코드 변경 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-27 00:18 KST
- 직전 23:59 체크포인트를 먼저 확인하고 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 657628.323 ETH, 관측 11-26 20:26:30.618 KST, blob 72c74b94aa040cca893aa90a879b2a6dcf418dbb 동일. 약 232분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건 직접 조회: 최신 독립 예약 #45810598827 및 이전 #45742688000 모두 success, 약 538분 간격. 신규 독립 예약 및 5분 연속 갱신 미확인. 원시 OKX HTTP 직접 호출 DNS 오류(curl 6). 실행 원문 로그 대조는 직전 체크포인트 증거에 한정; 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. 예약 지연 원인 미확정으로 코드 수정 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 23:59 KST
- main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 657628.323 ETH, 관측 20:26:30.618 KST, blob 72c74b94aa040cca893aa90a879b2a6dcf418dbb. 약 213분 경과, 300초 신선도 실패. Binance/전체 시장 OI 아님.
- 전체 schedule 및 전체 실행 각 최근 100건 조회. 최신 OKX OI 독립 예약 #45810598827 (20:26:25 KST success), 이전 #45742688000 (11:28:48 KST success), 약 538분 간격. 최신 job 139877102320 수집·검증·저장 단계 성공 및 원문 로그의 관측·수집시각, OI ETH/USD, 거래소·종목과 실제 push 53a47d6의 JSON 및 main blob 일치 확인. 5분 연속 갱신 미충족. 기존 보조 Binance Spot CVD 트리거 최근 실행은 조회 범위에서 확인되지 않음. 원시 HTTP 독립 대조 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. 예약 지연 원인 미확정으로 코드 변경 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 17:21 KST
- 직전 16:49 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 653948.046 ETH, 관측 11:28:53.037 KST, blob 8ebb6959b2b2836077a2561b70935aa068e79942 동일. 약 353분 경과, 300초 신선도 초과. Binance/전체 시장 OI 아님.
- 전체 schedule 및 전체 실행 각 최근 100건 재조회: 최신 OKX 독립 예약 45742688000 (11:28:48 KST success), 이전 45687075861 (04:37:47 KST success) 동일. 정상 5분 연속 갱신 미충족. 전체 최근 실행에는 ESI3 Binance live collection 17:10/17:15/17:20 KST 실행이 보이나 이는 별도 모델이며 ESI2 OKX OI 보조 실행 증거가 아님. 기존 Binance Spot CVD 완료 트리거의 최근 실행은 조회 범위에서 확인되지 않음. 원시 OKX HTTP 직접 요청 DNS 오류(curl 6). 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. 예약 지연 원인 미확정으로 코드 변경 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 18:49 KST
- main 수집기·워크플로·JSON 재조회. 독립 cron `2-59/5 * * * *` 및 Binance Spot CVD 완료 보조 트리거 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 653948.046 ETH, 관측 11:28:53.037 KST, blob `8ebb6959b2b2836077a2561b70935aa068e79942`; 약 440분 경과, 신규 갱신 없음, 300초 신선도 실패.
- 전체 schedule 최근 100건 직접 조회: 최신 OKX 독립 성공 #45742688000 (11:28:48 KST), 이전 #45687075861 (04:37:47 KST). 약 411분 간격으로 5분 연속 실행 미충족. 이번 회차 원시 API 및 완성 보고서 실측 반영 미검증. 기존 로그 대조 증거는 이전 체크포인트에 한정.
- OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입. 예약 지연 원인 미확정으로 코드 변경 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-26 16:49 KST
- 최신 14:33 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 653948.046 ETH, 관측 11:28:53.037 KST, blob 8ebb6959b2b2836077a2561b70935aa068e79942 동일. 약 320분 경과, 300초 신선도 초과. Binance/전체 시장 OI 아님.
- 전체 schedule 최근 100건 및 전체 실행 최근 100건 조회 성공. 최신 OKX 독립 예약 [45742688000](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45742688000) 11:28:48 KST success, 이전 [45687075861](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45687075861) 04:37:47 KST success. 약 411분 간격으로 5분 연속 예약 미충족. 최신 job 139651289518 원문 로그의 관측·수집시각, OI ETH/USD, 거래소·종목 및 실제 push 74fedfb와 저장 커밋 74fedfb8aaa915f57d95b631a908bbac9f0e370e JSON 및 main blob 일치 확인. API 수집·신선도·저장 단계 success. 원시 HTTP 직접 호출은 DNS 오류(curl 6), 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. 예약 지연 근본 원인 미확정으로 코드 수정 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 14:33 KST
- 최신 11:14 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 653948.046 ETH, 관측 11:28:53.037 KST, 수집 11:28:53.133010 KST, blob 8ebb6959b2b2836077a2561b70935aa068e79942. 이전 08:14:59 대비 약 194분 간격, 현재 약 184분 경과로 300초 신선도 초과. Binance/전체 시장 OI 아님.
- 신규 저장 커밋 74fedfb8aaa915f57d95b631a908bbac9f0e370e의 JSON blob 8ebb6959b2b2836077a2561b70935aa068e79942 확인. OKX 원시 API 및 GitHub Actions 독립 schedule 목록 직접 요청 DNS 실패(curl 6). 최신 실행 유형·독립 예약 연속 성공·실행 로그 대조·완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 11:14 KST
- 최신 10:15 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 643839.508 ETH, 관측 08:14:59.143 KST, blob 6fbbf17615cf3ec8cad1007ed72ee44d18c90729, 약 179분 경과, 300초 신선도 초과. Binance/전체 시장 OI 아님.
- GitHub 커넥터 전체 schedule 최근 100건 조회 성공: OKX 독립 예약 [45687075861](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45687075861) 11-26 04:37:47 KST 및 [45588521613](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45588521613) 11-25 18:46:02 KST success. 최신 job 139462388599 수집·신선도·저장 단계 success. 약 9시간 52분 간격으로 5분 연속 예약 성공 아님. 전용 workflow 목록 URL은 커넥터에서 거부됨. OKX 원시 API 직접 요청 DNS 실패(curl 6). 최신 로그↔JSON 및 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. 원인 미확정으로 코드 수정 없음. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 10:15 KST
- 최신 10:06 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 643839.508 ETH, 관측 08:14:59.143 KST, blob 6fbbf17615cf3ec8cad1007ed72ee44d18c90729 동일. 약 120분 경과, 300초 신선도 초과. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 Actions 독립 schedule 목록 직접 요청 모두 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 10:06 KST
- 최신 08:21 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 643839.508 ETH, 관측 08:14:59.143 KST, blob 6fbbf17615cf3ec8cad1007ed72ee44d18c90729 동일. 약 111분 경과, 300초 신선도 초과. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 Actions 독립 schedule 목록 직접 요청 모두 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 08:21 KST
- 최신 07:46 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 643839.508 ETH, 관측 08:14:59.143 KST, 수집 08:14:59.229480 KST, blob 6fbbf17615cf3ec8cad1007ed72ee44d18c90729. 이전 04:37:56 대비 약 217분 간격, 현재 약 385초 경과로 300초 신선도 초과. Binance/전체 시장 OI 아님.
- 신규 저장 커밋 [610d7f1](https://github.com/changwookseo/eth-cvd-monitor/commit/610d7f13f5f971c0761e3a9668cc85b5afe8d326) JSON blob 6fbbf17615cf3ec8cad1007ed72ee44d18c90729 확인. OKX 원시 API 및 Actions 독립 schedule 목록 직접 요청 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 07:46 KST
- 최신 06:46 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 644235.556 ETH, 관측 04:37:56.182 KST, blob c55feae5b743a638cbc974e242b512b682a11054 동일. 약 189분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님. OI 저장 커밋 검색 최신 3880d09 동일.
- OKX 원시 API 및 Actions 독립 schedule 목록 직접 요청 DNS 실패(curl 6). 커넥터 커밋 연계 실행 조회는 PR 실행만 지원. 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 06:46 KST
- 최신 06:12 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 644235.556 ETH, 관측 04:37:56.182 KST, blob c55feae5b743a638cbc974e242b512b682a11054 동일. 약 128분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님. OI 저장 커밋 검색 최신 3880d09 동일.
- OKX 원시 API 및 Actions 독립 schedule 목록 직접 요청 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 실행 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 06:12 KST
- 최신 04:30 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. 신규 OKX ETH-USDT-SWAP 단일 거래소 OI 644235.556 ETH, 관측 11-26 04:37:56.182 KST, 수집 04:37:56.242852 KST, blob c55feae5b743a638cbc974e242b512b682a11054. 약 94분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- bot 저장 커밋 [3880d09](https://github.com/changwookseo/eth-cvd-monitor/commit/3880d09d13459e02936aa339b2e2b4a30e1a8bd6) diff와 main JSON 일치. 이전 [373bf0d](https://github.com/changwookseo/eth-cvd-monitor/commit/373bf0d6e9b5d2fdd2ad84cfa5a0a3d597de9120) 관측 18:46:11 KST 대비 약 9시간 52분 간격으로 정상 5분 연속 갱신 아님.
- OKX 원시 API 및 Actions 독립 schedule 목록 직접 요청 DNS 실패(curl 6). 실행 유형, 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 04:30 KST
- 최신 03:41 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 680480.129 ETH, 관측 11-25 18:46:11.201 KST, blob 71a91d1e0835cd3a13636907b864fada1170d0f2 동일. 약 584분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 Actions 전용 schedule 목록 직접 요청 모두 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 03:41 KST
- 02:19 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 680480.129 ETH, 관측 11-25 18:46:11.201 KST, blob 71a91d1e0835cd3a13636907b864fada1170d0f2 동일. 약 535분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 Actions 전용 schedule 목록 직접 재요청 모두 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 02:19 KST
- 02:01 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 680480.129 ETH, 관측 11-25 18:46:11.201 KST, blob 71a91d1e0835cd3a13636907b864fada1170d0f2 동일. 약 453분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 Actions 독립 schedule 목록 직접 재요청 모두 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 02:01 KST
- 최신 00:38 체크포인트 및 main 수집기·워크플로·JSON 직접 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 680480.129 ETH, 관측 11-25 18:46:11.201 KST, 수집 18:46:11.283333 KST, blob 71a91d1e0835cd3a13636907b864fada1170d0f2 동일. 약 435분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 요청 모두 DNS 실패(curl 6). 커넥터 커밋 연계 실행 조회는 PR 실행만 지원. 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-26 00:38 KST
- 최신 11-25 23:33 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 680480.129 ETH, 관측 11-25 18:46:11.201 KST, 수집 18:46:11.283333 KST, blob 71a91d1e0835cd3a13636907b864fada1170d0f2 동일. 약 352분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 GitHub Actions 전용 schedule 목록 직접 요청 모두 DNS 실패(curl 6). 커넥터의 커밋 연계 실행 조회는 PR 실행만 지원. 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-25 23:33 KST
- 최신 23:02 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 680480.129 ETH, 관측 18:46:11.201 KST, 수집 18:46:11.283333 KST, blob 71a91d1e0835cd3a13636907b864fada1170d0f2 동일. 약 287분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 Actions 독립 schedule 목록 직접 요청 모두 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-25 23:02 KST
- 최신 21:42 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 680480.129 ETH, 관측 18:46:11.201 KST, 수집 18:46:11.283333 KST, blob 71a91d1e0835cd3a13636907b864fada1170d0f2 동일. 약 256분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 Actions 전용 schedule 목록 직접 요청 모두 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-25 21:42 KST
- 20:36 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 680480.129 ETH, 관측 18:46:11.201 KST, 수집 18:46:11.283333 KST, blob 71a91d1e0835cd3a13636907b864fada1170d0f2 동일. 약 176분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 Actions 독립 schedule 목록 직접 호출 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 실행 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-25 20:36 KST
- 19:20 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 680480.129 ETH, 관측 18:46:11.201 KST, 수집 18:46:11.283333 KST, blob 71a91d1e0835cd3a13636907b864fada1170d0f2 동일. 약 111분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- OKX 원시 API 및 Actions 독립 schedule 목록 직접 요청 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-25 19:20 KST
- 18:42 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. 신규 JSON blob 71a91d1e0835cd3a13636907b864fada1170d0f2: OKX ETH-USDT-SWAP 단일 거래소 OI 680480.129 ETH, 관측 18:46:11.201 KST, 수집 18:46:11.283333 KST. 이전 10:01 관측 이후 신규 저장 확인. 약 34분 경과로 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 전용 실행 목록 및 OKX 원시 API 직접 요청 DNS 실패(curl 6). 신규 저장의 실행 유형, 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-25 18:42 KST
- 최신 17:32 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 676449.738 ETH, 관측 10:01:20.318 KST, 수집 10:01:20.425737 KST, blob 5a9d1c0dcaf4c68ba8b07f6843b957232803f716 동일. 약 521분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 독립 schedule 목록 및 OKX 원시 API 직접 요청 모두 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-25 17:32 KST
- 최신 16:43 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 676449.738 ETH, 관측 10:01:20.318 KST, 수집 10:01:20.425737 KST, blob 5a9d1c0dcaf4c68ba8b07f6843b957232803f716 동일. 약 451분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 독립 schedule 목록 및 OKX 원시 API 직접 요청 DNS 실패(curl 6). 커넥터 커밋 연계 실행 조회는 PR 실행만 지원. 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-25 16:43 KST
- 15:33 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 676449.738 ETH, 관측 10:01:20.318 KST, 수집 10:01:20.425737 KST, blob 5a9d1c0dcaf4c68ba8b07f6843b957232803f716 동일. 약 402분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 독립 schedule 목록 및 OKX 원시 API 직접 요청 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-25 15:33 KST
- 14:51 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 676449.738 ETH, 관측 10:01:20.318 KST, 수집 10:01:20.425737 KST, blob 5a9d1c0dcaf4c68ba8b07f6843b957232803f716 동일. 약 332분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 독립 schedule 목록 및 OKX 원시 API 직접 요청 모두 DNS 실패(curl 6). 커넥터 커밋 연계 실행 조회는 PR 실행만 지원. 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-25 14:51 KST
- 13:15 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 676449.738 ETH, 관측 10:01:20.318 KST, 수집 10:01:20.425737 KST, blob 5a9d1c0dcaf4c68ba8b07f6843b957232803f716 동일. 약 290분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 독립 schedule 목록 및 OKX 원시 API 직접 요청 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-25 13:15 KST
- 12:48 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 676449.738 ETH, 관측 10:01:20.318 KST, 수집 10:01:20.425737 KST, blob 5a9d1c0dcaf4c68ba8b07f6843b957232803f716 동일. 약 194분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 전용 실행 목록 및 OKX 원시 API 직접 요청 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-25 12:48 KST
- 최신 11:36 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 676449.738 ETH, 관측 10:01:20.318 KST, 수집 10:01:20.425737 KST, blob 5a9d1c0dcaf4c68ba8b07f6843b957232803f716 동일. 약 167분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 전용 실행 목록 및 OKX 원시 API 직접 요청 DNS 실패(curl 6). 독립 예약 연속 성공, 최신 로그 대조, 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-25 11:36 KST
- 최신 저장 체크포인트 08:14 확인 후 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 676449.738 ETH, 관측 10:01:20.318 KST, 수집 10:01:20.425737 KST, blob 5a9d1c0dcaf4c68ba8b07f6843b957232803f716. 10:18 점검 이후 신규 갱신 없음. 약 95분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 전용 실행 목록 및 OKX 원시 API 직접 호출 DNS 실패(curl 6). 독립 예약 인접 2회 성공, 최신 로그 대조 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 및 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-25 08:14 KST
- 07:58 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 688548.208 ETH, 관측 01:27:32.997 KST, blob 7800c3c40e185bcbacfeae9db34839bd4df2b9ca 동일. 약 407분 경과, 300초 신선도 초과. Binance/전체 시장 OI 아님.
- 독립 schedule 및 보조 workflow_run 설정 유지. Actions 전용 실행 목록과 OKX 원시 API 직접 요청 DNS 실패(curl 6). 독립 연속 성공, 최신 로그 및 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 및 기존 현물 CVD·기술지표·보고서 정본·가중치·백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-25 07:58 KST
- 최신 저장 체크포인트 03:46 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 688548.208 ETH, 관측 01:27:32.997 KST, blob 7800c3c40e185bcbacfeae9db34839bd4df2b9ca 동일. 약 391분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- 독립 schedule 및 보조 workflow_run 설정 유지. Actions schedule 목록 및 OKX 원시 API 직접 요청 DNS 실패(curl 6). 독립 연속 실행, 최신 로그 대조, 완성 보고서 실측 반영 미검증. 원인 미확정으로 코드 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 및 기존 현물 CVD·기술지표·보고서 정본·가중치·백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-25 03:46 KST
- 최신 02:44 체크포인트와 main 수집기·워크플로·JSON 재조회. 독립 schedule 및 보조 workflow_run 설정 유지. OKX ETH-USDT-SWAP 단일 거래소 OI 688548.208 ETH, 관측 2026-11-24T16:27:32.997000+00:00, blob 7800c3c40e185bcbacfeae9db34839bd4df2b9ca. 직전 blob과 동일, 신규 갱신 없음. 관측 후 8328초 경과, 300초 신선도 기준 초과로 실시간 사용 금지. Binance/전체 시장 OI 아님.
- GitHub Actions 워크플로 실행 목록 및 OKX 원시 API 직접 호출 모두 DNS 해석 실패(curl 6). 독립 schedule 인접 2회 성공, 최신 실행 로그 대조, 완성 보고서 실측 반영 미검증. 갱신 지연 원인 미확정으로 코드 임의 수정 없음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-25 02:44 KST
- 02:09 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 및 보조 workflow_run 유지. OKX 단일 거래소 OI 688548.208 ETH, 관측 01:27:32.997 KST, blob 7800c3c40e185bcbacfeae9db34839bd4df2b9ca 이전과 동일. 약 77분 경과, 300초 신선도 초과, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 실행 목록 및 OKX 원시 API 직접 호출 DNS 실패. 독립 schedule 연속 성공, 최신 로그 대조, 완성 보고서 실측 반영 미검증. 원인 미확정. OI 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 및 기존 데이터·보고서 정본·가중치·백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-25 02:09 KST
- 최신 01:08 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지.
- 신규 저장 확인: OKX ETH-USDT-SWAP 단일 거래소 OI 688548.208 ETH, 관측 2026-11-25 01:27:32.997 KST, 수집 01:27:33.075261 KST, 내부 VERIFIED, blob 7800c3c40e185bcbacfeae9db34839bd4df2b9ca. 저장 커밋 a8443eb2802115ed1e5a6fe99e8015f8b4ca468c의 JSON과 main blob 일치. 이전 관측 23:36:13.457 대비 111분 19.540초 간격으로 연속 5분 갱신 미입증. 점검 시 약 42분 경과, 300초 신선도 초과로 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 목록 및 OKX 원시 API 직접 요청 DNS 실패. 커밋 연계 workflow 조회는 PR 실행만 지원하며 빈 결과로 독립 schedule 성공 여부 판단 불가. 최신 로그 및 완성 보고서 실측 반영 미검증. 신규 저장은 확인되나 갱신 지연 원인 미확정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-25 01:08 KST
- main 수집기·워크플로·JSON 재조회. 독립 schedule 및 보조 workflow_run 설정 유지. OKX 단일 거래소 OI 674416.636 ETH, 관측 2026-11-24 23:36:13.457 KST, blob d001938af6793e73b1742a6e94935bd27dbe7195 및 최신 저장 커밋 608918e6856b580a1d068dd32c2a8a6a25fbe5fe 이전과 동일. 약 92분 경과, 신규 갱신 미확인, 실시간 사용 금지. Binance/전체 시장 OI 아님.
- Actions 목록 및 OKX 원시 API 직접 호출 DNS 실패. 독립 schedule 연속 성공, 최신 로그 대조, 완성 보고서 실측 반영 미검증. 수집 중단 원인 미확정. OI 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 및 기존 데이터·보고서 정본·가중치·백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-24 23:51 KST
- 23:05 체크포인트 및 main 수집기·워크플로·JSON 확인. 독립 schedule 및 보조 workflow_run 설정 유지.
- OKX ETH-USDT-SWAP 단일 거래소 OI 674416.636 ETH, 관측 14:36:13.457 UTC, 수집 14:36:13.536805 UTC, 내부 VERIFIED, blob d001938af6793e73b1742a6e94935bd27dbe7195. 저장 커밋 608918e6856b580a1d068dd32c2a8a6a25fbe5fe와 main blob 일치. 직전 커밋 20823d841e051d21c37e4e2257902ae9f30aa2f4 OI 676784.882 ETH, 관측 14:31:07.891 UTC, 간격 305.566초. 단, 점검 시각 기준 최신 저장 관측은 약 15분 전으로 300초 신선도 기준 초과; 현재 실시간 값으로 사용 금지. Binance/전체 시장 OI 아님.
- Actions 목록 및 OKX 원시 API 직접 조회 DNS 실패. 독립 schedule 인접 2회 성공, 최신 로그 대조, 완성 보고서 실측 반영 미검증. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입. Secret 및 기존 데이터·보고서 정본·가중치·백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 23:05 KST
- 최신 21:42 체크포인트 및 main 수집기·워크플로·JSON 확인. 독립 schedule 2-59/5 및 보조 workflow_run 유지.
- OKX ETH-USDT-SWAP 단일 거래소 OI 680704.961 ETH, 관측 2026-11-24T14:01:19.684000+00:00, 수집 2026-11-24T14:01:19.784406+00:00, 내부 VERIFIED, blob 58763c8ac3f4df020719c3af36dc1bb1214b2689. 저장 커밋 02628b7dfcb36139e4c3e68bfcb299d24ddaac24, main 조회 blob 58763c8ac3f4df020719c3af36dc1bb1214b2689, 일치 true. 직전 저장 커밋 b0531d33e0dff0c42a64830bdcd18b4c8f906263 OI 680468.944 ETH, 관측 2026-11-24T13:55:59.055000+00:00, 간격 320.629초. Binance/전체 시장 OI 아님.
- Actions 독립 schedule 목록 및 OKX 원시 HTTP 직접 요청 DNS 해석 실패. 독립 schedule 인접 2회 성공, 최신 실행 로그 전체 대조, 완성 보고서 실측 반영 미검증. 연속 저장을 독립 예약 성공으로 간주하지 않음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 21:42 KST
- 최신 20:14 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지.
- OKX ETH-USDT-SWAP 단일 거래소 OI 685819.637 ETH, 관측 12:40:55.200 UTC, 수집 12:40:55.283783 UTC, 내부 VERIFIED, blob 1ec42c41599afe119975b7ad1421d5dbf0aa9ffd. 저장 커밋 d2b8e09e1ca93873c2ec6efa1f5a6e5d81f243be의 JSON과 main blob 일치. 직전 저장 커밋 862b3a9c052c5aca6a4fa3279b71a434a166c7ed의 OI 684565.120 ETH, 관측 12:35:51.958 UTC. 간격 303.242초. Binance/전체 시장 OI 아님.
- Actions 독립 schedule 목록 및 OKX 원시 HTTP 직접 요청 DNS 해석 실패. 독립 schedule 인접 2회 성공, 최신 실행 로그 전체 대조, 완성 보고서 실측 반영 미검증. 연속 저장을 독립 예약 성공으로 간주하지 않음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 20:14 KST
- 최신 19:44 체크포인트 및 main 수집기·워크플로·JSON 확인. 독립 schedule 2-59/5 및 보조 workflow_run 유지.
- OKX ETH-USDT-SWAP 단일 거래소 OI 685443.517 ETH, 관측 11:10:59.842 UTC, 수집 11:10:59.947257 UTC, 내부 VERIFIED, blob cb15d214c545259b1b06bc7d060a806e0dd79edc. 저장 커밋 2c18495624891da51a0e19d7d2494c73737fb8a4의 JSON과 main blob 일치. 직전 저장 커밋 a5439aba520b0a8396ea3e67e45d318d588fdd7b의 OI 684222.664 ETH, 관측 11:05:52.852 UTC. 간격 306.990초. Binance/전체 시장 OI 아님.
- Actions 독립 schedule 목록 및 OKX 원시 HTTP 직접 요청 모두 일시적 DNS 해석 실패. 독립 schedule 인접 2회 성공, 최신 실행 로그 전체 대조, 완성 보고서 실측 반영 미검증. 연속 저장을 독립 예약 성공으로 간주하지 않음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 19:44 KST
- 19:05 체크포인트 및 main 수집기·워크플로·JSON 확인. 독립 schedule 2-59/5 및 보조 workflow_run 유지.
- OKX ETH-USDT-SWAP 단일 거래소 OI 681857.383 ETH, 관측 10:40:55.455 UTC, 수집 10:40:55.533116 UTC, 내부 VERIFIED, blob bc93666fca6ac78e27260ac3cd9b8093b09c099e. 저장 커밋 e7a0e35df6d9a97cc57c843444c8a6d024b0308f과 main blob 일치. 직전 저장 커밋 d0042863a06f666c6b9f484c838fb0c0d14549fd OI 681877.328 ETH, 관측 10:35:48.044 UTC. 간격 307.411초. Binance/전체 시장 OI 아님.
- Actions 독립 schedule 목록 및 OKX 원시 HTTP 직접 요청 DNS 실패. 독립 schedule 인접 2회 성공, 최신 로그 전체 대조 및 완성 보고서 실측 반영 미검증. 기존 펀딩·선물 CVD 후보 저장 커밋은 존재하나 단계 승인하지 않음.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 및 기존 현물 CVD·기술지표·보고서 정본·가중치·백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 19:05 KST
- 18:12 체크포인트 및 main 수집기·워크플로·JSON 확인. 독립 schedule 및 보조 workflow_run 유지.
- OKX ETH-USDT-SWAP 단일 거래소 OI 679524.695 ETH, 관측 10:01:14.765 UTC, 수집 10:01:14.819782 UTC, 내부 VERIFIED, blob 1c5f0b830f76d24dd456dba5e542cef354366e73. 저장 커밋 0ce0d45369969b7991ca92fa2ee4f6d975bd0dc3과 main blob 일치. 직전 커밋 9ac4506e6256fe02672e29994c1b3174fcc8cd15 OI 678541.468 ETH, 관측 09:55:52.037 UTC. 간격 322.728초, 연속 저장 확인. Binance/전체 시장 OI 아님.
- Actions 목록 및 OKX 원시 HTTP 직접 요청 DNS 실패. 독립 schedule 인접 2회 성공, 최신 로그 전체 대조, 완성 보고서 실측 반영 미검증.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 및 기존 현물 CVD·기술지표·보고서 정본·가중치·백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 18:12 KST
- 17:02 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지.
- OKX ETH-USDT-SWAP 단일 거래소 OI 678099.222 ETH, 관측 09:10:58.221 UTC, 수집 09:10:58.302782 UTC, 내부 VERIFIED, blob 3cafdfb2023fd6b60a626f19a6d66ce1be0cb00d. 저장 커밋 5b31f5ad54d4e3381df11822861374322593bb14의 JSON과 main blob 일치. 직전 저장 커밋 169463dcb2a7919bae5154c67fc571628e204690의 OI 675910.666 ETH, 관측 09:06:04.485 UTC. 관측 간격 293.736초, 연속 저장 확인. Binance/전체 시장 OI 아님.
- Actions 목록 및 별도 OKX 원시 HTTP 직접 요청 DNS 실패. 독립 schedule 인접 2회 성공, 최신 실행 로그 전체 대조 및 완성 보고서 실측 반영 미검증. 15:20 로그 전체 일치 검증은 해당 실행에 한정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 17:02 KST
- 15:20 체크포인트 및 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지.
- OKX ETH-USDT-SWAP 단일 거래소 OI 680700.399 ETH, 관측 08:01:19.880 UTC, 수집 08:01:19.940597 UTC, 내부 VERIFIED, blob e07adfe12f4dd5d23d0e88f30c3951e8a6ca3639. 저장 커밋 8de5cb0036c020f80ed3e68c790f4b1a7b4ec8d9와 main blob 일치. 직전 커밋 9db5dbaabd4d533f0f52558a49afa96091920c9b의 OI 680121.388 ETH, 관측 07:55:51.089 UTC. 간격 328.791초, 연속 저장 확인. Binance/전체 시장 OI 아님.
- Actions 목록 및 별도 OKX 원시 HTTP 요청 DNS 실패. 독립 schedule 인접 2회 성공, 최신 실행 로그 전체 대조 및 완성 보고서 실측 반영 미검증. 15:20 로그 전체 일치 검증은 해당 과거 실행에 한정.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 15:20 KST
- 14:45 최신 체크포인트 확인 후 main 수집기·워크플로·JSON 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지.
- OKX ETH-USDT-SWAP 단일 거래소 OI 680662.375 ETH, 관측 06:15:54.913 UTC, 수집 06:15:54.995309 UTC, 내부 VERIFIED, blob edb8221b900a245b1212dfca941bb2643bfd1477. 저장 커밋 42805f236a97285955b90ae4107de608639e5139와 main blob 일치. 직전 커밋 454cfc4844b0220254209f6b8b3b90320f336948의 OI 679999.144 ETH, 관측 06:10:59.597 UTC. 관측 간격 295.316초. Binance/전체 시장 OI 아님.
- 보조 workflow_run #45339145858, #45338528551, #45337900252 모두 success. 최근 schedule 100건의 OKX 독립 성공 최신 두 건 #45334518423 (05:36:34 UTC), #45272661073 (전일 21:44:07 UTC); 인접 5분 독립 예약 성공 미입증.
- 신규 검증: job 138258300718 원문 로그의 타임스탬프/ANSI 제거 후 출력 JSON 전체와 저장 커밋 42805f236a97285955b90ae4107de608639e5139의 파일을 마지막 개행 포함 정확히 비교하여 일치 확인. STORED 및 push 로그 확인. 저장 blob SHA는 위와 동일.
- 별도 OKX 원시 HTTP 요청은 DNS 해석 실패. 완성 보고서 실측 반영 미검증. OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 14:45 KST
- 최신 13:07 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 673152.030 ETH, 관측 05:40:55.407 UTC, 수집 05:40:55.489669 UTC, 내부 VERIFIED, blob 48dce51ce207fa7a7470cdc25310c9de904e3591. 직전 저장 커밋 0568fcca59778addbeb268cf5ef0f1eb5a793772의 관측 05:36:49.075 UTC, OI 672948.378 ETH. 최신 저장 커밋 be53d6249a6d29239562b0d792aae5f323510214. Binance/전체 시장 OI 아님.
- Actions 목록 접근 복구: 독립 schedule #45334518423 (05:36:34 UTC) success, 보조 workflow_run #45334999278 (05:40:48 UTC) success. 이전 독립 schedule #45272661073 (전일 21:44:07 UTC) success로 인접 5분 독립 예약 2회 성공 미입증. 기존 펀딩 및 선물 CVD 후보 워크플로 실행도 목록에 존재하나 이번 점검에서 해당 단계 진입 또는 검증 승인하지 않음.
- 별도 원시 HTTP 응답, 실행 로그 전체와 저장 SHA 대조, 완성 보고서 실측 반영 미검증. OI 전체 게이트 미통과, 전체 미완료. Secret 및 기존 현물 CVD·기술지표·보고서 정본·가중치·백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 13:07 KST
- 11:17 체크포인트 확인 후 main 수집기·워크플로·JSON·보고서 호출 규칙 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지.
- main JSON OKX ETH-USDT-SWAP 단일 거래소 OI 674752.346 ETH, 관측 04:06:01.126 UTC, 수집 04:06:01.185981 UTC, 내부 VERIFIED, blob b6c02e699a5305ba5429634a96c55fd6775ef95b. Binance/전체 시장 OI 아님.
- 저장 커밋 539756561818f94ce237eb147e0264b2aeedbe4e의 JSON blob은 main과 동일. 직전 저장 커밋 be60289c59de5483d9551f63ff0382d2b2e59010의 관측 04:01:07.709 UTC, OI 674789.057 ETH, blob 7f15e6a6a89302e3f2e78c305f66d2e4b6f5312f. 관측 간격 293.417초, 연속 저장 확인.
- GitHub Actions 목록 및 OKX 원시 HTTP 직접 호출은 DNS 해석 실패. 커넥터에 일반 실행 목록 기능 없음. 이번 실행 이벤트 및 성공 상태, 독립 schedule 인접 2회 성공, 원시 응답 대조, 최신 로그 전체 SHA 대조 및 완성 보고서 실측 반영 미검증. 보고서 규칙의 OKX 범위·신선도 조건만 확인.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 11:17 KST
- 10:37 최신 체크포인트를 먼저 읽고 main 수집기·워크플로·JSON 및 보고서 호출 규칙 재조회. 독립 schedule 2-59/5 및 보조 workflow_run 유지.
- main JSON OKX ETH-USDT-SWAP 단일 거래소 OI 665030.008 ETH, 관측 02:15:57.097 UTC, 수집 02:15:57.158180 UTC, 내부 VERIFIED, blob 6f7989f424af660601de68e13d272ddd108f9ff7. Binance/전체 시장 OI 아님.
- 저장 커밋 c909f0c81bece93bbb65cc89254e97ed4f6de710의 JSON은 main과 동일 blob. 직전 저장 커밋 37cc374549ba7164460806fa40cfa281bff84ae8의 JSON은 관측 02:11:00.638 UTC, OI 664869.841 ETH, blob 0e3a3cc7d725c35d52d4d8e4d0b5b4136c436dae. 관측 간격 296.459초, 연속 저장 확인. 이번 실행의 이벤트 종류 및 성공 상태는 직접 조회하지 못했으므로 독립 예약 성공으로 인정하지 않음.
- 별도 환경에서 OKX 원시 API 및 GitHub Actions 목록 직접 호출 모두 DNS 해석 실패. 현재 커넥터의 실행 목록 기능은 확인되지 않음. 최신 실행 원문 전체와 저장 JSON 대조 및 완성 보고서 실측 반영 미검증. 보고서 호출 규칙의 OKX 범위·신선도 조건만 확인.
- OI 전체 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 10:37 KST
- 09:36 체크포인트 및 main 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 672306.660 ETH, 관측 01:35:49.693 UTC, 수집 01:35:49.774217 UTC, 내부 VERIFIED, blob 1d0777fc9c0099380b318cf139e836f1da984828. Binance/전체 시장 OI 아님.
- #45306188543, #45305593078, #45304965840 모두 workflow_run success. 최근 schedule 100건 내 최신 OKX 독립 성공 #45272661073 및 #45149771153은 약 12시간 간격. 인접 5분 독립 예약 2회 성공 미입증.
- 최신 job 138150487094 원문 로그에서 관측·수집시각, ETH·계약·USD 값 및 STORED, push d1b8a5e 확인. 해당 전체 커밋 d1b8a5e5dca7d0673c2aa98eb1e21e954c774e19의 JSON blob은 main 조회와 동일. 로그 JSON 전체 텍스트 비교 결과: 자동 추출 전체 일치 미입증. 별도 원시 HTTP 직접 대조 및 완성 보고서 실측 반영 미검증.
- OI 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 우회·노출·변경 없음. 기존 데이터·보고서 정본·가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 09:36 KST
- 08:42 체크포인트 확인 후 수집기·워크플로·JSON 재조회. OKX ETH-USDT-SWAP 단일 거래소 OI 667373.114 ETH, 관측 00:35:47.759 UTC, 수집 00:35:47.818991 UTC, 내부 VERIFIED, blob e88929edd534741ab7f1800dc5a52b648e335250. Binance/전체 시장 OI 아님.
- #45298419047, #45297778819, #45297055068 모두 workflow_run success. 최근 schedule 100건 내 최신 OKX 독립 성공 #45272661073 및 #45149771153은 12시간 간격. 인접 5분 독립 예약 2회 성공 미입증.
- 원시 HTTP 직접 대조, 최신 로그와 저장 SHA 대조, 완성 보고서 실측 반영 미검증. OI 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료. Secret 및 기존 데이터·보고서 정본·가중치 변경 없음.

## 자동 복구 점검 — 2026-11-24 08:42 KST
- 직전 08:11 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 수집기 `eth_oi_okx_live.py`, 워크플로 `.github/workflows/eth-oi-okx.yml`, 저장 JSON을 재조회. OKX 공개 API ETH-USDT-SWAP 단일 종목의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `e691671aaea408d872da6e706b72f93e7906723b`: **OKX ETH-USDT-SWAP 단일 거래소 OI 661746.482 ETH**, 거래소 관측 `2026-11-23T23:40:51.177Z` (08:40:51.177 KST), 수집 `23:40:51.230327Z`, 내부 `status=VERIFIED`. 이전 08:10:57 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- 최근 OKX Actions [#45290877479](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45290877479) (23:40:44 UTC), [#45290175157](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45290175157) (23:35:45 UTC), [#45289454560](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45289454560) (23:30:52 UTC)는 모두 `workflow_run` 완료 success. 약 5분 간격 보조 연속 실행은 확인했지만 독립 `schedule` 인접 2회 성공을 입증하지 못함.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-24 08:11 KST
- 최신 06:24 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API 단일 ETH-USDT-SWAP의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검증. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `b438551b24643dcbae0612f6cb75ef5063818c77`: **OKX ETH-USDT-SWAP 단일 거래소 OI 657573.735 ETH**, 거래소 관측 `2026-11-23T23:10:57.377Z` (08:10:57.377 KST), 수집 `23:10:57.456739Z`, 내부 `status=VERIFIED`. 직전 06:21 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- 최근 보조 `workflow_run` [#45286513606](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45286513606) (23:10:48 UTC), [#45285745618](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45285745618) (23:05:47 UTC), [#45285047566](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45285047566) (23:01:09 UTC) 모두 완료 success. 최근 `event=schedule` 100건 중 OKX 독립 예약 성공 [#45272661073](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45272661073) (21:44:07 UTC) 추가 확인. 그 이전 #45149771153 (09:44:35 UTC). **인접 5분 간격 독립 schedule 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-24 06:24 KST
- 직전 05:41 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 수집기·워크플로·JSON을 직접 조회. 수집기는 OKX 공개 API ETH-USDT-SWAP 단일 종목 oiCcy(ETH), code=0, 관측시각 및 300초 신선도 검사를 수행하며 워크플로는 독립 schedule 및 보조 workflow_run을 정의함.
- main JSON blob SHA `9ed0bc5ac8d2736eb48633711129556d4ed4a550`: **OKX ETH-USDT-SWAP 단일 거래소 OI 652741.911 ETH**, 거래소 관측 `2026-11-23T21:21:01.288000+00:00` (06:21:01.288 KST), 수집 `2026-11-23T21:21:01.367472+00:00`, 내부 status=VERIFIED. 05:41 체크포인트 이후 관측시각 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 최근 Actions OKX OI 실행 [#45268722534](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45268722534) (2026-11-23T21:20:54Z, event=workflow_run, success), [#45267851593](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45267851593) (2026-11-23T21:15:46Z, event=workflow_run, success), [#45266995065](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45266995065) (2026-11-23T21:10:51Z, event=workflow_run, success). 약 5분 간격 보조 실행의 연속 성공은 확인되나 독립 schedule 인접 2회 성공을 입증하지 못함.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron CRONJOB_API_KEY Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-24 05:41 KST
- 최신 04:19 KST 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기 OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), 응답 `code=0`, 거래소 관측시각 및 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `3b64b3704d8a9aad01d866c9b978f859c30867c9`: **OKX ETH-USDT-SWAP 단일 거래소 OI 651677.475 ETH**, 거래소 관측 `2026-11-23T20:41:00.407Z` (05:41:00.407 KST), 수집 `20:41:00.510557Z`, 내부 `status=VERIFIED`. 이전 04:15 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- Actions [#45261874562](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45261874562) (20:40:52 UTC), [#45260990549](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45260990549) (20:35:44 UTC)는 약 5분 간격 `workflow_run` success. 독립 `schedule` 2회 연속 성공으로 인정하지 않음. 최근 전체 `event=schedule` 100건에서 OKX 독립 성공은 #45149771153 (09:44:35 UTC), #45095102862 (01:32:08 UTC) 등으로 인접 5분 연속 성공 미입증.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 원문 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED 및 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-24 04:19 KST
- 직전 03:27 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 행의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도를 검사함. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `630765c809ad3841e61b55191e183c79c10d5829`: **OKX ETH-USDT-SWAP 단일 거래소 OI 663036.621 ETH**, 거래소 관측 `2026-11-23T19:15:55.694Z` (04:15:55.694 KST), 수집 `19:15:55.764348Z`, 내부 `status=VERIFIED`. 이전 03:25 관측보다 갱신됨. Binance OI 또는 시장 전체 OI가 아님.
- Actions [#45247084439](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45247084439) (19:15:48 UTC) 및 [#45246191669](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45246191669) (19:10:46 UTC) 모두 `workflow_run` success. 약 5분 간격 보조 실행의 연속 성공은 확인했지만 독립 예약 2회 연속 성공 증거가 아님.
- 전체 `event=schedule` 최근 100건에서 가장 최근 OKX 독립 예약 성공은 [#45149771153](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45149771153) (11월 23일 09:44:35 UTC), 그 전 #45095102862 (01:32:08 UTC). **인접 5분 독립 예약 2회 성공 미입증**. 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영도 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-24 03:27 KST
- 최신 02:38 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_latest.json`과 `.github/workflows/eth-oi-okx.yml` 재조회. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `6c32c66f657a000d8cb33f70a506789669febad6`: **OKX ETH-USDT-SWAP 단일 거래소 OI 666556.237 ETH**, 거래소 관측 `2026-11-23T18:25:45.923Z` (03:25:45.923 KST), 수집 `18:25:46.003178Z`, 내부 `status=VERIFIED`. 이전 02:36 관측보다 갱신. Binance OI나 전체 시장 OI가 아님.
- [#45238252158](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45238252158) (18:25:36 UTC) 및 [#45237391322](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45237391322) (18:20:47 UTC) 모두 `workflow_run` success. 두 실행의 jobs API에서 API 수집, 신선도 검증, JSON 저장 단계 success 확인. 단, 저장 단계 성공만으로 각각 새 커밋이나 stdout↔저장 SHA 일치를 단정하지 않음.
- 최근 전체 `event=schedule` 100건 중 OKX 독립 예약 성공은 #45149771153 (09:44:35 UTC), #45095102862 (01:32:08 UTC) 등으로 인접 5분 간격 2회 연속 성공은 여전히 미입증. 별도 OKX 원시 HTTP 본문 대조, 최신 로그↔JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 실측 OI 반영도 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-24 02:38 KST
- 직전 01:22 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 300초 신선도 검증 코드 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON blob SHA `b9f2ac77c611634e607160b77bae14862f84c7ac`: **OKX ETH-USDT-SWAP 단일 거래소 OI 673773.458 ETH**, 거래소 관측 `2026-11-23T17:36:00.138000+00:00` (02:36:00.138 KST), 수집 `17:36:00.192049 UTC`, 내부 `status=VERIFIED`. 직전 01:21 관측보다 갱신. Binance OI나 시장 전체 OI 아님.
- [#45229363542](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45229363542) (17:35:42 UTC), [#45228493628](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45228493628) (17:30:55 UTC) 모두 `workflow_run` success. 두 실행의 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 단계 성공만으로 매번 새 커밋 또는 전체 로그↔JSON SHA 일치를 단정하지 않음. 독립 `schedule`의 인접 5분 간격 2회 성공은 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 이번 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 생성된 ETH ESI 2.0 완성 보고서의 최신 실측 OI 반영은 미검증. 저장 JSON 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-24 01:22 KST
- 최신 01:12 KST 체크포인트를 먼저 확인하고 OI 게이트만 점검. main 수집기 `eth_oi_okx_live.py`와 워크플로 `.github/workflows/eth-oi-okx.yml` 확인: OKX ETH-USDT-SWAP 공개 API, `oiCcy`(ETH), 300초 신선도 검증, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `894c40dceb0227e6062dcab588dd401fd719e914`: **OKX ETH-USDT-SWAP 단일 거래소 OI 674055.4000000011 ETH**, 거래소 관측 `2026-11-23T16:21:03.146000+00:00` (01:21:03.146 KST), 수집 `2026-11-23T16:21:03.206277+00:00`, 내부 `status=VERIFIED`. 직전 01:11 관측보다 갱신. Binance OI나 시장 전체 OI가 아님.
- [#45215478424](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45215478424) (16:20:56 UTC), [#45214524308](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45214524308) (16:15:55 UTC)는 `workflow_run` 완료 success. 독립 `schedule` 인접 2회 성공으로 인정하지 않음. 최근 전체 `event=schedule` 100건에서 확인한 OKX 독립 성공은 #45149771153, #45095102862 등으로 인접 5분 연속 성공 미입증.
- 별도 OKX 원시 HTTP 본문 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 이번 점검에서 검증하지 못함. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-24 01:12 KST
- 직전 2026-11-23 23:29 KST 체크포인트 확인 후 OI 게이트만 재점검. main의 수집기·워크플로·저장 JSON을 직접 재조회. 수집기는 OKX 공개 API ETH-USDT-SWAP의 oiCcy(ETH), 응답 code=0, 300초 신선도 검사 유지. 워크플로는 독립 schedule 및 보조 workflow_run 병존.
- main JSON blob SHA `2cacca8c73cc2a13b0fe0a7d592694eb54a466d8`: **OKX ETH-USDT-SWAP 단일 거래소 OI 673663.947 ETH**, 거래소 관측 `2026-11-23T16:11:00.514000+00:00` (2026-11-24 01:11:00.514 KST), 수집 `2026-11-23T16:11:00.601102+00:00`, 내부 status=VERIFIED. 직전 23:25 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- 보조 workflow_run [#45213572258](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45213572258) (16:10:54 UTC) 및 [#45212598036](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45212598036) (16:05:53 UTC) 모두 success. 최신 실행의 jobs 단계 확인. 이는 독립 schedule 2회 성공이 아님.
- 최근 event=schedule 목록에서 OKX 독립 예약 성공은 [#45149771153](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45149771153) (09:44:35 UTC), #45095102862 (01:32:08 UTC) 등으로 인접 5분 간격 2회 연속 성공 미입증.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron CRONJOB_API_KEY Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 23:29 KST
- 직전 22:42 KST 체크포인트를 먼저 확인하고 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), 응답 `code=0`, 300초 신선도 검사 코드 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `9919cf94e077a1b105502d10e348f3c65e2b2983`: **OKX ETH-USDT-SWAP 단일 거래소 OI 674036.069 ETH**, 거래소 관측 `2026-11-23T14:25:54.886Z` (23:25:54.886 KST), 수집 `14:25:54.941848Z`, 내부 `status=VERIFIED`. 직전 22:40 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#45194100037](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45194100037) (14:25:47 UTC), [#45193288939](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45193288939) (14:21:17 UTC) 모두 success. 각 jobs API에서 API 수집, 신선도 검증, JSON 커밋 단계 success 확인. 두 실행 모두 독립 예약 성공이 아님; 커밋 단계 success만으로 신규 커밋이나 전체 stdout↔저장 JSON SHA 대조를 단정하지 않음.
- GitHub 전체 `event=schedule` 최근 100건 중 OKX 독립 예약 성공은 [#45149771153](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45149771153) (09:44:35 UTC), [#45095102862](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45095102862) (01:32:08 UTC). **인접 5분 간격 독립 schedule 2회 연속 성공 미입증**. 다른 워크플로의 schedule 성공을 OKX 성공으로 인정하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 22:42 KST
- 직전 21:50 KST 체크포인트 확인 후 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), 응답 `code=0`, 거래소 관측시각과 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `3235f15aae99546bc643447f64392982251aa59b`: **OKX ETH-USDT-SWAP 단일 거래소 OI 700038.689 ETH**, 거래소 관측 `2026-11-23T13:40:47.714Z` (22:40:47.714 KST), 수집 `13:40:47.794441Z`, 내부 `status=VERIFIED`. 21:45 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#45186283579](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45186283579) (13:40:41 UTC), [#45185449817](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45185449817) (13:35:34 UTC) 모두 success. 최신 실행 jobs API에서 API 수집, 신선도 검증, JSON 커밋 단계 success. 최신 저장 커밋 [55997a6](https://github.com/changwookseo/eth-cvd-monitor/commit/55997a615fa203dc5122834f830e5075283d0f72) diff의 OI와 관측시각이 main JSON과 일치함을 확인. 단, 전체 stdout↔저장 JSON SHA 직접 대조는 아님.
- 전체 `event=schedule` 최근 100건 중 OKX 독립 예약 성공은 [#45149771153](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45149771153) (09:44:35 UTC), #45095102862 (01:32:08 UTC). **인접 5분 간격 독립 schedule 2회 연속 성공 미입증**. 다른 워크플로의 예약 성공을 OKX 성공으로 오인하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 21:50 KST
- 최신 20:13 KST 체크포인트를 먼저 확인하고 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 공개 OKX ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 응답 code=0 및 300초 신선도 검사 코드 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `cf9c8bbf7ca427e14be8348406eb3a911b0d4d1b`: **OKX ETH-USDT-SWAP 단일 거래소 OI 702175.527 ETH**, 거래소 관측 `2026-11-23T12:45:49.175Z` (21:45:49.175 KST), 수집 `12:45:49.230068Z`, 내부 `status=VERIFIED`. 20:10 관측 대비 갱신. Binance OI 또는 전체 시장 OI 아님.
- 최신 완료된 [#45177351199](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45177351199) (12:45:41 UTC), [#45176579006](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45176579006) (12:40:43 UTC) 모두 보조 `workflow_run` success. 12:50:49 UTC 시작 [#45178153009](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45178153009)은 조회 시 완료 판정 없음. 두 성공은 독립 예약 2회 성공 증거가 아님.
- 전체 `event=schedule` 최근 100건의 OKX 독립 예약 성공은 #45149771153 (09:44:35 UTC), #45095102862 (01:32:08 UTC)로 **인접 5분 간격 독립 예약 2회 연속 성공 미입증**. 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영도 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 20:13 KST
- 최신 19:46 KST 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. 수집기는 OKX 공개 API ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 응답 `code=0`, 거래소 관측시각과 300초 신선도를 검증. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `447f89135dd551664554bc29dc12a113d4e4936e`: **OKX ETH-USDT-SWAP 단일 거래소 OI 699761.991 ETH**, 거래소 관측 `2026-11-23T11:10:47.726Z` (20:10:47.726 KST), 수집 `11:10:47.808139Z`, 내부 `status=VERIFIED`. 19:45 관측 이후 갱신. Binance 또는 전체 시장 OI가 아님.
- 최근 [#45162774160](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45162774160) (11:10:41 UTC), [#45161977905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45161977905) (11:05:34 UTC) 모두 **보조 `workflow_run` success**. 최신 #45162774160 jobs API에서 API 수집, 신선도 검증, JSON 커밋 단계 success 확인. 성공 단계만으로 stdout↔저장 JSON 전체 SHA 일치까지 단정하지 않음.
- `event=schedule` 최근 100건에서 최신 OKX 독립 성공 [#45149771153](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45149771153) (09:44:35 UTC), 그 이전 #45095102862 (01:32:08 UTC): **인접 독립 schedule 5분 간격 2회 연속 성공 미입증**. 다른 워크플로의 schedule 성공을 OKX 성공으로 간주하지 않음.
- 별도 OKX 원시 HTTP 본문 직접 대조, 이번 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 19:46 KST
- 최신 18:21 KST 체크포인트를 먼저 읽고 main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API 단일 ETH-USDT-SWAP의 `oiCcy` ETH, 응답 code=0, 거래소 시각 및 300초 신선도 검사 코드 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON blob SHA `ffca759f3a04bf2c5aa0de6c5f1defde45675a2a`: **OKX ETH-USDT-SWAP 단일 거래소 OI 698045.895 ETH**, 관측 `2026-11-23T10:45:56.199Z` (19:45:56.199 KST), 수집 `10:45:56.252101Z`, 내부 `status=VERIFIED`. 직전 18:20 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- Actions [#45159024174](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45159024174) (10:45:42 UTC), [#45158302842](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45158302842) (10:40:49 UTC) 등은 약 5분 간격의 **보조 `workflow_run` success**. 최신 독립 `schedule` 성공 [#45149771153](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45149771153) (09:44:35 UTC)도 확인했으나 이전 독립 성공 #45095102862 (01:32:08 UTC)와 약 8시간 차이. 인접 독립 예약 2회 연속 성공 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 교차대조, 최신 job stdout↔저장 JSON 전체 SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. collector 내부 VERIFIED와 보조 실행 success는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 18:21 KST
- 직전 18:06 KST 체크포인트 확인 후 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. OKX 공개 API ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 응답 code=0, 거래소 관측시각 및 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `d7345c3c629d9081f5ce2b7b804fd752ac84b0b2`: **OKX ETH-USDT-SWAP 단일 거래소 OI 697837.364 ETH**, 거래소 관측 `2026-11-23T09:20:58.618Z` (18:20:58.618 KST), 수집 `09:20:58.706541Z`, 내부 `status=VERIFIED`. 직전 18:05 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 최근 [#45146171101](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45146171101) (09:20:46 UTC), [#45145417514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45145417514) (09:15:42 UTC), [#45144694466](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45144694466) (09:10:43 UTC) 모두 **보조 `workflow_run` success**. 최신 실행 jobs API에서 수집·신선도 검증·JSON 커밋 단계 success 확인. 단계 성공만으로 신규 커밋 및 원문 로그와 저장 SHA 일치까지 단정하지 않음. 독립 `schedule` 인접 5분 2회 성공 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 교차대조, 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 18:06 KST
- 직전 16:43 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 공개 OKX API의 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 300초 신선도 검사 로직과 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 구성 확인.
- main JSON blob SHA `106abc5dbe9c6000b84e79fc31a9637a543fc1b3`: **OKX ETH-USDT-SWAP 단일 거래소 OI 698206.019 ETH**, 거래소 관측 `2026-11-23T09:05:42.620Z` (18:05:42.620 KST), 수집 `09:05:42.716757Z`, 내부 `status=VERIFIED`. 이전 16:40 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 최신 OKX Actions [#45143934566](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45143934566) (09:05:36 UTC), [#45143291259](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45143291259) (09:00:59 UTC), #45142555352 (08:55:38 UTC) 모두 **보조 `workflow_run` success**. 보조 연속 성공은 독립 예약 연속 성공으로 인정하지 않음. 최근 전체 `event=schedule` 실행 목록에서 최신 OKX 독립 예약 성공은 #45095102862 (01:32:08 UTC), 이전 #45069249372 (전날 20:56:31 UTC); 인접 5분 간격 두 번의 독립 예약 성공 미입증.
- 이번 회차 별도 OKX 원시 HTTP 응답 본문 직접 교차대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 16:43 KST
- 직전 15:21 KST 체크포인트를 먼저 확인한 뒤 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 조회. OKX 공개 API `ETH-USDT-SWAP` 단일 상품 `oiCcy`(ETH), 응답 code=0, 300초 신선도 검사 로직 유지.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 697860.709 ETH**, 거래소 관측 `2026-11-23T07:40:49.076Z` (16:40:49.076 KST), 수집 `07:40:49.167375Z`, 내부 `status=VERIFIED`. 직전 15:20 관측 이후 갱신. Binance OI나 시장 전체 OI 아님.
- 최근 [#45132849068](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45132849068) (07:40:42 UTC), #45132236626 (07:35:37 UTC), #45131664140 (07:30:58 UTC) 모두 보조 `workflow_run` success. 최신 #45132849068 jobs API에서 API 수집, 신선도 검사, JSON 커밋 단계 success 확인. 보조 실행의 성공은 독립 예약 연속 성공을 뜻하지 않음.
- 전체 `event=schedule` 최근 100건 중 OKX 독립 예약 성공은 #45095102862 (01:32:08 UTC), #45069249372 (전날 20:56:31 UTC) 등으로 **독립 예약 인접 5분 2회 연속 성공 미입증**. 별도 OKX 원시 HTTP 본문 직접 교차검증, 최신 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증. JSON 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-23 15:21 KST
- 직전 15:03 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. OKX public API ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 응답 code=0, 관측시각 및 300초 신선도 검사 로직 유지.
- main JSON blob SHA `63b66e94ea8b22bea38b7b2f802c1594a7d456d8`: **OKX ETH-USDT-SWAP 단일 거래소 OI 683435.614 ETH**, 관측 `2026-11-23T06:20:47.968Z` (15:20:47.968 KST), 수집 `06:20:48.058679Z`, 내부 `status=VERIFIED`. 이전 15:01 관측 이후 갱신. Binance OI나 전체 시장 OI가 아님.
- 최근 [#45123464291](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45123464291) (06:20:41 UTC), [#45122915383](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45122915383) (06:15:42 UTC) 모두 **보조 `workflow_run` success**. 이는 독립 예약 실행의 연속 성공 증거가 아님. 최근 `event=schedule` 100건 중 OKX 독립 예약 성공은 #45095102862 (01:32:08 UTC), #45069249372 (전날 20:56:31 UTC) 등이며 **독립 `schedule` 인접 5분 간격 2회 연속 성공은 미입증**.
- 이번 점검에서 개별 job 원문 로그와 저장 JSON 전체 SHA 직접 대조, 별도 OKX 원시 HTTP 본문 교차검증, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 15:03 KST
- 직전 13:30 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기는 OKX 공개 API ETH-USDT-SWAP 단일 상품의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도 검사를 수행. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main JSON blob SHA `1c4184b15c277ff11c351ba056dc5fa4c95504c0`: **OKX ETH-USDT-SWAP 단일 거래소 OI 684982.135 ETH**, 관측 `2026-11-23T06:01:08.745Z` (15:01:08.745 KST), 수집 `06:01:08.799948Z`, 내부 `status=VERIFIED`. 이전 13:25 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- [#45121341305](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45121341305) (06:01:01 UTC) 및 [#45120798617](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45120798617) (05:55:38 UTC) 모두 **보조 `workflow_run` success**. 두 실행 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 성공 단계만으로 각 실행의 신규 저장 커밋 및 전체 stdout↔저장 SHA 일치를 단정하지 않음.
- 최근 `event=schedule` 100건 중 OKX 독립 예약 성공은 #45095102862 (01:32:08 UTC), #45069249372 (전날 20:56:31 UTC) 등이며 인접 5분 연속 2회 성공이 아님. **독립 예약 5분 간격 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 직접 교차대조, 최신 실행 원문 로그↔저장 JSON 전체 SHA 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 회차 미검증. JSON 내부 VERIFIED는 전체 OI 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 13:30 KST
- 직전 12:16 KST 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `30559a2a40d85779cb1531e5dc6dbd6cdc4e59f3`: **OKX ETH-USDT-SWAP 단일 거래소 OI 679702.135 ETH**, 관측 `2026-11-23T04:25:46.466Z` (13:25:46.466 KST), 수집 `04:25:46.519400Z`, 내부 `status=VERIFIED`. 이전 12:15 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- [#45111780486](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45111780486) (04:25:39 UTC)와 [#45111278030](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45111278030) (04:20:39 UTC) 모두 **보조 `workflow_run` success**. 양쪽 jobs API에서 수집·신선도 검사·커밋 단계 success 확인. 최신 job 원문 로그에서 `d5e8f29` 커밋과 main push, `STORED` 확인. 이는 독립 예약 2회 연속 성공을 입증하지 않음.
- 이번 점검에서 독립 `schedule` 인접 5분 간격 2회 성공, 별도 OKX 원시 HTTP 본문 교차대조, 전체 stdout↔저장 JSON SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 12:16 KST
- 최신 12:06 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `19610064063a81f20331e9418a318ce4944e62d7`: **OKX ETH-USDT-SWAP 단일 거래소 OI 683181.868 ETH**, 관측 `2026-11-23T03:15:57.767000+00:00` (12:15:57.767 KST), 수집 `2026-11-23T03:15:57.843719+00:00`, 내부 `status=VERIFIED`. 이전 12:05 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 최근 [#45104934569](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45104934569) (03:15:51 UTC) 및 [#45104418843](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45104418843) (03:10:46 UTC)는 모두 **보조 `workflow_run` success**. 최신 실행의 jobs API 단계 결과 확인. 독립 예약 5분 간격 2회 연속 성공의 증거로 인정하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 독립 `schedule` 인접 2회 성공, 완성 ETH ESI 2.0 보고서 최신 OI 실측 반영은 여전히 미검증. collector 내부 VERIFIED는 전체 게이트 통과를 의미하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번 변경은 상태 문서만 대상.

## 자동 복구 점검 — 2026-11-23 12:06 KST
- 직전 10:42 KST 체크포인트를 먼저 읽고 OI 게이트만 점검. main의 `eth_oi_okx_latest.json`, `.github/workflows/eth-oi-okx.yml` 확인. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 실측 JSON blob SHA `d67d72d92ad7b4679dcb92881c9a5e767963221f`: **OKX ETH-USDT-SWAP 단일 거래소 OI 686837.569 ETH**, 관측 `2026-11-23T03:05:46.222Z` (12:05:46.222 KST), 수집 `03:05:46.301129Z`, 내부 `status=VERIFIED`. 직전 10:40 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#45103898861](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45103898861) (03:05:38 UTC) success. jobs API에서 수집·신선도 검증·JSON 커밋 모두 success. 원문 job 로그에 JSON의 OI·관측·수집시각이 main JSON과 일치하며 커밋 `4509d9a`의 main push 및 STORED 메시지 확인. 전체 바이트 SHA 별도 대조는 미수행.
- 최근 전체 `event=schedule` 100건 중 OKX 독립 성공 #45095102862 (01:32:08 UTC), #45069249372 (전날 20:56:31 UTC) 등은 인접 5분 연속 성공이 아님. **독립 예약 5분 간격 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 본문 교차검증 및 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-23 10:42 KST
- 직전 10:07 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_latest.json`과 `.github/workflows/eth-oi-okx.yml`을 직접 조회. 워크플로에는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`이 병존.
- main JSON blob SHA `3e8340e43a516e925298aca58481f83bba0496fd`: **OKX ETH-USDT-SWAP 단일 거래소 OI 682513.666 ETH**, 거래소 관측 `2026-11-23T01:40:49.347Z` (10:40:49.347 KST), 수집 `01:40:49.423987Z`, 내부 `status=VERIFIED`. 직전 10:05 관측보다 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 보조 `workflow_run` [#45095903794](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45095903794) (01:40:43 UTC) 및 #45095421030 (01:35:34 UTC) success. 최신 실행 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 성공한 단계만으로 신규 커밋과 전체 SHA 직접 대조까지 입증하지 않음.
- 독립 `schedule` [#45095102862](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45095102862) (01:32:08 UTC) success 추가 확인. 이전 독립 성공 #45069249372 (전날 20:56:31 UTC)와 약 4시간 36분 간격. 최근 schedule 100건 조회에서 **독립 예약 인접 5분 2회 연속 성공 미입증**. 보조 실행과 혼동하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 교차검증, 최신 job stdout↔저장 JSON 전체 SHA 직접 대조, 완성 ETH ESI 2.0 보고서에 최신 OI 실측 반영은 이번 회차 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-23 10:07 KST
- 직전 08:44 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), 응답 code=0, 거래소 시각·300초 신선도 검사. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `3ceb16dbed1b8bb6cf489ea67594d3532910d3f8`: **OKX ETH-USDT-SWAP 단일 거래소 OI 682670.781 ETH**, 관측 `2026-11-23T01:05:56.660Z` (10:05:56.660 KST), 수집 `01:05:56.755118Z`, 내부 `status=VERIFIED`. 이전 08:40 관측보다 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 최근 [#45092564443](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45092564443) (01:05:43 UTC), [#45092107868](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45092107868) (01:00:55 UTC), [#45091597310](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45091597310) (00:55:33 UTC)는 모두 **보조 `workflow_run` success**. 독립 예약 연속 성공으로 간주하지 않음. 최근 `event=schedule` 조회의 OKX 독립 예약 성공은 #45069249372 (20:56:31 UTC), #45035199149 (14:52:45 UTC)로 인접 5분 2회 성공 미입증.
- 별도 OKX 원시 HTTP 응답 본문 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영은 미검증. JSON 내부 VERIFIED는 전체 게이트 통과가 아님. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 상태 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-23 08:44 KST
- 최신 07:18 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `0101859261acfe05f29f86c45475a4449d841103`: **OKX ETH-USDT-SWAP 단일 거래소 OI 675252.120 ETH**, 관측 `2026-11-22T23:40:48.195Z` (08:40:48.195 KST), 수집 `23:40:48.270997Z`, 내부 `status=VERIFIED`. 이전 07:15 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- 최근 [#45084529873](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45084529873) (23:40:42 UTC)와 [#45084088452](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45084088452) (23:35:40 UTC) 모두 보조 `workflow_run` success; jobs API에서 수집·신선도·JSON 저장 단계 성공 확인. 최신 job 원문 로그에 관측시각 `23:40:48.195Z`·OI `675252.120` 출력, `STORED` 및 커밋 `f3120a3` 원격 push 성공 확인. main JSON 필드와 직접 일치. 다만 원문 전체 SHA 계산 대조는 별도 미수행.
- 전체 `event=schedule` 최근 100건에서 OKX 독립 성공은 [#45069249372](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45069249372) (20:56:31 UTC), [#45035199149](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45035199149) (14:52:45 UTC)로 약 6시간 간격. **독립 schedule 인접 5분 2회 연속 성공 미입증**. 보조 실행 성공과 구분.
- 별도 OKX 원시 HTTP 응답 본문 대조, 전체 SHA 대조, 완성 ETH ESI 2.0 보고서에 실측 OI 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 상태 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-23 07:18 KST
- 직전 06:28 KST 체크포인트 확인 후 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), code=0, 거래소 시각·300초 신선도 검증 로직과 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존 유지.
- main 최신 JSON blob SHA `d656ba5d4e6294846e8a3361bfd6970b28b5fbfb`: **OKX ETH-USDT-SWAP 단일 거래소 OI 675080.770 ETH**, 관측 `2026-11-22T22:15:50.862Z` (07:15:50.862 KST), 수집 `22:15:50.939894Z`, 내부 `status=VERIFIED`. 직전 06:25 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 최근 보조 `workflow_run` [#45076717367](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45076717367) (22:15:43 UTC), [#45076228006](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45076228006) (22:10:38 UTC), [#45075736480](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45075736480) (22:05:37 UTC) 모두 success. 전체 `event=schedule` 최근 100건에서 OKX 독립 성공은 #45069249372 (20:56:31 UTC), #45035199149 (14:52:45 UTC)로 약 6시간 간격. **독립 schedule 인접 5분 2회 연속 성공 미입증**. 보조 성공을 독립 예약 성공으로 간주하지 않음.
- 이번 회차 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 원문 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님. 원인 입증 없는 코드·스케줄 변경 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 상태 문서만 갱신.

## 자동 복구 점검 — 2026-11-23 06:28 KST
- 최신 05:36 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 조회. OKX 단일 `ETH-USDT-SWAP`, `oiCcy` ETH, 응답 검증·300초 신선도 로직 및 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존 확인.
- main JSON blob SHA `94152ca92237d7e2648a2c45a08895aa8b9e00d6`: **OKX ETH-USDT-SWAP 단일 거래소 OI 673654.158 ETH**, 거래소 관측 `2026-11-22T21:25:42.657Z` (06:25:42.657 KST), 수집 `21:25:42.710445Z`, 내부 `status=VERIFIED`. 직전 05:35 관측보다 갱신. Binance OI나 시장 전체 OI 아님.
- 최신 보조 `workflow_run` #45072030712 (21:25:35 UTC), #45071565673 (21:20:37 UTC), #45071091429 (21:15:39 UTC) 모두 success. 독립 `schedule` #45069249372 (20:56:31 UTC) success 및 jobs API의 수집·신선도·JSON 저장 단계 success 확인. 그 이전 독립 OKX `schedule` #45035199149 (14:52:45 UTC)와 약 6시간 간격이므로 **독립 예약 5분 인접 2회 성공은 미입증**.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증. 내부 VERIFIED·보조 실행 성공으로 전체 OI 게이트를 통과시키지 않음. 원인 입증 없는 수집 코드·예약 설정 수정 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번 변경은 상태 문서만 대상.

## 자동 복구 점검 — 2026-11-23 05:36 KST
- 직전 04:33 KST 체크포인트를 먼저 확인한 후 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. 수집기는 OKX 공개 API 단일 `ETH-USDT-SWAP`, `oiCcy` ETH, 응답 `code=0`, 거래소 시각 및 300초 신선도를 검증. 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `663fc4cf721e19453180ef88a277257e34e421a2`: **OKX ETH-USDT-SWAP 단일 거래소 OI 675011.551 ETH**, 거래소 관측 `2026-11-22T20:35:48.100Z` (05:35:48.100 KST), 수집 `20:35:48.160410Z`, 내부 `status=VERIFIED`. 직전 04:30 관측 이후 갱신. Binance OI나 전체 시장 OI가 아님.
- 최신 [#45067314467](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45067314467) (20:35:41 UTC) 및 [#45066840463](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45066840463) (20:30:47 UTC)는 **보조 `workflow_run` success**. 양쪽 jobs API에서 API 수집·출력 신선도 검사·JSON 저장 단계 success 확인. 독립 `schedule`의 인접 2회 성공 증거로 인정하지 않음. 직전 체크포인트의 독립 예약 인접 성공 미입증 상태 유지.
- 별도 OKX 원시 HTTP 응답 본문 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 이번 회차 미검증. 내부 VERIFIED와 보조 실행 성공만으로 전체 OI 게이트 통과 불가. 원인 입증 없는 코드·예약 수정 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번 변경은 상태 문서만 대상.

## 자동 복구 점검 — 2026-11-23 04:33 KST
- 직전 03:28 KST 체크포인트를 먼저 확인. main의 OKX OI 수집기, 워크플로 및 최신 JSON 재조회. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존하며, OKX ETH-USDT-SWAP 단일 거래소 수집으로 유지.
- main `eth_oi_okx_latest.json` blob SHA `3c2f64283bd84c7451d415312e604964b8974988`: **OKX ETH-USDT-SWAP OI 673467.348 ETH**, 거래소 관측 `2026-11-22T19:30:58.292Z` (04:30:58.292 KST), 수집 `19:30:58.347010Z`, 내부 `status=VERIFIED`. 이전 03:25:39 KST보다 갱신. Binance OI나 전체 시장 OI 아님.
- 최신 OKX 실행 [#45061161956](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45061161956) (19:30:46 UTC), [#45060687600](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45060687600) (19:25:39 UTC), [#45060209478](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45060209478) (19:20:39 UTC)는 모두 `workflow_run` success. GitHub Actions 전체 `event=schedule` 목록의 최근 OKX 독립 예약 성공은 #45035199149 (14:52:45 UTC) 및 #44994135632 (06:31:50 UTC)로 약 8시간 21분 간격. **독립 예약 5분 인접 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증. 내부 VERIFIED와 보조 실행 성공만으로 전체 OI 게이트를 통과시키지 않음. 원인 입증 없는 코드·예약 설정 수정 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번 변경은 상태 문서만 대상.

## 자동 복구 점검 — 2026-11-23 03:28 KST
- 직전 02:39 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 코드의 OKX 공개 API `ETH-USDT-SWAP` 단일 관측, `oiCcy` ETH, 응답 code=0, 300초 신선도 검사와 워크플로의 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 구성 확인.
- main 최신 JSON blob SHA `c179544223070d849c13971cab512f4acb528faa`: **OKX ETH-USDT-SWAP 단일 거래소 OI 674018.612 ETH**, 거래소 관측 `2026-11-22T18:25:39.369Z` (03:25:39.369 KST), 수집 `18:25:39.447595Z`, 내부 status=VERIFIED. 직전 02:35 관측 이후 갱신. Binance OI나 시장 전체 OI 아님.
- 최근 OKX 보조 `workflow_run` [#45055003854](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45055003854) (18:25:33 UTC), [#45054534199](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45054534199) (18:20:45 UTC), [#45054051008](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45054051008) (18:15:38 UTC) 모두 success. 독립 `schedule` 최근 조회 성공 [#45035199149](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45035199149) (14:52:45 UTC), [#44994135632](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44994135632) (06:31:50 UTC)로 약 8시간 21분 간격. **독립 예약 5분 인접 2회 연속 성공 미입증**.
- 이번 회차 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job 원문 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가. 원인 입증 없는 수집 코드·예약 설정 변경 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번에는 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 02:39 KST
- 최신 01:28 KST 체크포인트를 먼저 읽고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 수집기는 OKX 공개 API의 단일 `ETH-USDT-SWAP` `oiCcy`(ETH), code=0, 거래소 관측시각 및 300초 신선도 검사. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 674211.614 ETH**, 거래소 관측 `2026-11-22T17:35:43.315Z` (02:35:43.315 KST), 수집 `17:35:43.370475Z`, 내부 status=VERIFIED. 이전 01:25 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 최근 OKX 보조 `workflow_run` [#45050319056](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45050319056) (17:35:36 UTC), [#45049848782](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45049848782) (17:30:45 UTC), [#45049379909](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45049379909) (17:25:36 UTC) success. 독립 `schedule` 최근 100건의 OKX 성공은 #45035199149 (14:52:45 UTC), #44994135632 (06:31:50 UTC)로 약 8시간 21분 간격. **독립 예약 5분 인접 2회 연속 성공 미입증**. 보조 실행을 독립 예약으로 간주하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 VERIFIED만으로 전체 OI 게이트 통과 불가. 원인 입증 없는 코드·스케줄 변경 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번에는 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 01:28 KST
- 직전 00:24 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_latest.json`은 **OKX ETH-USDT-SWAP 단일 거래소 OI 674019.682 ETH**, 거래소 관측 `2026-11-22T16:25:43.231Z` (01:25:43.231 KST), 수집 `16:25:43.307575Z`, 내부 `status=VERIFIED`. 직전 00:20 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- 워크플로 `.github/workflows/eth-oi-okx.yml`에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존. 최근 보조 성공 [#45043771685](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45043771685) (16:25:36 UTC), [#45043298930](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45043298930) (16:20:39 UTC), [#45042820299](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45042820299) (16:15:38 UTC) 확인. 독립 예약 실행으로 오인하지 않음.
- 전체 `event=schedule` 최근 100건에서 OKX 독립 예약 성공 [#45035199149](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45035199149) (14:52:45 UTC)을 추가 확인. 직전 OKX 독립 예약 [#44994135632](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44994135632) (06:31:50 UTC)와 약 8시간 21분 간격. **독립 예약 5분 인접 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 교차검증, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 VERIFIED와 보조 실행만으로 OI 전체 게이트 통과 불가. 원인 입증 없는 스케줄 수정은 보류.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번에는 상태 문서만 수정.

## 자동 복구 점검 — 2026-11-23 00:24 KST
- 최신 2026-11-22 23:25 KST 체크포인트를 먼저 확인하고 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 수집기는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도를 검증. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 666468.498 ETH**, 거래소 관측 `2026-11-22T15:20:57.888Z` (2026-11-23 00:20:57.888 KST), 수집 `15:20:57.937850Z`, 내부 `status=VERIFIED`. 이전 23:20 관측보다 갱신. Binance OI 또는 시장 전체 OI 아님.
- GitHub Actions 전체 최신 30건 중 OKX 보조 `workflow_run` [#45037784398](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45037784398) (15:20:44 UTC), [#45037315667](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45037315667) (15:15:42 UTC), [#45036839741](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45036839741) (15:10:39 UTC) 모두 success. 보조 실행의 5분대 성공과 저장 JSON 갱신은 확인했지만 **독립 schedule 인접 2회 연속 성공을 입증하지 않음**. 전용 workflow runs 조회는 GitHub 커넥터 URL 제한으로 실패; 전체 목록 최신 30건에는 OKX 독립 schedule 없음.
- 이번 회차 별도 OKX 원시 HTTP 본문 직접 교차검증, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED 및 보조 실행 성공만으로 전체 게이트 통과 불가. 별도의 펀딩비·선물 CVD 후보 워크플로 성공이 보여도 OI 게이트 전에는 복구 완료 판정이나 다음 단계 진입을 하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번 변경은 상태 문서만 대상.

## 자동 복구 점검 — 2026-11-22 23:25 KST
- 최신 22:47 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. `eth_oi_okx_live.py`는 OKX 공개 API의 `ETH-USDT-SWAP` 단일 행 `oiCcy`(ETH), 응답 code=0, 관측시각과 300초 신선도 검사 유지. `.github/workflows/eth-oi-okx.yml`에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main JSON blob SHA `2bfcc5cb54b1838c7538b0d063dea26cc44757ae`: **OKX ETH-USDT-SWAP 단일 거래소 OI 662064.901 ETH**, 거래소 관측 `2026-11-22T14:20:53.622Z` (23:20:53.622 KST), 수집 `14:20:53.729819Z`, 내부 status=VERIFIED. 직전 22:45 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- GitHub Actions 최근 OKX 보조 `workflow_run` [#45032316594](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45032316594) (14:20:47 UTC), [#45031853200](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45031853200) (14:15:41 UTC) success. 전체 `event=schedule` 조회에서 최근 OKX 독립 예약 성공 [#44994135632](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44994135632) (06:31:50 UTC), 이전 [#44964288629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44964288629) (전일 23:57:41 UTC). 독립 예약 인접 5분 2회 연속 성공 미입증. 보조 성공을 독립 예약 성공으로 간주하지 않음.
- 별도 OKX 공개 API 원시 HTTP 직접 호출은 실행 환경의 DNS 해석 실패로 대조 불가. 최신 job stdout↔저장 JSON 전체 SHA 대조 및 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가. 근거 없는 수집기/스케줄 수정 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번 변경은 상태 문서만 대상.

## 자동 복구 점검 — 2026-11-22 22:47 KST
- 직전 22:05 KST 체크포인트를 읽고 OI 선행 게이트만 재검증. main의 수집기와 워크플로는 OKX 공개 API 단일 ETH-USDT-SWAP, 300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 구성 유지.
- main JSON blob SHA `ae1576c7c8937a0bdc40f53b2cc5822fee97afa0`: **OKX ETH-USDT-SWAP 단일 거래소 OI 660190.823 ETH**, 거래소 관측 `2026-11-22T13:45:46.631000+00:00` (22:45:46.631 KST), 수집 `2026-11-22T13:45:46.681149+00:00`, 내부 status=VERIFIED. 22:05 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- GitHub Actions 최근 `event=schedule` 실행 목록 직접 조회: OKX 독립 예약 최근 [#44994135632](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44994135632) (2026-11-22 06:31:50 UTC, success), 이전 [#44964288629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44964288629) (2026-11-21 23:57:41 UTC, success). 인접 5분 독립 예약 2회 성공 미입증. 최신 main JSON의 관측시각 진전은 확인했지만 해당 갱신을 독립 schedule 성공으로 간주하지 않음.
- 미검증: 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영. 내부 VERIFIED는 전체 게이트 통과가 아님. 근거 없는 코드/스케줄 수정은 하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번 변경은 상태 문서만 대상.

## 자동 복구 점검 — 2026-11-22 22:05 KST
- 최신 20:17 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 300초 신선도 검사 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `e8548b6661113a56c6f76fa2e2fd71a7faca32d8`: **OKX ETH-USDT-SWAP 단일 거래소 OI 661249.008 ETH**, 거래소 관측 `2026-11-22T13:05:49.905Z` (22:05:49.905 KST), 수집 `13:05:49.989844Z`, 내부 status=VERIFIED. 직전 20:15 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- 최근 OKX Actions [#45025662661](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45025662661) (13:05:42 UTC), [#45025239910](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45025239910) (13:00:59 UTC)는 **보조 `workflow_run` success**. 최근 `event=schedule` 100건의 OKX 독립 예약 성공은 [#44994135632](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44994135632) (06:31:50 UTC)와 이전 #44964288629 (전일 23:57:41 UTC). 독립 예약 인접 5분 2회 연속 성공 미입증. 보조 실행을 독립 예약으로 간주하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 실측 OI 반영 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가. OI 워크플로는 이미 보조 실행으로 5분대 갱신 중이므로 근거 없이 설정을 변경하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번 변경은 상태 문서만 대상.

## 자동 복구 점검 — 2026-11-22 20:17 KST
- 직전 20:07 KST 체크포인트 확인 후 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. collector는 OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 300초 신선도 검사 유지. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `01b8712acb862db31d32fd3df7f8e17c500f2ab7`: **OKX ETH-USDT-SWAP 단일 거래소 OI 669753.807 ETH**, 거래소 관측 `2026-11-22T11:15:58.838Z` (20:15:58.838 KST), 수집 `11:15:58.890451Z`, 내부 status=VERIFIED. 직전 20:05 관측보다 갱신. Binance OI 또는 전체 시장 OI가 아님.
- GitHub Actions 최신 [#45016439928](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45016439928) (11:15:44 UTC), [#45016026808](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45016026808) (11:10:44 UTC)는 모두 **보조 `workflow_run` success**. `event=schedule` 최근 100건 중 OKX 독립 예약 성공 최신 #44994135632 (06:31:50 UTC), 이전 #44964288629 (전일 23:57:41 UTC). **독립 예약 인접 5분 2회 연속 성공 미입증**. 보조 실행을 독립 예약으로 간주하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 실측 OI 반영 미검증. JSON 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번 변경은 상태 문서만 대상.

## 자동 복구 점검 — 2026-11-22 20:07 KST
- 직전 19:09 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. collector의 OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), 응답 code=0, 300초 신선도 검사 유지. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `8c22211cbf6403b45779fa681343fb889e36c24e`: **OKX ETH-USDT-SWAP 단일 거래소 OI 669312.176 ETH**, 거래소 관측 `2026-11-22T11:05:44.563Z` (20:05:44.563 KST), 수집 `11:05:44.617419Z`, 내부 status=VERIFIED. 이전 19:05 관측보다 갱신. Binance OI 또는 시장 전체 OI가 아님.
- GitHub Actions 최근 전체 실행 목록: [#45015600555](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45015600555) (11:05:36 UTC), [#45015205001](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45015205001) (11:00:58 UTC) 모두 **보조 `workflow_run` success**. `event=schedule` 최근 100건의 OKX 독립 예약 성공 최근 [#44994135632](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44994135632) (06:31:50 UTC), 이전 #44964288629 (전일 23:57:41 UTC). **독립 예약 5분 간격 인접 2회 성공 미입증**. 보조 실행을 독립 예약 성공으로 간주하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 VERIFIED만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음. 이번 변경은 상태 문서만 대상으로 함.

## 자동 복구 점검 — 2026-11-22 19:09 KST
- 직전 17:15 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 조회. collector의 OKX `oiCcy` 및 300초 검사 로직, 워크플로의 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 설정 유지.
- main JSON blob SHA `6fd19865eecf56f4e5bd804f28d318357faf7532`: **OKX ETH-USDT-SWAP 단일 거래소 OI 664894.460 ETH**, 거래소 관측 `2026-11-22T10:05:48.786000+00:00` (19:05:48.786 KST), 수집 `2026-11-22T10:05:48.869939+00:00`, 내부 status=VERIFIED. 직전 17:10 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- 이번 회차 GitHub Actions 실행 목록 API 조회는 커넥터 URL 허용 범위 오류로 실패하여 독립 schedule 인접 2회 성공 여부와 최신 job 로그를 재확인하지 못함. 저장 JSON 갱신만으로 독립 예약 2회 성공을 추정하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 실행 stdout↔저장 JSON SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 17:15 KST
- 직전 16:29 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. collector는 OKX 공개 API의 단일 `ETH-USDT-SWAP` `oiCcy`(ETH), `code=0`, 관측시각과 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON blob SHA `e6e5bff867afc76e463201f827f82456d3a5f3d0`: **OKX ETH-USDT-SWAP 단일 거래소 OI 672283.733 ETH**, 거래소 관측 `2026-11-22T08:10:54.318Z` (17:10:54.318 KST), 수집 `08:10:54.398765Z`, 내부 `status=VERIFIED`. 이전 16:25 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- 최신 보조 `workflow_run` [#45001582859](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45001582859) (08:10:46 UTC), [#45001179364](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45001179364) (08:05:35 UTC), [#45000810507](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/45000810507) (08:00:56 UTC) 모두 success. 보조 실행을 독립 예약 성공으로 오인하지 않음.
- Actions 전체 `event=schedule` 최근 100건 중 OKX 독립 예약 성공 최근 [#44994135632](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44994135632) (06:31:50 UTC) 및 [#44964288629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44964288629) (전일 23:57:41 UTC). **독립 schedule 5분 간격 인접 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 직접 대조, 이번 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED 및 보조 실행 success는 전체 OI 게이트 통과를 의미하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번 변경은 상태 문서만 대상으로 하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 16:29 KST
- 직전 16:08 KST 체크포인트를 먼저 확인. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. OKX 공개 API의 ETH-USDT-SWAP 단일 거래소 OI `oiCcy`(ETH), code=0·관측시각·300초 신선도 검사 코드 확인. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 설정 유지.
- main JSON blob SHA `dc678b0d0331161654fcf49d383771c81e9d803f`: **OKX ETH-USDT-SWAP 단일 거래소 OI 672799.048 ETH**, 거래소 관측 `2026-11-22T07:25:47.490Z` (16:25:47.490 KST), 수집 `07:25:47.549172Z`, 내부 status=VERIFIED. 직전 16:05 관측보다 갱신됨. Binance OI 또는 전체 시장 OI 아님.
- Actions 최신 보조 `workflow_run` [#44998182869](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44998182869) (07:25:40 UTC) 및 [#44997808186](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44997808186) (07:20:47 UTC) 모두 success. 독립 `schedule` 최근 성공 [#44994135632](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44994135632) (06:31:50 UTC) 및 [#44964288629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44964288629) (전일 23:57:41 UTC)은 인접 5분 실행이 아님. **독립 schedule 5분 간격 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 직접 교차대조, 최신 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 실측 OI 반영은 미검증. collector 내부 VERIFIED 및 보조 실행 success만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 16:08 KST
- 최신 14:51 KST 체크포인트를 먼저 확인하고 OI만 검증. main의 OKX 수집 코드와 워크플로, 저장 JSON 직접 조회. OKX ETH-USDT-SWAP 단일 거래소 OI **671071.202 ETH**, 관측 2026-11-22T07:05:47.355Z (16:05:47.355 KST), 수집 07:05:47.431937Z, 내부 status=VERIFIED. 14:51 대비 갱신; Binance 또는 전체 시장 OI 아님.
- 독립 schedule 성공 [#44994135632](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44994135632) (06:31:50 UTC) 신규 확인. 수집·신선도 검사·저장 job 단계 success. 이전 독립 성공 #44964288629 (전일 23:57:41 UTC)와 인접하지 않음. 보조 workflow_run [#44996645762](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44996645762) (07:05:39 UTC) 등 연속 성공. **독립 schedule 5분 간격 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 실측 반영은 미검증. 내부 VERIFIED나 job success만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron CRONJOB_API_KEY Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번 변경은 상태 문서만 대상으로 하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 14:51 KST
- 직전 13:27 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 읽음. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 행, `oiCcy` ETH, `code=0`, 거래소 관측시각과 300초 신선도 검사. 워크플로는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `ab3bdc9ecf238dd1d29fe9001c5bcb98f20ab663`: **OKX ETH-USDT-SWAP 단일 거래소 OI 668670.902 ETH**, 거래소 관측 `2026-11-22T05:51:05.280Z` (14:51:05.280 KST), 수집 `05:51:05.333155Z`, 내부 `status=VERIFIED`. 13:25 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 최근 전체 실행 목록 직접 조회: OKX 실행 [#44991148814](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44991148814) (05:50:56 UTC), [#44990796161](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44990796161) (05:45:50 UTC), [#44990444615](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44990444615) (05:40:49 UTC) 모두 `workflow_run` success. 보조 실행의 연속 성공은 독립 예약 성공으로 인정하지 않음. 이번 조회의 독립 `schedule` 인접 2회 성공은 미입증.
- 별도 OKX 원시 HTTP 응답 본문 대조, 최신 job stdout↔저장 JSON 전체 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영은 미검증. JSON 내부 VERIFIED만으로 전체 OI 게이트 통과 불가. 수집 코드 수정 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 13:27 KST
- 최신 12:50 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 검증. main 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존 확인.
- main `eth_oi_okx_latest.json` blob SHA `ab404ce6ffc87339589f847d26715a0590d5c1fa`: **OKX ETH-USDT-SWAP 단일 거래소 OI 665361.788 ETH**, 거래소 관측 `2026-11-22T04:25:43.474Z` (13:25:43.474 KST), 수집 `04:25:43.547170Z`, 내부 status=VERIFIED. 직전 12:46 관측 이후 갱신. Binance 또는 전체 시장 OI가 아님.
- GitHub Actions `event=schedule` 최근 100건에서 OKX 독립 성공 최신 [#44964288629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44964288629) (전일 23:57:41 UTC), 이전 [#44942455449](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44942455449) (19:43:29 UTC). **독립 5분 간격 인접 2회 성공 미입증**. 보조 workflow 실행과 구분함.
- 워크플로의 API 수집·신선도 검사·JSON 저장 로직은 확인했으나 별도 OKX 원시 HTTP 본문 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 반영은 이번 회차 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님. 코드 수정 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 12:50 KST
- 직전 12:12 KST 체크포인트를 확인하고 OI 선행 게이트만 점검. main의 `.github/workflows/eth-oi-okx.yml`에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존 확인.
- main `eth_oi_okx_latest.json` blob SHA `add954cb9be8ccf0f54ab0345de19a5a64e484af`: **OKX ETH-USDT-SWAP 단일 거래소 OI 669471.789 ETH**, 관측 `2026-11-22T03:46:10.462Z` (12:46:10.462 KST), 수집 `03:46:10.515658Z`, 내부 status=VERIFIED. 직전 12:11 관측 이후 갱신. Binance 또는 전체 시장 OI가 아님.
- 최근 보조 `workflow_run` [#44982098416](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44982098416) (03:45:56 UTC), [#44981724069](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44981724069) (03:40:46 UTC)는 모두 success. 03:50:48 UTC 보조 실행 #44982449269은 조회 당시 완료 결론 미확정. 보조 연속 성공을 독립 예약 성공으로 인정하지 않음.
- Actions `event=schedule` 최근 100건에서 OKX 독립 성공 최신 [#44964288629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44964288629) (전일 23:57:41 UTC), 이전 [#44942455449](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44942455449) (19:43:29 UTC). 독립 5분 간격 인접 2회 성공 미입증. 조회 범위 밖 실행 부재 단정하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 실측 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님. 코드 수정 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 12:12 KST
- 최신 10:32 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`(OKX 공개 API 단일 ETH-USDT-SWAP, code=0, oiCcy ETH, 300초 신선도), `.github/workflows/eth-oi-okx.yml`(독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`) 직접 확인.
- main `eth_oi_okx_latest.json` blob SHA `7a8d2e76748f6050b50504036295b2ac964bf28d`: **OKX ETH-USDT-SWAP 단일 거래소 OI 665118.023 ETH**, 거래소 관측 `2026-11-22T03:11:01.718Z` (12:11:01.718 KST), 수집 `03:11:01.804658Z`, 내부 status=VERIFIED. 이전 10:31 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 최근 [#44979442176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44979442176) (03:10:55 UTC) 및 [#44979046316](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44979046316) (03:05:47 UTC)은 모두 보조 `workflow_run` success. 각각 jobs API에서 API 수집, 신선도 검증, JSON 저장 단계 success 확인. OI JSON 저장 커밋 [2576581](https://github.com/changwookseo/eth-cvd-monitor/commit/2576581840c3c372a8bdecced83987d846aa1aec) (03:11:02 UTC) 및 [23ec3d3](https://github.com/changwookseo/eth-cvd-monitor/commit/23ec3d3f69f956fbb3ad2a3269451f220f9cfb48) (03:05:55 UTC) 확인. 이는 보조 실행에 의한 연속 갱신이지 독립 예약 성공 증거가 아님.
- Actions `event=schedule` 최근 100건에서 확인된 최신 OKX 독립 성공은 [#44964288629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44964288629) (전일 23:57:41 UTC), 이전 [#44942455449](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44942455449) (19:43:29 UTC). **독립 schedule 인접 5분 2회 성공 미입증**. 조회 범위 밖의 실행 부재를 단정하지 않음.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증. 수집기 내부 VERIFIED 및 job 단계 성공만으로 전체 게이트 통과 불가. 코드 변경 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` 미등록 체크포인트 유지, 우회·노출·등록 없음. 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 10:32 KST
- 직전 10:11 KST 체크포인트 확인 후 OI 선행 게이트만 재점검. main 워크플로의 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존 확인.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 663184.320 ETH**, 관측 `2026-11-22T01:31:06.213Z` (10:31:06.213 KST), 수집 `01:31:06.268713Z`, 내부 status=VERIFIED. 직전 10:11 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- Actions 최근 보조 `workflow_run` [#44971806902](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44971806902) (01:30:52 UTC) 및 [#44971411590](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44971411590) (01:25:40 UTC) success. 독립 `schedule` 최신 성공 [#44964288629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44964288629) (전일 23:57:41 UTC), 이전 [#44942455449](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44942455449) (19:43:29 UTC). **독립 예약 인접 5분 2회 성공 미입증**. 조회 범위의 관찰로 이후 실행 부재를 단정하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가. 코드 변경 없음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 10:11 KST
- 최신 08:26 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. 수집기는 OKX 공개 API ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 응답 code=0, 거래소 관측시각 및 300초 신선도를 검증. 워크플로에 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 최신 JSON blob `4922253ef04a5b8cfefbb10e19141a3be4d9e640`: **OKX ETH-USDT-SWAP 단일 거래소 OI 663123.593 ETH**, 거래소 관측 `2026-11-22T01:11:00.130000+00:00` (10:11:00.130 KST), 수집 `01:11:00.181305Z`, 내부 status=VERIFIED. 직전 08:25:52.131 KST보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- 수집 코드 및 워크플로 설정은 확인했으나 이번 회차 GitHub 커넥터에서 최신 Actions 실행 목록/트리거를 직접 열람하는 기능을 확보하지 못해 **독립 `schedule` 5분 간격 인접 2회 성공 미입증**. 이전 체크포인트의 최신 독립 예약 성공은 #44942455449, #44904053629로 인접하지 않음. JSON 갱신만으로 독립 예약 성공을 추정하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job 로그 출력↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증. JSON 내부 VERIFIED는 전체 게이트 통과가 아님. 이번에는 검증되지 않은 항목의 코드 변경을 하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 08:26 KST
- 최신 07:27 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 확인. OKX 공개 API ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 응답 code=0, 거래소 관측시각과 300초 신선도 검사 로직 유지. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main 최신 JSON blob `2e1a19afbd935c8b4d73489d1542ccf7f1555e47`: **OKX ETH-USDT-SWAP 단일 거래소 OI 659168.474 ETH**, 거래소 관측 `2026-11-21T23:25:52.131Z` (08:25:52.131 KST), 수집 `23:25:52.200179Z`, 내부 status=VERIFIED. 직전 07:25:46.644 KST보다 갱신. Binance OI나 전체 시장 OI가 아님.
- GitHub Actions 최근 [#44961745580](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44961745580) (23:25:44 UTC), [#44961346603](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44961346603) (23:20:54 UTC) 모두 `workflow_run` success. 보조 트리거의 연속 성공은 독립 예약 연속 성공으로 인정하지 않음.
- Actions 전체 `event=schedule` 목록에서 최신 OKX OI 독립 성공 [#44942455449](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44942455449) (19:43:29 UTC), 이전 [#44904053629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44904053629) (12:28:10 UTC). 인접 5분 간격 독립 `schedule` 2회 연속 성공 **미입증**. 조회된 목록의 시차를 고려해 최신 실행 부재를 단정하지 않음.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증. JSON 내부 VERIFIED는 전체 게이트 통과가 아님. 별도의 펀딩비 및 선물 CVD 후보 워크플로가 실행 목록에 존재하더라도 OI 게이트 통과 전에는 다음 단계 복구/완료로 인정하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번 변경은 상태 문서에만 한정; 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 07:27 KST
- 직전 06:42 KST 체크포인트를 먼저 확인하고 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. 수집기는 OKX 공개 API ETH-USDT-SWAP 단일 종목의 `oiCcy`(ETH), 응답 `code=0`, 관측시각 및 300초 신선도를 검사하며 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 661407.018 ETH**, 거래소 관측 `2026-11-21T22:25:46.644Z` (07:25:46.644 KST), 수집 `22:25:46.740009Z`, 내부 `status=VERIFIED`. 06:40:55.974 KST 대비 관측시각 갱신. Binance OI나 전체 시장 OI가 아님.
- 최신 OKX Actions [#44956690449](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44956690449) (22:25:38 UTC), [#44956270874](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44956270874) (22:20:49 UTC)는 모두 **보조 `workflow_run` success**. 두 실행의 jobs API에서 수집·신선도 검증·JSON 커밋 단계 success 확인. 단계 성공은 신규 커밋 발생이나 전체 SHA 대조의 직접 증거는 아님.
- 최근 Actions `event=schedule` 100건 조회에서 최신 OKX 독립 예약 성공 [#44942455449](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44942455449) (19:43:29 UTC), 이전 [#44904053629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44904053629) (12:28:10 UTC). **독립 schedule 인접 5분 2회 연속 성공 미입증**. 목록의 최신성 지연 가능성을 고려하여 이후 실행 부재를 단정하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증. 내부 VERIFIED 및 보조 실행 성공만으로 OI 전체 게이트를 통과시키지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번 수정은 상태 문서만 대상이며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 06:42 KST
- 05:13 KST 최신 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 수집기 `eth_oi_okx_live.py`, 워크플로 `.github/workflows/eth-oi-okx.yml`, 저장 파일 `eth_oi_okx_latest.json` 직접 확인. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 저장 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 661262.333 ETH**, 거래소 관측 `2026-11-21T21:40:55.974Z` (06:40:55.974 KST), 수집 `21:40:56.053306Z`, 내부 `status=VERIFIED`. 직전 05:10:58.720 KST 관측보다 갱신됨. Binance OI 또는 전체 시장 OI 아님.
- 최신 OKX Actions [#44952781915](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44952781915) (21:40:47 UTC), [#44952346886](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44952346886) (21:35:40 UTC)는 모두 **보조 `workflow_run` success**. 두 실행의 수집·신선도 검사·저장 job 단계 success 확인. 최신 job 원문 로그에서 `STORED` 및 커밋 [8b6c6b7](https://github.com/changwookseo/eth-cvd-monitor/commit/8b6c6b7ebd3b51c853881a848bc9b2a383f2e9f2)로 main 반영 확인. 21:35:49 UTC 커밋 [59664a4](https://github.com/changwookseo/eth-cvd-monitor/commit/59664a4b9a100cb38cd25b416109b164447f72de)도 확인. 이는 보조 트리거 기반 연속 갱신이며 독립 예약 연속 성공 증거는 아님.
- **OI 전체 게이트 미통과:** 독립 `schedule` 인접 5분 2회 성공 미입증, 별도 OKX 원시 HTTP 본문 교차검증 미수행, 최신 로그 JSON 전체 SHA 직접 대조 및 실제 완성 ETH ESI 2.0 보고서의 실측 반영 미검증. 원문 로그의 저장 성공은 확인했으나 모든 게이트가 충족된 것은 아님.
- **펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번 변경은 상태 문서에 한정하며 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 05:13 KST
- 직전 04:31 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재확인. 수집기는 OKX 공개 API의 ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도 검사를 수행함.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 663540.630 ETH**, 거래소 관측 `2026-11-21T20:10:58.720Z` (05:10:58.720 KST), 수집 `20:10:58.802155Z`, 내부 status=VERIFIED, blob SHA `3b7b7c7616e0c9131ca4b835244ee95600e66818`. 직전 04:31 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- 전체 Actions `event=schedule` 목록에서 새로운 OKX 독립 예약 성공 [#44942455449](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44942455449) (2026-11-21 19:43:29 UTC)을 확인. 해당 실행의 jobs API에서 수집, 신선도 검증, JSON 저장 단계 모두 success. 직전 조회 가능한 OKX 독립 예약 성공 [#44904053629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44904053629) (12:28:10 UTC)와 약 7시간 15분 간격. **인접한 5분 독립 `schedule` 2회 연속 성공은 여전히 미입증**. 저장 단계 success는 반드시 새 커밋을 뜻하지 않음.
- 별도 환경에서 OKX 원시 HTTP 직접 호출은 DNS 해석 실패. 최신 job stdout↔저장 JSON 전체 SHA 대조 및 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증. 보조 `workflow_run`과 collector 내부 VERIFIED는 전체 게이트 통과 근거가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 이외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 04:31 KST
- 직전 03:46 KST 체크포인트 확인 후 OI 게이트만 검증. main의 수집기, 독립 예약 및 보조 트리거 워크플로, 최신 저장 JSON 재조회. 수집기는 OKX 공개 API ETH-USDT-SWAP 단일 종목 oiCcy(ETH), code=0, 관측시각 및 300초 신선도를 검사함.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 665222.303 ETH**, 관측 `2026-11-21T19:31:07.905Z` (04:31:07.905 KST), 수집 `19:31:07.983389Z`, 내부 status=VERIFIED, blob SHA `e44dd4124678d3bab49f1c1a175072c63fc0f8a9`. 직전 03:46 KST 관측 대비 갱신. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 최근 100건 중 OKX 실행 [#44941337795](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44941337795) (19:30:58 UTC) 및 [#44940885073](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44940885073) (19:25:48 UTC) 포함 최근 12건은 모두 보조 `workflow_run` success. **독립 `schedule` 인접 5분 예약 2회 연속 성공 미입증**. 조회 범위 밖의 실행 부재는 단정하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 반영은 미검증. 내부 VERIFIED와 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer CRONJOB_API_KEY Secret 미등록 상태 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 03:46 KST
- 02:39 KST 최신 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`는 OKX 공개 API ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), code=0, 관측시각 및 300초 신선도를 검사. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON의 OKX ETH-USDT-SWAP **단일 거래소 OI 665139.265 ETH**, 관측 `2026-11-21T18:46:03.516Z` (03:46:03.516 KST), 수집 `18:46:03.589752Z`, 내부 `status=VERIFIED`. 02:36 관측보다 갱신. Binance OI나 전체 시장 OI가 아님.
- Actions [#44937291584](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44937291584) (18:45:54 UTC) 및 [#44936836680](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44936836680) (18:40:49 UTC) 모두 **보조 `workflow_run` 성공**. 두 실행의 수집·신선도 검증·저장 단계 jobs API 성공 확인. 5분 간격 독립 `schedule` 2회 연속 성공의 증거는 아님.
- 별도 OKX 원시 HTTP 본문 교차검증, 최신 stdout↔저장 JSON 전체 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서 실측 반영 및 인접 독립 예약 2회 성공은 미검증. 보조 실행 및 내부 VERIFIED만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과, 펀딩비·선물 CVD 복구 단계 미진입, 전체 복구 미완료, 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 02:39 KST
- 직전 01:19 KST 체크포인트를 먼저 읽고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 수집기는 OKX 공개 API의 ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 관측시각과 300초 신선도를 검증. 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 666276.359 ETH**, 거래소 관측 `2026-11-21T17:36:00.378Z` (02:36:00.378 KST), 수집 `17:36:00.469946Z`, 내부 `status=VERIFIED`. 직전 01:16 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- 조회 가능한 최근 전체 Actions 실행 목록의 OKX 워크플로 [#44930917118](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44930917118) (17:35:50 UTC) 및 [#44930456263](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44930456263) (17:30:54 UTC) 등 최근 5건은 모두 `workflow_run` success. **독립 `schedule` 5분 인접 2회 연속 성공은 이번에도 미입증**. 조회 목록 범위 밖의 실행 부재를 단정하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED 및 보조 실행 success만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번 수정은 상태 문서만 대상으로 하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 01:19 KST
- 최신 01:12 KST 체크포인트 확인 후 OI 선행 게이트만 점검. main의 수집 코드와 워크플로, 저장 JSON 직접 조회. 수집기는 OKX 공개 API 단일 ETH-USDT-SWAP의 oiCcy(ETH), 거래소 관측시각 및 300초 신선도를 검증하며, 독립 schedule과 보조 workflow_run이 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 663037.029 ETH**, 관측 `2026-11-21T16:16:09.466000+00:00` (01:16:09.466 KST), 수집 `2026-11-21T16:16:09.518239+00:00`, 내부 status=VERIFIED, blob SHA `fd3a0da1be0904522dddb946186ce34e0df2d336`. 직전 01:11:05.522 KST 대비 관측시각 갱신. Binance OI 또는 시장 전체 OI 아님.
- GitHub Actions 전체 event=schedule 최근 100건 조회: 최신 OKX 독립 예약 성공 [#44904053629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44904053629) (2026-11-21 12:28:10 UTC), 이전 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC). 약 8시간 31분 간격이므로 **5분 인접 독립 schedule 2회 연속 성공 미입증**. 목록 최신은 12:32 UTC로 지연되어 이후 실행 부재 단정 불가. 보조 workflow_run을 독립 예약으로 인정하지 않음.
- 별도 OKX 원시 HTTP 직접 대조는 외부 조회 접근 실패로 미검증. 최신 실행 stdout↔저장 JSON 전체 SHA 대조 및 완성 ETH ESI 2.0 보고서의 실측 OI 반영도 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer CRONJOB_API_KEY Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-22 01:12 KST
- 최신 2026-11-21 23:17 KST 체크포인트를 먼저 읽고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API 단일 ETH-USDT-SWAP의 `oiCcy`(ETH), 거래소 시각, 300초 신선도를 검사함.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 662491.372 ETH**, 관측 `2026-11-21T16:11:05.522Z` (2026-11-22 01:11:05.522 KST), 수집 `16:11:05.580318Z`, 내부 status=VERIFIED, blob SHA `608e6563b90aa08b4f1c3d6490599d189079d794`. 직전 23:16 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 전체 `event=schedule` 최근 100건 재조회: 최신 OKX 독립 예약 성공 [#44904053629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44904053629) (2026-11-21 12:28:10 UTC), 이전 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC). 약 8시간 31분 간격이며 **인접 5분 독립 schedule 2회 연속 성공 미입증**. 조회 목록의 최신성이 지연될 수 있어 이후 실행 부재 단정 불가. 보조 workflow_run은 독립 예약으로 인정하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 23:17 KST
- 최신 23:10 KST 체크포인트 확인 후 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. 수집기는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 거래소 관측시각, 300초 신선도를 검증함.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 660205.576 ETH**, 거래소 관측 `2026-11-21T14:16:22.701Z` (23:16:22.701 KST), 수집 `14:16:22.752239Z`, 내부 status=VERIFIED, blob SHA `f85b77132b3d2f31a4d19e0d0ea4d910285e7c7d`. 23:06 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 전체 `event=schedule` 최근 100건 재조회: 최신 OKX 독립 예약 성공 [#44904053629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44904053629) (12:28:10 UTC), 이전 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC). 약 8시간 31분 간격. **인접 5분 독립 schedule 2회 연속 성공 미입증**. 조회된 목록 최신은 12:32 UTC로 이후 실행 부재 단정 불가. `workflow_run`은 독립 예약 성공으로 인정하지 않음.
- 이번 회차 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 수집기 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 23:10 KST
- 최신 21:51 KST 체크포인트를 먼저 읽고 OI 게이트만 재점검. main의 수집기, 워크플로, JSON을 직접 확인. 수집기는 OKX 공개 API ETH-USDT-SWAP 단일 상품의 oiCcy(ETH), 거래소 관측시각, 300초 신선도를 검사함.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 653957.494 ETH**, 관측 `2026-11-21T14:06:05.460000+00:00` (23:06:05.460 KST), 수집 `2026-11-21T14:06:05.519705+00:00`, 내부 status=VERIFIED, blob SHA `3c19cc709c36b5af9d032ecf1bb3ea9ee3ef44ff`. 21:51 관측 대비 갱신. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 전체 event=schedule 목록 최근 100건 조회: 최신 OKX 독립 예약 성공 [#44904053629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44904053629) (12:28:10 UTC), 이전 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC). 약 8시간 31분 간격. **5분 인접 독립 schedule 2회 연속 성공 미입증**. 조회 목록 최신이 12:32 UTC이므로 이후 실행 부재 단정 불가. 보조 workflow_run은 독립 예약으로 계산하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 직접 대조, 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer CRONJOB_API_KEY Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 21:51 KST
- 직전 20:21 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 상품의 `oiCcy`(ETH), 거래소 시각, 300초 신선도를 검증함.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 663992.642 ETH**, 관측 `2026-11-21T12:51:00.643Z` (21:51:00.643 KST), 수집 `12:51:00.735554Z`, 내부 `status=VERIFIED`, blob SHA `73583f6d83e5533a8b6da98806e14f5e889e313e`. 이전 20:16 관측 이후 갱신. Binance OI나 전체 시장 OI가 아님.
- 독립 `schedule` 성공 [#44904053629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44904053629) (12:28:10 UTC) 신규 확인. jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 이전 독립 예약 성공 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC)과 약 8시간 31분 간격이므로 **인접 5분 독립 schedule 2회 연속 성공은 미입증**. 보조 `workflow_run`을 독립 예약으로 계산하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED 및 단계 success만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 20:21 KST
- 직전 19:27 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 OKX 전용 워크플로 및 최신 JSON 직접 조회.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 671725.094 ETH**, 관측 `2026-11-21T11:16:02.776Z` (20:16:02.776 KST), 수집 `11:16:02.859483Z`, 내부 `status=VERIFIED`. 이전 19:25 관측 이후 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- 워크플로에는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존. 최신 OKX Actions [#44898265423](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44898265423) (11:15:53 UTC), [#44897862541](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44897862541) (11:10:52 UTC)는 모두 **보조 workflow_run success**. [#44898677660](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44898677660) (11:20:58 UTC)는 조회 당시 queued. 이 기록을 독립 schedule 인접 2회 성공으로 인정하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 로그↔저장 JSON 전체 SHA 대조, 독립 schedule 5분 인접 2회 연속 성공, 완성 ETH ESI 2.0 보고서 실측 OI 반영은 미검증. 수집기 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 19:27 KST
- 직전 18:24 KST 체크포인트를 먼저 읽고 OI 게이트만 재점검. main의 `.github/workflows/eth-oi-okx.yml`과 `eth_oi_okx_latest.json` 직접 조회.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 669703.962 ETH**, 관측 `2026-11-21T10:25:57.629Z` (19:25:57.629 KST), 수집 `10:25:57.715117Z`, 내부 `status=VERIFIED`. 직전 18:21 관측보다 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 워크플로 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존 확인. 최신 Actions 목록의 OKX 실행 #44894303659 (10:25:48 UTC), #44893911740 (10:20:55 UTC), #44893508930 (10:15:57 UTC), #44893090613 (10:10:53 UTC), #44892684792 (10:05:53 UTC)는 모두 **보조 `workflow_run` success**. 독립 `schedule` 인접 2회 성공 증거로 인정하지 않음.
- 이번 점검 미검증: 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 로그↔저장 JSON 전체 SHA 대조, 독립 schedule 인접 2회 연속 성공, 완성 ETH ESI 2.0 보고서의 실측 OI 반영. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 18:24 KST
- 직전 17:51 KST 체크포인트 확인 후 OI 선행 게이트만 재점검. main의 OKX 전용 워크플로 설정과 최신 JSON을 조회.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 669271.548 ETH**, 관측 `2026-11-21T09:21:07.574000+00:00` (18:21:07.574 KST), 수집 `2026-11-21T09:21:07.632884+00:00`, 내부 `status=VERIFIED`, blob SHA `5dd1097283ddf0d823c277c2c0e3425ef3e96e60`. 직전 17:51 관측보다 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존. GitHub Actions 전체 `event=schedule` 조회 최신 기록(06:56 UTC)에서 OKX 독립 성공 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC), [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (전날 23:04:33 UTC) 확인. 약 4시간 52분 간격으로 **5분 인접 독립 예약 2회 성공 미입증**. 목록 최신 시각 지연으로 이후 실행 부재 단정 불가.
- 미검증: 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영. 수집기 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 17:51 KST
- 직전 17:07 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 재점검. main의 수집기 `eth_oi_okx_live.py`, 워크플로 `.github/workflows/eth-oi-okx.yml`, 저장 `eth_oi_okx_latest.json` 직접 조회.
- main JSON 실측: **OKX ETH-USDT-SWAP 단일 거래소 OI 668261.775 ETH**, 거래소 관측 `2026-11-21T08:51:09.668Z` (17:51:09.668 KST), 수집 `08:51:09.724686Z`, 내부 `status=VERIFIED`. 직전 17:06 관측 대비 갱신. Binance OI 또는 전체 시장 OI 아님.
- 워크플로는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존. GitHub Actions 전체 `event=schedule` 최근 100건 조회에서 OKX 독립 예약 성공 최신 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC), 이전 [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (전날 23:04:33 UTC). 조회 목록 자체가 06:56 UTC까지만 보이므로 이후 실행 부재를 단정하지 않음. **인접 5분 독립 schedule 2회 연속 성공 미입증**.
- 수집 코드에서 OKX 공개 API 단일 상품 `oiCcy`(ETH), 거래소 관측시각, 300초 신선도 검사를 확인. 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 17:07 KST
- 직전 15:45 KST 체크포인트 확인 후 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `oi`, `oiUsd`, 거래소 관측시각과 300초 신선도 검사를 구현. `.github/workflows/eth-oi-okx.yml`에 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`이 병존함.
- main의 `eth_oi_okx_latest.json`에서 **OKX ETH-USDT-SWAP 단일 거래소 OI 660197.188 ETH** 확인. 거래소 관측 `2026-11-21T08:06:00.440Z` (17:06:00.440 KST), 수집 `08:06:00.494172Z`, 내부 `status=VERIFIED`. 이전 15:41 관측 대비 갱신됨. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 전체 `event=schedule` 최근 100건 조회(목록 최신 항목 06:56 UTC): OKX 독립 예약 성공 최신 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC), 이전 [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (전날 23:04:33 UTC). 약 4시간 52분 간격이며 **인접 5분 독립 schedule 2회 연속 성공 미입증**. 목록 조회 지연 가능성으로 이후 실행 부재를 단정하지 않음.
- 이번 점검에서는 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영을 검증하지 못함. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 15:45 KST
- 직전 14:42 KST 체크포인트를 읽고 OI 선행 게이트만 재점검. main의 OKX OI 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 병행하며, 두 트리거를 구별해야 함.
- main JSON 확인: **OKX ETH-USDT-SWAP 단일 거래소 OI 696950.525 ETH**, 관측 `2026-11-21T06:41:13.045000+00:00` (15:41:13.045 KST), 수집 `2026-11-21T06:41:13.096469+00:00`, 내부 `status=VERIFIED`, blob SHA `70bcece239365567fb7f04c5ebb4c8536b24f0d8`. 직전 14:41 관측 이후 갱신됨. Binance OI나 전체 시장 OI가 아님.
- GitHub Actions 전체 `event=schedule` 최근 100건 조회에서 OKX 독립 예약 성공 최신 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC), 직전 [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (전날 23:04:33 UTC). 조회 목록 최신 기록 자체가 04:01 UTC로 지연되어, 이후 독립 예약의 부재를 단정할 수 없음. **인접 5분 간격 독립 schedule 2회 연속 성공 미입증**.
- 미검증: 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 14:42 KST
- 직전 14:04 KST 체크포인트 확인 후 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 수집기 OKX 공개 API `ETH-USDT-SWAP` 단일 상품 `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도 검증 로직 확인. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 692355.534 ETH**, 관측 `2026-11-21T05:41:16.938Z` (14:41:16.938 KST), 수집 `05:41:16.998014Z`, 내부 `status=VERIFIED`, blob SHA `d188a32258ea7881b0df20cbdbc984eb9b376000`. 14:01 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- 최신 OKX Actions [#44872021795](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44872021795) (05:41:08 UTC) 및 [#44871624819](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44871624819) (05:35:54 UTC)는 모두 **보조 `workflow_run` success**. 최근 전체 `event=schedule` 목록의 OKX 독립 예약 성공은 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC), [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (전날 23:04:33 UTC). **5분 간격 독립 schedule 2회 연속 성공 미입증**.
- 미검증: 별도 OKX 원시 HTTP 본문 직접 대조, 이번 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 이외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 14:04 KST
- 직전 13:07 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API의 `ETH-USDT-SWAP` 단일 상품 `oiCcy`(ETH), 관측시각과 300초 신선도를 검사. 워크플로에 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 700369.402 ETH**, 거래소 관측 `2026-11-21T05:01:25.214Z` (14:01:25.214 KST), 수집 `05:01:25.268376Z`, 내부 `status=VERIFIED`. 직전 13:06 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- GitHub Actions 최근 전체 실행 목록에서 [#44868854643](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44868854643) (05:01:10 UTC), [#44868466637](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44868466637) (04:56:11 UTC)는 모두 보조 `workflow_run` success. 전체 `event=schedule` 최근 100건 중 OKX 독립 예약 성공은 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC) 및 [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (전날 23:04:33 UTC). **5분 간격 인접 독립 schedule 2회 연속 성공은 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 13:07 KST
- 직전 11:32 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 종목의 `oiCcy`(ETH), 거래소 시각과 300초 신선도를 검증. 워크플로는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 699558.314 ETH**, 관측 `2026-11-21T04:06:12.526Z` (13:06:12.526 KST), 수집 `04:06:12.607385Z`, 내부 `status=VERIFIED`. 직전 11:31 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- 전체 GitHub Actions `event=schedule` 최근 100건에서 새 독립 OKX 예약 성공 [#44863645176](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44863645176) (03:56:54 UTC) 확인. 직전 독립 예약 성공 [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (전날 23:04:33 UTC)과 약 4시간 52분 간격. **5분 간격 인접 독립 schedule 2회 연속 성공은 미입증**. 보조 workflow_run을 독립 예약으로 간주하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 이번 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 수집기 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 11:32 KST
- 직전 10:50 KST 체크포인트를 먼저 확인하고 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API의 `ETH-USDT-SWAP` 단일 상품 `oiCcy`(ETH), `code=0`, 거래소 관측시각, 300초 신선도 검사 구현. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 716369.357 ETH**, 거래소 관측 `2026-11-21T02:31:18.830Z` (11:31:18.830 KST), 수집 `02:31:18.881194Z`, 내부 `status=VERIFIED`, blob SHA `58dd2640b1d027544dd3cf562c13885b1c1659cb`. 직전 10:46 관측 이후 갱신. Binance OI 또는 시장 전체 OI가 아님.
- GitHub Actions 전체 `event=schedule` 최신 100건 중 OKX 독립 예약 실행 최근 성공 [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (2026-11-20 23:04:33 UTC), [#44779899244](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44779899244) (17:05:36 UTC). 인접 5분 간격 독립 예약 2회 연속 성공 **미입증**. 조회 결과의 최신 실행시각은 23:14 UTC로, 조회 시점보다 뒤처질 가능성이 있어 부재를 확정하지 않음. 보조 `workflow_run` 성공을 독립 예약으로 오인하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. JSON 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 10:50 KST
- 최신 09:36 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_latest.json` 및 `.github/workflows/eth-oi-okx.yml` 재조회. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- 최신 main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 713865.286 ETH**, 거래소 관측 `2026-11-21T01:46:03.319Z` (10:46:03.319 KST), 수집 `01:46:03.415272Z`, 내부 `status=VERIFIED`. 직전 09:35:51 관측보다 갱신. Binance OI나 시장 전체 OI가 아님.
- GitHub Actions 최근 `event=schedule` 목록에서 OKX 독립 예약 성공 [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (2026-11-20 23:04:33 UTC) 및 [#44779899244](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44779899244) (17:05:36 UTC)를 확인. 두 실행은 약 6시간 간격이므로 **인접한 5분 간격 독립 예약 2회 연속 성공은 미입증**. 다른 워크플로의 schedule 성공이나 보조 workflow_run을 OKX 독립 예약 성공으로 간주하지 않음.
- 이번 점검에서 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. JSON 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 09:36 KST
- 직전 08:25 KST 체크포인트를 먼저 확인하고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 및 보고서 호출 규칙 직접 확인.
- 최신 main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 707227.157 ETH**, 거래소 관측 `2026-11-21T00:35:51.090Z` (09:35:51.090 KST), 수집 `00:35:51.167957Z`, 내부 `status=VERIFIED`. 직전 08:21 관측보다 갱신. Binance 또는 시장 전체 OI 아님. 수집 코드가 OKX 공개 API 응답 `code=0`, 단일 ETH-USDT-SWAP 행, `oiCcy`, 관측시각, 300초 신선도를 검사하는 것을 확인.
- 최근 보조 `workflow_run` [#44844859964](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44844859964) (00:35:42 UTC), [#44844325956](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44844325956) (00:30:55 UTC) 모두 success. 독립 `schedule` 최근 성공 [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (전날 23:04:33 UTC)와 [#44779899244](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44779899244) (전날 17:05:36 UTC)는 5분 인접 실행이 아님. 최근 schedule 목록에서 독립 예약 2회 연속 성공 **미입증**. 워크플로 설정은 `2-59/5 * * * *`이나 실제 독립 예약 실행 빈도와 동일하다고 볼 수 없음.
- 별도 OKX 원시 HTTP 본문 직접 대조, 이번 실행 로그↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 보고서 호출 규칙의 OKX 보조 원천 참조 지침만 확인. 수집기 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 08:25 KST
- 최신 07:22 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_latest.json` 실측: **OKX ETH-USDT-SWAP 단일 거래소 OI 701997.182 ETH**, 관측 `2026-11-20T23:21:05.870Z` (08:21:05.870 KST), 수집 `23:21:05.923508Z`, 내부 `status=VERIFIED`, blob SHA `09d8dbc212a6bf117842889ecc31095fe60737e2`. 07:21 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- 이번에 독립 `schedule` 성공 [#44834036151](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44834036151) (23:04:33 UTC) 추가 확인. jobs API에서 API 수집·출력 신선도 검사·JSON 저장 단계 모두 success. 이전 독립 성공 [#44779899244](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44779899244) (17:05:36 UTC)와 약 6시간 차이이므로 **5분 간격 인접 독립 schedule 2회 연속 성공은 미입증**. 워크플로는 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 병행하며 보조 실행 성공을 독립 예약 성공으로 오인하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 이번 점검에서 미검증. collector 내부 VERIFIED 및 단계 success만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 07:22 KST
- 직전 06:34 KST 체크포인트를 먼저 확인하고 OI 게이트만 점검. main의 수집 코드·워크플로·JSON을 직접 재조회. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 702703.940000002 ETH**, 관측 `2026-11-20T22:21:11.135000+00:00` (2026-11-21 07:21:11 KST), 수집 `2026-11-20T22:21:11.209827+00:00`, 내부 status=VERIFIED, blob SHA `96aff1b695b0fd3831b06492ef942354b873867f`. 직전 06:31 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- 최신 보조 `workflow_run` [#44828206628](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44828206628) (22:20:59 UTC), [#44827537190](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44827537190) (22:16:12 UTC) 모두 success. 전체 Actions 최근 `event=schedule` 조회에서 OKX 독립 예약 최근 성공은 [#44779899244](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44779899244) (17:05:36 UTC) 및 이전 [#44701744382](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44701744382) (08:20:25 UTC). **독립 예약 인접 5분 간격 2회 연속 성공 미입증**. 보조 실행을 독립 예약으로 간주하지 않음.
- 별도 OKX 원시 HTTP 본문 교차검증, 이번 실행 로그↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서 최신 실측 반영 미검증. collector 내부 VERIFIED만으로 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 06:34 KST
- 직전 05:26 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. collector는 OKX 공개 API `ETH-USDT-SWAP` 단일 종목의 `oiCcy`(ETH), `code=0`, 거래소 관측시각과 300초 신선도를 검사함. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 706389.486 ETH**, 관측 `2026-11-20T21:31:31.553Z` (06:31:31.553 KST), 수집 `21:31:31.652187Z`, 내부 `status=VERIFIED`, blob SHA `e38f2fc85d1f7f3075099524fe710a916ba9fe27`. 직전 05:25:53 관측 이후 갱신됨. Binance OI나 전체 시장 OI 아님.
- 워크플로 설정의 독립 schedule은 확인했으나, 이번 조회에서 최신 Actions 실행 목록을 확보하지 못하여 독립 schedule의 인접 5분 간격 2회 성공은 **미검증**. 직전 체크포인트에서 확인된 독립 schedule 성공 [#44779899244](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44779899244) 1건만 기존 증거로 유지. 보조 `workflow_run`을 독립 예약 성공으로 간주하지 않음.
- 이번 회차 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 job stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영도 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 05:26 KST
- 직전 05:03 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도 검사를 구현. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 693590.961 ETH**, 거래소 관측 `2026-11-20T20:25:53.080Z` (05:25:53.080 KST), 수집 `20:25:53.158426Z`, 내부 `status=VERIFIED`, blob SHA `649a6532a1ac65106456f0a9c6eb2ff5901b07e7`. 이전 05:01 관측보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- 최근 OKX 실행 [#44811277350](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44811277350) (20:25:44 UTC), [#44810530900](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44810530900) (20:20:55 UTC), [#44809762889](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44809762889) (20:15:54 UTC) 모두 `workflow_run` success. GitHub 전체 `event=schedule` 최근 100건 중 OKX 독립 예약 성공은 [#44779899244](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44779899244) (17:05:36 UTC) 1건으로, 인접한 5분 간격 독립 예약 2회 연속 성공 미입증. 보조 실행을 독립 예약 성공으로 오인하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 이번 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번에는 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 05:03 KST
- 직전 03:38 KST 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기는 OKX 공개 API의 단일 ETH-USDT-SWAP `oiCcy`(ETH), 응답 code=0, 거래소 시각 및 300초 신선도를 검사함.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 697385.296 ETH**, 관측 `2026-11-20T20:01:25.581Z` (05:01:25.581 KST), 수집 `20:01:25.641126Z`, 내부 `status=VERIFIED`, blob SHA `16188c2d8ac6c901c3abe1574d4ba49763965f05`. 직전 03:35 관측보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- 최신 보조 `workflow_run` [#44807513158](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44807513158) (20:01:16 UTC), [#44806729264](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44806729264) (19:56:07 UTC) 모두 success. 최근 독립 `schedule` 성공 [#44779899244](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44779899244) (17:05:36 UTC) 확인; jobs API에서 API 수집·신선도 검사·JSON 저장 단계 success. 그러나 독립 예약의 5분 간격 인접 2회 성공은 미입증.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job 원문 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서에 최신 OI 실측 반영은 미검증. JSON 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 03:38 KST
- 직전 02:26 KST 체크포인트 확인 후 OI 게이트만 재검증. main의 `eth_oi_okx_latest.json`과 `.github/workflows/eth-oi-okx.yml` 직접 조회. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 710305.675 ETH**, 거래소 관측 `2026-11-20T18:35:54.100Z` (03:35:54.100 KST), 수집 `18:35:54.181885Z`, 내부 `status=VERIFIED`, blob SHA `e8065c71eb2fe50701e61a4b8d493591df765877`. 직전 02:25 관측보다 갱신됨. Binance OI나 전체 시장 OI가 아님.
- 최근 보조 `workflow_run` [#44794246954](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44794246954) (18:35:45 UTC), [#44793502202](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44793502202) (18:31:01 UTC) 모두 success. 최근 `event=schedule` 100건 중 OKX 독립 성공은 [#44779899244](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44779899244) (17:05:36 UTC) 한 건이며, 인접 5분 간격 독립 예약 2회 연속 성공 미입증. 보조 실행 성공을 독립 예약 성공으로 간주하지 않음.
- 이번 점검에서 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job 원문 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 02:26 KST
- 직전 01:47 KST 체크포인트를 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 종목의 `oiCcy`(ETH), `code=0`, 거래소 관측시각과 300초 신선도를 검증하며 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 설정이 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 701978.959 ETH**, 관측 `2026-11-20T17:25:55.756Z` (02:25:55.756 KST), 수집 `17:25:55.832873Z`, 내부 `status=VERIFIED`, blob SHA `a56e13619ceb1f50980abdbffe31201dc5b4d4c2`. 이전 01:46 관측보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- 이번에 **독립 schedule 성공** [#44779899244](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44779899244) (17:05:36 UTC) 확인. jobs API에서 수집·신선도 검사·저장 단계 모두 success. 최신 보조 `workflow_run` [#44783205454](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44783205454) (17:25:46 UTC)도 동일 단계 success. 하지만 최근 독립 schedule 성공은 인접 5분 2회가 아니므로 **독립 schedule 2회 연속 성공 미입증**.
- 이번 회차에는 별도 OKX 원시 HTTP 응답 본문 대조, 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. jobs의 저장 단계 success만으로 새 커밋이나 전체 SHA 동일성을 단정하지 않음. collector 내부 VERIFIED는 전체 OI 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 01:47 KST
- 직전 00:14 KST 체크포인트를 먼저 확인한 후 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 종목의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검사함.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 698968.684 ETH**, 거래소 관측 `2026-11-20T16:46:31.785Z` (2026-11-21 01:46:31.785 KST), 수집 `16:46:31.840247Z`, 내부 `status=VERIFIED`, blob SHA `ba91ab2a301f9a7abac0dc8d030ba9e57fb14e5b`. 직전 00:11 관측 대비 진전. Binance OI 또는 전체 시장 OI가 아님.
- 최근 OKX 실행 [#44776681769](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44776681769) (16:46:15 UTC) 및 [#44775802853](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44775802853) (16:40:57 UTC)는 모두 **보조 `workflow_run` success**. 독립 예약 `schedule: 2-59/5 * * * *`는 설정되어 있으나, 최근 전체 `event=schedule` 목록에서 OKX 독립 성공 [#44701744382](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44701744382) (08:20:25 UTC) 및 이전 [#44649661514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44649661514) (00:55:14 UTC)만 확인되어 인접 5분 간격 독립 예약 2회 연속 성공은 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영은 미검증. 내부 VERIFIED 및 보조 실행 success만으로 전체 OI 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 00:14 KST
- 직전 00:06 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_latest.json`에서 **OKX ETH-USDT-SWAP 단일 거래소 OI 674011.149 ETH**, 거래소 관측 `2026-11-20T15:11:19.579Z` (00:11:19.579 KST), 수집 `15:11:19.641272Z`, 내부 `status=VERIFIED` 확인. 직전 00:06 대비 관측시각 진전. Binance OI나 시장 전체 OI 아님.
- OKX 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 함께 정의. 최근 [#44760723501](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44760723501) (15:11:10 UTC), [#44759841065](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44759841065) (15:05:51 UTC) 모두 **보조 workflow_run success**. 전체 `event=schedule` 최신 목록에서 OKX 독립 실행은 [#44701744382](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44701744382) (08:20:25 UTC), 이전 [#44649661514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44649661514) (00:55:14 UTC)로 인접 5분 간격 독립 예약 2회 연속 성공 미입증.
- 이번 회차에서 별도 OKX 원시 HTTP 본문 직접 대조, 최신 job 원문↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서 실측 반영 검증은 수행하지 못함. 내부 VERIFIED와 보조 실행 success만으로 전체 OI 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-21 00:06 KST
- 직전 2026-11-20 22:31 KST 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 수집기는 OKX 공개 open-interest API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON **OKX 단일 거래소 OI 670003.270 ETH**, 거래소 관측 `2026-11-20T15:06:05.691Z` (2026-11-21 00:06:05.691 KST), 수집 `15:06:05.770925Z`, 내부 `status=VERIFIED`, blob SHA `3f9f6bdb5812dced421545eff0f0e1fc3f78f29b`. 직전 22:31 KST 관측보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- 보조 `workflow_run` [#44759841065](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44759841065) (15:05:51 UTC)와 [#44759054439](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44759054439) (15:01:13 UTC) 모두 success. 각 jobs API에서 API 수집·신선도 검사·JSON 저장 단계 success 확인. 최신 job 원문 로그의 JSON 필드·수치·관측/수집시각은 main JSON과 일치하며 `STORED` 및 OI 파일 커밋 [c2c0a36](https://github.com/changwookseo/eth-cvd-monitor/commit/c2c0a36) 확인. 단, 전체 바이트 SHA 동일성은 별도 검증하지 않음.
- 전체 `event=schedule` 최근 100건 조회에서 가장 최근 OKX OI 독립 예약 성공은 [#44701744382](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44701744382) (2026-11-20 08:20:25 UTC), 그 전 [#44649661514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44649661514) (00:55:14 UTC). **인접 5분 간격 독립 예약 2회 성공은 미입증**. 최근 보조 실행의 연속 성공을 독립 schedule 성공으로 혼동하지 않음.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 job 출력↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 22:31 KST
- 직전 21:22 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_latest.json`에서 **OKX ETH-USDT-SWAP 단일 거래소 OI 679155.400 ETH**, 관측 `2026-11-20T13:31:05.431Z` (22:31:05.431 KST), 수집 `13:31:05.522640Z`, 내부 `status=VERIFIED` 확인. 직전 21:21 관측 이후 갱신. Binance OI나 시장 전체 OI가 아님.
- 워크플로 `.github/workflows/eth-oi-okx.yml`의 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존 확인. 최신 [#44744975852](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44744975852) (13:30:58 UTC) 및 [#44744220695](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44744220695) (13:25:42 UTC) 모두 **보조 `workflow_run` success**. 최신 실행 jobs API에서 API 수집·신선도 검사·JSON 저장 단계 success 확인.
- `event=schedule` 최근 100건 중 OKX 독립 실행 [#44701744382](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44701744382) (08:20:25 UTC)와 [#44649661514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44649661514) (00:55:14 UTC) success 확인. 인접 5분 간격 독립 예약 2회 연속 성공은 **미입증**.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED 및 보조 실행 success만으로 OI 전체 게이트를 통과시키지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 21:22 KST
- 최신 21:08 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 응답 `code=0`, 관측시각 및 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON의 **OKX 단일 거래소 OI 665539.920 ETH**, 관측 `2026-11-20T12:21:11.926Z` (21:21:11.926 KST), 수집 `12:21:11.981525Z`, 내부 `status=VERIFIED`. 직전 21:05 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 최신 [#44735021883](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44735021883) (12:20:54 UTC) 및 [#44734312639](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44734312639) (12:15:48 UTC) 모두 **보조 `workflow_run` success**. 두 실행의 jobs API에서 수집·신선도 검사·JSON 저장 단계 success 확인. 독립 `schedule`의 5분 간격 인접 2회 성공 증거로 인정하지 않음. 저장 단계 성공만으로 신규 커밋 발생을 단정하지 않음.
- **미검증:** 독립 `schedule` 인접 2회 연속 성공, 별도 OKX 원시 HTTP 응답 본문 교차검증, 최신 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. 내부 VERIFIED만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 21:08 KST
- 직전 19:39 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 공개 OKX API `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 668101.694 ETH**, 관측 `2026-11-20T12:05:57.746Z` (21:05:57.746 KST), 수집 `12:05:57.829116Z`, 내부 `status=VERIFIED`. 이전 19:35 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- [#44732914229](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44732914229) (12:05:43 UTC), [#44732284269](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44732284269) (12:01:10 UTC)는 모두 보조 `workflow_run` success. 두 실행의 jobs API에서 API 수집·신선도 검증·JSON 저장 단계 success 확인. 최근 OKX 실행 12건도 `workflow_run`으로, 독립 `schedule` 인접 2회 성공 증거가 아님. 단계 success는 실제 새 커밋의 직접 증명이 아님.
- 별도 OKX 원시 HTTP 본문 교차검증, 최신 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 반영, 독립 예약 5분 간격 2회 연속 성공은 미검증. 내부 VERIFIED만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 19:39 KST
- 최신 18:19 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 시각 및 300초 신선도 검사 로직과 독립 `schedule: 2-59/5 * * * *` / 보조 `workflow_run` 병존 확인.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 670661.169 ETH**, 거래소 관측 `2026-11-20T10:35:53.809Z` (19:35:53.809 KST), 수집 `10:35:53.844908Z`, 내부 `status=VERIFIED`. 직전 18:15 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- 최신 [#44720572140](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44720572140) (10:35:45 UTC), [#44719879407](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44719879407) (10:30:57 UTC) 모두 **보조 `workflow_run` success**. 양쪽 jobs API에서 API 수집, 신선도 검사, JSON 커밋 단계 success 확인. 이는 독립 `schedule` 5분 간격 2회 연속 성공 증거가 아니며, 단계 success 자체가 신규 커밋의 증명은 아님.
- **미검증:** 독립 예약 인접 2회 연속 성공, 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 18:19 KST
- 직전 17:17 KST 체크포인트를 먼저 읽고 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 681066.598 ETH**, 거래소 관측 `2026-11-20T09:15:51.064Z` (18:15:51.064 KST), 수집 `09:15:51.148244Z`, 내부 `status=VERIFIED`. 이전 17:15 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- 최신 OKX 실행 [#44709213606](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44709213606) (09:15:44 UTC), [#44708515116](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44708515116) (09:10:49 UTC), [#44707784739](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44707784739) (09:05:42 UTC) 모두 `workflow_run` success. 독립 `schedule` 연속 성공 증거가 아님. 이번 조회의 최근 전체 실행 첫 페이지에는 `schedule`이 없음.
- 별도 OKX 원시 HTTP 응답 대조, 최신 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 실측 반영, 독립 예약 5분 간격 2회 연속 성공은 여전히 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 17:17 KST
- 직전 16:31 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 관측시각 및 300초 신선도 검증 코드 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 682526.503 ETH**, 거래소 관측 `2026-11-20T08:15:52.512Z` (17:15:52.512 KST), 수집 `08:15:52.566406Z`, 내부 `status=VERIFIED`. 직전 16:31 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- 최근 보조 `workflow_run` [#44701126119](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44701126119) (08:15:43 UTC), [#44700487813](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44700487813) (08:10:49 UTC) 모두 success. 두 실행의 jobs API에서 수집·신선도 검증·JSON 커밋 단계 success 확인. 저장 단계 success는 신규 커밋 발생과 동일하지 않음.
- 최신 전체 `event=schedule` 목록에서 OKX 독립 예약 성공 [#44649661514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44649661514) (00:55:14 UTC)와 [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (전날 18:35:53 UTC) 확인. **5분 간격 독립 예약 실행 2회 연속 성공 미입증**. 펀딩비 및 선물 CVD의 별도 schedule 성공은 OI 검증으로 대체하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 16:31 KST
- 직전 15:52 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. collector는 OKX 공개 API `ETH-USDT-SWAP` 단일 계약의 `oiCcy`(ETH), 응답 code=0, 거래소 관측시각 및 300초 신선도를 검사. 워크플로에 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 689845.432 ETH**, 거래소 관측 `2026-11-20T07:31:01.020Z` (16:31:01.020 KST), 수집 `07:31:01.094681Z`, 내부 `status=VERIFIED`, blob SHA `a0e13464ca229fd6c9e3c2809989d7dd4e15cbce`. 직전 15:50 관측보다 갱신. Binance OI나 전체 시장 OI 아님.
- 최근 OKX [#44695516944](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44695516944) (07:30:53 UTC) 및 [#44694878577](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44694878577) (07:25:39 UTC) 모두 `workflow_run` success. 보조 실행의 연속 성공이며 독립 예약 연속 성공으로 간주하지 않음.
- 최근 `event=schedule` 목록의 OKX 독립 예약 성공 [#44649661514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44649661514) (00:55:14 UTC), [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (전날 18:35:53 UTC). **인접한 5분 간격 독립 예약 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 수집기 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 15:52 KST
- 직전 14:31 KST 체크포인트 확인 후 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기에서 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도 검증을 확인. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 691168.724 ETH**, 관측 `2026-11-20T06:50:51.367000+00:00` (15:50:51.367 KST), 수집 `2026-11-20T06:50:51.441390+00:00`, 내부 `status=VERIFIED`, blob SHA `f55cca968e262011f2d54b8348a52584c3db3184`. 직전 14:31 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- 최근 보조 `workflow_run` [#44690677177](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44690677177) (06:50:44 UTC), [#44690088755](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44690088755) (06:45:44 UTC), [#44689492931](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44689492931) (06:40:43 UTC) 모두 success. 독립 예약 2회 연속 성공의 증거가 아님.
- 최근 `event=schedule` 100건에서 OKX 독립 예약 성공 [#44649661514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44649661514) (00:55:14 UTC), [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (전날 18:35:53 UTC) 확인. **5분 간격 독립 예약 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 원문 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 14:31 KST
- 직전 13:51 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API `ETH-USDT-SWAP` 단일 계약의 `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도 검사 코드 유지. 워크플로 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 692026.028 ETH**, 거래소 관측 `2026-11-20T05:31:07.009Z` (14:31:07.009 KST), 수집 `05:31:07.083906Z`, 내부 `status=VERIFIED`. 직전 13:50:54.601 KST 대비 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#44681534836](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44681534836) (05:31:01 UTC), [#44680958996](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44680958996) (05:25:43 UTC) 모두 success; jobs API에서 API 수집·신선도 검사·JSON 저장 단계 success. 저장 단계 success는 SKIP 가능성이 있으므로 신규 저장과 동일시하지 않음.
- 최근 `event=schedule` 목록의 OKX OI 독립 성공은 [#44649661514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44649661514) (00:55:14 UTC), [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (전날 18:35:53 UTC). **인접 5분 간격 독립 예약 2회 연속 성공 미입증**. 다른 펀딩·선물 CVD 워크플로의 schedule 성공은 OI 게이트 증거로 대체하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 실행 원문 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED와 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 13:51 KST
- 직전 12:49 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API의 단일 `ETH-USDT-SWAP` `oiCcy`(ETH), 거래소 관측시각, 300초 신선도를 검사. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 691748.561 ETH**, 거래소 관측 `2026-11-20T04:50:54.601Z` (13:50:54.601 KST), 수집 `04:50:54.653606Z`, 내부 `status=VERIFIED`. 직전 12:45 관측 이후 갱신. Binance OI나 전체 시장 OI가 아님.
- 최근 Actions 목록에서 [#44677094560](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44677094560) (04:50:46 UTC), [#44676553509](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44676553509) (04:45:46 UTC), [#44676012076](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44676012076) (04:40:46 UTC) 모두 **보조 `workflow_run` success**. 이들 성공은 독립 `schedule` 인접 2회 연속 성공 증거가 아님.
- 이번 점검에서는 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영을 입증하지 못함. 독립 `schedule` 5분 간격 2회 연속 성공 역시 미입증. 내부 VERIFIED 및 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 12:49 KST
- 직전 11:43 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집 코드는 OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 관측시각과 300초 신선도를 검증하며 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 684062.037 ETH**, 거래소 관측 `2026-11-20T03:45:51.596Z` (12:45:51.596 KST), 수집 `03:45:51.652197Z`, 내부 `status=VERIFIED`. 이전 11:40 관측보다 갱신. Binance OI나 시장 전체 OI가 아님.
- 최근 보조 `workflow_run` [#44669890632](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44669890632) (03:45:43 UTC) 및 [#44669346279](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44669346279) (03:40:45 UTC) success. 최신 실행 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 이들은 독립 예약 실행이 아님.
- 최근 100개 `event=schedule` 목록에서 OKX 독립 예약 성공은 [#44649661514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44649661514) (00:55:14 UTC), [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (전날 18:35:53 UTC). **5분 간격 독립 schedule 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 이번 점검에서 미검증. collector 내부 VERIFIED와 jobs 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 11:43 KST
- 최신 10:18 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_latest.json`과 `.github/workflows/eth-oi-okx.yml` 직접 조회. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 686921.281 ETH**, 관측 `2026-11-20T02:40:54.823Z` (11:40:54.823 KST), 수집 `02:40:54.874313Z`, 내부 `status=VERIFIED`. 직전 10:15 관측보다 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 보조 `workflow_run` [#44662506567](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44662506567) (02:40:47 UTC), [#44661913748](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44661913748) (02:35:42 UTC) success. 각 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 그러나 이는 독립 예약 2회 연속 성공 증거가 아님.
- 최근 100개 `event=schedule` 조회에서 OKX 독립 예약 성공은 #44649661514 (00:55:14 UTC) 및 #44589494460 (전날 18:35:53 UTC) 등으로, 인접 5분 간격 2회 연속 성공 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. collector 내부 VERIFIED와 단계 success만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 10:18 KST
- 직전 체크포인트 확인 후 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 681165.082 ETH**, 관측 `2026-11-20T01:15:51.511Z` (10:15:51.511 KST), 수집 `01:15:51.602933Z`, 내부 `status=VERIFIED`, blob SHA `c8b8fdc9d153a8fb4b4ad62dcbe64e200cc969f5`. 직전 09:15 관측 이후 갱신. Binance 또는 전체 시장 OI가 아님.
- 보조 `workflow_run` [#44652296678](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44652296678) (01:15:45 UTC) 및 [#44651667641](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44651667641) (01:10:52 UTC) success. 두 실행 jobs API에서 API 수집, 신선도 검사, JSON 저장 단계 success 확인. 독립 `schedule` [#44649661514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44649661514) (00:55:14 UTC) success 및 동일 단계 성공 확인. 이전 독립 schedule #44589494460 (전날 18:35:53 UTC)과 약 6시간 19분 간격; **5분 간격 독립 예약 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 직접 대조, 실행 stdout↔저장 JSON 전체 바이트 SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 단계 success나 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 09:17 KST
- 직전 08:44 KST 체크포인트를 먼저 확인한 뒤 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. collector는 OKX 공개 API의 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- 최신 main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 678046.161 ETH**, 관측 `2026-11-20T00:15:49.829Z` (09:15:49.829 KST), 수집 `00:15:49.908729Z`, 내부 `status=VERIFIED`, blob SHA `ebe7b621707e2eca7f5c3eb6a4cf5ecddafc16ca`. 이전 08:40 관측보다 갱신. Binance OI 또는 전체 시장 OI가 아님.
- OKX Actions [#44644418876](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44644418876) (00:15:43 UTC), [#44643733397](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44643733397) (00:10:46 UTC)는 모두 **보조 `workflow_run` success**. 두 jobs API에서 API 수집, 신선도 검사, JSON 저장 단계 success 확인. 독립 예약 2회 연속 성공의 증거로 인정하지 않음.
- 최근 `event=schedule` 목록에서 OKX 독립 예약 실행은 [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (11/19 18:35:53 UTC) 이후 인접 5분 성공 2회가 확인되지 않음. 최근 100개 중 11/20 00:15 UTC까지 OKX 독립 예약 인접 성공 미입증.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 08:44 KST
- 최신 상태 문서를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. collector는 OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도를 검사. 워크플로에 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- 최신 main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 674805.521 ETH**, 관측 `2026-11-19T23:40:51.380Z` (08:40:51.380 KST), 수집 `23:40:51.476491Z`, 내부 `status=VERIFIED`, blob SHA `357af166b5bc4c5c37d9ac40f30ed9b40a93a592`. 직전 07:20 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- 최근 OKX Actions [#44639662963](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44639662963) (23:40:44 UTC), [#44638970909](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44638970909) (23:35:40 UTC) 모두 **보조 `workflow_run` success**. 두 jobs API에서 API 수집, 신선도 검사, JSON 커밋 단계 success 확인. 독립 `schedule` 인접 2회 연속 성공 증거로 인정하지 않음.
- 미검증: 독립 예약 실행 5분 간격 2회 연속 성공, 별도 OKX 원시 HTTP 응답 직접 교차대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 07:21 KST
- 최신 06:29 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. 수집기는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도 검증을 구현하며 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main 최신 저장 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 673980.733 ETH**, 관측 `2026-11-19T22:20:55.930Z` (07:20:55.930 KST), 수집 `22:20:55.991406Z`, 내부 `status=VERIFIED`, blob SHA `419005b2706582dd87268a91142635e97c318f6b`. 직전 06:25 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- GitHub Actions [#44627735347](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44627735347) (22:20:47 UTC), [#44626921675](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44626921675) (22:15:47 UTC), [#44626078920](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44626078920) (22:10:46 UTC)는 모두 `workflow_run` success. 독립 예약 연속 성공 증거가 아님.
- GitHub Actions `event=schedule` 최근 100건 중 OKX 독립 예약 성공은 [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (18:35:53 UTC), [#44496406941](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44496406941) (09:26:18 UTC). **5분 간격 인접 독립 schedule 2회 연속 성공 미입증**.
- 이번 회차 별도 OKX 원시 HTTP 응답 직접 교차검증, 실행 원문 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과를 의미하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번에는 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 06:29 KST
- 직전 05:37 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 상품의 `oiCcy`(ETH), 응답 `code=0`, 거래소 시각, 300초 신선도 검사를 구현. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 저장 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 673154.444 ETH**, 관측 `2026-11-19T21:25:56.036Z` (06:25:56.036 KST), 수집 `21:25:56.124256Z`, 내부 `status=VERIFIED`, blob SHA `4400c24be6e0b0061d8ec740275b6d90a84dd55e`. 직전 05:35 관측 이후 갱신됨. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions [#44618682953](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44618682953) (21:25:50 UTC), [#44617835514](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44617835514) (21:20:52 UTC), [#44616990130](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44616990130) (21:15:49 UTC)는 모두 **보조 `workflow_run` success**. 인접 보조 실행을 독립 예약 성공으로 오인하지 않음.
- 최근 100건 `event=schedule` 목록에서 OKX 독립 성공 [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (18:35:53 UTC), [#44496406941](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44496406941) (09:26:18 UTC) 확인. **독립 schedule 5분 간격 2회 연속 성공 미입증**.
- 이번 회차 별도 OKX 원시 HTTP 응답 직접 대조, 실행 원문 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 `VERIFIED`는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 05:37 KST
- 직전 04:25 KST 체크포인트를 먼저 읽고 OI 전체 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도를 검증. 워크플로에는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON 실측: **OKX ETH-USDT-SWAP 단일 거래소 OI 680527.384 ETH**, 거래소 관측 `2026-11-19T20:35:55.646Z` (05:35:55.646 KST), 수집 `20:35:55.696774Z`, 내부 `status=VERIFIED`. 이전 04:21 KST 관측보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- 최근 OKX 실행 [#44610276013](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44610276013) (20:35:46 UTC), [#44609446622](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44609446622) (20:30:56 UTC) 모두 **보조 `workflow_run` success**. 연속 보조 실행은 확인되지만 독립 예약 연속 성공으로 간주하지 않음.
- 최근 조회된 `event=schedule` OKX 독립 실행은 [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (18:35:53 UTC), [#44496406941](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44496406941) (09:26:18 UTC) 성공. **5분 간격 독립 예약 2회 연속 성공 미입증**. GitHub 예약 실행 지연/누락 가능성은 남아 있음.
- 이번 점검에서 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 원문 로그↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 수집기 내부 `VERIFIED`만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 04:25 KST
- 직전 03:45 KST 체크포인트를 먼저 읽고 OI 전체 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 조회. OKX 공개 API의 `ETH-USDT-SWAP` 단일 종목 `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도 검증 로직 확인. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON 최신 실측: **OKX ETH-USDT-SWAP 단일 거래소 OI 680789.583 ETH**, 거래소 관측 `2026-11-19T19:21:21.007Z` (04:21:21.007 KST), 수집 `19:21:21.061186Z`, 내부 `status=VERIFIED`. 이전 03:41 KST 관측보다 갱신됨. Binance OI 또는 시장 전체 OI가 아님.
- GitHub Actions [#44597383616](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44597383616) (19:21 UTC), [#44596471006](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44596471006) (19:15 UTC) 모두 **보조 `workflow_run` success**. jobs API에서 수집·신선도 검증·JSON 커밋 단계 각각 success 확인. 다만 단계 success는 실제 신규 저장 여부 및 로그↔저장 JSON 전체 바이트 일치까지 보장하지 않음.
- 전체 `event=schedule` 목록의 최근 OKX 독립 예약 성공은 [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (18:35:53 UTC)이며 jobs 단계 모두 success. 이전 OKX 독립 예약 성공은 [#44496406941](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44496406941) (09:26 UTC). **5분 간격 인접 독립 예약 실행 2회 연속 성공은 미입증**. 19:08 UTC `Schedule Test` 성공은 OKX 실행으로 간주하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영은 미검증. 내부 `VERIFIED`만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 03:45 KST
- 최신 02:44 KST 체크포인트를 먼저 읽고 OI만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 관측시각·300초 신선도 검증 코드 확인. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 683266.807 ETH**, 거래소 관측 `2026-11-19T18:41:09.073Z` (03:41:09.073 KST), 수집 `18:41:09.163368Z`, blob SHA `b45f9cfc1b3f21f501860d66e1d1ddedf902a1e5`. 직전 02:40:58 KST 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- Actions 최신 목록에서 독립 `schedule` 성공 [#44589494460](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589494460) (18:35:53 UTC) **1건 확인**. 인접 독립 schedule 2회 연속 성공은 미입증. 보조 `workflow_run` [#44590372674](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44590372674) (18:40:53 UTC) 및 [#44589464634](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44589464634) (18:35:42 UTC) success. 18:45:48 UTC 보조 실행 #44591225584는 조회 당시 결론 미확정.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 `VERIFIED`는 전체 게이트 통과 증거가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 02:44 KST
- 최신 01:17 KST 체크포인트를 먼저 확인한 뒤 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`는 OKX 공개 API `ETH-USDT-SWAP` 단일 종목 `oiCcy`(ETH), 응답 `code=0`, 거래소 시각과 300초 신선도 검사를 수행함. `.github/workflows/eth-oi-okx.yml`에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main `eth_oi_okx_latest.json`: **OKX 단일 거래소 ETH-USDT-SWAP OI 690236.480 ETH**, 관측 `2026-11-19T17:40:58.147Z` (02:40:58.147 KST), 수집 `17:40:58.230412Z`, 내부 `status=VERIFIED`. 이전 01:15:59 KST보다 관측시각 진전. Binance OI나 시장 전체 OI 아님.
- Actions 최근 목록의 OKX [#44579773166](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44579773166) (17:40:51 UTC), [#44578870203](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44578870203) (17:35:45 UTC) 및 [#44577991218](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44577991218) (17:30:56 UTC)는 모두 `workflow_run` success. 이는 보조 실행의 연속 성공이지 독립 `schedule` 5분 간격 2회 연속 성공 증거가 아님.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서에 최신 OI 실측 반영은 미검증. JSON의 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 01:17 KST
- 직전 00:22 KST 체크포인트를 먼저 확인한 뒤 OI 선행 게이트를 재점검. `eth_oi_okx_live.py`의 OKX 공개 API 단일 `ETH-USDT-SWAP` `oiCcy`(ETH), 응답 `code=0`, 거래소 관측시각 및 300초 신선도 검증 코드 확인. `.github/workflows/eth-oi-okx.yml`의 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존 확인.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 711483.076 ETH**, 거래소 관측 `2026-11-19T16:15:59.308Z` (2026-11-20 01:15:59.308 KST), 수집 `16:15:59.392022Z`, 내부 `status=VERIFIED`. 직전 00:20:59 KST 관측 이후 갱신. Binance OI나 시장 전체 OI 아님.
- Actions 전체 최신 목록의 OKX OI [#44564086703](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44564086703) (16:15:48 UTC), [#44563147948](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44563147948) (16:10:49 UTC), [#44562195831](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44562195831) (16:05:46 UTC) 모두 `workflow_run` success. 약 5분 간격 보조 실행은 확인되나 **독립 schedule 2회 연속 성공은 미입증**. 별도로 펀딩 및 선물 CVD 후보 워크플로의 실행 흔적도 목록에 존재하지만 OI 전체 게이트 통과 또는 해당 지표의 보고서 실측 복구 완료 증거로 인정하지 않으며 이 단계에서는 수정·승격하지 않음.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-20 00:22 KST
- 직전 2026-11-19 23:26 KST 체크포인트를 먼저 읽고 OI 전체 게이트만 재검증. main 수집기 `eth_oi_okx_live.py`는 OKX 공개 API `ETH-USDT-SWAP` 단일 행의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도를 검증. 워크플로 `.github/workflows/eth-oi-okx.yml`에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 716554.594 ETH**, 관측 `2026-11-19T15:20:59.557000+00:00` (2026-11-20 00:20:59.557 KST), 수집 `2026-11-19T15:20:59.674062+00:00`, 내부 `status=VERIFIED`, blob SHA `1b1dda805bdd46c47f1e79b74b870c3cc91df9ee`. 이전 23:25 KST 관측보다 갱신. Binance OI나 전체 시장 OI가 아님.
- Actions 전체 최신 실행 목록: [#44553754152](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44553754152) (15:20:52 UTC) 및 [#44552799083](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44552799083) (15:15:48 UTC) 모두 OKX OI **보조 `workflow_run` success**. 이 둘은 독립 `schedule` 5분 간격 2회 연속 성공 증거가 아님. 이번 조회의 최신 실행 목록에는 인접 독립 예약 성공 2회가 확인되지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 이번 실행 원문 로그↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 수집기 내부 VERIFIED만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 23:26 KST
- 최신 22:18 KST 체크포인트를 먼저 확인하고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 수집 코드는 OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도 검증을 유지. 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 병행.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 718831.707 ETH**, 거래소 관측 `2026-11-19T14:25:42.797Z` (23:25:42.797 KST), 수집 `14:25:42.901974Z`, 내부 `status=VERIFIED`, blob SHA `e8c20b3fec67f59b53616bb16c583e00b5b39462`. 직전 22:15 관측 이후 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 최신 OKX Actions [#44543605137](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44543605137) (14:25:35 UTC), [#44542716069](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44542716069) (14:20:44 UTC) 모두 `workflow_run` success. 5분 부근 연속 보조 실행 성공 및 최신 JSON 갱신을 확인했으나, 이것은 독립 예약 성공 2회가 아님.
- 최근 전체 `event=schedule` 목록에서 최신 OKX 독립 예약 성공은 [#44496406941](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44496406941) (09:26:18 UTC), 이전 [#44437128461](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44437128461) (01:28:12 UTC). **독립 `schedule` 5분 간격 인접 2회 성공 미입증**. 다른 워크플로의 예약 성공과 구분함.
- 이번 회차 별도 OKX 원시 HTTP 응답 본문 교차검증, 최신 job 로그↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 22:18 KST
- 직전 21:20 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py` 및 `.github/workflows/eth-oi-okx.yml` 확인: OKX 공개 API ETH-USDT-SWAP 단일 거래소 `oiCcy`(ETH), `code=0`, 300초 신선도 검증, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 716944.253 ETH**, 거래소 관측 `2026-11-19T13:15:52.192000+00:00` (22:15:52.192 KST), 수집 `2026-11-19T13:15:52.288391+00:00`, 내부 `status=VERIFIED`, blob SHA `72a7c987a75db87d64299b96a5b1aae82dd7e9b3`. 직전 21:15 관측보다 갱신. Binance OI 또는 전체 시장 OI가 아님.
- GitHub Actions 전체 `event=schedule` 최신 목록에서 OKX 독립 예약 성공 [#44496406941](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44496406941) (09:26:18 UTC), 그 이전 [#44437128461](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44437128461) (01:28:12 UTC). 인접한 독립 예약 5분 간격 2회 연속 성공은 여전히 미입증. 다른 워크플로의 예약 성공 및 보조 workflow_run 성공을 독립 OKX 예약으로 혼동하지 않음.
- 이번 점검은 수집 코드·워크플로·저장 JSON 및 Actions 예약 목록 직접 확인에 한정. 별도 OKX 원시 HTTP 응답 대조, 최신 실행 원문 로그↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서 최신 OI 실측 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 21:20 KST
- 최신 21:12 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`은 OKX 공개 API ETH-USDT-SWAP 단일 거래소 `oiCcy`(ETH), `code=0`, 거래소 관측시각·300초 신선도 검사를 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 717645.027 ETH**, 관측 `2026-11-19T12:15:50.502Z` (21:15:50.502 KST), 수집 `12:15:50.562981Z`, 내부 `status=VERIFIED`, blob SHA `5c05ef25b860d8cac28e8fb4808bebf346b6de2f`. 직전 21:10 관측 이후 갱신; Binance OI 또는 전체 시장 OI가 아님.
- 보조 `workflow_run` [#44522232299](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44522232299) (12:15:42 UTC)와 [#44521474357](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44521474357) (12:10:47 UTC) 모두 success. 최신 실행 job #135553504952의 API 수집·신선도 검사·JSON 커밋 단계 success 및 원문 로그의 OI/관측·수집시각과 main JSON 값 일치, `STORED: verified OKX OI observation committed to main` 확인. 전체 바이트 SHA 비교는 수행하지 않음.
- `event=schedule` 최근 100건 중 OKX 독립 예약 성공 최신 [#44496406941](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44496406941) (09:26:18 UTC), 이전 [#44437128461](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44437128461) (01:28:12 UTC). **5분 간격 독립 예약 인접 2회 성공 미입증**. 보조 실행 연속 성공과 혼동하지 않음.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 21:12 KST
- 19:42 KST 최신 체크포인트를 먼저 확인하고 OI 게이트만 점검. main의 수집기 `eth_oi_okx_live.py`, 워크플로 `.github/workflows/eth-oi-okx.yml`, 저장 `eth_oi_okx_latest.json`을 재조회. OKX 공개 API `ETH-USDT-SWAP` 단일 거래소 `oiCcy`(ETH), `code=0`, 300초 신선도 검증 코드 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 717357.630 ETH**, 관측 `2026-11-19T12:10:54.074Z` (21:10:54.074 KST), 수집 `12:10:54.177003Z`, 내부 `status=VERIFIED`, blob SHA `d38578ee90ca7d44c3119cb7af8ab1a02c3918bf`. 직전 19:40 관측보다 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 보조 `workflow_run` [#44521474357](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44521474357) (12:10:47 UTC) 및 [#44520676406](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44520676406) (12:05:40 UTC) 모두 success. 각각 jobs API의 수집·신선도 검사·JSON 커밋 단계 success 확인. 단계 성공만으로 실제 신규 커밋 또는 출력과 저장 바이트 SHA 일치까지 단정하지 않음.
- 전체 `event=schedule` 최근 100건에서 OKX 독립 예약 성공 [#44496406941](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44496406941) (09:26:18 UTC), 이전 [#44437128461](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44437128461) (01:28:12 UTC). **독립 예약 인접 5분 2회 연속 성공 미입증**. 보조 실행 성공과 혼동하지 않음.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영 미검증. 수집기 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 19:42 KST
- 최신 18:22 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. OKX 공개 API `ETH-USDT-SWAP` 단일 거래소 `oiCcy`(ETH), code=0·300초 신선도 검사 로직과 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존 확인.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 719339.954 ETH**, 관측 `2026-11-19T10:40:52.278Z` (19:40:52.278 KST), 수집 `10:40:52.355745Z`, 내부 `status=VERIFIED`. 직전 18:20 관측보다 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 보조 `workflow_run` [#44507883372](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44507883372) (10:40:45 UTC) 및 [#44507103628](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44507103628) (10:35:36 UTC) 모두 success. 두 실행의 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 두 실행 모두 독립 `schedule`이 아니며 단계 success는 개별 신규 커밋의 증거와 구별.
- **미검증:** 독립 `schedule`의 5분 간격 인접 2회 연속 성공, 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번 변경은 상태 문서에 한정하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 18:22 KST
- 최신 17:18 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), 응답 code=0·300초 신선도 검사 로직 및 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존 확인.
- main JSON **OKX ETH-USDT-SWAP 단일 거래소 OI 715072.266 ETH**, 거래소 관측 `2026-11-19T09:20:50.413Z` (18:20:50.413 KST), 수집 `09:20:50.500079Z`, 내부 `status=VERIFIED`, blob SHA `8f6644440093ab0eb512935f002e1901b0cd2b0f`. 직전 17:15 관측 이후 갱신. Binance OI나 시장 전체 OI 아님.
- 보조 `workflow_run` [#44495550665](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44495550665) (09:20:43 UTC) 및 [#44494780417](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44494780417) (09:15:42 UTC) 모두 success. Jobs API에서 두 실행의 API 수집·신선도 검증·JSON 저장 단계 success 확인. 단계 성공은 개별 신규 커밋 증거와 구분.
- 전체 `event=schedule` 최근 40건 중 OKX 독립 예약 성공 최신 [#44437128461](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44437128461) (01:28:12 UTC), 이전 [#44381683375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381683375) (전날 19:33:08 UTC). 독립 schedule 5분 간격 인접 2회 연속 성공 미입증. 다른 워크플로의 schedule 실행과 혼동하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 여전히 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번 변경은 상태 문서에 한정; 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 17:18 KST
- 16:44 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main 수집기 및 워크플로의 OKX 단일 `ETH-USDT-SWAP` 공개 API, 300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 구성을 재확인.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 713064.890 ETH**, 관측 `2026-11-19T08:15:49.913Z` (17:15:49.913 KST), 수집 `08:15:50.022275Z`, 내부 `status=VERIFIED`. 직전 16:40 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- 보조 `workflow_run` [#44486109987](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44486109987) (08:15:43 UTC), [#44485416917](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44485416917) (08:10:43 UTC) 모두 success. Jobs의 API 수집·신선도·JSON 저장 단계 성공 확인. 두 실행 모두 독립 `schedule`이 아니므로 독립 예약 인접 2회 성공 증거가 아님.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 16:44 KST
- 16:10 KST 최신 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도 검증 로직 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 708384.781 ETH**, 관측 `2026-11-19T07:40:57.232Z` (16:40:57.232 KST), 수집 `07:40:57.327643Z`, 내부 `status=VERIFIED`, blob SHA `da7c2f278bfe892fae74ca3560e23b2d20c8ee65`. 16:05 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#44481459263](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44481459263) (07:40:43 UTC) 및 [#44480823327](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44480823327) (07:35:42 UTC) 모두 success. 두 실행의 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 이는 독립 `schedule` 성공 증거가 아니며, 단계 success만으로 개별 신규 커밋을 확정하지 않음.
- 독립 `schedule`의 인접 5분 2회 연속 성공, 별도 OKX 원시 HTTP 본문 직접 대조, 최신 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 16:10 KST
- 직전 14:25 KST 체크포인트를 먼저 확인하고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API 단일 `ETH-USDT-SWAP` `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도 검증 로직 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 705481.810 ETH**, 관측 `2026-11-19T07:05:56.290000+00:00` (16:05:56.290 KST), 수집 `07:05:56.343465Z`, 내부 `status=VERIFIED`. 14:20 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#44476979430](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44476979430) (07:05:48 UTC) 및 [#44476376206](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44476376206) (07:01:00 UTC) 모두 success. 각 jobs API에서 API 수집·신선도 검사·JSON 저장 단계 success 확인. 최신 07:10:42 UTC 보조 실행 #44477601034는 조회 당시 진행 중이므로 성공으로 간주하지 않음.
- 독립 `schedule`의 인접 5분 2회 연속 성공은 이번 조회에서 확인되지 않음. 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증. collector 내부 VERIFIED와 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 14:25 KST
- 직전 13:22 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도 검증 로직 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 699559.431 ETH**, 관측 `2026-11-19T05:20:56.158Z` (14:20:56.158 KST), 수집 `05:20:56.242715Z`, 내부 `status=VERIFIED`. 직전 13:20 관측보다 갱신됨. Binance OI 또는 시장 전체 OI 아님.
- 보조 `workflow_run` [#44464523795](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44464523795) (05:20:47 UTC) 및 [#44463944242](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44463944242) (05:15:44 UTC) 모두 success. 양쪽 jobs에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 최신 실행 job 원문 로그에서 관측시각·OI·USD·수집시각이 main JSON과 일치하며 `STORED: verified OKX OI observation committed to main` 출력 확인. 이는 별도 API 원시 HTTP 본문 또는 전체 바이트 SHA 대조가 아님.
- 전체 `event=schedule` 최근 100건 중 OKX 독립 예약 성공 최신 [#44437128461](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44437128461) (01:28:12 UTC), 이전 [#44381683375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381683375) (전날 19:33:08 UTC). 약 5시간 55분 간격으로 **독립 schedule 인접 5분 2회 연속 성공 미입증**.
- 미검증: 별도 OKX 원시 HTTP 응답 본문 직접 대조, job stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. 수집기 내부 VERIFIED와 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 13:22 KST
- 직전 12:30 KST 체크포인트를 먼저 확인하고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기는 OKX 공개 API의 `ETH-USDT-SWAP` 단일 종목 `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도 검사 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 692677.716 ETH**, 관측 `2026-11-19T04:20:49.641000+00:00` (13:20:49.641 KST), 수집 `04:20:49.723315+00:00`, 내부 `status=VERIFIED`, blob SHA `b07616bdf4d067a51cff3d84c9e5e4bf5b4ae98d`. 직전 12:25 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 최근 보조 `workflow_run` [#44457670515](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44457670515) (04:20:43 UTC), [#44457114996](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44457114996) (04:15:54 UTC) 모두 success. 각 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 다만 단계 성공만으로 해당 실행의 신규 저장 커밋이나 전체 바이트 SHA 일치를 확정하지 않음.
- 최근 전체 `event=schedule` 100건 중 OKX 독립 예약 성공 최신 [#44437128461](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44437128461) (01:28:12 UTC), 이전 [#44381683375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381683375) (11/18 19:33:08 UTC). 약 5시간 55분 간격으로 **독립 schedule 인접 5분 2회 연속 성공 미입증**.
- 미검증: 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. 호출 규칙의 OKX 참조 지침만으로 완성 보고서 반영을 인정하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 12:30 KST
- 직전 11:36 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 재조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 종목의 `oiCcy`(ETH), 거래소 관측시각과 300초 신선도 검사 유지. 워크플로의 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 설정 유지.
- main JSON 실측: **OKX ETH-USDT-SWAP 단일 거래소 OI 692178.554 ETH**, 관측 `2026-11-19T03:25:49.148Z` (12:25:49.148 KST), 수집 `03:25:49.199079Z`, 내부 `status=VERIFIED`, blob SHA `2efcd3b20337edb03c1d79520b9f6281ebd6901c`. 직전 11:35 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 최근 보조 `workflow_run` [#44451350553](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44451350553) (03:25:41 UTC) 및 [#44450778276](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44450778276) (03:20:46 UTC) 모두 success. 각 jobs API에서 수집·신선도 검사·JSON 저장 단계 success 확인. 03:30:51 UTC [#44451956195](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44451956195)는 조회 당시 진행 중이므로 성공으로 간주하지 않음.
- 최근 전체 `event=schedule` 100건 중 OKX 독립 예약 성공 최신 [#44437128461](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44437128461) (01:28:12 UTC), 이전 [#44381683375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381683375) (11/18 19:33:08 UTC). 약 5시간 55분 간격이므로 **독립 schedule의 5분 간격 인접 2회 연속 성공은 미입증**.
- 미검증: 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영. collector 내부 VERIFIED와 jobs success만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 11:36 KST
- 최신 10:43 KST 체크포인트를 먼저 읽고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- 최신 main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 688403.045 ETH**, 거래소 관측 `2026-11-19T02:35:56.031Z` (11:35:56.031 KST), 수집 `02:35:56.090298Z`, 내부 `status=VERIFIED`, blob SHA `cbb1e5867278f567039f86df175730477a6f7326`. 직전 10:40 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- 최신 보조 `workflow_run` [#44445459585](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44445459585) (02:35:43 UTC), [#44444865159](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44444865159) (02:30:49 UTC) 모두 success. jobs API에서 각각 수집·신선도 검사·JSON 저장 단계 success 확인. 단계 성공만으로 신규 저장 커밋 또는 전체 바이트 SHA 일치를 확정하지 않음.
- 최근 전체 `event=schedule` 100건 중 OKX 독립 예약 성공 최신 [#44437128461](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44437128461) (01:28:12 UTC), 이전 [#44381683375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381683375) (11/18 19:33:08 UTC). 약 5시간 55분 간격으로 **독립 schedule 인접 5분 2회 연속 성공은 미입증**.
- 미검증: 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 10:43 KST
- 직전 10:08 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `.github/workflows/eth-oi-okx.yml`에 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`이 병존함을 재확인.
- main 최신 `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 687735.750 ETH**, 거래소 관측 `2026-11-19T01:40:54.357Z` (10:40:54.357 KST), 수집 `01:40:54.434419Z`, 내부 `status=VERIFIED`. 10:05 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- [#44438707170](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44438707170) (01:40:47 UTC), [#44438069146](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44438069146) (01:35:37 UTC) 모두 **보조 `workflow_run` success**. 두 실행 jobs API에서 API 수집·신선도 검증·JSON 저장 단계 success 확인. 단계 success는 각 실행에서 실제 신규 커밋 발생을 보장하지 않음.
- 이번 점검에서는 **독립 `schedule` 인접 2회 연속 성공 미입증**, 별도 OKX 원시 HTTP 응답 본문 대조 미검증, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조 미검증, 완성 ETH ESI 2.0 보고서의 실측 OI 반영 미검증. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 10:08 KST
- 직전 08:41 KST 체크포인트를 먼저 확인한 후 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 689389.865 ETH**, 거래소 관측 `2026-11-19T01:05:53.221Z` (10:05:53.221 KST), 수집 `01:05:53.274627Z`, 내부 `status=VERIFIED`, blob SHA `fa13478e5c13b6653dafaa358c8a00bf7e2f9b41`. 이전 08:40 관측보다 진전. Binance OI나 시장 전체 OI가 아님.
- 보조 `workflow_run` [#44434228903](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44434228903) (01:05:38 UTC), [#44433600225](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44433600225) (01:00:59 UTC) 모두 success. 각 jobs API에서 수집·신선도 검사·JSON 저장 단계 success 확인. 최신 실행 **원문 job 로그**에서 `69b0ab7` 커밋을 main에 push하고 `STORED`를 출력한 사실도 확인. 단계 성공만이 아닌 실제 신규 저장 커밋 확인 진척.
- 최근 `event=schedule` 목록에서 OKX 독립 예약 성공 최신 [#44381683375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381683375) (11/18 19:33:08 UTC), 이전 [#44295145521](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44295145521) (11:29:24 UTC). 약 8시간 4분 간격. **5분 간격 독립 schedule 인접 2회 연속 성공은 여전히 미입증**.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 stdout과 저장 JSON의 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 08:41 KST
- 최신 07:48 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API ETH-USDT-SWAP의 `oiCcy`(ETH), 관측시각, 300초 신선도 검사를 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- 최신 main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 690731.361 ETH**, 거래소 관측 `2026-11-18T23:40:52.654Z` (08:40:52.654 KST), 수집 `23:40:52.761705Z`, 내부 `status=VERIFIED`, blob SHA `8d1c9fb355e7135c9334f13c3e9384b0b3afbc4d`. 07:45 관측 이후 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- 최근 보조 `workflow_run` [#44422786753](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44422786753) (23:40:46 UTC) 및 [#44422087688](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44422087688) (23:35:45 UTC) 모두 success. 개별 jobs API에서 수집·신선도 검증·JSON 커밋 단계 success 확인. 저장 단계 success가 반드시 신규 커밋 또는 stdout과 저장 파일의 전체 SHA 일치를 뜻하지는 않음.
- 최근 전체 `event=schedule` 100건에서 OKX 독립 예약 성공 최신 [#44381683375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381683375) (19:33:08 UTC), 이전 [#44295145521](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44295145521) (11:29:24 UTC). 약 8시간 4분 간격이므로 **독립 schedule의 인접 5분 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 VERIFIED는 전체 OI 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 07:48 KST
- 직전 06:51 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 종목의 `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도 검사 로직을 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 693412.819 ETH**, 거래소 관측 `2026-11-18T22:45:49.370Z` (07:45:49.370 KST), 수집 `22:45:49.465014Z`, 내부 `status=VERIFIED`, blob SHA `90a1d5affc3cb5be95ac593545055af0cad9091f`. 이전 06:45 관측 이후 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 최신 보조 `workflow_run` [#44414622674](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44414622674) (22:45:42 UTC), [#44413855411](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44413855411) (22:40:44 UTC) 모두 success. 각 jobs API에서 API 수집, 신선도 검증, JSON 저장 단계 success. 단계 성공은 반드시 신규 커밋이 생겼음을 의미하지 않음.
- 최근 전체 `event=schedule` 100건 중 OKX 독립 예약 성공 최신 [#44381683375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381683375) (19:33:08 UTC), 이전 [#44295145521](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44295145521) (11:29:24 UTC). 약 8시간 간격이므로 **5분 간격 인접 독립 schedule 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 직접 교차검증, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 점검에서 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 06:51 KST
- 최신 05:12 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 조회. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main JSON 실측: **OKX ETH-USDT-SWAP 단일 거래소 OI 692996.827 ETH**, 관측 `2026-11-18T21:45:51.817Z` (06:45:51.817 KST), 수집 `21:45:51.903539Z`, 내부 `status=VERIFIED`. 직전 05:10 관측 이후 갱신. Binance OI나 시장 전체 OI가 아님.
- 보조 `workflow_run` [#44405650297](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44405650297) (21:50:48 UTC) 및 [#44404786526](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44404786526) (21:45:45 UTC) success. 두 실행의 jobs API에서 API 수집·신선도 검사·JSON 저장 단계 모두 success. 단계 성공은 실제 신규 커밋을 보장하지 않으며 최신 JSON 관측시각은 21:45 UTC.
- 최근 OKX 실행 5건은 모두 `workflow_run`. 독립 `schedule` 인접 2회 연속 성공은 미입증. 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 05:12 KST
- 최신 04:34 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 695318.493 ETH**, 거래소 관측 `2026-11-18T20:10:56.471Z` (05:10:56.471 KST), 수집 `20:10:56.530206Z`, 내부 `status=VERIFIED`, blob SHA `d2b7c231399b35fc0fbfb108bb18934f010541eb`. 직전 04:33 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 보조 `workflow_run` [#44388258388](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44388258388) (20:10:47 UTC) 및 [#44387353640](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44387353640) (20:05:42 UTC) success. 최신 실행 jobs API에서 수집·신선도 검사·JSON 저장 단계 success 직접 확인. 최근 독립 `schedule` 성공 [#44381683375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381683375) (19:33:08 UTC) 및 이전 [#44295145521](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44295145521) (11:29:24 UTC)은 약 8시간 간격으로, 인접 5분 독립 예약 2회 연속 성공 미입증.
- 별도 실행환경에서 OKX 공개 API 직접 HTTP 호출은 DNS 해석 오류로 실패. 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조 및 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영도 미검증. 내부 VERIFIED와 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 04:34 KST
- 최신 03:31 KST 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 종목의 `oiCcy`(ETH)와 거래소 시각 및 300초 신선도 검사를 구현. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 695348.846 ETH**, 거래소 관측 `2026-11-18T19:33:15.438Z` (04:33:15.438 KST), 수집 `19:33:15.522743Z`, 내부 `status=VERIFIED`, blob SHA `0eba8f2b1f09e07a6217ac1dad19552c6fbdc692`. 03:31 관측보다 갱신됨. Binance OI나 전체 시장 OI가 아님.
- **새로운 진척:** 독립 `schedule` [#44381683375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381683375) (19:33:08 UTC) **success** 확인. jobs API의 수집·신선도·JSON 저장 단계 모두 success. 직전 보조 `workflow_run` [#44381333706](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44381333706) (19:30:53 UTC)도 success. 독립 schedule 성공 1건 추가로 **인접 독립 schedule 2회 연속 성공은 아직 미입증**. 단계 성공만으로 실제 신규 커밋과 전체 SHA 대조를 확정하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 이번 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 03:31 KST
- 직전 02:37 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 조회. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 695100.033 ETH**, 거래소 관측 `2026-11-18T18:31:03.742000+00:00` (03:31:03.742 KST), 수집 `2026-11-18T18:31:03.828649+00:00`, 내부 `status=VERIFIED`. 직전 02:36:11 KST 관측 이후 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 보조 `workflow_run` [#44370544430](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44370544430) (18:30:56 UTC) 및 [#44369585127](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44369585127) (18:25:39 UTC) success. 최신 run jobs API에서 API 수집·신선도 검사·JSON 저장 단계 success. 이는 독립 예약 실행 2회 연속 성공 증거가 아님.
- GitHub 전체 `event=schedule` 최근 100건 재조회: OKX 독립 예약 성공 최신 [#44295145521](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44295145521) (11:29:24 UTC) 및 이전 [#44227117999](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44227117999) (02:58:46 UTC). 인접 5분 독립 schedule 2회 성공 미입증.
- 별도 OKX 원시 HTTP 응답 직접 대조, 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 이번 회차 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출 없음. 상태 문서 외 기존 수집기·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 02:37 KST
- 최신 01:16 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도 검사를 수행. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 690029.687 ETH**, 거래소 관측 `2026-11-18T17:36:11.074Z` (02:36:11.074 KST), 수집 `17:36:11.153362Z`, 내부 `status=VERIFIED`, blob SHA `18db776f8125c5151905628830cf02d76305fc97`. 직전 01:15 관측 이후 갱신. Binance OI나 전체 시장 OI가 아님.
- 최신 보조 `workflow_run` [#44360472680](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44360472680) (17:36:04 UTC), 직전 [#44359564555](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44359564555) (17:31:09 UTC) 모두 success. 최신 run jobs API에서 API 수집·신선도 검사·JSON 저장 단계 success 확인. 최근 조회된 OKX 실행 10건 모두 보조 `workflow_run`이므로 독립 `schedule` 연속 성공과 구분.
- GitHub 전체 `event=schedule` 최근 100건 중 OKX 독립 예약 성공 [#44295145521](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44295145521) (11:29:24 UTC) 및 [#44227117999](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44227117999) (02:58:46 UTC) 확인. 약 8시간 31분 간격으로 **인접 5분 독립 예약 2회 연속 성공은 미입증**.
- 이번 회차 별도 OKX 원시 HTTP 응답 본문 직접 대조, 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED 및 보조 실행 성공만으로 전체 OI 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 01:16 KST
- 직전 01:09 KST 체크포인트를 먼저 읽고 OI 게이트만 점검. main의 `.github/workflows/eth-oi-okx.yml`과 `eth_oi_okx_latest.json`을 재조회. 워크플로에 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 699382.443 ETH**, 거래소 관측 `2026-11-18T16:15:57.574Z` (01:15:57.574 KST), 수집 `16:15:57.627937Z`, 내부 `status=VERIFIED`. 직전 01:05:54.887 KST 관측 이후 갱신. Binance OI나 시장 전체 OI 아님.
- [#44345165812](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44345165812) (16:15:49 UTC), [#44344231104](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44344231104) (16:11:06 UTC) 모두 `workflow_run` success. 최신 실행 jobs API에서 API 수집·신선도 검증·JSON 저장 단계 success 확인. 두 실행 모두 독립 `schedule`이 아니므로 인접 2회 독립 예약 성공은 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 이번 실행 원문 로그↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED 및 성공 단계만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 이외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 01:09 KST
- 직전 00:06 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API `ETH-USDT-SWAP` 단일 종목 `oiCcy`(ETH), `code=0`, 거래소 관측시각·300초 신선도 검사 로직 확인. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 699190.069 ETH**, 관측 `2026-11-18T16:05:54.887Z` (01:05:54.887 KST), 수집 `16:05:54.968268Z`, 내부 `status=VERIFIED`. 직전 00:05 관측 이후 갱신. Binance OI나 전체 시장 OI가 아님.
- [#44343196904](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44343196904) (16:05:47 UTC) 및 [#44342283127](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44342283127) (16:01:08 UTC) 모두 `workflow_run` success. 각 jobs API에서 API 수집·출력 신선도 검사·JSON 저장 단계 success 확인. 최근 12개 OKX 실행 모두 보조 `workflow_run`으로, **독립 schedule 인접 2회 연속 성공은 미입증**. 단계 성공만으로 신규 커밋이나 원문 SHA 일치가 보장되지는 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 이번 실행 로그 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-19 00:06 KST
- 직전 2026-11-18 22:15 KST 체크포인트 선확인. main의 OKX OI JSON과 워크플로 재조회. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존. 
- 최신 main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 692115.610 ETH**, 거래소 관측 `2026-11-18T15:05:55.493Z` (2026-11-19 00:05:55.493 KST), 수집 `15:05:55.606956Z`, 내부 `status=VERIFIED`. 직전 22:15 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- Actions 최신 실행 목록에서 [#44331631402](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44331631402) (15:05:48 UTC), [#44330770089](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44330770089) (15:01:22 UTC) 모두 `workflow_run` success 확인. 보조 경로 연속 성공으로서 독립 `schedule` 인접 2회 성공의 증거가 아님. 최신 5개 OI 실행 모두 `workflow_run`이었음.
- 이번 점검에서 독립 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 검증하지 못함. 전체 OI 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 이외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 22:15 KST
- 직전 21:48 KST 체크포인트를 먼저 확인하고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. collector는 OKX 공개 API의 단일 `ETH-USDT-SWAP` `oiCcy`(ETH), `code=0`, 거래소 관측시각과 300초 신선도 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 690558.802 ETH**, 거래소 관측 `2026-11-18T13:15:55.284Z` (22:15:55.284 KST), 수집 `13:15:55.365413Z`, 내부 `status=VERIFIED`. 직전 21:45 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- 최근 [#44311926430](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44311926430) (13:15:47 UTC) 및 [#44311093656](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44311093656) (13:10:55 UTC)는 모두 보조 `workflow_run` success. 두 실행의 jobs API 검증 결과를 별도 확인. 인접 독립 `schedule` 2회 연속 성공은 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 교차검증, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED 및 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 21:48 KST
- 직전 21:12 KST 체크포인트를 먼저 확인하고 OI 전체 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 재조회. 수집기는 OKX 공개 API의 ETH-USDT-SWAP 단일 종목 `oiCcy`(ETH), 응답 `code=0`, 거래소 관측시각과 300초 신선도 검사를 수행. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON 실측: **OKX ETH-USDT-SWAP 단일 거래소 OI 690293.782 ETH**, 거래소 관측 `2026-11-18T12:45:57.064Z` (21:45:57.064 KST), 수집 `12:45:57.145293Z`, 내부 `status=VERIFIED`. 직전 21:10 관측 이후 갱신. Binance OI나 시장 전체 OI가 아님.
- 보조 `workflow_run` [#44307025009](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44307025009) (12:45:49 UTC) 및 [#44306223692](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44306223692) (12:40:48 UTC) success. 두 실행 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 성공 단계는 반드시 신규 커밋이나 원문 SHA 일치를 의미하지 않음.
- 독립 `schedule` 성공 [#44295145521](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44295145521) (11:29:24 UTC) 추가 확인; jobs 단계 success. 직전 독립 예약 성공 #44227117999 (02:58:46 UTC)와 약 8시간 31분 간격으로 **인접 5분 독립 예약 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 본문 교차검증, 이번 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 21:12 KST
- 직전 19:28 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기에서 OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 관측시각과 300초 신선도 검사를 확인. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 691806.729 ETH**, 거래소 관측 `2026-11-18T12:10:50.228Z` (21:10:50.228 KST), 수집 `12:10:50.313159Z`, 내부 `status=VERIFIED`. 이전 19:25 관측보다 갱신. Binance OI 또는 시장 전체 OI 아님.
- 보조 `workflow_run` [#44301437383](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44301437383) (12:10:42 UTC) 및 [#44300640236](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44300640236) (12:05:42 UTC) success. 두 실행 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 성공 단계가 실제 신규 커밋이나 원문 SHA 일치까지 보장하지는 않음. 둘 다 보조 실행이므로 독립 schedule 인접 2회 연속 성공 미입증.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 점검에서 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 19:28 KST
- 직전 18:15 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_latest.json` 및 `.github/workflows/eth-oi-okx.yml` 직접 조회. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 690039.583 ETH**, 거래소 관측 `2026-11-18T10:25:54.883Z` (19:25:54.883 KST), 수집 `10:25:54.934803Z`, 내부 `status=VERIFIED`. 이전 18:10:59.132 KST 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- 보조 `workflow_run` [#44285320365](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44285320365) (10:25:46 UTC) 및 [#44284527842](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44284527842) (10:20:49 UTC) 모두 success. 두 실행의 jobs API에서 API 수집·신선도 검사·JSON 저장 단계 success 직접 확인. 성공한 저장 단계는 신규 커밋 자체를 보장하지 않음. 두 실행 모두 보조 실행이므로 **독립 schedule 인접 2회 연속 성공은 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 교차검증, 최신 job stdout↔저장 JSON 전체 바이트 SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 18:15 KST
- 최신 17:14 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_latest.json` 및 `.github/workflows/eth-oi-okx.yml` 직접 조회. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 688456.360 ETH**, 거래소 관측 `2026-11-18T09:10:59.132Z` (18:10:59.132 KST), 수집 `09:10:59.205954Z`, 내부 `status=VERIFIED`. 직전 17:10:53.150 KST보다 갱신됨. Binance OI나 전체 시장 OI가 아님.
- 보조 `workflow_run` [#44273493934](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44273493934) (09:10:51 UTC), [#44272726231](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44272726231) (09:05:54 UTC) 모두 success. 각 jobs API에서 수집·신선도 검증·JSON 커밋 단계 success 확인. **독립 schedule 인접 2회 연속 성공은 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 대조, 최신 job stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 17:14 KST
- 직전 16:47 KST 체크포인트 선확인. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. OKX 단일 `ETH-USDT-SWAP` `oiCcy`(ETH), `code=0`, 300초 신선도 검사 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON의 **OKX ETH-USDT-SWAP 단일 거래소 OI 684981.499 ETH**, 거래소 관측 `2026-11-18T08:10:53.150Z` (17:10:53.150 KST), 수집 `08:10:53.237451Z`, 내부 `status=VERIFIED`. 직전 16:45:54.784 KST 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#44264768053](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44264768053) (08:10:45 UTC), [#44264040060](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44264040060) (08:05:39 UTC) 모두 success. 두 실행의 jobs API에서 수집·신선도·저장 단계 success 확인. 최신 실행 원문 job 로그에서 `STORED` 및 OI 저장 커밋 [c7916a1](https://github.com/changwookseo/eth-cvd-monitor/commit/c7916a1) 확인. 연속 보조 실행 성공은 독립 schedule 성공으로 오인하지 않음.
- 최근 전체 Actions 100건 조회 중 OKX 독립 `schedule`의 인접 2회 연속 성공 미입증. 별도 OKX 원시 HTTP 본문 직접 대조, 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 수집기 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 16:47 KST
- 직전 15:42 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 수집기는 OKX 공개 API의 단일 `ETH-USDT-SWAP` `oiCcy`(ETH), `code=0`, 관측시각과 300초 신선도를 검사. 워크플로에 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 682642.409 ETH**, 관측 `2026-11-18T07:45:54.784Z` (16:45:54.784 KST), 수집 `07:45:54.858622Z`, 내부 `status=VERIFIED`. 직전 15:40 관측 이후 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 보조 `workflow_run` [#44261405459](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44261405459) (07:45:46 UTC), [#44260764449](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44260764449) (07:40:49 UTC) 모두 success. 두 실행 jobs API의 API 수집·신선도 검증·JSON 커밋 단계 success 직접 확인. 다만 성공 단계가 각 실행의 신규 커밋이나 출력↔저장 SHA 일치를 입증하지는 않음.
- 최근 100건 `event=schedule`에서 OKX 독립 예약 성공은 [#44227117999](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44227117999) (02:58:46 UTC), [#44178408246](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44178408246) (전날 21:18:24 UTC). **인접 5분 독립 schedule 2회 연속 성공은 미입증.**
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 15:42 KST
- 직전 14:19 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 확인. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 응답 `code=0`, 거래소 시각 및 300초 신선도 검사 코드 유지. 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 681779.625 ETH**, 관측 `2026-11-18T06:40:57.092Z` (15:40:57.092 KST), 수집 `06:40:57.191849Z`, 내부 `status=VERIFIED`. 직전 14:15 관측보다 진전. Binance OI 또는 전체 시장 OI 아님.
- 최근 보조 `workflow_run` [#44253117088](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44253117088) (06:40:49 UTC), [#44252488950](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44252488950) (06:35:41 UTC) 모두 success. 인접 5분 보조 실행은 독립 schedule 성공의 증거가 아님.
- 최근 조회된 `event=schedule` 목록의 OKX 독립 실행 성공은 [#44227117999](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44227117999) (02:58:46 UTC)와 [#44178408246](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44178408246) (전날 21:18:24 UTC)로, **독립 schedule 인접 2회 연속 성공은 미입증**.
- 이번 점검에서 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 확인되지 않음. 내부 VERIFIED는 전체 게이트 통과를 의미하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 14:19 KST
- 직전 13:49 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_latest.json`과 `.github/workflows/eth-oi-okx.yml` 직접 조회. 워크플로는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 680648.962 ETH**, 관측 `2026-11-18T05:15:58.412Z` (14:15:58.412 KST), 수집 `05:15:58.473895Z`, 내부 `status=VERIFIED`. 직전 13:45 관측보다 진전. Binance OI나 시장 전체 OI 아님.
- 최근 보조 `workflow_run` [#44243019575](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44243019575) (05:15:50 UTC), [#44242402030](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44242402030) (05:10:47 UTC) 모두 success. 두 실행 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 둘 다 독립 `schedule` 실행이 아니므로 인접 독립 예약 2회 연속 성공으로 인정하지 않음.
- 이번 점검에서 독립 schedule 인접 2회 성공, 별도 OKX 원시 HTTP 응답 직접 대조, job stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 확인되지 않음. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 13:49 KST
- 직전 13:01 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 관측시각과 300초 신선도 검사 로직 유지.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 680331.213 ETH**, 관측 `2026-11-18T04:45:55.174Z` (13:45:55.174 KST), 수집 `04:45:55.250207Z`, 내부 `status=VERIFIED`, blob SHA `9dfecd667efb03c4683745fb428d609f5819f949`. 직전 13:01 관측보다 진전. Binance 또는 전체 시장 OI가 아님.
- 최근 보조 `workflow_run` [#44239556384](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44239556384) (04:45:47 UTC) 및 [#44238994285](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44238994285) (04:40:53 UTC) success. 최근 `event=schedule` 100건 조회에서 OKX 독립 예약 최신 성공 [#44227117999](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44227117999) (02:58:46 UTC), 그 이전 [#44178408246](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44178408246) (전날 21:18:24 UTC). **인접 독립 schedule 2회 연속 성공은 미입증.**
- 이번 회차 별도 OKX 원시 HTTP 응답 본문 직접 대조, 실행 원문 로그↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 최신 OI 실측 반영은 미검증. 내부 VERIFIED 및 보조 workflow 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 13:01 KST
- 직전 11:26 KST 체크포인트 선확인 후 OI만 재점검. main의 `eth_oi_okx_latest.json`에서 **OKX ETH-USDT-SWAP 단일 거래소 OI 678988.639 ETH**, 관측 `2026-11-18T04:01:09.043000+00:00` (13:01:09.043 KST), 수집 `2026-11-18T04:01:09.128783+00:00`, 내부 `status=VERIFIED` 확인. Binance OI 또는 전체 시장 OI가 아님. 이전 11:25 관측보다 진전됨.
- `.github/workflows/eth-oi-okx.yml`에서 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존 확인. GitHub Actions 독립 schedule [#44227117999](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44227117999) (02:58:46 UTC) 및 [#44178408246](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44178408246) (전날 21:18:24 UTC)는 success; 두 실행의 API 수집·신선도 검사·JSON 커밋 단계 success를 jobs API에서 확인. 다만 **인접한 5분 독립 schedule 2회 연속 성공은 여전히 입증되지 않음**. 단계 성공이 신규 JSON 커밋 또는 출력↔저장 바이트 일치를 보장하지 않음.
- 이번 점검에서 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. JSON 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 11:26 KST
- 최신 10:30 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 거래소 관측시각, 300초 신선도 검사 코드 유지.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 677527.277 ETH**, 관측 `2026-11-18T02:25:59.822Z` (11:25:59.822 KST), 수집 `02:25:59.907391Z`, 내부 `status=VERIFIED`. 직전 10:25 관측 이후 갱신. Binance OI나 시장 전체 OI가 아님.
- GitHub Actions [#44223187164](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44223187164) (02:25:51 UTC), [#44222564284](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44222564284) (02:20:48 UTC)는 모두 **보조 `workflow_run` success**. 두 실행 jobs API에서 API 수집, 신선도 검사, JSON 커밋 단계 success 확인. 커밋 단계 성공만으로 각 실행의 신규 저장 및 stdout↔저장 SHA 일치를 확정하지 않음.
- 최근 100건 `event=schedule` 조회에서 OKX 독립 예약 최신 성공 [#44178408246](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44178408246) (2026-11-17 21:18:24 UTC), 이전 [#44083887275](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44083887275) (12:31:09 UTC). **인접 독립 schedule 2회 연속 성공은 입증되지 않음.**
- 별도 OKX 원시 HTTP 응답 본문 대조, 최신 job stdout↔저장 JSON 전체 바이트 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 10:30 KST
- 직전 10:11 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 계약 `oiCcy`(ETH)와 거래소 관측시각 및 300초 신선도 검사; 워크플로에는 독립 `schedule` 및 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 670858.370 ETH**, 거래소 관측 `2026-11-18T01:25:51.093Z` (10:25:51.093 KST), 수집 `01:25:51.187180Z`, 내부 `status=VERIFIED`. 직전 10:06 관측보다 갱신됨. Binance OI 또는 시장 전체 OI가 아님.
- GitHub Actions [#44215733666](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44215733666) (01:25:43 UTC) 및 [#44215091182](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44215091182) (01:20:48 UTC)는 모두 **보조 `workflow_run` success**. 독립 `schedule`의 인접 2회 연속 성공 증거가 아님. 현재 실행들의 개별 job 원문 로그와 출력↔저장 JSON SHA 대조는 미수행.
- 별도 OKX 원시 HTTP 응답 본문 교차검증, 독립 예약 인접 2회 성공, 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 10:11 KST
- 08:13 KST 체크포인트 선확인 후 OI만 검증. main JSON OKX ETH-USDT-SWAP 단일 거래소 OI **668850.195 ETH**, 관측 2026-11-18T01:06:03.267Z (10:06:03.267 KST), 내부 VERIFIED. Binance/전체 시장 OI 아님.
- 보조 workflow_run [#44213122568](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44213122568) 및 [#44212500748](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44212500748) success; #44213780033 조회 당시 진행 중. 독립 schedule 인접 2회 성공, 원시 API 직접 대조, stdout↔JSON 전체 SHA 대조, 완성 보고서 OI 반영은 미검증.
- **OI 게이트 미통과, 펀딩비·선물 CVD 미진입, 전체 미완료.** Secret 미등록 유지·우회 없음. 상태 문서 외 변경 없음.

## 자동 복구 점검 — 2026-11-18 08:13 KST
- 최신 07:39 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 응답 `code=0`, 관측시각 및 300초 신선도 검사 코드 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 663990.310 ETH**, 관측 `2026-11-17T23:11:01.197Z` (08:11:01.197 KST), 수집 `23:11:01.275440Z`, 내부 `status=VERIFIED`. 직전 07:35 관측 이후 갱신. Binance OI나 시장 전체 OI가 아님.
- 보조 `workflow_run` [#44197054977](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44197054977) (23:10:53 UTC) 및 [#44196250958](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44196250958) (23:05:43 UTC) 모두 success. jobs API에서 수집·신선도 검사·JSON 커밋 단계 모두 success 확인. 다만 단계 success는 실제 신규 커밋을 각각 보장하지 않으며 두 실행은 독립 `schedule` 인접 2회 성공의 증거가 아님.
- 이번 회차 독립 `schedule` 인접 2회 연속 성공, 별도 OKX 원시 HTTP 응답 본문 대조, 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 07:39 KST
- 최신 07:12 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 OKX 전용 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 함께 정의하며, JSON 저장 전에 ETH-USDT-SWAP 단일 거래소·300초 신선도를 검사함.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 665678.791 ETH**, 거래소 관측 `2026-11-17T22:35:56.007Z` (07:35:56.007 KST), 수집 `22:35:56.088701Z`, 내부 `status=VERIFIED`. 07:11 관측보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- [#44191580031](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44191580031) (22:35:47 UTC) 및 [#44190805124](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44190805124) (22:31:00 UTC)는 모두 **보조 `workflow_run` success**. 각 jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인. 두 실행은 독립 예약 `schedule` 2회 연속 성공의 증거가 아님.
- 여전히 미검증: 독립 `schedule` 인접 2회 연속 성공, 별도 OKX 원시 HTTP 본문 교차검증, 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. 내부 `VERIFIED`는 전체 OI 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이 체크포인트 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 07:12 KST
- 직전 06:08 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. OKX 공개 API `ETH-USDT-SWAP` 단일 계약의 `oiCcy`(ETH), 응답 `code=0`, 관측시각 및 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 665718.568 ETH**, 관측 `2026-11-17T22:11:12.409Z` (2026-11-18 07:11:12.409 KST), 수집 `22:11:12.464120Z`, 내부 `status=VERIFIED`, blob SHA `6fc7a3944de8cf32c2eb546dc2d96c2c3bab972e`. 06:06 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#44187453434](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44187453434) (22:10:54 UTC) 및 [#44186584804](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44186584804) (22:05:47 UTC) 모두 success. 두 jobs의 API 수집·신선도 검사·커밋 단계 success 확인. 그러나 성공 단계가 각각 신규 저장 및 stdout↔저장 JSON 전체 바이트 SHA 일치를 입증하지는 않음.
- 최근 독립 `schedule` 성공 [#44178408246](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44178408246) (21:18:24 UTC) 확인; jobs 수집·검사·커밋 단계 success. 이전 독립 schedule 성공은 #44083887275 (12:31:09 UTC). **인접 5분 독립 schedule 2회 연속 성공은 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. collector 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 06:08 KST
- 최신 05:11 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 계약의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 665594.026 ETH**, 관측 `2026-11-17T21:06:07.479Z` (2026-11-18 06:06:07.479 KST), 수집 `21:06:07.563426Z`, 내부 `status=VERIFIED`, blob SHA `6db872da8cf9687ca7be3ae53590529eeaf96b30`. 직전 05:10 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- Actions [#44176201546](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44176201546) (21:05:53 UTC) 및 [#44175360652](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44175360652) (21:01:09 UTC) 모두 **보조 `workflow_run` success**. 독립 예약 `schedule` 최근 100건에서 최신 OKX 실행 [#44083887275](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44083887275) (전날 12:31 UTC), 이전 #44011834416 (03:40 UTC) 확인; 인접 독립 예약 2회 연속 성공 미입증.
- 이번 회차 별도 OKX 원시 HTTP 응답 직접 대조, 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. JSON 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 05:11 KST
- 최신 03:14 KST 체크포인트를 먼저 확인한 후 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. collector는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 관측시각과 300초 신선도를 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 668032.737 ETH**, 거래소 관측 `2026-11-17T20:10:56.579Z` (2026-11-18 05:10:56.579 KST), 수집 `20:10:56.667276Z`, 내부 `status=VERIFIED`. 직전 체크포인트 03:11 관측보다 갱신. Binance OI나 전체 시장 OI가 아님.
- Actions [#44166527360](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44166527360) (20:10:50 UTC) 및 [#44165615879](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44165615879) (20:05:43 UTC) 모두 **보조 `workflow_run` success**. 두 실행의 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 그러나 독립 `schedule` 인접 2회 성공 증거는 아니며 커밋 단계 success가 반드시 신규 저장을 뜻하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 교차검증, 최신 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 이번 회차 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 03:14 KST
- 직전 02:50 KST 체크포인트를 먼저 읽고 OI 게이트만 점검. main의 `eth_oi_okx_latest.json` 및 `.github/workflows/eth-oi-okx.yml` 재조회. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 670009.387 ETH**, 거래소 관측 `2026-11-17T18:11:14.262Z` (2026-11-18 03:11:14.262 KST), 수집 `18:11:14.316113Z`, 내부 `status=VERIFIED`. 직전 02:46 관측보다 갱신. Binance OI나 시장 전체 OI 아님.
- Actions [#44145041901](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44145041901) (18:10:55 UTC) 및 [#44144145969](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44144145969) (18:05:55 UTC)는 모두 **보조 `workflow_run` success**. 양쪽 jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인. 독립 `schedule` 최근 100건 중 OKX 최신 성공은 [#44083887275](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44083887275) (전날 12:31:09 UTC), 그 전 #44011834416 (03:40:21 UTC). 인접 독립 예약 2회 성공 미입증.
- 별도 OKX 원시 HTTP 응답 본문 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 직접 대조, 완성 ETH ESI 2.0 보고서 최신 OI 실측 반영은 미검증. collector 내부 VERIFIED나 job 단계 success만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 02:50 KST
- 01:27 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API의 ETH-USDT-SWAP 단일 계약 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검사. 워크플로는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 670401.835 ETH**, 관측 `2026-11-17T17:46:05.143Z` (02:46:05.143 KST), 수집 `17:46:05.224233Z`, 내부 `status=VERIFIED`. 직전 01:26 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 최신 [#44140554784](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44140554784) (17:45:57 UTC), 직전 [#44139650311](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44139650311) (17:40:57 UTC)는 모두 **보조 `workflow_run` success**. 각 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 성공 단계만으로 신규 커밋 또는 전체 바이트 SHA 일치까지 입증하지 않음. 독립 `schedule` 인접 2회 성공은 확인되지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 01:27 KST
- 직전 00:30 KST 체크포인트를 먼저 읽고 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 수집기는 OKX 공개 API의 단일 ETH-USDT-SWAP `oiCcy`(ETH), 응답 code=0, 관측시각 및 300초 신선도를 검사하며 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 670586.578 ETH**, 관측 `2026-11-17T16:26:05.567Z` (2026-11-18 01:26:05.567 KST), 수집 `16:26:05.662527Z`, 내부 `status=VERIFIED`. 직전 00:26 관측보다 갱신. Binance OI나 전체 시장 OI 아님.
- 최근 [#44125686707](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44125686707) (16:25:56 UTC), [#44124756957](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44124756957) (16:21:06 UTC) 모두 **보조 `workflow_run` success**. 두 실행의 jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인. 최신 전체 실행 목록의 OKX 실행들은 보조 실행이며 독립 `schedule` 인접 2회 성공은 확인되지 않음. 커밋 단계 success만으로 매 실행의 신규 저장 또는 전체 바이트 SHA 일치를 단정하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 조회는 DNS 해석 오류로 실패. 실행 stdout↔저장 JSON 전체 바이트 SHA 대조 및 실제 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-18 00:30 KST
- 직전 2026-11-17 23:27 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 ETH-USDT-SWAP 단일 계약 `oiCcy`(ETH), `code=0`, 관측시각과 300초 신선도 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 674331.739000001 ETH**, 관측 `2026-11-17T15:26:17.465000+00:00` (2026-11-18 00:26:17.465 KST), 수집 `15:26:17.520820Z`, 내부 `status=VERIFIED`. 이전 23:25 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- [#44114290723](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44114290723) (15:26:08 UTC)와 [#44113287240](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44113287240) (15:20:57 UTC) 모두 **보조 `workflow_run` success**. 두 실행의 jobs API에서 수집·신선도 검증·JSON 커밋 단계 success 확인. 최근 전체 실행 목록에서 인접한 독립 `schedule` 성공 2회는 확인되지 않음. 단계 success만으로 신규 커밋이나 전체 바이트 SHA 일치를 단정하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 회차 미검증. JSON 내부 VERIFIED는 전체 게이트 통과를 의미하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 23:27 KST
- 직전 22:38 KST 체크포인트를 먼저 확인한 뒤 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob `27f001c80a69d4a024c03dd5d6acd921b406d9f2`: **OKX ETH-USDT-SWAP 단일 거래소 OI 676391.058 ETH**, 관측 `2026-11-17T14:25:51.332Z` (23:25:51.332 KST), 수집 `14:25:51.426846Z`, 내부 `status=VERIFIED`. 이전 22:36 관측 이후 갱신. Binance OI나 전체 시장 OI가 아님.
- 최근 [#44102987777](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44102987777) (14:25:40 UTC) 및 [#44102082924](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44102082924) (14:20:46 UTC)는 모두 **보조 workflow_run success**. 두 실행 jobs API에서 API 수집, 신선도 검사, JSON 커밋 단계 success 확인. 보조 실행을 독립 schedule 2회 연속 성공으로 인정하지 않음.
- 별도 OKX 원시 HTTP 직접 조회는 실행환경 DNS 해석 실패로 대조 불가. 최신 실행 출력↔저장 JSON 전체 바이트 SHA 대조, 인접 독립 schedule 2회 성공, 완성 ETH ESI 2.0 보고서 최신 실측 반영은 미검증. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 22:38 KST
- 직전 21:22 KST 체크포인트 확인 후 OI 선행 게이트만 재검증. main의 OKX 전용 workflow는 독립 schedule 및 보조 workflow_run을 병행하며, OKX ETH-USDT-SWAP 단일 거래소 자료임.
- main 최신 eth_oi_okx_latest.json: OKX OI **674424.489 ETH**, 거래소 관측 **2026-11-17T13:36:03.667Z** (22:36:03.667 KST), 수집 13:36:03.753920Z, 내부 status VERIFIED. 이전 21:20 관측 이후 갱신. Binance OI나 시장 전체 OI가 아님. 최신 저장 커밋 [a8fdf90](https://github.com/changwookseo/eth-cvd-monitor/commit/a8fdf90c6c63e2f1e9b415aa9938e33c7c7aeaae), 직전 [7bc81bc](https://github.com/changwookseo/eth-cvd-monitor/commit/7bc81bcf9df9911f5b8d1a6b346f0313edc4e34e)으로 5분 간격 연속 JSON 갱신 확인.
- 최신 OKX Actions [#44094308417](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44094308417) 및 [#44093477499](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44093477499) 모두 workflow_run success. 독립 schedule 인접 2회 연속 성공 증거가 아니므로 해당 게이트 미통과.
- 별도 OKX 원시 HTTP 본문 직접 대조, 실행 stdout과 저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과를 의미하지 않음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**
- Binance Cron CRONJOB_API_KEY Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 21:22 KST
- 직전 20:42 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기는 OKX 공개 API의 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 관측시각·300초 신선도를 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON blob `7f2798ebb64d6be9f69c3a2b83c56f19a459bcab`: **OKX ETH-USDT-SWAP 단일 거래소 OI 671804.608 ETH**, 거래소 관측 `2026-11-17T12:20:57.851Z` (21:20:57.851 KST), 수집 `12:20:57.932412Z`, 내부 `status=VERIFIED`. 직전 20:40 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 최근 보조 `workflow_run` [#44082272041](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44082272041) (12:20:51 UTC), [#44081479836](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44081479836) (12:15:45 UTC) 모두 `success`. 최근 100개 전체 Actions 실행 중 확인된 OKX 실행 12건은 모두 보조 `workflow_run`으로, 독립 `schedule` 인접 2회 연속 성공의 증거가 아님. 최신 JSON의 관측시각 진전으로 연속 갱신 확인.
- 이번 점검에서 별도 OKX 원시 HTTP 응답 본문 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 검증되지 않음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**
- Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 20:42 KST
- 직전 19:38 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 계약의 `oiCcy`(ETH), `code=0`, 거래소 관측시각과 300초 신선도를 검사하며, 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 병행.
- main 최신 JSON blob `2064ddc8f49df0648007167ff2103e616811b99d`: **OKX ETH-USDT-SWAP 단일 거래소 OI 677132.258 ETH**, 거래소 관측 `2026-11-17T11:40:57.048Z` (20:40:57.048 KST), 수집 `11:40:57.130291Z`, 내부 `status=VERIFIED`. 직전 19:35 관측 이후 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 보조 `workflow_run` [#44076181067](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44076181067) (11:40:50 UTC)와 [#44075436235](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44075436235) (11:35:43 UTC) 모두 success. 두 실행의 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 커밋 단계 success만으로 각 실행의 신규 커밋이나 출력↔저장 파일 전체 바이트 SHA 일치를 단정하지 않음.
- 최근 전체 `event=schedule` 실행 목록에서 OKX 독립 예약 성공 최신 [#44011834416](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44011834416) (03:40:21 UTC), 이전 [#43954833115](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43954833115) (전날 20:55:55 UTC). 인접 독립 schedule 2회 연속 성공 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**
- Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 19:38 KST
- 최신 19:00 KST 체크포인트를 먼저 확인. main의 OKX OI 워크플로에서 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존을 재확인.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 687587.514 ETH**, 거래소 관측 `2026-11-17T10:35:47.347Z` (19:35:47.347 KST), 수집 `10:35:47.401627Z`, 내부 status=VERIFIED. 직전 18:55 관측 이후 갱신. Binance 또는 시장 전체 OI가 아님.
- 최근 [#44066265842](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44066265842) (10:35:39 UTC), [#44065560838](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44065560838) (10:31:09 UTC) 모두 보조 `workflow_run` success. 최근 목록에서 연속 갱신 정황 확인; 독립 `schedule` 인접 2회 성공 증거가 아님.
- 별도 OKX 원시 HTTP 응답 본문 대조, 실행 출력↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 반영은 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**
- Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 19:00 KST
- 직전 18:07 KST 체크포인트를 먼저 확인하고 OI 게이트만 점검. main의 `.github/workflows/eth-oi-okx.yml`은 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`을 병행.
- main `eth_oi_okx_latest.json` blob SHA `5c94d2e7d8633793c072349d64e6c95852bae5eb`: **OKX ETH-USDT-SWAP 단일 거래소 OI 678108.141 ETH**, 관측 `2026-11-17T09:55:52.940Z` (18:55:52.940 KST), 수집 `09:55:53.020123Z`, 내부 status=VERIFIED. 직전 18:05 관측 이후 갱신됨. Binance OI 또는 시장 전체 OI 아님.
- 보조 `workflow_run` [#44060066752](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44060066752) (09:55:46 UTC), [#44059328624](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44059328624) (09:50:55 UTC) 모두 success. 각각 jobs API에서 수집·신선도 검증·커밋 단계 success. 최신 전체 실행 100건 중 OKX 실행 12건 모두 보조 workflow_run이며 독립 schedule 인접 2회 연속 성공 증거는 없음.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. JSON 내부 VERIFIED나 단계 success만으로 전체 게이트 통과 인정하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 18:07 KST
- 직전 16:17 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. OKX 공개 ETH-USDT-SWAP 단일 거래소 `oiCcy`(ETH), code=0, 300초 신선도 검사 로직과 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존 확인.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 671719.171 ETH**, 거래소 관측 `2026-11-17T09:05:58.275000+00:00` (18:05:58.275 KST), 수집 `09:05:58.334235+00:00`, 내부 `status=VERIFIED`. 직전 16:15 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- [#44052410837](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44052410837) (09:05:51 UTC) 및 [#44051676066](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44051676066) (09:00:58 UTC)는 모두 **보조 `workflow_run` success**. 각각 jobs API에서 수집·신선도 검증·JSON 커밋 단계 success 확인. 단계 성공만으로 각 실행의 신규 저장 커밋이나 전체 바이트 SHA 일치를 단정하지 않음.
- 독립 `schedule`의 인접 2회 연속 성공, 별도 OKX 원시 HTTP 본문 직접 대조, 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 16:17 KST
- 직전 15:28 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob `25c20f8f67202fc1f6ca6a333f4af9b9f1a49efc`: **OKX ETH-USDT-SWAP 단일 거래소 OI 669217.703 ETH**, 거래소 관측 `2026-11-17T07:15:51.899000+00:00` (16:15:51.899 KST), 수집 `2026-11-17T07:15:51.950794+00:00`, 내부 `status=VERIFIED`. 15:25 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#44037331978](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44037331978) (07:15:44 UTC), [#44036692720](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44036692720) (07:10:48 UTC) 모두 success. 각 jobs API에서 수집·신선도 검증·JSON 커밋 단계 success 확인. 커밋 단계 성공만으로 실제 신규 커밋 발생이나 전체 바이트 SHA 일치를 단정하지 않음. 최근 전체 실행 목록 100건의 OKX 실행은 보조 경로이며 독립 `schedule` 인접 2회 성공 증거는 확인되지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 바이트 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 15:28 KST
- 최신 15:11 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON blob `181e20a0604885665eb8417092ab4342788a9818`: **OKX ETH-USDT-SWAP 단일 거래소 OI 676192.574 ETH**, 거래소 관측 `2026-11-17T06:25:43.629Z` (15:25:43.629 KST), 수집 `06:25:43.680692Z`, 내부 `status=VERIFIED`. 직전 15:11 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#44031117014](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44031117014) (06:25:34 UTC) 및 [#44030515168](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44030515168) (06:20:44 UTC) 모두 success. 각 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 최신 원문 job 로그에서 main 저장 커밋 `5fa81dd` 및 `STORED` 확인. 이는 보조 실행의 연속 갱신 증거이며 독립 예약 연속 성공 증거가 아님.
- 전체 `event=schedule` 최근 100건 조회에서 OKX 독립 예약 성공 최신 [#44011834416](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44011834416) (03:40:21 UTC), 이전 [#43954833115](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43954833115) (11/16 20:55:55 UTC). **인접 독립 schedule 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 본문 직접 대조, 실행 출력과 저장 JSON의 전체 바이트 SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 15:11 KST
- 최신 13:34 KST 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존, API code=0/ETH-USDT-SWAP 단일 관측/300초 신선도 검사 로직 유지.
- main JSON blob `590ca5e2aa987f12d02b197412c272d45757a7e0`: **OKX ETH-USDT-SWAP 단일 거래소 OI 677158.375 ETH**, 거래소 관측 `2026-11-17T06:11:01.090Z` (15:11:01.090 KST), 수집 `06:11:01.182008Z`, 내부 status=VERIFIED. 이전 13:31 관측보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- 최신 보조 `workflow_run` [#44029310783](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44029310783) (06:10:55 UTC) 및 [#44028663275](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44028663275) (06:05:37 UTC) 모두 success. 두 실행의 jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인. 조회된 최근 5개 OKX 실행 모두 보조 workflow_run; **독립 schedule 인접 2회 연속 성공은 미입증**.
- 별도 OKX 원시 HTTP 본문 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED 및 단계 success만으로 전체 게이트 통과로 인정하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 13:34 KST
- 직전 12:48 KST 체크포인트를 먼저 확인하고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 ETH-USDT-SWAP 단일 거래소 `oiCcy`(ETH), API code=0 및 300초 신선도 검증 로직, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 구성 유지.
- main 최신 JSON blob `f7132dc49782c995423eab7e5a61fb0014c28011`: **OKX ETH-USDT-SWAP 단일 거래소 OI 670544.814 ETH**, 거래소 관측 `2026-11-17T04:31:06.262Z` (13:31:06.262 KST), 수집 `04:31:06.343715Z`, 내부 status=VERIFIED. 이전 12:45 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- GitHub Actions 최근 보조 `workflow_run` [#44017708647](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44017708647) (04:30:57 UTC) 및 [#44017097126](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44017097126) (04:25:36 UTC) 모두 success. 전체 `event=schedule` 최근 100건 중 OKX 독립 예약 성공 최신 [#44011834416](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44011834416) (03:40:21 UTC), 직전 [#43954833115](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43954833115) (11/16 20:55:55 UTC). **인접한 독립 schedule 2회 연속 성공은 미입증**. 최근 보조 성공은 독립 예약 성공으로 취급하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 점검에서 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 12:48 KST
- 직전 11:47 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 공개 OKX ETH-USDT-SWAP 단일 거래소 `oiCcy`(ETH), code=0, 관측시각 및 300초 신선도 검증 로직과 독립 `schedule: 2-59/5 * * * *`·보조 `workflow_run` 구성 유지.
- main JSON blob `346bb34f6caae68a5d7bcb948c4cc4471c322c78`: **OKX ETH-USDT-SWAP 단일 거래소 OI 666583.017 ETH**, 거래소 관측 `2026-11-17T03:45:56.228Z` (12:45:56.228 KST), 수집 `03:45:56.286740Z`, 내부 status=VERIFIED. 이전 11:45 관측 이후 갱신. Binance OI나 시장 전체 OI 아님.
- 독립 `schedule` 실행 [#44011834416](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44011834416) (03:40:21 UTC) **success** 신규 확인. 보조 `workflow_run` [#44011880856](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44011880856) (03:40:44 UTC), [#44012454712](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44012454712) (03:45:47 UTC) 모두 success. 세 실행의 jobs API에서 API 수집, 출력 신선도 검증, JSON 커밋 단계 모두 success 확인. 다만 인접한 독립 schedule 두 번의 연속 성공은 아직 입증되지 않음.
- 별도 OKX 원시 HTTP 응답 본문 대조, 이번 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 11:47 KST
- 직전 10:54 KST 체크포인트를 먼저 읽고 OI 게이트만 재점검. main 워크플로의 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존 확인.
- main 최신 `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 669005.213 ETH**, 거래소 관측 `2026-11-17T02:45:52.078Z` (11:45:52.078 KST), 수집 `02:45:52.179689Z`, 내부 `status=VERIFIED`. 이전 10:50 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- GitHub Actions 전체 최신 실행 조회에서 [#44005336541](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44005336541) (02:45:45 UTC), [#44004741889](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/44004741889) (02:40:43 UTC) 등 최근 5건 OKX OI 실행 모두 `workflow_run` success. 독립 `schedule`의 인접 2회 연속 성공 증거는 아님. 이전 체크포인트의 독립 예약 성공 기록만 유지.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 10:54 KST
- 직전 09:26 KST 체크포인트를 먼저 읽고 OI 게이트만 재점검. main의 `.github/workflows/eth-oi-okx.yml`은 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 함께 사용하며, 검증·커밋 단계를 유지함.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 663756.963 ETH**, 관측 `2026-11-17T01:50:52.230Z` (10:50:52.230 KST), 수집 `01:50:52.285463Z`, 내부 `status=VERIFIED`. 이전 09:25 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 최근 보조 `workflow_run` [#43998618773](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43998618773) (01:50:45 UTC), [#43998010974](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43998010974) (01:45:43 UTC) 모두 completed/success. 다만 이는 독립 예약 연속 성공이 아님.
- 전체 `event=schedule` 최근 100건에서 OKX OI 독립 예약 성공 최신 [#43954833115](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43954833115) (11/16 20:55:55 UTC), 이전 [#43853421423](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43853421423) (11/16 10:57:26 UTC). **인접 독립 schedule 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 본문 직접 대조, 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 점검에서 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 09:26 KST
- 직전 08:23 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 원문 확인. OKX 공개 API의 단일 `ETH-USDT-SWAP` `oiCcy`(ETH) 및 300초 신선도 검증 로직, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob `a6f7e955b2a7af18a721e78cb602fdcfc84e81da`: **OKX ETH-USDT-SWAP 단일 거래소 OI 661622.563 ETH**, 관측 `2026-11-17T00:25:52.624Z` (09:25:52.624 KST), 수집 `00:25:52.677910Z`, 내부 `status=VERIFIED`. 이전 08:20 관측 이후 갱신. Binance 또는 시장 전체 OI 아님.
- 보조 `workflow_run` [#43987530450](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43987530450) (00:25:41 UTC), [#43986870331](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43986870331) (00:20:47 UTC) 모두 success. 최신 job #133719428979의 수집·신선도·커밋 단계 success, 원문 로그의 `PASS`, 실제 main 저장 커밋 [31ac7d7](https://github.com/changwookseo/eth-cvd-monitor/commit/31ac7d7), `STORED` 확인. 다만 실행 출력↔저장 파일 전체 바이트 SHA 직접 대조는 별도 미실시.
- 최근 전체 `event=schedule` 100건에서 OKX 독립 예약 최신 성공 [#43954833115](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43954833115) (11/16 20:55:55 UTC), 직전 [#43853421423](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43853421423) (11/16 10:57:26 UTC). **인접 독립 schedule 2회 연속 성공 미입증**. 별도 OKX 원시 HTTP 본문 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 08:23 KST
- 최신 07:34 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml` 원문 재확인: OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json` blob `d79fb6a209f624cc1641df8250998c0657ff769e`: **OKX ETH-USDT-SWAP 단일 거래소 OI 659079.224 ETH**, 관측 `2026-11-16T23:20:56.973Z` (08:20:56.973 KST), 수집 `23:20:57.035867Z`, 내부 `status=VERIFIED`. 이전 07:30 관측보다 갱신. Binance OI 또는 시장 전체 OI 아님.
- 보조 [#43978476534](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43978476534) (23:20:49 UTC) 및 [#43977723279](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43977723279) (23:15:44 UTC) 모두 `workflow_run` success. 최신 job #133688483720 원문에서 수집 출력값·관측시각이 main JSON과 일치하고 `PASS`, 실제 커밋 [0f89ef4](https://github.com/changwookseo/eth-cvd-monitor/commit/0f89ef4), `HEAD -> main`, `STORED` 확인. 단 전체 JSON 바이트 SHA 비교는 별도 미실시.
- 최근 `event=schedule` 조회의 OKX 독립 예약 성공 최신은 [#43954833115](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43954833115) (11/16 20:55:55 UTC), 직전 [#43853421423](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43853421423) (10:57:26 UTC). **인접 독립 schedule 2회 연속 성공 미입증**. 별도 OKX 원시 HTTP 본문 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 07:34 KST
- 직전 06:31 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 검증. main 워크플로의 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 설정 유지.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 659175.343 ETH**, 관측 `2026-11-16T22:30:59.678Z` (07:30:59.678 KST), 수집 `22:30:59.752182Z`, 내부 `status=VERIFIED`. 직전 06:31 관측보다 갱신. Binance 또는 전체 시장 OI 아님.
- 최신 [#43970777628](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43970777628) (22:30:53 UTC), 직전 [#43969944972](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43969944972) (22:25:40 UTC)는 모두 **보조 workflow_run success**. 두 실행의 jobs 단계 상태: [[["Set up job","success"],["Run actions/checkout@v4","success"],["Run actions/setup-python@v5","success"],["Fetch and validate OKX ETH swap OI","success"],["Validate output contract and freshness","success"],["Commit verified OKX OI snapshot","success"],["Post Run actions/setup-python@v5","success"],["Post Run actions/checkout@v4","success"],["Complete job","success"]],[["Set up job","success"],["Run actions/checkout@v4","success"],["Run actions/setup-python@v5","success"],["Fetch and validate OKX ETH swap OI","success"],["Validate output contract and freshness","success"],["Commit verified OKX OI snapshot","success"],["Post Run actions/setup-python@v5","success"],["Post Run actions/checkout@v4","success"],["Complete job","success"]]]. 독립 schedule 인접 2회 성공으로 인정하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**
- Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 06:31 KST
- 직전 05:52 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml` 원문 재확인: OKX 공개 API ETH-USDT-SWAP 단일 상품, `oiCcy`(ETH), `code=0`·300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json` blob `a33866242d61c5afc1059e02a3199dc26e19ea50`: **OKX ETH-USDT-SWAP 단일 거래소 OI 660202.453 ETH**, 관측 `2026-11-16T21:31:12.502Z` (06:31:12.502 KST), 수집 `21:31:12.597650Z`, 내부 `status=VERIFIED`. 직전 05:50 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- 독립 `schedule` 성공 [#43954833115](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43954833115) (20:55:55 UTC) 1건 새로 확인. 최근 보조 `workflow_run` [#43959980841](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43959980841) (21:25:41 UTC), [#43960879318](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43960879318) (21:31:05 UTC) 모두 success. 세 실행 모두 jobs API의 수집·신선도·커밋 단계 success. 최신 job #133627612857 원문 로그에서 실제 저장 커밋 [d607f6a](https://github.com/changwookseo/eth-cvd-monitor/commit/d607f6a) 및 `STORED` 확인.
- 독립 `schedule` **인접 2회 연속 성공 미입증**. 별도 OKX 원시 HTTP 응답 본문 직접 대조, 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증. 내부 VERIFIED 및 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 05:52 KST
- 직전 04:22 체크포인트를 먼저 확인하고 OI 선행 게이트만 재검증. `eth_oi_okx_live.py` 및 `.github/workflows/eth-oi-okx.yml` 원문 확인: OKX 공개 API의 ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 응답 코드·300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json` blob `1a87de89a737ee2295da7f98250300cdb3ba5906`: **OKX ETH-USDT-SWAP 단일 거래소 OI 659327.116 ETH**, 거래소 관측 `2026-11-16T20:50:55.661Z` (05:50:55.661 KST), 수집 `20:50:55.746186Z`, 내부 `status=VERIFIED`. 직전 04:20 관측보다 갱신. Binance OI나 전체 시장 OI 아님.
- Actions [#43953974091](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43953974091) (20:50:48 UTC), [#43953097526](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43953097526) (20:45:42 UTC)는 모두 보조 `workflow_run` success; 수집·검증·커밋 단계 success. 최신 job #133603507892 원문 로그에서 push 충돌 후 재시도 및 실제 main 저장 커밋 `539dba5`, `STORED` 확인.
- 독립 `schedule`의 인접 2회 연속 성공, 별도 OKX 원시 HTTP 응답 본문 직접 대조, 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 아직 미검증. 보조 workflow_run 연속 성공이나 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 04:22 KST
- 직전 04:10 KST 체크포인트 확인 후 OI 선행 게이트만 검증. main 수집기 `eth_oi_okx_live.py`는 OKX 공개 API의 단일 `ETH-USDT-SWAP` 상품 `oiCcy`(ETH), `code=0`, 거래소 시각 및 300초 신선도를 검사. 워크플로 `.github/workflows/eth-oi-okx.yml`에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 662393.017 ETH**, 관측 `2026-11-16T19:20:52.550Z` (04:20:52.550 KST), 수집 `19:20:52.629606Z`, 내부 `status=VERIFIED`. 직전 04:05 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- Actions [#43938358537](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43938358537) (19:20:44 UTC), [#43937472436](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43937472436) (19:15:44 UTC)는 모두 **보조 `workflow_run` success**. 각 jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인. 단계 성공만으로 실제 신규 커밋을 단정하지 않음.
- `event=schedule` 최근 100건에서 OKX 독립 예약 성공 최신 [#43853421423](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43853421423) (11/16 10:57:26 UTC), 직전 #43795139612 (02:56:25 UTC). 인접 독립 schedule 2회 연속 성공은 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 04:10 KST
- 직전 02:48 KST 체크포인트 확인 후 OI 선행 게이트만 점검. main 수집기 `eth_oi_okx_live.py`는 OKX 공개 API `ETH-USDT-SWAP` 단일 상품의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검증. `.github/workflows/eth-oi-okx.yml`에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 661129.732 ETH**, 관측 `2026-11-16T19:05:50.196Z` (04:05:50.196 KST), 수집 `19:05:50.272808Z`, 내부 `status=VERIFIED`. 이전 02:45 관측보다 갱신. Binance OI나 시장 전체 OI 아님.
- Actions [#43935696792](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43935696792) (19:05:41 UTC), [#43934878164](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43934878164) (19:01:03 UTC) 모두 **보조 `workflow_run` success**. 각 jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인. 다만 커밋 단계 success는 반드시 신규 저장을 의미하지 않음.
- `event=schedule` 최근 100건 중 OKX 독립 예약 성공 최신 [#43853421423](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43853421423) (11/16 10:57:26 UTC), 직전 [#43795139612](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43795139612) (02:56:25 UTC). 인접 독립 schedule 2회 연속 성공은 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. JSON 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 02:48 KST
- 최신 01:27 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 응답 `code=0`, 거래소 관측시각 및 300초 신선도 검사를 수행. `.github/workflows/eth-oi-okx.yml`에 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`이 병존함을 확인.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 666233.138 ETH**, 거래소 관측 `2026-11-16T17:45:56.674Z` (02:45:56.674 KST), 수집 `17:45:56.753043Z`, 내부 `status=VERIFIED`. 이전 01:26 관측 이후 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- Actions 최근 100건 중 OKX [#43921760413](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43921760413) (17:45:48 UTC), [#43920896154](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43920896154) (17:40:47 UTC), [#43920009079](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43920009079) (17:35:41 UTC) 모두 `workflow_run` success. 독립 `schedule` 인접 2회 연속 성공 증거로 인정하지 않음.
- 이번 회차에는 독립 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job 원문↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영, 독립 schedule 인접 2회 연속 성공은 검증되지 않음. collector의 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 01:27 KST
- 최신 01:17 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 재검증. main 수집기 `eth_oi_okx_live.py` 및 워크플로 `.github/workflows/eth-oi-okx.yml` 내용 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json` blob `4f87563a6fdfbbdd7f918d7b05d41e167342c670`: **OKX ETH-USDT-SWAP 단일 거래소 OI 667340.012 ETH**, 관측 `2026-11-16T16:26:04.758Z` (01:26:04.758 KST), 수집 `16:26:04.821783Z`, 내부 `status=VERIFIED`. 이전 01:15:59 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- [#43907414401](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43907414401) (16:25:57 UTC) 및 [#43906493019](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43906493019) (16:21:02 UTC)는 모두 보조 `workflow_run` success; jobs API에서 수집·신선도 검사·커밋 단계 success 확인. 최신 job #133439865720 원문 로그에서 push 충돌 후 재시도, 실제 main 저장 커밋 `3f8922a` 및 `STORED` 확인.
- **미검증:** 독립 schedule 인접 2회 연속 성공, 별도 OKX 원시 HTTP 본문 직접 대조, 실행 stdout↔저장 JSON 전체 SHA 바이트 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영. 보고서 호출 규칙에 OKX 보조 원천이 명시된 사실은 확인했으나 실제 보고서 출력 증거는 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-17 01:17 KST
- 직전 2026-11-16 23:30 KST 체크포인트 확인 후 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`(blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`)와 `.github/workflows/eth-oi-okx.yml`(blob `e83eda4680206efbc50952e4e0dde49a501a2c06`) 원문 확인. OKX 공개 API ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 관측시각 및 300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json` blob `acc75c8cf46089e7d6409b27d4578580208d9164`: **OKX ETH-USDT-SWAP 단일 거래소 OI 669588.994 ETH**, 거래소 관측 `2026-11-16T16:15:59.958Z` (2026-11-17 01:15:59.958 KST), 수집 `16:16:00.022147Z`, 내부 `status=VERIFIED`. 전 체크포인트 23:25 관측보다 갱신. Binance OI 또는 시장 전체 OI 아님.
- 보조 [#43905548654](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43905548654) (16:15:52 UTC), [#43904656489](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43904656489) (16:11:06 UTC) 모두 `workflow_run` success. 개별 jobs API에서 API 수집, 신선도 검사, JSON 커밋 단계 success 확인. 이 성공만으로 실제 신규 커밋 또는 전체 SHA 대조가 입증되는 것은 아님.
- 최근 `event=schedule` 100건에서 OKX 독립 예약 성공 최신 [#43853421423](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43853421423) (2026-11-16 10:57:26 UTC), 그 전 #43795139612 (02:56:25 UTC). 인접한 독립 schedule 2회 연속 성공 미입증.
- 별도 OKX 원시 HTTP 본문 직접 대조, 이번 실행 stdout↔저장 JSON 전체 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 23:30 KST
- 직전 22:28 KST 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml` 원문 확인: OKX 공개 API ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 677776.684 ETH**, 관측 `2026-11-16T14:25:49.015Z` (23:25:49.015 KST), 수집 `14:25:49.109404Z`, 내부 `status=VERIFIED`. 22:25 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- [#43885605570](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43885605570) (14:25:42 UTC)와 [#43885251997](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43885251997) (14:23:42 UTC)는 모두 **보조 `workflow_run` success**. 두 실행 jobs API에서 수집·신선도 검사·커밋 단계 success 확인. 최신 job #133362779256 원문 로그에서 `PASS`, 커밋 `511847c`, `HEAD -> main`, `STORED` 확인. 직전 job #133361521143에서는 push 충돌 후 재시도 성공(`0d40418`). 이로써 보조 경로의 실제 연속 저장 및 충돌 복구 진척 확인.
- 이번 조회의 최신 Actions 목록에는 OKX 독립 `schedule` 인접 2회 성공 증거가 없음. 별도 OKX 원시 HTTP 본문 직접 대조, 로그↔JSON 전체 SHA 바이트 대조, 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영도 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** 다른 파생 후보 워크플로의 실행 성공을 복구 완료로 간주하지 않음. Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 22:28 KST
- 최신 21:32 KST 체크포인트 확인 후 OI 게이트만 재검증. main 수집기 `eth_oi_okx_live.py`와 워크플로 `.github/workflows/eth-oi-okx.yml` 유지. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 거래소 시각 및 300초 신선도 검사; 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 679384.709 ETH**, 거래소 관측 `2026-11-16T13:25:52.731Z` (22:25:52.731 KST), 수집 `13:25:52.811483Z`, 내부 `status=VERIFIED`. 21:31 관측보다 진전. Binance 또는 전체 시장 OI 아님.
- GitHub Actions [#43875659821](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43875659821) (13:25:46 UTC), [#43874887937](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43874887937) (13:20:51 UTC) 모두 `workflow_run` success. 개별 jobs API에서 수집·신선도·JSON 커밋 단계 success 확인. 두 보조 실행은 독립 `schedule` 인접 2회 연속 성공 증거가 아님.
- 이번 회차 별도 OKX 원시 HTTP 응답 본문 직접 교차검증, 실행 stdout↔저장 JSON 전체 SHA 대조, 독립 예약 2회 연속 성공, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. JSON 내부 VERIFIED 및 커밋 단계 success만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 21:32 KST
- 최신 상태 문서 체크포인트(17:23 KST)를 읽고 OI 게이트만 점검. main 수집기 `eth_oi_okx_live.py` blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, 워크플로 `.github/workflows/eth-oi-okx.yml` blob `e83eda4680206efbc50952e4e0dde49a501a2c06` 확인. 공개 OKX ETH-USDT-SWAP 단일 상품 `oiCcy` ETH, 300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json` blob `cc6c1e6e39f7e325db7aa039afd93adc89bdffb7`: **OKX ETH-USDT-SWAP 단일 거래소 OI 681073.165 ETH**, 거래소 관측 `2026-11-16T12:31:03.446Z` (21:31:03.446 KST), 수집 `12:31:03.505247Z`, 내부 `status=VERIFIED`. 이전 17:20 관측보다 진전. Binance OI 또는 전체 시장 OI가 아님.
- GitHub Actions 최근 전체 실행 목록에서 [#43867262400](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43867262400) (12:30:55 UTC) 및 [#43866474618](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43866474618) (12:25:42 UTC) 모두 `workflow_run` success 확인. 독립 `schedule` 인접 2회 성공으로 인정하지 않음. 이번 회차 개별 jobs 원문, API 원시 HTTP 본문, 실행 stdout↔저장 JSON 전체 SHA, 완성 보고서의 실측 반영은 검증하지 못함.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 17:23 KST
- 직전 16:39 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`(blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`) 및 `.github/workflows/eth-oi-okx.yml`(blob `e83eda4680206efbc50952e4e0dde49a501a2c06`) 확인. OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), 관측시각 및 300초 신선도 검사; 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 `eth_oi_okx_latest.json` blob `28b91c35e1b0f2e4704a8481fef5bdb0eb6ebbad`: **OKX ETH-USDT-SWAP 단일 거래소 OI 684769.482 ETH**, 관측 `2026-11-16T08:20:56.555Z` (17:20:56.555 KST), 수집 `08:20:56.630410Z`, 내부 `status=VERIFIED`. 직전 16:35 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- [#43830470167](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43830470167) (08:20:49 UTC)와 [#43829833387](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43829833387) (08:15:52 UTC)는 모두 **보조 `workflow_run` success**. 두 실행의 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 단계 성공만으로 실제 신규 커밋 및 전체 JSON SHA 대조까지 입증하지 않음.
- 최근 `event=schedule` 100건 중 OKX 독립 예약 성공 최신 [#43795139612](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43795139612) (02:56:25 UTC), 이전 #43774432171 (전날 23:22:13 UTC). 인접 독립 예약 2회 연속 성공 미입증. 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 16:39 KST
- 직전 15:29 KST 체크포인트 확인 후 OI 게이트만 재검증. main의 수집기 blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, 워크플로 blob `e83eda4680206efbc50952e4e0dde49a501a2c06` 유지. OKX 공개 API ETH-USDT-SWAP 단일 거래소 `oiCcy`(ETH) 및 300초 신선도 검사; 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob `dbc28d2b2897e5fc9b22efddca05f77b72a4ff40`: **OKX ETH-USDT-SWAP 단일 거래소 OI 681965.413 ETH**, 관측 `2026-11-16T07:35:55.703Z` (16:35:55.703 KST), 수집 `07:35:55.755603Z`, 내부 `status=VERIFIED`. 직전 15:25 관측 이후 갱신. Binance OI/시장 전체 OI 아님.
- 보조 [#43824950169](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43824950169) (07:35:40 UTC)와 [#43824405861](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43824405861) (07:30:53 UTC) 모두 `workflow_run` success; 수집·신선도·커밋 단계 success. **이번에는 최신 job #133156452577 원문 로그를 직접 확인**: 출력 `value=681965.4130000011`은 main JSON과 일치하며 `a5d604c` 커밋 생성 및 `HEAD -> main`, `STORED` 메시지 확인. 단 전체 JSON 바이트 SHA 직접 대조는 별도 미완료.
- `event=schedule` 최근 100건의 OKX 독립 예약 성공 최신은 [#43795139612](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43795139612) (02:56:25 UTC), 이전 #43774432171 (전날 23:22:13 UTC). 인접 독립 예약 2회 연속 성공 미입증. 별도 OKX 원시 HTTP 응답 본문 직접 대조 및 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 15:29 KST
- 직전 14:42 KST 체크포인트 확인 후 OI 선행 게이트만 재검증. main 수집기 `eth_oi_okx_live.py`(blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`)와 워크플로 `.github/workflows/eth-oi-okx.yml`(blob `e83eda4680206efbc50952e4e0dde49a501a2c06`) 재조회. OKX 공개 API ETH-USDT-SWAP 단일 상품의 `oiCcy`(ETH), 관측시각·300초 신선도 검사; 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 `eth_oi_okx_latest.json` blob `5a066c88f6c1b081502e8e83ae1905fc586c6e63`: **OKX ETH-USDT-SWAP 단일 거래소 OI 686863.612 ETH**, 거래소 관측 `2026-11-16T06:25:53.499Z` (15:25:53.499 KST), 수집 `06:25:53.550966Z`, 내부 `status=VERIFIED`. 직전 14:40 관측보다 갱신. Binance 또는 전체 시장 OI가 아님.
- 보조 [#43816673730](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43816673730) (06:25:44 UTC) 및 [#43816117774](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43816117774) (06:20:46 UTC) 모두 `workflow_run` success. 각 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 단계 success만으로 신규 커밋이나 원문 로그↔저장 SHA 일치를 단정하지 않음.
- 최근 GitHub Actions `event=schedule` 100건 중 OKX 독립 예약 성공 최신은 [#43795139612](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43795139612) (02:56:25 UTC), 이전 [#43774432171](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43774432171) (전날 23:22:13 UTC). 인접한 독립 schedule 2회 연속 성공은 입증되지 않음.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 원문 stdout↔저장 JSON 전체 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 회차 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 14:42 KST
- 최신 13:16 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`(blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`), `.github/workflows/eth-oi-okx.yml`(blob `e83eda4680206efbc50952e4e0dde49a501a2c06`) 확인. OKX 공개 API 단일 ETH-USDT-SWAP의 `oiCcy`(ETH), 관측시각·300초 신선도 검사 및 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json` blob `70e42a582151e24eb056b255fd1316bf228f46d0`: **OKX ETH-USDT-SWAP 단일 거래소 OI 682159.019 ETH**, 거래소 관측 `2026-11-16T05:40:54.323Z` (14:40:54.323 KST), 수집 `05:40:54.406546Z`, 내부 `status=VERIFIED`. 직전 13:15 관측 이후 갱신. Binance 또는 전체 시장 OI가 아님.
- [#43811808375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43811808375) (05:40:48 UTC) 및 [#43811246242](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43811246242) (05:35:38 UTC) 모두 **보조 `workflow_run` success**. jobs API에서 각각 API 수집·신선도 검증·JSON 커밋 단계 success 확인. `event=schedule` 최근 100건 중 OKX 독립 성공 최신은 [#43795139612](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43795139612) (02:56:25 UTC), 이전 #43774432171 (전날 23:22:13 UTC): 인접 독립 예약 2회 연속 성공은 입증되지 않음.
- 별도 OKX 원시 HTTP 응답 직접 호출은 실행 환경 DNS 해석 오류로 실패. 최신 job stdout↔저장 JSON 전체 SHA 직접 대조 및 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영도 미검증. jobs의 커밋 단계 성공만으로 신규 커밋 또는 stdout 일치를 단정하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 13:16 KST
- 직전 12:56 KST 체크포인트 확인 후 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py` (blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`), `.github/workflows/eth-oi-okx.yml` (blob `e83eda4680206efbc50952e4e0dde49a501a2c06`) 및 JSON을 직접 조회. OKX 공개 ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존 확인.
- main `eth_oi_okx_latest.json` blob `e8162ed28829ee5da84b598902ed7e6e1b5497f4`: **OKX ETH-USDT-SWAP 단일 거래소 OI 677852.002 ETH**, 거래소 관측 `2026-11-16T04:15:50.167Z` (13:15:50.167 KST), 수집 `04:15:50.243417Z`, 내부 `status=VERIFIED`. 직전 12:55 관측 이후 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 보조 [#43803011912](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43803011912) (04:15:43 UTC) 및 [#43802481712](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43802481712) (04:10:43 UTC) 모두 `workflow_run` success. 각각 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 새 독립 `schedule` 성공 [#43795139612](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43795139612) (02:56:25 UTC)도 jobs 단계 success 확인. 하지만 인접한 독립 예약 2회 연속 성공은 입증되지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 stdout↔저장 JSON 전체 SHA 직접 대조, 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영은 미검증. jobs의 커밋 단계 success만으로 실제 신규 저장 커밋과 stdout 일치를 단정하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 12:56 KST
- 직전 11:38 KST 체크포인트 확인 후 OI 선행 게이트만 재검증. main의 `eth_oi_okx_latest.json` 거래소 관측 `2026-11-16T03:55:49.911Z` (12:55:49.911 KST), 수집 `03:55:50.015271Z`, **OKX ETH-USDT-SWAP 단일 거래소 OI 677425.789 ETH**, 내부 `status=VERIFIED`. 직전 11:35 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- main `.github/workflows/eth-oi-okx.yml`의 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 설정 재확인. [#43801011924](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43801011924) (03:55:43 UTC), [#43800549827](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43800549827) (03:50:46 UTC)는 **모두 보조 workflow_run success**. 두 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 보조 성공을 독립 schedule 연속 성공으로 오인하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 독립 `schedule` 인접 2회 성공, 최신 stdout↔저장 JSON 전체 SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. JSON 내부 VERIFIED와 jobs success만으로 전체 OI 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 11:38 KST
- 직전 10:13 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py` 및 `.github/workflows/eth-oi-okx.yml` 확인: OKX ETH-USDT-SWAP 단일 거래소 공개 API, `oiCcy`(ETH), 관측시각·300초 신선도 검증, 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json` blob SHA `294c20f3fb2de3c7a0bd256546eee95ea507d6ac`: **OKX ETH-USDT-SWAP 단일 거래소 OI 674192.715000001 ETH**, 관측 `2026-11-16T02:35:49.321000+00:00` (11:35:49.321 KST), 수집 `2026-11-16T02:35:49.399139+00:00`, 내부 `status=VERIFIED`. 직전 10:11 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- [#43793119815](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43793119815) (02:35:42 UTC), [#43792636889](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43792636889) (02:30:56 UTC) 모두 **보조 `workflow_run` success**. 각 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 두 성공을 독립 `schedule` 연속 성공으로 인정하지 않음. 조회된 최근 5개 OKX 실행 모두 보조 실행.
- 미검증: 독립 `schedule` 인접 2회 연속 성공, 별도 OKX 원시 HTTP 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영. 내부 `VERIFIED` 및 jobs 단계 success만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 10:13 KST
- 직전 09:43 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main 수집기 `eth_oi_okx_live.py`(blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`)와 워크플로 `.github/workflows/eth-oi-okx.yml`(blob `e83eda4680206efbc50952e4e0dde49a501a2c06`) 확인: OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), 거래소 관측시각·300초 신선도 검사; 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json` blob `f20cdc0ed21d7918bf4f3e972b149804fdb9899e`: **OKX ETH-USDT-SWAP 단일 거래소 OI 671741.759000001 ETH**, 관측 `2026-11-16T01:11:12.082Z` (10:11:12.082 KST), 수집 `01:11:12.135053Z`, 내부 `status=VERIFIED`. 직전 09:41 관측보다 갱신. Binance 또는 시장 전체 OI가 아님.
- 보조 [#43784726695](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43784726695) (01:10:57 UTC) 및 [#43784204941](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43784204941) (01:05:47 UTC) 모두 `workflow_run` success. 최신 실행 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 단계 성공만으로 신규 커밋 또는 stdout↔저장 SHA 직접 일치가 입증되지는 않음.
- 최근 `event=schedule` 100건 중 OKX 독립 예약 성공 최신은 [#43774432171](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43774432171) (23:22:13 UTC), 이전 [#43750090961](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43750090961) (19:02:03 UTC). 인접 독립 예약 2회 연속 성공 미입증. 별도 OKX 원시 HTTP 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 최신 실측 반영 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 09:43 KST
- 직전 09:00 KST 체크포인트를 먼저 확인. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 수집기는 OKX 공개 ETH-USDT-SWAP 단일 상품의 `oiCcy`(ETH) 및 300초 신선도 검사. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main JSON blob SHA `7475e714b97bb43b60890b475266837ccc720f32`: **OKX ETH-USDT-SWAP 단일 거래소 OI 671499.235 ETH**, 거래소 관측 `2026-11-16T00:41:00.529Z` (09:41:00.529 KST), 수집 `00:41:00.581673Z`, 내부 `status=VERIFIED`. 직전 08:55:50.773 KST 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#43781806487](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43781806487) (00:40:52 UTC), [#43781298021](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43781298021) (00:35:43 UTC) success. #43781806487의 수집·신선도·JSON 커밋 단계 success 확인. 성공 단계가 반드시 신규 커밋 생성 및 출력 SHA 일치를 증명하지는 않음.
- 최근 `event=schedule` 100건의 OKX 독립 예약 성공 최신은 #43774432171 (23:22:13 UTC), 이전 #43750090961 (19:02:03 UTC). 인접 독립 예약 2회 연속 성공 미입증. 별도 OKX 원시 HTTP 본문 직접 대조, 최신 job 원문 출력↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 반영도 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 09:00 KST
- 07:29 KST 최신 체크포인트를 먼저 확인하고 main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재검증. 공개 OKX API `ETH-USDT-SWAP`의 `oiCcy` ETH, 관측시각 및 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `b2e0e8e4d6cc831843500e546467eb5ab5f18676`: **OKX ETH-USDT-SWAP 단일 거래소 OI 667638.512 ETH**, 거래소 관측 `2026-11-15T23:55:50.773Z` (08:55:50.773 KST), 수집 `23:55:50.828308Z`, 내부 `status=VERIFIED`. 이전 07:25 관측보다 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 보조 `workflow_run` [#43777420308](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43777420308) (23:55:42 UTC) 및 [#43776992726](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43776992726) (23:50:47 UTC) 모두 success. 두 실행 jobs API에서 API 수집·출력 신선도 검사·JSON 커밋 단계 success 확인. 독립 schedule 연속 성공으로 인정하지 않음.
- 새로운 독립 `schedule` 성공 [#43774432171](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43774432171) (23:22:13 UTC), jobs 단계 모두 success 확인. 이전 독립 성공 #43750090961 (19:02:03 UTC)과 인접 5분 실행이 아니므로 독립 예약 2회 연속 성공 미입증.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 07:29 KST
- 직전 06:16 KST 체크포인트를 먼저 확인하고 OI 전체 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. collector는 OKX 공개 API의 단일 `ETH-USDT-SWAP` `oiCcy`(ETH), API code=0, 거래소 관측시각, 300초 신선도 검사. workflow에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main 최신 JSON blob SHA `3d5e8cfe4ae68490c40f56452946c702603aa331`: **OKX ETH-USDT-SWAP 단일 거래소 OI 670581.455 ETH**, 관측 `2026-11-15T22:25:56.722Z` (07:25:56.722 KST), 수집 `22:25:56.816298Z`, 내부 `status=VERIFIED`. 직전 06:10 관측보다 갱신. Binance OI나 전체 시장 OI가 아님.
- 최신 보조 `workflow_run` [#43769243077](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43769243077) (22:25:48 UTC) 및 [#43768764680](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43768764680) (22:20:40 UTC) 모두 success. 이는 독립 schedule의 인접 2회 성공이 아님.
- 최근 전체 `event=schedule` 목록에서 OKX 독립 예약 성공 최신은 [#43750090961](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43750090961) (19:02:03 UTC), 그 이전 [#43713612207](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43713612207) (12:23:42 UTC). 인접한 독립 예약 2회 연속 성공은 미입증. 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 06:16 KST
- 직전 06:02 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 수집기, 워크플로 및 JSON 확인: OKX 공개 API ETH-USDT-SWAP 단일 거래소 `oiCcy`(ETH), 300초 신선도 검사; 독립 `schedule`과 보조 `workflow_run` 병존.
- main JSON blob SHA `b2c6f71a1c0729cff8b846b4bc84efef24afbdc3`: **OKX ETH-USDT-SWAP 단일 거래소 OI 670444.661 ETH**, 거래소 관측 `2026-11-15T21:10:59.129Z` (06:10:59.129 KST), 수집 `21:10:59.213881Z`, 내부 `status=VERIFIED`. 06:01 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#43762221791](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43762221791) (21:10:46 UTC), [#43761732661](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43761732661) (21:05:41 UTC) 모두 success. 21:15:47 UTC 보조 실행 #43762696948은 조회 당시 in_progress. 독립 예약 2회 연속 성공 증거가 아님.
- 최근 `event=schedule` 조회의 OKX 독립 예약 성공은 #43750090961 (19:02:03 UTC) 등이며 인접한 2회 연속 성공은 확인되지 않음. 별도 OKX 원시 HTTP 본문 교차검증, 최신 job stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 06:02 KST
- 최신 04:51 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 관측시각, 300초 신선도 검증 로직과 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 최신 JSON blob SHA `88e4f7906bea483e6df2340981f7dddda5e4fd86`: **OKX ETH-USDT-SWAP 단일 거래소 OI 670075.426 ETH**, 거래소 관측 `2026-11-15T21:01:10.830Z` (06:01:10.830 KST), 수집 `21:01:10.888957Z`, 내부 `status=VERIFIED`. 직전 04:51 관측보다 갱신. Binance OI 또는 시장 전체 OI 아님.
- 보조 `workflow_run` [#43761264560](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43761264560) (21:01:01 UTC) 및 [#43760782320](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43760782320) (20:55:42 UTC) 모두 success. 두 실행 jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인. 단계 성공만으로 새 커밋 발생이나 로그↔저장 SHA 일치가 입증되지는 않음.
- 최근 전체 `event=schedule` 100건의 OKX 독립 예약 성공 최신은 [#43750090961](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43750090961) (19:02:03 UTC), 이전 #43713612207 (12:23:42 UTC). **인접 독립 예약 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 대조, 최신 job stdout↔저장 JSON 전체 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED와 보조 실행 성공만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 04:51 KST
- 최신 03:22 KST 체크포인트를 먼저 읽고 OI 전체 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 확인. OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), 관측시각 및 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON blob SHA `98720b31889ec825ca4fb8c0f9e253ca6f706a31`: **OKX ETH-USDT-SWAP 단일 거래소 OI 674247.018 ETH**, 거래소 관측 `2026-11-15T19:51:03.941Z` (04:51:03.941 KST), 수집 `19:51:03.993773Z`, 내부 `status=VERIFIED`. 이전 03:20 관측보다 갱신. Binance OI나 시장 전체 OI가 아님.
- 보조 `workflow_run` [#43754688258](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43754688258) (19:50:48 UTC) 및 [#43754219612](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43754219612) (19:45:47 UTC) 모두 success. jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인. 이 두 실행은 독립 schedule이 아님.
- 새 독립 `schedule` 성공 [#43750090961](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43750090961) (19:02:03 UTC) 확인, 해당 jobs 단계도 success. 직전 독립 예약 성공 #43713612207 (12:23:42 UTC)과 인접 5분 실행이 아니므로 **독립 schedule 인접 2회 연속 성공은 여전히 미입증**.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job 원문 stdout↔저장 JSON 전체 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED 및 단계 success만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 03:22 KST
- 직전 03:00 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 OKX OI JSON과 workflow 정의 확인: 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 676355.381 ETH**, 거래소 관측 `2026-11-15T18:20:58.533Z` (03:20:58.533 KST), 수집 `18:20:58.589474Z`, 내부 `status=VERIFIED`. 직전 02:55 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- [#43746234366](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43746234366) (18:20:48 UTC), [#43745760875](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43745760875) (18:15:54 UTC) 모두 **보조 `workflow_run` success**. 두 jobs API에서 API 수집, 출력 신선도 검사, JSON 저장 단계 success 확인. 이는 독립 schedule 연속 성공을 증명하지 않음.
- `event=schedule` 최근 100건 중 OKX 독립 예약 성공 최근 2건은 [#43713612207](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43713612207) (12:23:42 UTC), [#43678396890](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43678396890) (04:49:05 UTC). 인접 독립 예약 2회 연속 성공은 미입증.
- 별도 OKX 원시 HTTP 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번에는 상태 문서만 수정하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 03:00 KST
- 직전 01:12 KST 체크포인트 확인 후 OI 선행 게이트만 점검. main 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병용. OKX ETH-USDT-SWAP 단일 거래소 OI만 대상.
- main `eth_oi_okx_latest.json`: **676164.872 ETH**, 거래소 관측 `2026-11-15T17:55:56.362Z` (02:55:56.362 KST), 수집 `17:55:56.415329Z`, 내부 `status=VERIFIED`. 직전 01:11 관측 이후 갱신. Binance OI나 시장 전체 OI 아님.
- 보조 `workflow_run` [#43743842355](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43743842355) (17:55:47 UTC) 및 [#43743397287](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43743397287) (17:50:54 UTC) 모두 success. 보조 실행은 독립 schedule의 연속 성공 증거가 아님.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 독립 schedule 인접 2회 성공, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 01:12 KST
- 직전 00:35 KST 체크포인트를 먼저 확인하고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 ETH-USDT-SWAP 응답의 `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도 검사를 수행하며 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 병용.
- main JSON blob SHA `8e4b73ccee729d73315c898cbaa3d9daccef7a3b`: **OKX ETH-USDT-SWAP 단일 거래소 OI 685943.543 ETH**, 거래소 관측 `2026-11-15T16:11:02.367Z` (01:11:02.367 KST), 수집 `16:11:02.477399Z`, 내부 `status=VERIFIED`. 00:35 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- [#43734010801](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43734010801) (16:10:54 UTC), [#43733514184](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43733514184) (16:05:40 UTC) 모두 **보조 `workflow_run` success**; jobs API에서 수집·신선도 검증·커밋 단계 모두 success. 직전 미확정 [#43730760046](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43730760046)도 success로 확정. 단계 success는 신규 커밋이나 출력↔저장 SHA 직접 일치를 보장하지 않음.
- 최근 조회된 `event=schedule` 100건의 OKX OI 독립 예약 성공은 #43713612207 (12:23:42 UTC), #43678396890 (04:49:05 UTC) 등이며, **인접 독립 예약 2회 연속 성공은 미입증**. 다른 OKX Funding/Futures CVD 워크플로의 독립 예약 성공은 OI의 성공으로 계산하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 교차검증, 최신 job stdout↔저장 JSON 전체 SHA 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 보고서 호출 규칙의 OKX OI 참조 조항만 확인했으며 완성 보고서 반영으로 간주하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번 변경은 상태 문서만이며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-16 00:35 KST
- 직전 2026-11-15 23:47 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 수집기는 OKX 공개 ETH-USDT-SWAP `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도 검사를 수행하며 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main 최신 JSON blob SHA `236dc0c9979c59ba648e8997108a0e3cffa4daab`: **OKX ETH-USDT-SWAP 단일 거래소 OI 685261.361 ETH**, 관측 `2026-11-15T15:35:52.693000+00:00` (00:35:52.693 KST), 수집 `2026-11-15T15:35:52.744603+00:00`, 내부 `status=VERIFIED`. 이전 23:46 KST 관측보다 갱신됨. Binance OI나 시장 전체 OI 아님.
- [#43730312010](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43730312010) (15:31:04 UTC) 및 [#43729821379](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43729821379) (15:25:43 UTC)는 보조 `workflow_run` success. [#43730760046](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43730760046) (15:35:44 UTC)는 조회 시 완료 결론 없음. 보조 성공을 독립 예약 성공으로 간주하지 않음.
- 최근 `event=schedule` 100건 중 OKX 독립 예약 성공은 #43713612207 (12:23:42 UTC), #43678396890 (04:49:05 UTC) 등이며 인접한 독립 예약 2회 연속 성공 미입증.
- 별도 OKX 원시 HTTP 응답 본문 대조, 이번 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 23:47 KST
- 직전 22:47 KST 체크포인트를 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 확인. OKX 공개 API ETH-USDT-SWAP의 `oiCcy`(ETH), 거래소 관측시각, 300초 신선도 검증과 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 설정 유지.
- main JSON blob SHA `0ee77dcce48ece04dd9edd12a5376f1bf9411d4a`: **OKX ETH-USDT-SWAP 단일 거래소 OI 683136.495 ETH**, 거래소 관측 `2026-11-15T14:46:11.546Z` (23:46:11.546 KST), 수집 `14:46:11.627101Z`, 내부 `status=VERIFIED`. 22:45 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- [#43726140948](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43726140948) (14:46:03 UTC) 및 [#43725676675](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43725676675) (14:40:56 UTC) 모두 **보조 `workflow_run` success**. 두 실행의 jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인. 단계 성공은 실제 신규 커밋이나 전체 SHA 대조의 직접 증거가 아님.
- `event=schedule` 최근 100건에서 OKX 독립 예약 최근 성공은 [#43713612207](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43713612207) (12:23:42 UTC), 이전 [#43678396890](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43678396890) (04:49:05 UTC). 인접 독립 예약 2회 연속 성공 미입증.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 내부 VERIFIED 및 보조 실행 성공만으로 전체 OI 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번 변경은 상태 문서만이며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 22:47 KST
- 최신 21:50 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 공개 OKX API `ETH-USDT-SWAP`의 `oiCcy`(ETH), 관측시각, 300초 신선도 검사 및 독립 `schedule: 2-59/5 * * * *` + 보조 `workflow_run` 설정 유지.
- main JSON blob SHA `c6589a5e4e979809e5f2bdc6a5875d723784b9b4`: **OKX ETH-USDT-SWAP 단일 거래소 OI 682428.332 ETH**, 거래소 관측 `2026-11-15T13:45:58.847Z` (22:45:58.847 KST), 수집 `13:45:58.902355Z`, 내부 `status=VERIFIED`. 21:45 관측 대비 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- 최신 [#43720684474](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43720684474) (13:45:49 UTC) 및 [#43720257727](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43720257727) (13:40:52 UTC) 모두 **보조 `workflow_run` success**. 최근 전체 실행 30건의 OKX 5건 모두 보조 실행.
- `event=schedule` 최근 100건에서 새로 확인된 OKX 독립 예약 성공 [#43713612207](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43713612207) (12:23:42 UTC). 직전 확인된 독립 성공 [#43678396890](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43678396890) (04:49:05 UTC)과 5분 간격 인접 실행이 아니므로 **독립 예약 2회 연속 성공 미입증**.
- 이번 회차 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. API 코드 및 저장 JSON의 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번 변경은 상태 문서만이며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 21:50 KST
- 직전 20:27 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 점검. main의 `.github/workflows/eth-oi-okx.yml`에는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`이 병존함.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 681479.942 ETH**, 거래소 관측 `2026-11-15T12:45:56.668Z` (21:45:56.668 KST), 수집 `12:45:56.739539Z`, 내부 `status=VERIFIED`. 직전 20:26 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- 최근 [#43715486024](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43715486024) (12:45:47 UTC), [#43715075664](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43715075664) (12:40:51 UTC)는 모두 **보조 `workflow_run` success**. 각각 jobs API에서 API 수집·신선도 검증·JSON 저장 단계 success 확인. 이는 독립 예약의 인접 2회 연속 성공을 입증하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 stdout↔저장 JSON 전체 SHA 대조, 독립 `schedule` 인접 2회 연속 성공, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED 및 보조 실행 성공만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 20:27 KST
- 19:48 KST 체크포인트를 먼저 읽고 OI 게이트만 점검. main 수집기 `eth_oi_okx_live.py`와 워크플로 `.github/workflows/eth-oi-okx.yml` 확인: OKX public `ETH-USDT-SWAP`의 `oiCcy`(ETH), 300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json` blob SHA `ef4aaa5b631bcaa11b6cce5d2ba847d6856f9690`: **OKX 단일 거래소 ETH-USDT-SWAP OI 681802.614 ETH**, 거래소 관측 `2026-11-15T11:26:01.761Z` (20:26:01.761 KST), 수집 `11:26:01.856774Z`, 내부 `status=VERIFIED`. 이전 19:45:56 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 최근 [#43708874607](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43708874607) (11:25:46 UTC) 및 [#43708483781](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43708483781) (11:20:53 UTC)은 모두 **보조 `workflow_run` success**. 최근 30개 전체 실행 목록에 나타난 OKX 실행 5건 모두 보조 실행. 독립 예약의 연속 성공으로 인정하지 않음.
- `event=schedule` 최근 100건에서 OKX 독립 예약 성공은 최근 [#43678396890](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43678396890) (04:49:05 UTC), 이전 [#43655293571](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43655293571) (전일 23:51:20 UTC). 인접 5분 독립 예약 2회 연속 성공 미입증.
- 이번 회차 별도 OKX 원시 HTTP 본문 직접 대조, 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED와 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번 변경은 상태 문서만이며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 19:48 KST
- 최신 18:51 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py` 및 `.github/workflows/eth-oi-okx.yml` 확인: OKX 공개 API ETH-USDT-SWAP 단일 거래소 `oiCcy` ETH, 300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 유지.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 681885.221 ETH**, 거래소 관측 `2026-11-15T10:45:56.271Z` (19:45:56.271 KST), 수집 `10:45:56.342229Z`, 내부 `status=VERIFIED`. 직전 18:51 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- [#43705637411](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43705637411) (10:45:47 UTC)와 [#43705243653](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43705243653) (10:40:48 UTC) 모두 **보조 `workflow_run` success**. 두 실행의 jobs API에서 API 수집·출력 신선도 검증·JSON 커밋 단계 success 확인. 단계 성공만으로 신규 커밋과 로그↔저장 전체 SHA 대조를 입증하지 않음.
- 최근 조회된 실행 5건은 모두 보조 `workflow_run`. **독립 `schedule` 인접 2회 연속 성공 미입증**. 별도 OKX 원시 HTTP 응답 본문 대조, 최신 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번 변경은 상태 문서만이며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 18:51 KST
- 직전 17:22 KST 체크포인트를 확인하고 OI 게이트만 점검. main의 수집 코드 및 workflow 설정은 OKX 공개 API `ETH-USDT-SWAP` 단일 거래소 `oiCcy`(ETH), 300초 신선도 검증, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 유지함.
- main `eth_oi_okx_latest.json` blob SHA `cb8bc33b3b9e4255f2648171059c01353076b2d4`: **OKX ETH-USDT-SWAP 단일 거래소 OI 680053.262 ETH**, 거래소 관측 `2026-11-15T09:51:00.472Z` (18:51:00.472 KST), 수집 `09:51:00.529251Z`, 내부 `status=VERIFIED`. 이전 17:20 관측 대비 갱신됨. Binance 또는 전체 시장 OI 아님.
- [#43701198403](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43701198403) (09:50:49 UTC), [#43700801654](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43700801654) (09:45:51 UTC) 모두 **보조 `workflow_run` success**. 각각 jobs API의 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 단계 성공만으로 신규 저장 커밋이나 전체 JSON SHA 일치 입증 불가.
- `event=schedule` 최근 100건의 OKX 독립 예약 성공 최근 [#43678396890](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43678396890) (04:49:05 UTC), 이전 [#43655293571](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43655293571) (전일 23:51:20 UTC). **인접 5분 독립 예약 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번 변경은 상태 문서에만 한정하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터를 변경하지 않음.

## 자동 복구 점검 — 2026-11-15 17:22 KST
- 16:34 KST 최신 체크포인트를 먼저 확인하고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. OKX 공개 API의 ETH-USDT-SWAP 단일 거래소 `oiCcy`(ETH) 및 300초 신선도 검증 코드, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 구성 유지.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 682234.762 ETH**, 관측 `2026-11-15T08:20:59.574Z` (17:20:59.574 KST), 수집 `08:20:59.646542Z`, 내부 `status=VERIFIED`. 이전 16:31 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- [#43694068197](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43694068197) (08:20:50 UTC) 및 [#43693672722](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43693672722) (08:15:48 UTC)는 모두 보조 `workflow_run` success. 두 실행 jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인. 단, 커밋 단계 성공만으로 신규 저장 또는 전체 SHA 동일성 입증 불가.
- `event=schedule` 최근 100건 중 OKX 독립 예약 성공 최근 [#43678396890](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43678396890) (04:49:05 UTC), 이전 [#43655293571](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43655293571) (23:51:20 UTC). 인접 5분 독립 예약 2회 연속 성공은 미입증. 보조 실행을 독립 예약으로 간주하지 않음.
- 별도 OKX 원시 HTTP 본문 직접 교차검증, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 16:34 KST
- 최신 15:45 KST 체크포인트를 먼저 확인하고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 및 보고서 호출 규칙을 재조회. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON blob SHA `dac56aafa1dce93abd15ebc5b3d7c6478a085dac`: **OKX ETH-USDT-SWAP 단일 거래소 OI 685793.107 ETH**, 거래소 관측 `2026-11-15T07:31:06.940Z` (16:31:06.940 KST), 수집 `07:31:06.993178Z`, 내부 `status=VERIFIED`. 이전 15:41 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#43690275511](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43690275511) (07:30:54 UTC), [#43689899455](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43689899455) (07:25:42 UTC) 모두 success. jobs API에서 각각 API 수집, 신선도 검사, JSON 커밋 단계 success 확인. 단, 단계 success만으로 신규 저장 커밋이나 stdout↔저장 JSON 전체 SHA 동일성은 입증되지 않음.
- `event=schedule` 최근 100건 중 OKX 독립 예약 성공 최근 [#43678396890](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43678396890) (04:49:05 UTC), 그 이전 [#43655293571](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43655293571) (23:51:20 UTC). 인접한 5분 독립 예약 2회 연속 성공은 미입증. 보조 실행을 독립 예약으로 오인하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영 미검증. 보고서 호출 규칙에 OI 참조 지시가 존재하는 것은 실제 보고서 반영 증거가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 15:45 KST
- 직전 14:30 KST 체크포인트를 먼저 확인. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`과 보고서 호출 규칙을 재조회. 수집기는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검증. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON blob SHA `2b5ae7971ce73bd71db236a2b7ec1fa44fa04418`: **OKX ETH-USDT-SWAP 단일 거래소 OI 682710.791 ETH**, 거래소 관측 `2026-11-15T06:41:08.260000+00:00` (15:41:08.260 KST), 수집 `06:41:08.313327Z`, 내부 `status=VERIFIED`. 직전 14:25 관측보다 갱신. Binance OI 또는 시장 전체 OI 아님.
- 보조 `workflow_run` [#43686546069](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43686546069) (06:40:51 UTC) 및 [#43686164617](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43686164617) (06:35:47 UTC) 모두 success. 두 실행의 jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 단계 성공만으로 stdout↔JSON 전체 SHA 동일성은 입증되지 않음.
- 최근 `event=schedule` 100건에서 OKX 독립 예약 성공은 [#43678396890](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43678396890) (04:49:05 UTC), 이전 [#43655293571](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43655293571) (23:51:20 UTC). 인접한 5분 독립 schedule 2회 연속 성공 미입증. 보조 workflow_run을 독립 예약으로 간주하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 보고서 호출 규칙에 OKX OI 조회 지시가 존재하지만 실제 보고서 반영의 증거는 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 14:30 KST
- 직전 13:22 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON **OKX ETH-USDT-SWAP 단일 거래소 OI 687744.775 ETH**, 거래소 관측 `2026-11-15T05:25:58.859Z` (14:25:58.859 KST), 수집 `05:25:58.934122Z`, 내부 `status=VERIFIED`, blob SHA `433f443634f424b525572f3ed4e904c888458e95`. 이전 13:20 관측보다 갱신. Binance OI나 전체 시장 OI가 아님.
- [#43681045499](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43681045499) (05:25:49 UTC), [#43680681331](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43680681331) (05:20:48 UTC) 모두 **보조 `workflow_run` success**. 두 실행의 API 수집·신선도 검증·JSON 저장 job 단계 success 확인. 최신 #43681045499의 원문 job 로그에 출력된 OI·관측·수집 시각·필드가 main JSON과 일치하고 로그에 저장 커밋 `225e5af` 및 `STORED` 확인. 전체 JSON blob SHA와 원시 HTTP 본문 독립 대조까지 확인한 것은 아님.
- `event=schedule` 최근 목록에서 OKX 독립 예약 성공 [#43678396890](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43678396890) (04:49:05 UTC) 확인. 그 이전은 [#43655293571](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43655293571) (전일 23:51:20 UTC). **인접 5분 독립 schedule 2회 연속 성공은 미입증**. GitHub schedule 지연·누락 여부 원인 미확정.
- 별도 OKX 원시 HTTP 응답 직접 교차검증 및 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. collector 내부 VERIFIED와 보조 실행 성공만으로 전체 OI 게이트를 통과시키지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 13:22 KST
- 최신 12:34 KST 체크포인트를 먼저 읽고 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 686111.765 ETH**, 거래소 관측 `2026-11-15T04:20:58.361Z` (13:20:58.361 KST), 수집 `04:20:58.413387Z`, 내부 `status=VERIFIED`. 12:31 관측 이후 갱신. Binance OI 또는 시장 전체 OI가 아님.
- GitHub Actions [#43676355763](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43676355763) (04:20:48 UTC) 및 [#43675984087](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43675984087) (04:15:45 UTC) 모두 **보조 `workflow_run` success**. 두 실행의 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 독립 예약 2회 연속 성공의 증거는 아님. 이번 조회 최신 100개 전체 실행에서 OKX 독립 schedule의 인접 2회 성공 확인되지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영은 미검증. `VERIFIED`는 collector 내부 상태이며 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 12:34 KST
- 직전 12:03 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 조회. 워크플로는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 682151.239 ETH**, 거래소 관측 `2026-11-15T03:31:07.965Z` (12:31:07.965 KST), 수집 `03:31:08.048919Z`, 내부 `status=VERIFIED`, blob SHA `f4b7a1e6460cdb434788ed12154ed3793d741ee3`. 이전 12:01 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 최근 [#43672709643](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43672709643) (03:31:01 UTC) 및 [#43672319703](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43672319703) (03:25:46 UTC)은 모두 `workflow_run` success. 이는 독립 schedule 인접 2회 성공의 증거가 아님.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 stdout↔저장 JSON 전체 SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 점검에서 미검증. 독립 schedule의 인접 2회 연속 성공도 미입증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 12:03 KST
- 최신 10:21 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API의 단일 `ETH-USDT-SWAP` `oiCcy`(ETH), 응답 code=0, 거래소 관측시각과 300초 신선도를 검사하며 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`이 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 680268.144 ETH**, 거래소 관측 `2026-11-15T03:01:22.137Z` (12:01:22.137 KST), 수집 `03:01:22.218759Z`, 내부 `status=VERIFIED`, blob SHA `9373b3921d0092ebc3228198dc074cc76c4a528c`. 10:21 관측보다 갱신됨. Binance OI나 시장 전체 OI 아님.
- 보조 `workflow_run` [#43670417826](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43670417826) (03:01:13 UTC) 및 [#43670014340](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43670014340) (02:55:43 UTC) 모두 success. 두 실행의 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 그러나 `Commit` 단계 success만으로 신규 커밋 생성 및 stdout↔저장 JSON 전체 SHA 일치를 확정하지 않음.
- 최근 전체 `event=schedule` 100건에서 OKX 독립 예약 성공은 [#43655293571](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43655293571) (23:51:20 UTC) 및 [#43635097141](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43635097141) (20:00:07 UTC). 인접 5분 독립 예약 2회 연속 성공은 미입증. 보조 실행과 구분.
- 별도 OKX 원시 HTTP 직접 요청은 DNS `Temporary failure in name resolution`로 실패. 최신 실행 원문↔저장 JSON 전체 SHA 직접 대조 및 완성 ETH ESI 2.0 보고서의 실측 OI 반영도 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 10:21 KST
- 최신 10:09 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 수집 코드는 OKX 공개 API `ETH-USDT-SWAP` 단일 상품의 `oiCcy`(ETH), `code=0`, 거래소 관측시각, 300초 신선도 검사를 수행. 워크플로에는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`이 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 688725.996 ETH**, 관측 `2026-11-15T01:21:04.142Z` (10:21:04.142 KST), 수집 `01:21:04.218492Z`, 내부 `status=VERIFIED`, blob SHA `91edbbfb9a748c5fcb8c00dcd3369d9b76f3ccee`. 직전 10:06 관측 이후 갱신. Binance OI나 전체 시장 OI가 아님.
- Actions 최근 보조 `workflow_run` [#43662665047](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43662665047) (01:20:54 UTC)와 [#43662261642](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43662261642) (01:15:53 UTC)는 모두 `success`. 최근 전체 `event=schedule` 100건 중 OKX 독립 예약 성공은 [#43655293571](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43655293571) (23:51:20 UTC), 이전 [#43635097141](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43635097141) (20:00:07 UTC). **인접 독립 예약 2회 연속 성공은 미입증**. 보조 실행 성공을 독립 예약 성공으로 오인하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 이번 실행의 원문 로그↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED 및 Actions 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 10:09 KST
- 최신 체크포인트(08:53 KST)를 먼저 확인하고 OI 선행 게이트만 재검증. `eth_oi_okx_live.py`는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도를 검증. 워크플로는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`을 함께 정의.
- main 최신 `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 684784.545 ETH**, 거래소 관측 `2026-11-15T01:06:03.662Z` (10:06:03.662 KST), 수집 `01:06:03.744393Z`, 내부 `VERIFIED`, blob SHA `85e4288354003de84a41cdc15aed92848a9fa579`. 이전 08:51 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- 보조 `workflow_run` [#43661438391](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43661438391) (01:05:57 UTC)와 [#43661025113](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43661025113) (01:00:59 UTC)는 모두 success. jobs API에서 수집·신선도 검증·커밋 단계 모두 success 확인. 단, 이 둘은 독립 schedule이 아님.
- 최근 `event=schedule` 100건에서 OKX 독립 예약 성공은 [#43655293571](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43655293571) (23:51:20 UTC), 이전 [#43635097141](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43635097141) (20:00:07 UTC). **인접 독립 예약 2회 연속 성공은 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 직접 교차검증, 최신 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. job 단계 성공과 collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번에는 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 08:53 KST
- 최신 체크포인트 확인 후 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. OKX 공개 API 단일 ETH-USDT-SWAP의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도 검증 코드 유지. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 설정 확인.
- main JSON의 **OKX ETH-USDT-SWAP 단일 거래소 OI 683739.694 ETH**, 거래소 관측 `2026-11-14T23:51:28.673Z` (08:51:28.673 KST), 수집 `23:51:28.729571Z`, 내부 `VERIFIED`, blob SHA `8e9b205c19a3c1b7dfc7101412fb9f762cb5af2e`. 이전 07:46 관측보다 갱신. Binance OI 또는 시장 전체 OI 아님.
- 새 독립 `event=schedule` [#43655293571](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43655293571) (23:51:20 UTC / 08:51:20 KST) **success**, jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 모두 success. 이전 독립 예약 성공 [#43635097141](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43635097141) (20:00:07 UTC)과는 약 3시간 51분 간격이므로 **인접한 5분 독립 예약 2회 연속 성공은 여전히 미입증**. 보조 workflow_run과 구분.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 실행 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. job 단계 성공은 전체 게이트 통과의 충분조건이 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 06:20 KST

## 자동 복구 점검 — 2026-11-15 07:47 KST
- 최신 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 공개 OKX ETH-USDT-SWAP 단일 거래소 OI 수집, 응답 code=0·관측시각·300초 신선도 검증 로직 및 독립 `schedule: 2-59/5 * * * *` + 보조 `workflow_run` 설정 유지.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 680698.840 ETH**, 거래소 관측 `2026-11-14T22:46:04.030Z` (07:46:04.030 KST), 수집 `22:46:04.090526Z`, `status=VERIFIED`, blob SHA `550c24b74f9dfbe1ede191465ce8c67a141437b5`. 이전 06:16 관측보다 갱신. Binance OI 또는 시장 전체 OI 아님.
- 보조 `workflow_run` [#43649787205](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43649787205) (22:45:55 UTC) 및 [#43649353146](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43649353146) (22:40:53 UTC) 모두 success; jobs API에서 API 수집·신선도 검증·커밋 단계 각각 success. 단계 성공만으로 각 실행의 신규 커밋이나 전체 SHA 대조를 입증하지 않음.
- 최근 `event=schedule` 100건 중 OKX 독립 예약 성공 [#43635097141](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43635097141) (20:00:07 UTC)과 이전 [#43609708642](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43609708642) (15:21:04 UTC) 확인. **인접 5분 독립 예약 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 교차검증, 최신 실행 원문 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

- 직전 05:49 KST 체크포인트를 먼저 확인. `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 재조회. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존하고 수집기는 OKX 공개 API의 ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 응답 코드, 관측시각, 300초 신선도를 검증.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 680693.275 ETH**, 관측 `2026-11-14T21:16:08.370Z` (06:16:08.370 KST), 수집 `21:16:08.445872Z`; 05:46 관측보다 갱신. Binance 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#43641888110](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43641888110) (21:16 UTC), [#43641440093](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43641440093) (21:11 UTC) 모두 success. 최신 실행 job 원문 로그에서 수집·신선도 PASS와 `STORED` 커밋 `7588aa3` 확인. 로그 출력의 관측시각·OI·USD·수집시각이 main JSON과 일치. 저장 JSON의 전체 SHA 및 별도 OKX 원시 HTTP 본문 직접 대조는 미완료.
- 최근 `event=schedule` 목록의 OKX 독립 예약 성공 [#43635097141](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43635097141) (20:00:07 UTC) 및 이전 [#43609708642](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43609708642) (15:21:04 UTC). 인접 5분 간격 독립 schedule 2회 연속 성공은 입증되지 않음. 최신 독립 실행의 수집·신선도·저장 job 단계는 모두 success.
- 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 05:49 KST
- 최신 04:17 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 응답 코드 및 거래소 관측시각·300초 신선도를 검사함. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 707463.435 ETH**, 거래소 관측 `2026-11-14T20:46:04.873Z` (05:46:04.873 KST), 수집 `20:46:04.925024Z`, 내부 `VERIFIED`, blob SHA `2d62015a139f24059d555f5ef42c191bf063de41`. 04:15 관측 이후 갱신됨. Binance OI 또는 시장 전체 OI 아님.
- Actions [#43639208189](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43639208189) (20:45:50 UTC) 및 [#43638764005](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43638764005) (20:40:47 UTC)는 모두 **보조 `workflow_run` success**. jobs API에서 두 실행의 API 수집·신선도 검증·JSON 커밋 단계 success 확인. 단계 성공만으로 실제 신규 커밋이나 stdout↔저장 JSON SHA 동일성을 입증하지 않음.
- 추가로 **독립 `schedule` 실행 [#43635097141](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43635097141)** (20:00:07 UTC, 05:00:07 KST) success 및 jobs의 세 단계 success 확인. 이전 독립 schedule 성공은 [#43609708642](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43609708642) (15:21:04 UTC). 독립 예약의 인접 2회 연속 성공은 여전히 미입증.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 job 원문 stdout↔저장 JSON 전체 SHA 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 `VERIFIED`는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번에는 상태 문서만 수정하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 04:17 KST
- 직전 03:44 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. OKX 공개 API ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 응답 코드·관측시각·300초 신선도 검사 구현 및 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 설정 확인.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 705743.700 ETH**, 거래소 관측 `2026-11-14T19:15:52.964Z` (04:15:52.964 KST), 수집 `19:15:53.035406Z`, 내부 `VERIFIED`, blob SHA `be76d837f8f9dce21bba924925dd345a45b15768`. 03:40 관측보다 갱신됨. Binance OI나 시장 전체 OI가 아님.
- Actions [#43631123242](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43631123242) (19:15:45 UTC) 및 [#43630665769](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43630665769) (19:10:45 UTC) 모두 **보조 `workflow_run` success**. 두 실행 jobs API의 API 수집·신선도 검사·JSON 저장 단계 success 확인. 이는 독립 예약 실행 2회 연속 성공 증거가 아님.
- 최근 전체 `event=schedule` 100건 중 가장 최근 OKX 독립 예약 성공은 [#43609708642](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43609708642) (15:21:04 UTC), 이전 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC). **인접한 독립 schedule 2회 연속 성공 미입증**.
- 별도 환경에서 OKX 원시 HTTP 호출을 시도했으나 DNS 이름 해석 실패. 최신 job stdout↔저장 JSON 전체 SHA 직접 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 03:44 KST
- 직전 02:19 KST 체크포인트를 먼저 읽고 OI 전체 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`, 보고서 호출 규칙을 재조회. 수집기는 OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도 검사 구현. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 설정 유지.
- main JSON의 **OKX ETH-USDT-SWAP 단일 거래소 OI 704832.441 ETH**, 관측 `2026-11-14T18:40:50.096000+00:00` (03:40:50.096 KST), 수집 `18:40:50.176909Z`, 내부 `VERIFIED`, blob SHA `da08315f2aa7dea9afbf6577bd543643254b2cae`. 직전 02:15 관측보다 갱신. Binance OI 또는 전체 시장 OI 아님.
- Actions [#43627935446](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43627935446) (18:40:43 UTC), [#43627466168](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43627466168) (18:35:39 UTC) 모두 **보조 `workflow_run` success**. 최신 실행 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 이는 독립 schedule 2회 연속 성공 증거가 아님.
- 최근 전체 `event=schedule` 100건 조회에서 가장 최근 독립 OKX 예약 성공은 [#43609708642](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43609708642) (15:21:04 UTC), 그 전 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC). **독립 예약 인접 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 job stdout↔저장 JSON 전체 SHA 직접 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 보고서 호출 규칙에 OKX 단일 거래소 OI 참조 조항이 있으나 실제 보고서 반영 증거는 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번에는 상태 문서만 갱신하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 02:19 KST
- 직전 02:06 KST 체크포인트를 먼저 읽고 OI 전체 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. collector의 OKX 공개 API `ETH-USDT-SWAP` 단일 상품 `oiCcy`(ETH), 응답 `code=0`, 거래소 관측시각 및 300초 신선도 검사 구현 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON **OKX ETH-USDT-SWAP 단일 거래소 OI 707339.047 ETH**, 거래소 관측 `2026-11-14T17:15:52.375Z` (02:15:52.375 KST), 수집 `17:15:52.474148Z`, 내부 `VERIFIED`, blob SHA `1a467af981d1faca4f88636ae7b6e8adf2bb3aec`. 이전 02:06 관측 이후 갱신. Binance OI나 시장 전체 OI 아님.
- Actions [#43620129804](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43620129804) (17:15:45 UTC), [#43619688939](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43619688939) (17:10:51 UTC) 모두 **보조 `workflow_run` success**. 각 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 이는 독립 `schedule`의 인접 2회 연속 성공 증거가 아님.
- **미검증:** 독립 예약 2회 연속 성공, 별도 OKX 원시 HTTP 응답 본문 직접 교차검증, 이번 실행 원문 stdout↔저장 JSON 전체 SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. collector 내부 VERIFIED 및 job 단계 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 02:06 KST
- 직전 01:07 KST 체크포인트를 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 수집기는 OKX 공개 API의 ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), 응답 `code=0`, 관측시각 및 300초 신선도를 검사하도록 구현되어 있음.
- main JSON의 **OKX ETH-USDT-SWAP 단일 거래소 OI 706460.911 ETH**, 거래소 관측 `2026-11-14T17:06:02.854Z` (02:06:02.854 KST), 수집 `17:06:02.938309Z`, 내부 `VERIFIED`, blob SHA `749fc5c39641e89463c287a8b9fbe364b37a03fc`. 직전 01:05 관측보다 갱신됨. Binance OI 또는 시장 전체 OI가 아님.
- 보조 Actions [#43619224708](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43619224708) (17:05:56 UTC) 및 [#43618759823](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43618759823) (17:01:04 UTC) 모두 `workflow_run` success. 두 실행의 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 모두 success 확인. 단계 성공만으로 실제 신규 커밋이나 실행 stdout↔저장 JSON SHA 대조까지 입증되지는 않음.
- 전체 최근 100건의 `event=schedule` 목록에서 가장 최근 OKX 독립 예약 성공은 [#43609708642](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43609708642) (15:21:04 UTC), 그 전 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC). **인접한 독립 schedule 2회 연속 성공 미입증**. 보조 workflow_run 성공과 구분.
- 별도 OKX 원시 HTTP 응답 본문 직접 대조, 최신 실행 원문 stdout↔저장 JSON 전체 SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 회차 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-15 01:07 KST
- 직전 2026-11-14 23:40 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 재조회. 수집기는 OKX 공개 API ETH-USDT-SWAP 단일 상품의 `oiCcy`(ETH), 응답 `code=0`, 거래소 관측시각 및 300초 신선도를 검사하도록 구현됨. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 704757.920 ETH**, 관측 `2026-11-14T16:05:49.009Z` (2026-11-15 01:05:49.009 KST), 수집 `16:05:49.092724Z`, 내부 `VERIFIED`. 직전 23:35 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- Actions [#43613706418](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43613706418) (16:05:42 UTC) 및 [#43613262991](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43613262991) (16:01:01 UTC)는 모두 보조 `workflow_run` success. OI JSON 저장 커밋 [edb8a83](https://github.com/changwookseo/eth-cvd-monitor/commit/edb8a83a508576651e82f69449bfef7ed2f67cc0) (16:05:49 UTC), [52bf7ad](https://github.com/changwookseo/eth-cvd-monitor/commit/52bf7adf9988271008fbf9b7ea09451237e4d2e7) (16:01:12 UTC) 확인. 저장 커밋의 존재는 확인했지만 실행 원문 stdout과 JSON 전체 SHA 대조까지 입증하지 않음.
- 최근 100건의 전체 `event=schedule` 목록에서 가장 최근 OKX 독립 예약 성공 [#43609708642](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43609708642) (15:21:04 UTC), 그 전 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC). **5분 주기의 인접 독립 schedule 2회 연속 성공은 여전히 미입증**. 보조 workflow_run을 독립 예약으로 간주하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 직접 교차검증, 최신 실행 stdout↔저장 JSON 전체 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영은 이번 회차 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 23:40 KST
- 직전 22:50 KST 체크포인트 확인 후 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 상품의 `oiCcy`(ETH), 응답 `code=0`, 거래소 관측시각 및 300초 신선도를 검사하도록 구현됨.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 694299.778 ETH**, 관측 `2026-11-14T14:35:49.184Z` (23:35:49.184 KST), 수집 `14:35:49.244393Z`, 내부 `VERIFIED`, blob SHA `ae974813530d4a8fb655b439c405a8862da01870`. 22:45 관측보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- [#43605679408](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43605679408) (14:35:41 UTC) 및 [#43605263750](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43605263750) (14:31:03 UTC)는 모두 보조 `workflow_run` success. 최신 #43605679408의 API 수집·신선도 검사·JSON 커밋 단계 success를 jobs API에서 확인. 단계 success만으로 실행 원문과 저장 파일 전체 SHA 대조가 입증되는 것은 아님.
- 최근 100개 전체 `event=schedule` 중 OKX 독립 예약 실행은 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC)와 [#43543037732](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43543037732) (01:51:26 UTC) 등이 success이나 수시간 간격. **설정된 5분 주기의 인접 독립 schedule 2회 연속 성공은 미입증**.
- 별도 OKX 원시 HTTP 본문 직접 교차대조, 최신 stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번에는 상태 문서만 변경하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 22:50 KST
- 직전 21:55 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 확인. OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도 검사 구현 유지.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 709913.640 ETH**, 거래소 관측 `2026-11-14T13:45:49.355Z` (22:45:49.355 KST), 수집 `13:45:49.430316Z`, 내부 `VERIFIED`, blob SHA `dfe3dc1ddcb3a810cb846e17372e5bfaf0b914cd`. 이전 21:55 관측 대비 갱신. Binance OI 또는 시장 전체 OI가 아님.
- 보조 Actions [#43601376609](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43601376609) (13:45:42 UTC) 및 [#43600964028](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43600964028) (13:40:42 UTC) 모두 `workflow_run` success. #43601376609 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 성공 단계만으로 신규 커밋이나 stdout↔JSON 전체 SHA 대조가 입증되지는 않음.
- 최근 전체 `event=schedule` 100건 중 OKX 독립 예약 성공은 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC), 이전 [#43543037732](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43543037732) (01:51:26 UTC) 등으로 간격이 수시간. **설정된 5분 주기의 인접 독립 schedule 2회 연속 성공 미입증**. 보조 workflow_run 연속 성공과 구분.
- 미검증: 별도 OKX 원시 HTTP 본문 직접 교차대조, 최신 실행 원문 stdout↔저장 JSON 전체 SHA 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번에는 상태 문서만 변경하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 21:55 KST
- 직전 20:46 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. collector는 OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도를 검증하도록 구현됨.
- main JSON의 **OKX ETH-USDT-SWAP 단일 거래소 OI 705368.241 ETH**, 관측 `2026-11-14T12:55:45.629000+00:00` (21:55:45.629 KST), 수집 `2026-11-14T12:55:45.684377+00:00`, 내부 `VERIFIED`, blob SHA `5e86f6621796c1073e8622179e437f0adc24dd9c`. 이전 20:45 관측보다 갱신. Binance OI 또는 전체 시장 OI가 아님.
- Actions [#43596792278](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43596792278) (12:50:42 UTC) 및 [#43597181681](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43597181681) (12:55:37 UTC) 모두 보조 `workflow_run` success. OI JSON 저장 커밋 [6492a15](https://github.com/changwookseo/eth-cvd-monitor/commit/6492a15f89679c5ef479fd896e14acddc39b1db0) (12:50:51 UTC), [aebec14](https://github.com/changwookseo/eth-cvd-monitor/commit/aebec14d2efc66070a4f917e6de2766cba3b85e7) (12:55:46 UTC) 확인. JSON 파일 조회와 커밋 목록의 시간 관계는 확인했으나 실행 원문↔저장 전체 SHA 대조는 미완료.
- 전체 최근 100건 `event=schedule` 조회에서 가장 최근 OKX 독립 예약 성공 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC), 이전 [#43543037732](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43543037732) (01:51:26 UTC). 인접 독립 예약 2회 연속 성공 미입증. 보조 `workflow_run`은 독립 예약으로 간주하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 실행 원문 stdout↔저장 JSON 전체 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 수집기 내부 `VERIFIED`는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 20:46 KST
- 직전 19:26 KST 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재확인. collector는 OKX 공개 API의 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도를 검증하도록 구현되어 있음.
- main JSON의 **OKX ETH-USDT-SWAP 단일 거래소 OI 706685.857 ETH**, 관측 `2026-11-14T11:45:52.501Z` (20:45:52.501 KST), 수집 `11:45:52.581573Z`, 내부 `VERIFIED`, blob SHA `d743def97d51a311127d20437d78625bde2fabd5`. 19:25 관측 대비 갱신. Binance OI나 전체 시장 OI가 아님.
- Actions [#43591554622](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43591554622) (11:45:45 UTC) 및 [#43591161933](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43591161933) (11:40:43 UTC) 모두 보조 `workflow_run` success. 각 실행의 수집·신선도 검사·커밋 단계가 jobs API에서 success. 단, 단계 성공만으로 신규 JSON 커밋 및 stdout↔blob SHA 일치를 입증하지 않음.
- 최근 100개 `event=schedule` 조회 중 OKX 독립 예약 성공은 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC), 이전 [#43543037732](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43543037732) (01:51:26 UTC). 인접 독립 schedule 2회 연속 성공은 미입증. `workflow_run`을 독립 예약으로 계산하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 교차대조, 최신 실행 stdout↔저장 JSON 전체 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 점검에서 검증되지 않음. 내부 `VERIFIED`는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 이외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 19:26 KST
- 직전 18:16 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 확인. 수집기는 OKX 공개 API 단일 ETH-USDT-SWAP의 `oiCcy`(ETH), 응답 `code=0`, 관측시각 및 300초 신선도를 검사. 워크플로에는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`이 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 705680.736 ETH**, 거래소 관측 `2026-11-14T10:25:42.223Z` (19:25:42.223 KST), 수집 `10:25:42.304720Z`, 내부 `VERIFIED`, blob SHA `6318a320bc44a143fdf94227e030631c040a4362`. 18:15 관측보다 갱신. Binance OI나 전체 시장 OI가 아님.
- 보조 Actions [#43585221661](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43585221661) (10:25:35 UTC) 및 [#43584829023](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43584829023) (10:20:41 UTC)는 모두 `workflow_run` success. 최신 실행의 수집·신선도·JSON 커밋 단계 success를 jobs API로 확인. 실제 OI JSON 저장 커밋 [e7e0e2d](https://github.com/changwookseo/eth-cvd-monitor/commit/e7e0e2d1c24b4b2aa87fc0e60a7be33df8197c67) (10:25:46 UTC) 및 이전 [b0ae59d](https://github.com/changwookseo/eth-cvd-monitor/commit/b0ae59debff458189a8c210be946aef2beb7bd50) (10:20:50 UTC) 확인. 최신 커밋 diff의 OI·관측시각이 main JSON과 일치. 실행 원문 stdout↔저장 전체 SHA 직접 대조까지는 아님.
- 최근 100개 전체 `event=schedule` 실행 중 OKX 독립 예약 성공은 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC) 및 이전 #43543037732 (01:51:26 UTC). **독립 schedule의 인접 2회 연속 성공 미입증**. 보조 실행 성공과 혼동하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 교차대조, 최신 실행 원문 stdout↔저장 JSON 전체 SHA 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 18:16 KST
- 직전 18:07 KST 체크포인트 확인 후 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기는 OKX 공개 API 단일 ETH-USDT-SWAP의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 709349.181 ETH**, 관측 `2026-11-14T09:15:50.315Z` (18:15:50.315 KST), 수집 `09:15:50.391019Z`, 내부 `VERIFIED`, blob SHA `13cca852a22c1ae6e20af583ed212cbf881c399c`. 직전 18:05 관측보다 갱신됨. Binance OI나 시장 전체 OI 아님.
- Actions [#43579709840](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43579709840) (09:15:42 UTC), [#43579298440](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43579298440) (09:10:40 UTC) 모두 보조 `workflow_run` success. 확인된 독립 `schedule` 성공 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC)은 인접 독립 예약 2회 연속 성공의 증거가 아님.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 원문 로그↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서에 최신 OI 실측 반영은 미검증. 수집기 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 18:07 KST
- 직전 16:28 KST 체크포인트를 먼저 읽고 OI 전체 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 및 보고서 호출 규칙 재조회. collector는 OKX 공개 API ETH-USDT-SWAP 단일 계약의 `oiCcy`(ETH), 응답 code=0, 관측시각과 300초 신선도를 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 설정 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 707834.270 ETH**, 관측 `2026-11-14T09:05:46.878Z` (18:05:46.878 KST), 수집 `09:05:46.963499Z`, 내부 `status=VERIFIED`. 직전 16:25 관측보다 갱신. Binance OI나 전체 시장 OI 아님.
- [#43578888972](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43578888972) (09:05:39 UTC)와 [#43578496900](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43578496900) (09:00:57 UTC)는 모두 보조 `workflow_run` success. 최신 실행의 수집·신선도 검증·커밋 단계 success 확인. 이는 개별 신규 JSON 커밋과 stdout SHA 대조를 자동 입증하지 않음.
- 새롭게 확인한 독립 `schedule` 성공은 [#43576665342](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43576665342) (08:36:59 UTC). 이전 독립 예약 성공은 #43543037732 (01:51:26 UTC). 최근 100건 예약 목록에서 **인접 독립 예약 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 job 원문↔저장 JSON 전체 SHA 직접 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 미검증. 보고서 규칙의 OKX OI 참조 조항은 확인했으나 실제 보고서 반영 성공과 구분.
- **OI 전체 게이트 미통과. 펀딩비·선물 CVD 단계 미진입, 전체 복구 미완료, 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 16:28 KST
- 직전 15:48 KST 체크포인트를 읽고 OI 게이트만 재점검. main `eth_oi_okx_latest.json`에 OKX ETH-USDT-SWAP 단일 거래소 OI **703764.466 ETH**, 관측 `2026-11-14T07:25:50.944Z` (16:25:50.944 KST), 수집 `07:25:51.038878Z`, 내부 `VERIFIED` 확인. 직전 15:45 관측보다 갱신됨. Binance OI 또는 전체 시장 OI 아님.
- Actions 최신 실행 #43571052561 (07:25:44 UTC), #43570665538 (07:20:48 UTC) `workflow_run` success 확인. 같은 시각 다수 보조 실행이 발생하며, 독립 `schedule` 인접 2회 성공 증거가 아님.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job 원문↔저장 JSON SHA 직접 대조, 독립 schedule 인접 2회 연속 성공, 완성 ETH ESI 2.0 보고서의 실측 반영은 이번 회차 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 완료 알림 금지.** Binance Cron Secret 미등록 유지, 우회·노출·변경 없음. 기존 지표·보고서·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 15:48 KST
- 최신 14:54 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. OKX 공개 API 단일 ETH-USDT-SWAP의 `oiCcy`(ETH), 거래소 관측시각과 300초 신선도 검증 코드 유지. 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 704573.876 ETH**, 관측 `2026-11-14T06:45:46.494Z` (15:45:46.494 KST), 수집 `06:45:46.575258Z`, 내부 `VERIFIED`, blob SHA `f0fe23bbeb3f7c6cb00d61378859aeadcc105b1f`. 이전 14:50 관측 이후 갱신. Binance 또는 전체 시장 OI 아님.
- Actions [#43567903375](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43567903375) (06:45:40 UTC) 및 [#43567511445](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43567511445) (06:40:43 UTC)는 모두 **보조 `workflow_run` success**. 최신 100개 `event=schedule` 조회에서 OKX 독립 예약 성공은 #43543037732 (01:51:26 UTC), 이전 #43512670076 (전날 21:39:44 UTC)로, 인접 독립 schedule 2회 연속 성공은 미입증.
- 별도 OKX 원시 HTTP 본문 대조, 최신 job stdout↔저장 JSON 전체 SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 회차 미검증. 수집기 내부 VERIFIED와 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 14:54 KST
- 직전 13:33 KST 체크포인트를 먼저 확인한 후 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 행의 `oiCcy` ETH 및 300초 신선도 검사 구현; 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 702082.733 ETH**, 거래소 관측 `2026-11-14T05:50:54.132Z` (14:50:54.132 KST), 수집 `05:50:54.206318Z`, 내부 `VERIFIED`, blob SHA `bca6bc4b6eece331560cefd7196a1cec5af794a4`. 직전 13:31 관측 이후 갱신. Binance OI나 전체 시장 OI가 아님.
- Actions [#43563471005](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43563471005) (05:50:47 UTC) 및 [#43563083076](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43563083076) (05:45:48 UTC)는 모두 보조 `workflow_run` success. 양쪽 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 최근 100개 `event=schedule` 중 OKX 독립 예약 성공은 [#43543037732](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43543037732) (01:51:26 UTC), 이전 #43512670076 (전날 21:39:44 UTC); **인접 독립 schedule 2회 연속 성공 미입증**.
- 이번 회차 별도 OKX 원시 HTTP 본문 교차대조, 최신 실행 원문 stdout↔저장 JSON SHA 대조, 실제 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED 및 보조 실행 success만으로 전체 OI 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 13:33 KST
- 직전 12:40 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 수집기는 OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy` ETH, `code=0`, 300초 신선도 검증 구현. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 저장 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 701074.366 ETH**, 관측 `2026-11-14T04:31:14.391Z` (13:31:14.391 KST), 수집 `04:31:14.444899Z`, 내부 `VERIFIED`, blob SHA `3e0f14de065ccd45e00c7cc4d7664f5ff6a4c14a`. 직전 12:36 관측 이후 갱신. Binance OI나 전체 시장 OI 아님.
- GitHub Actions 최근 [#43557032574](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43557032574) (04:30:59 UTC), [#43556611247](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43556611247) (04:25:49 UTC), [#43556186819](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43556186819) (04:20:49 UTC) 모두 `workflow_run` success. 독립 `schedule` 인접 2회 성공을 증명하지 않음.
- 별도 OKX 원시 HTTP 응답 본문 대조, 최신 job stdout↔저장 JSON 전체 SHA 대조, 실제 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영은 이번 회차 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 12:40 KST
- 직전 11:38 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재점검. main의 `.github/workflows/eth-oi-okx.yml`에 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존 확인.
- main 최신 `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 690014.321 ETH**, 관측 `2026-11-14T03:36:05.905Z` (12:36:05.905 KST), 수집 `03:36:05.994784Z`, 내부 `status=VERIFIED`. 직전 11:35 관측 이후 갱신됨. Binance OI나 전체 시장 OI가 아님.
- 최근 [#43552463922](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43552463922) (03:35:58 UTC), [#43552017633](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43552017633) (03:30:54 UTC)는 모두 **보조 `workflow_run` success**. 최근 100개 `event=schedule` 중 최신 OKX 독립 예약 성공 [#43543037732](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43543037732) (01:51:26 UTC), 이전 #43512670076 (전날 21:39:44 UTC). 인접한 독립 예약 2회 연속 성공은 입증되지 않음.
- 이번 회차 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증. GitHub 저장 JSON 내부 VERIFIED 및 보조 실행 성공만으로 전체 OI 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 11:38 KST
- 10:51 KST 최신 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 수집기는 OKX 공개 API의 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 거래소 관측시각과 300초 신선도 검사를 구현하며 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main 저장 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 680229.218 ETH**, 관측 `2026-11-14T02:35:55.111Z` (11:35:55.111 KST), 수집 `02:35:55.189323Z`, 내부 `VERIFIED`, blob SHA `088383d042f96f2c7e46c4cb3fc9ca19f8189c4a`. 직전 10:50 관측 이후 갱신됨. Binance OI나 시장 전체 OI가 아님.
- Actions 최근 실행 [#43547183635](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43547183635) (02:35:47 UTC), [#43546785327](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43546785327) (02:31:31 UTC) 모두 `workflow_run` success. 최신 독립 예약 성공 [#43543037732](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43543037732) (01:51:26 UTC), 이전 [#43512670076](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43512670076) (전날 21:39:44 UTC) 확인. 조회된 인접 독립 schedule 2회 연속 성공은 입증되지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 이번 회차 미검증. collector 내부 VERIFIED 및 보조 실행 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 10:51 KST
- 최신 09:16 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 재점검. main의 `.github/workflows/eth-oi-okx.yml`에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존을 재확인.
- main 저장 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 696114.797 ETH**, 거래소 관측 `2026-11-14T01:50:54.508000+00:00` (10:50:54.508 KST), 수집 `2026-11-14T01:50:54.589963+00:00`, 내부 `VERIFIED`, blob SHA `846199fa965b8a75ebf2f214b9bb8567563f3120`. 직전 09:15 관측보다 갱신. Binance OI나 전체 시장 OI가 아님.
- GitHub Actions 최근 실행 목록에서 [#43542497583](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43542497583) (01:45:41 UTC), [#43542020771](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43542020771) (01:40:45 UTC)는 `workflow_run` success. 01:50 UTC 실행 #43542977828은 앞선 조회 당시 결론 미확정. 보조 실행을 독립 `schedule` 성공으로 오인하지 않음.
- 독립 `schedule` 인접 2회 연속 성공, 별도 OKX 원시 HTTP 본문 대조, 최신 job stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영은 이번 점검에서 입증되지 않음. JSON 내부 VERIFIED만으로 전체 게이트를 통과시키지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 09:16 KST
- 최신 08:45 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 수집기는 OKX 공개 API 단일 ETH-USDT-SWAP의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도를 검증하며 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 691295.748 ETH**, 관측 `2026-11-14T00:15:57.192Z` (09:15:57.192 KST), 수집 `00:15:57.253608Z`, 내부 `VERIFIED`, blob SHA `3a32028fa8beb5896672c74bfd1340d9f523db35`. 이전 체크포인트보다 관측시각 갱신. Binance OI나 전체 시장 OI 아님.
- GitHub Actions [#43532989442](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43532989442) (00:15:48 UTC) 및 [#43532400587](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43532400587) (00:10:47 UTC)는 모두 보조 `workflow_run` success. 최근 100개 `event=schedule` 조회에서 최신 OKX 독립 예약 성공은 [#43512670076](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43512670076) (전날 21:39:44 UTC), 이전 #43454729243 (15:39:04 UTC). 인접한 독립 예약 2회 연속 성공 미입증. #43512670076 jobs API에서 수집·신선도 검사·JSON 커밋 단계 success 확인.
- 별도 OKX 원시 HTTP 요청은 DNS 해석 실패로 원문 응답 직접 대조 불가. 최신 job stdout↔저장 JSON 전체 SHA 직접 대조 및 **실제 완성 ETH ESI 2.0 보고서에 최신 OI 실측 반영**은 미검증. 보고서 호출 규칙의 OKX 단일 거래소 보조 원천 지침은 확인했으나 실측 보고서 실행의 증거는 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 상태 유지, 우회·노출·등록 없음. 이번에는 상태 문서만 갱신하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 08:45 KST
- 직전 08:05 KST 체크포인트 확인 후 OI 게이트만 점검. main의 OKX OI 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 유지.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 691940.976 ETH**, 거래소 관측 `2026-11-13T23:45:51+00:00` (08:40:58.574 KST), 수집 `2026-11-13T23:45:51.063447+00:00`, 내부 `VERIFIED`, blob SHA `bb0a90dffd443864329f408949ba11111056bf79`. 08:05 체크포인트보다 관측시각이 갱신됨. Binance OI나 시장 전체 OI가 아님.
- [#43528894597](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43528894597) (23:40:50 UTC) 및 [#43528268670](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43528268670) (23:35:39 UTC)은 보조 `workflow_run` 성공. 최신 실행 jobs API에서 수집·신선도 검증·JSON 커밋 단계 success 확인. 이는 독립 schedule 연속 성공을 뜻하지 않으며 commit 단계 success만으로 신규 저장 SHA 대조까지 증명되지 않음.
- 최근 100건 `event=schedule` 중 최신 OKX 독립 예약 성공은 [#43512670076](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43512670076) (21:39:44 UTC), 직전은 #43454729243 (15:39:04 UTC). 인접 5분 독립 예약 2회 연속 성공은 확인되지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 이번 실행 stdout↔저장 JSON SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` 미등록 상태 유지, 우회·노출·수정 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 08:05 KST
- 직전 06:47 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX ETH-USDT-SWAP 단일 종목의 공개 API `oiCcy`(ETH), `code=0`, 관측시각과 300초 신선도 검사를 구현. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 689661.468 ETH**, 관측 `2026-11-13T23:05:52.745Z` (08:05:52.745 KST), 수집 `23:05:52.808442Z`, 내부 `VERIFIED`, blob SHA `69e0f1d9b5d94644e8775dd2e9b071131ab1620e`. 이전 06:45 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- Actions 전체 최근 목록에서 [#43524473048](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43524473048) (23:05:44 UTC) 및 [#43523864109](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43523864109) (23:01:02 UTC) 모두 `workflow_run` success. 최근 schedule 전용 목록에서 최신 OKX 독립 예약 성공은 [#43512670076](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43512670076) (21:39:44 UTC), 그 이전 #43454729243 (15:39:04 UTC). **인접 독립 schedule 2회 연속 성공 미입증**.
- 이번 회차 별도 OKX 원시 HTTP 응답 본문 대조, 최신 job stdout↔저장 JSON 전체 SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. 수집기 내부 VERIFIED 및 보조 실행 성공만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번에는 상태 문서만 갱신하며 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 06:47 KST
- 05:46 KST 최신 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`, 보고서 호출 규칙 직접 조회. 수집기는 OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), code=0, 거래소 관측시각과 300초 신선도 검사를 구현. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 691000.954 ETH**, 관측 `2026-11-13T21:45:59.169Z` (06:45:59.169 KST), 수집 `21:45:59.253556Z`, 내부 `VERIFIED`, blob SHA `304219492dfe5469fef69cd900d4025ffc229f77`. 05:45 관측보다 갱신됨. Binance OI나 전체 시장 OI가 아님.
- GitHub Actions 최근 목록에서 [#43513562162](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43513562162) (21:45:51 UTC), [#43512845107](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43512845107) (21:40:54 UTC) 모두 보조 `workflow_run` success. [#43512670076](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43512670076) (21:39:44 UTC)은 독립 `schedule` success로 확인되어 **새로운 독립 예약 실행 성공 1건**을 추가 확보. 그러나 인접한 독립 예약 실행 2회 연속 성공은 여전히 미입증.
- 이번 점검에서는 별도 OKX 원시 HTTP 응답 본문 대조, 최신 실행 stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영이 검증되지 않음. 수집기 내부 VERIFIED 및 워크플로 success만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 상태 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 05:46 KST
- 최신 04:35 KST 체크포인트 확인 후 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. OKX 단일 ETH-USDT-SWAP `oiCcy` ETH, 거래소 관측시각 및 300초 신선도 검증 로직 유지; 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 695585.009 ETH**, 관측 `2026-11-13T20:45:52.776Z` (05:45:52.776 KST), 수집 `20:45:52.858628Z`, 내부 `VERIFIED`, blob SHA `a285255c9783b2c54935995888f5103b3e6346ec`. 이전 05:40:55.061 KST 관측의 695732.133 ETH보다 갱신. Binance OI/전체 시장 OI 아님.
- [#43504520904](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43504520904) (20:45:45 UTC) 및 [#43503765906](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43503765906) (20:40:46 UTC)는 모두 보조 `workflow_run` success. jobs API에서 수집·신선도 검사·JSON 저장 단계 성공 확인. 최신 job 원문에서 0d11a50 커밋 및 `STORED` 메시지 확인; 최신 stdout의 관측시각·OI 값과 main JSON 일치. 직전 job 원문에서도 20:40:55.061Z, 695732.133 ETH 및 `STORED` 확인. 원시 HTTP 응답 본문을 별도로 취득한 것은 아님.
- 최근 100건 `event=schedule` 조회에서 OKX 독립 schedule 성공 [#43454729243](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43454729243) (2026-11-13 15:39:04 UTC), 이전 [#43385969455](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43385969455) (07:28:11 UTC) 확인. **인접한 독립 schedule 2회 연속 성공 미입증**.
- 별도 OKX 원시 HTTP 응답 본문 교차검증, 최신 실행 stdout↔저장 파일 전체 SHA 동일성 검증, 완성 ETH ESI 2.0 보고서에 최신 OI 실측 반영 검증은 미완료. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 04:35 KST
- 직전 03:26 KST 체크포인트를 먼저 확인하고 OI 전체 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 재조회. 수집기는 OKX 공개 API의 ETH-USDT-SWAP 단일 상품 `oiCcy`(ETH), API code=0, 관측시각 및 300초 신선도 검사를 구현. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 698558.856 ETH**, 관측 `2026-11-13T19:35:49.617Z` (04:35:49.617 KST), 수집 `19:35:49.697486Z`, 내부 `status=VERIFIED`, blob SHA `fc4fcea8604509cf131162fb665febe627089736`. 직전 03:25 관측보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- Actions [#43493688369](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43493688369) (19:35:41 UTC) 및 [#43492912725](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43492912725) (19:30:53 UTC)는 모두 **보조 `workflow_run` success**. 양쪽 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 커밋 단계 success만으로 실제 신규 저장 커밋을 확정하지 않음. 최근 100건 중 조회된 OKX 실행은 보조 `workflow_run`이며 독립 `schedule`의 인접 2회 연속 성공은 미입증.
- 별도 OKX 원시 HTTP 본문 직접 교차검증, 최신 실행 stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 점검에서 확인하지 못함. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 03:26 KST
- 직전 02:19 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), 거래소 관측시각, 300초 신선도 검사를 구현; 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 701200.329 ETH**, 거래소 관측 `2026-11-13T18:25:47.152Z` (2026-11-14 03:25:47.152 KST), 수집 `18:25:47.207910Z`, 내부 `status=VERIFIED`, blob SHA `8deb6874cc2eddaff5e787d9f8347c824deaf215`. 이전 02:15 관측보다 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- GitHub Actions [#43482519377](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43482519377) (18:25:36 UTC), [#43481733397](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43481733397) (18:20:47 UTC)는 모두 **보조 `workflow_run` success**. 두 실행의 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 다만 커밋 단계 성공은 실제 신규 커밋을 보장하지 않으며 독립 `schedule` 인접 2회 성공 증거가 아님.
- 별도 실행환경에서 OKX 원시 HTTP 요청은 DNS 해석 오류로 실패. 최신 실행 원문 stdout↔저장 JSON SHA 직접 대조 및 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영은 미검증. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.**
- Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번에는 상태 문서만 갱신하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 02:19 KST
- 최신 01:31 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 코드에는 OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 관측시각과 300초 신선도 검사가 구현되어 있고 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`이 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 700513.028 ETH**, 관측 `2026-11-13T17:15:54.111Z` (2026-11-14 02:15:54.111 KST), 수집 `17:15:54.186984Z`, 내부 `status=VERIFIED`, blob SHA `f8bee5db466146a0c2e78d72c8c7eba2284d4806`. 직전 01:31 관측보다 진전됨. Binance OI 또는 전체 시장 OI가 아님.
- GitHub Actions [#43471036871](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43471036871) (17:15:45 UTC) 및 [#43470196388](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43470196388) (17:10:50 UTC) 모두 **보조 `workflow_run` success**. 최신 실행 jobs API에서 수집·신선도 검사·JSON 커밋 단계 모두 success 확인. 커밋 단계 success는 신규 저장을 보장하지 않음. 인접 독립 `schedule` 2회 연속 성공은 미입증.
- 이번 회차 별도 OKX 원시 HTTP 응답 직접 교차검증, 최신 실행 stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. 내부 VERIFIED만으로 전체 OI 게이트를 통과시키지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-14 01:31 KST
- 최신 00:23 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 조회. 수집기는 OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), 거래소 관측시각 및 300초 신선도 검사를 수행하도록 구현. 워크플로에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 697677.882 ETH**, 관측 `2026-11-13T16:31:10.613Z` (2026-11-14 01:31:10.613 KST), 수집 `16:31:10.699411Z`, 내부 `status=VERIFIED`, blob SHA `25d57717b04ad260bccae48da76315f880faa12b`. 직전 00:21 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions [#43463475898](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43463475898) (16:31:03 UTC) 및 [#43462630476](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43462630476) (16:25:47 UTC)는 모두 **보조 `workflow_run` success**. 두 실행 jobs API에서 API 수집·출력 신선도 검사·JSON 커밋 단계 success 확인. 다만 커밋 단계 성공만으로 신규 커밋 발생은 확정되지 않으며, 두 실행은 독립 예약 실행 연속 성공의 증거가 아님.
- 이번 회차 **독립 `schedule` 인접 2회 연속 성공, 별도 OKX 원시 HTTP 본문 대조, 실행 stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증**. collector 내부 VERIFIED만으로 전체 게이트를 통과시키지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번에는 상태 문서만 갱신하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터는 변경하지 않음.

## 자동 복구 점검 — 2026-11-14 00:23 KST
- 직전 2026-11-13 23:22 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_latest.json`, `.github/workflows/eth-oi-okx.yml` 직접 조회. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON의 **OKX ETH-USDT-SWAP 단일 거래소 OI 699406.816 ETH**, 거래소 관측 `2026-11-13T15:21:14.165Z` (2026-11-14 00:21:14.165 KST), 수집 `15:21:14.263865Z`, 내부 `status=VERIFIED`. 직전 23:20 관측 이후 갱신. Binance OI 또는 전체 시장 OI 아님.
- 최근 OKX 실행 [#43451728631](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43451728631) (15:21:04 UTC) 및 [#43450851238](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43450851238) (15:15:57 UTC)는 모두 **보조 `workflow_run` success**. OI 저장 커밋 [0b9547e](https://github.com/changwookseo/eth-cvd-monitor/commit/0b9547e98dcd098229829d2921dd8ec04548d11e) (15:21:14 UTC), [970dafb](https://github.com/changwookseo/eth-cvd-monitor/commit/970dafb537298b52b99f6059b6f5876592879d73) (15:16:07 UTC) 확인. 5분 전후 간격의 연속 JSON 갱신 증거이나 독립 예약 연속 성공은 아님.
- 조회된 `event=schedule` 최근 목록의 OKX 독립 성공은 #43385969455 (07:28 UTC), #43339979206 (00:48 UTC) 등이며 **인접 독립 예약 2회 연속 성공 미입증**. 이번 회차 별도 OKX 원시 HTTP 본문 대조, 최신 실행 stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증. JSON 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 23:22 KST
- 직전 22:33 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_latest.json`과 `.github/workflows/eth-oi-okx.yml` 직접 조회. 워크플로는 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main JSON의 **OKX ETH-USDT-SWAP 단일 거래소 OI 701398.431 ETH**, 거래소 관측 `2026-11-13T14:20:58.519Z` (23:20:58.519 KST), 수집 `14:20:58.602491Z`, 내부 `status=VERIFIED`. 이전 22:31 관측 이후 갱신됨. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 최신 OKX 실행 [#43441843897](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43441843897) (14:20:49 UTC) 및 [#43441070924](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43441070924) (14:15:52 UTC) 모두 **보조 `workflow_run` success**. 최신 실행의 jobs API에서 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 이는 독립 `schedule` 인접 2회 성공을 입증하지 않으며 커밋 단계 성공만으로 새 커밋을 확정하지 않음.
- 이번 점검에서 별도 OKX 원시 HTTP 응답 본문 대조, 최신 job stdout↔저장 JSON SHA 직접 대조, 독립 schedule 인접 2회 성공, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 확인되지 않음. JSON 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 22:33 KST
- 직전 22:07 KST 체크포인트를 먼저 읽고 main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 및 보고서 호출 규칙을 직접 재조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 관측시각과 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 704284.816 ETH**, 거래소 관측 `2026-11-13T13:31:13.118Z` (22:31:13.118 KST), 수집 `13:31:13.209717Z`, 내부 `status=VERIFIED`, blob SHA `55348b5aaf949e98dd8d842c94bfd1fda1662d4c`. 이전 22:05 관측 이후 갱신됨. Binance OI 또는 전체 시장 OI가 아님.
- Actions 최근 100개 실행 중 OKX `workflow_run` [#43434325127](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43434325127) (13:31:05 UTC), [#43433554868](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43433554868) (13:25:42 UTC) 모두 success. 최신 실행의 jobs API에서 API 수집, 신선도 검증, JSON 커밋 단계 success 확인. 그러나 이 두 실행은 **독립 schedule이 아닌 보조 workflow_run**이며 커밋 단계 success만으로 신규 저장 여부를 확정하지 않음.
- 별도 환경의 OKX 원시 HTTP 요청은 DNS 해석 실패. 최신 job stdout↔저장 JSON SHA 직접 대조, 독립 schedule의 인접 2회 연속 성공, **실제로 생성된 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영**은 여전히 미검증. 보고서 호출 규칙에 OKX OI 참조가 있음은 확인했으나 실제 완성 보고서 반영 증거는 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 22:07 KST
- 최신 20:48 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 및 보고서 호출 규칙을 직접 조회. 수집기는 OKX 공개 API 단일 ETH-USDT-SWAP의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검증하도록 구현. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 713294.059 ETH**, 거래소 관측 `2026-11-13T13:05:53.557Z` (22:05:53.557 KST), 수집 `13:05:53.616902Z`, 내부 `status=VERIFIED`. 이전 20:45 KST 관측보다 갱신됨. Binance OI 또는 전체 시장 OI 아님.
- Actions 보조 `workflow_run` [#43430682368](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43430682368) (13:05:44 UTC) 및 [#43430011328](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43430011328) (13:01:04 UTC) 모두 success; 두 실행의 수집·신선도 검증·커밋 단계 모두 success. 단계 성공이 반드시 새 커밋을 뜻하지는 않음.
- Actions `event=schedule` 최근 100건의 OKX 독립 예약 실행은 #43385969455 (07:28:11 UTC), #43339979206 (00:48:23 UTC) 등으로 성공했지만 인접 5분 간격 독립 예약 2회 연속 성공은 미입증. 다른 워크플로 예약 실행 및 보조 workflow_run을 합산하지 않음.
- 이번 회차 별도 OKX 원시 HTTP 응답 직접 대조, 최신 실행 stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 20:48 KST
- 최신 20:09 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. 수집기는 OKX 공개 API의 단일 `ETH-USDT-SWAP` 상품 `oiCcy`(ETH), 응답 code=0, 거래소 관측시각 및 300초 신선도를 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 717882.860 ETH**, 거래소 관측 `2026-11-13T11:45:51.078000+00:00`, 수집 `2026-11-13T11:45:51.165710+00:00`, 내부 status=`VERIFIED`, blob SHA `68df9a6dabfe81f93be79c1eb1e66ff77cffb6f0`. 직전 20:05 KST 관측보다 갱신됨. Binance OI 또는 시장 전체 OI가 아님.
- GitHub Actions 최근 보조 실행 [#43419625796](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43419625796) (11:45:43 UTC), [#43418981324](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43418981324) (11:40:48 UTC) 모두 `workflow_run` success. 이는 독립 예약 실행 연속 성공 증거가 아님.
- GitHub Actions 전체 `event=schedule` 최근 100건에서 OKX 독립 예약 성공은 [#43385969455](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43385969455) (07:28:11 UTC), [#43339979206](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43339979206) (00:48:23 UTC) 등으로, **5분 간격 인접 독립 schedule 2회 연속 성공은 입증되지 않음**.
- 이번 점검에서 별도 OKX 원시 HTTP 응답 본문, 최신 실행 stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 검증하지 못함. 내부 VERIFIED는 전체 OI 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 20:09 KST
- 직전 18:59 KST 체크포인트 확인 후 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 및 보고서 호출 규칙 직접 조회. OKX 공개 API `ETH-USDT-SWAP` 단일 상품 `oiCcy`(ETH), `code=0`, 거래소 관측시각과 300초 신선도 검사 로직 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 717493.860 ETH**, 관측 `2026-11-13T11:05:55.898Z` (20:05:55.898 KST), 수집 `11:05:55.976961Z`, 내부 `status=VERIFIED`, blob SHA `eb9a9c519238fb4fd0b59589c42f06f8dee51023`. 직전 18:55 관측 이후 갱신. Binance OI나 시장 전체 OI 아님.
- GitHub Actions [#43414259433](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43414259433) (11:05:47 UTC), [#43413601532](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43413601532) (11:00:59 UTC) 모두 `workflow_run` success. 각 jobs API에서 API 수집·신선도 검증·커밋 단계 success. 독립 예약 실행 연속 성공으로 간주하지 않음.
- 전체 `event=schedule` 조회에서 가장 최근 OKX 독립 예약 성공은 [#43385969455](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43385969455) (07:28:11 UTC), 그 이전 [#43339979206](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43339979206) (00:48:23 UTC). 5분 간격 인접 독립 schedule 2회 성공 미입증. 다른 워크플로의 schedule 성공은 제외.
- 별도 실행환경 OKX 원시 HTTP 요청은 DNS 해석 실패. 이번 실행의 원문 stdout↔저장 JSON SHA 직접 대조 및 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영 미검증. `VERIFIED`는 수집기 내부 상태이며 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서만 갱신하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 18:59 KST
- 최신 17:43 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 및 보고서 호출 규칙을 직접 조회. 수집기는 OKX 공개 API `ETH-USDT-SWAP` 단일 종목의 `oiCcy`(ETH), `code=0`, 관측시각 및 300초 신선도를 검증하도록 구현되어 있음. 워크플로에는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존.
- main JSON의 **OKX ETH-USDT-SWAP 단일 거래소 OI 719511.309 ETH**, 거래소 관측 `2026-11-13T09:55:51.087Z` (18:55:51.087 KST), 수집 `09:55:51.167985Z`, 내부 `status=VERIFIED`, blob SHA `4570a87662ac37c67ff1790af787b300ea3ed847`. 이전 17:40 관측 대비 갱신. Binance OI나 전체 시장 OI가 아님.
- 실제 OI JSON 저장 커밋 [3a9d758](https://github.com/changwookseo/eth-cvd-monitor/commit/3a9d758c33a1d73e9a1aca6742908e7d38d5b181) 및 [555b747](https://github.com/changwookseo/eth-cvd-monitor/commit/555b747051a6030802adef6d17bec73936363501)의 diff를 직접 확인. 각각 18:50:54→18:55:51, 18:45:54→18:50:54 KST의 관측시각 및 OI 수치가 갱신되었으며 최신 커밋 diff는 main JSON과 일치. **연속 저장 확인은 독립 schedule 연속 성공 증거가 아님**.
- 이번 커넥터 도구에는 Actions 전체 실행 목록 조회가 없어 최신 실행의 `event=schedule` 여부 및 인접 독립 예약 2회 성공을 재입증하지 못함. 최신 job 원문 stdout↔저장 JSON SHA 직접 대조, 별도 OKX 원시 HTTP 응답 대조, 실제 완성 ETH ESI 2.0 보고서의 실측 OI 반영도 미검증. 보고서 호출 규칙의 OKX 참조 지시만으로 실측 반영을 인정하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 17:43 KST
- 직전 16:58 KST 체크포인트를 먼저 읽고 OI 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 및 보고서 호출 규칙을 직접 재조회. OKX 공개 API 단일 `ETH-USDT-SWAP`의 `oiCcy`(ETH), `code=0`, 거래소 관측시각 및 300초 신선도 검사 로직 유지.
- main JSON의 **OKX ETH-USDT-SWAP 단일 거래소 OI 712825.850 ETH**, 거래소 관측 `2026-11-13T08:40:58.208Z` (17:40:58.208 KST), 수집 `08:40:58.283718Z`, 내부 `status=VERIFIED`, blob SHA `6f9f874b21ab5e7dd6560198cc7a25f0e3c43be7`. 16:55 KST 관측 이후 갱신. Binance OI 또는 전체 시장 OI가 아님.
- GitHub Actions 최신 OKX 보조 `workflow_run` [#43395106807](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43395106807) (08:40:50 UTC)와 [#43394449629](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43394449629) (08:35:46 UTC) 모두 success. 독립 `schedule` 최근 성공 [#43385969455](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43385969455) (07:28:11 UTC) 및 [#43339979206](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43339979206) (00:48:23 UTC)은 인접한 5분 간격 실행이 아니므로 **독립 예약 2회 연속 성공 미입증**. 다른 워크플로의 예약 성공을 OKX 성공으로 계산하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON SHA 직접 대조, 실제 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 이번 점검에서 입증하지 못함. 보고서 호출 규칙의 OKX 참조 지시만으로 실측 반영을 인정하지 않음. GitHub Actions 예약 실행 간격은 설정값과 실제 실행 시각이 다름; 근거 없는 성공 판정이나 무검증 코드 변경을 하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 16:58 KST
- 최신 15:45 KST 체크포인트를 먼저 읽고 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. collector는 OKX 공개 API `ETH-USDT-SWAP` 단일 상품의 `oiCcy`(ETH), 응답 `code=0`, 관측시각 및 300초 신선도를 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 709963.354 ETH**, 거래소 관측 `2026-11-13T07:55:54.388Z` (16:55:54.388 KST), 수집 `07:55:54.443907Z`, 내부 `status=VERIFIED`, blob SHA `b8dffd62da56c0b8330c20aa90723a8e7d70e21e`. 이전 15:40 KST 관측 대비 갱신. Binance OI 또는 전체 시장 OI 아님.
- GitHub Actions 최근 100건에서 보조 `workflow_run` [#43389272875](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43389272875) (07:55:45 UTC)와 [#43388675427](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43388675427) (07:50:49 UTC) success. 추가로 독립 `schedule` [#43385969455](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43385969455) (07:28:11 UTC) success 확인. 하지만 **독립 schedule의 인접 2회 연속 성공은 여전히 미입증**. workflow_run 성공을 schedule 성공으로 계산하지 않음.
- 별도 환경 OKX 원시 HTTP 요청은 DNS 해석 오류로 실패. 이번 실행의 job 원문 stdout↔저장 JSON SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 미검증. JSON 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 상태 문서 외 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 15:45 KST
- 최신 14:31 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 확인. OKX 공개 API ETH-USDT-SWAP 단일 종목의 `oiCcy`(ETH), 응답 code=0, 관측시각 및 300초 신선도 검증 로직 유지. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- 조회 시점 main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 707633.577 ETH**, 관측 `2026-11-13T06:40:59.797Z` (15:40:59.797 KST), 수집 `06:40:59.855279Z`, 내부 `status=VERIFIED`, blob SHA `3765e398fb40c34c1d100574d7e0e1f5969f2132`. 14:25 KST 대비 갱신. Binance OI 또는 전체 시장 OI 아님.
- 보조 `workflow_run` [#43380379819](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43380379819) (06:40:51 UTC)와 [#43379783229](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43379783229) (06:35:40 UTC) success; jobs API에서 수집·신선도 검사·JSON 커밋 단계 모두 success 확인. 연속 실제 저장 커밋 [43ec0b1](https://github.com/changwookseo/eth-cvd-monitor/commit/43ec0b1b62d6e27bbbdd0c84d7c9ab064bd6f580) (06:41 UTC), [eba9768](https://github.com/changwookseo/eth-cvd-monitor/commit/eba97685b1fc74c5a8f93d4af3f96321ae920689) (06:35 UTC) 확인. 최신 커밋 diff의 OI 및 관측시각은 조회한 main JSON과 일치. 이는 독립 schedule 연속 성공이 아님.
- 전체 `event=schedule` 최근 100건에서 OKX 독립 예약 성공은 #43339979206 (00:48:23 UTC), #43293980765 (전날 19:48:48 UTC)로 인접 5분 예약 2회 연속 성공 미입증. 별도 OKX 원시 HTTP 응답 본문 대조, 최신 job stdout↔저장 JSON SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영도 미검증. 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 이번에는 상태 문서만 수정하고 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터는 변경하지 않음.

## 자동 복구 점검 — 2026-11-13 14:31 KST
- 직전 13:28 KST 체크포인트를 먼저 읽고 OI 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 직접 확인. 수집기는 OKX 공개 API `ETH-USDT-SWAP`의 `oiCcy`(ETH), 응답 `code=0`, 거래소 관측시각 및 300초 신선도를 검사. 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 709400.001 ETH**, 거래소 관측 `2026-11-13T05:25:51.966Z` (14:25:51.966 KST), 수집 `05:25:52.049006Z`, 내부 `status=VERIFIED`, blob SHA `16594aaf08b1b492878d3054211e47b32951afd1`. 직전 13:25 관측 대비 갱신. Binance OI 또는 전체 시장 OI 아님.
- [#43371966780](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43371966780) (05:25:45 UTC), [#43372534220](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43372534220) (05:31:07 UTC) 모두 보조 `workflow_run` success. 두 실행의 수집·신선도·커밋 단계 success 확인. 커밋 단계 success만으로 실제 신규 커밋을 뜻하지 않으며, 05:31 실행의 최신 저장 결과는 이번 점검에서 확인하지 못함.
- 독립 `schedule` 인접 2회 연속 성공 미입증. 별도 OKX 원시 HTTP 응답 직접 대조, 실행 원문 stdout↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영 미검증. 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 13:28 KST
- 직전 12:49 KST 체크포인트를 먼저 확인하고 OI 전체 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. collector는 OKX 공개 API의 ETH-USDT-SWAP 단일 종목 `oiCcy`(ETH), 응답 code=0, 관측시각 및 300초 신선도를 검사하며 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 설정이 유지됨.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 693020.604 ETH**, 관측 `2026-11-13T04:25:52.397Z` (13:25:52.397 KST), 수집 `04:25:52.475174Z`, 내부 `status=VERIFIED`, blob SHA `6c83a4aafdd60aad878d2c02214c018e8ea12614`. 직전 12:45 관측보다 갱신됨. Binance OI나 전체 시장 OI 아님.
- Actions 최근 실행 [#43365453308](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43365453308) (04:25:40 UTC) 및 [#43364907392](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43364907392) (04:20:46 UTC)는 모두 보조 `workflow_run` success. 연속 실행은 관측되지만 독립 예약 2회 성공으로 간주하지 않음.
- 전체 `event=schedule` 최근 100건에서 가장 최근 OKX 독립 예약 성공은 [#43339979206](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43339979206) (00:48:23 UTC), 그 전은 #43293980765 (전날 19:48:48 UTC). 5분 간격 인접 독립 예약 2회 성공은 입증되지 않음.
- 별도 OKX 원시 HTTP 본문 교차검증, 이번 실행 원문 로그↔저장 JSON SHA 직접 대조, 실제 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 이번 점검에서 확인되지 않음. collector 내부 VERIFIED는 전체 게이트 통과가 아님.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 12:49 KST
- 직전 12:02 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 및 보고서 호출 규칙을 직접 조회. 코드의 OKX 공개 API 단일 ETH-USDT-SWAP `oiCcy`(ETH), `code=0`, 거래소 관측시각, 300초 신선도 검증 로직 유지.
- main 최신 JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 656356.139 ETH**, 거래소 관측 `2026-11-13T03:45:56.095Z` (12:45:56.095 KST), 수집 `03:45:56.168883Z`, 내부 `status=VERIFIED`, blob SHA `5e9a3eb4de7783f92b6e3f7eeaf6515d16411dff`. 직전 12:01 관측 대비 연속 갱신. Binance 또는 시장 전체 OI 아님.
- 보조 `workflow_run` [#43361096419](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43361096419) (03:45:49 UTC) success; jobs API에서 API 수집·신선도 검증·JSON 커밋 단계 모두 success. 03:40:56 UTC [#43360574642](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43360574642) 역시 보조 `workflow_run` success. 성공한 커밋 단계가 반드시 신규 저장을 뜻하지는 않음(동일/더 최신 관측이면 SKIP 가능).
- GitHub 전체 `event=schedule` 최근 목록에서 OKX 독립 예약 성공 [#43339979206](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43339979206) (00:48:23 UTC)와 [#43293980765](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43293980765) (전날 19:48:48 UTC) 확인; 두 실행의 jobs 단계는 모두 success. 다만 5분 간격 인접 예약 2회가 아니며, 독립 schedule이 설정된 5분 주기대로 연속 실행되는 것은 입증되지 않음. 실제 연속 수집은 주로 보조 workflow_run 경로에서 관측.
- 별도 실행환경의 OKX 원시 HTTP 직접 요청은 DNS 해석 오류로 실패. 최신 실행 stdout↔저장 JSON SHA 직접 대조 및 실제 생성된 완성 ETH ESI 2.0 보고서의 실측 OI 반영도 미검증. 보고서 호출 규칙에 OKX OI 참조가 있다는 사실만으로 완성 보고서 반영을 인정하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 이번에는 상태 문서만 수정하며 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터는 변경하지 않음.

## 자동 복구 점검 — 2026-11-13 12:02 KST
- 직전 10:53 KST 체크포인트 확인 후 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json` 재조회. 수집 코드는 OKX 공개 API의 ETH-USDT-SWAP `oiCcy`(ETH)와 관측시각·300초 신선도 검사를 수행하며, 워크플로에는 독립 `schedule`과 보조 `workflow_run`이 병존.
- 최신 main JSON: **OKX ETH-USDT-SWAP 단일 거래소 OI 658346.240 ETH**, 관측 `2026-11-13T03:01:09.945Z` (12:01:09.945 KST), 수집 `03:01:10.038530Z`, 내부 `status=VERIFIED`, blob SHA `018f9f7236603c6d44ec45782222653d5606acb4`. 10:50 관측보다 갱신됨. Binance OI나 전체 시장 OI 아님.
- [#43356071535](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43356071535) (03:01:02 UTC) 및 [#43355493378](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43355493378) (02:55:47 UTC)는 모두 **보조 `workflow_run` success**. 두 실행 jobs API에서 API 수집, 출력 신선도 검사, JSON 커밋 단계 모두 success 확인. 단, 단계 success는 실제 신규 커밋 발생 및 로그↔저장 SHA 대조까지 자동으로 입증하지 않음.
- 이번 조회의 최근 100개 전체 `event=schedule` 중 OKX 독립 예약 성공 [#43339979206](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43339979206) (00:48:23 UTC)을 추가 확인. 그 전 OKX 독립 예약 성공은 #43293980765 (전날 19:48:48 UTC). **인접한 독립 예약 2회 연속 성공은 확인되지 않음**.
- 별도 OKX 원시 HTTP 본문 대조, 이번 실행 stdout↔저장 JSON SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 10:53 KST
- 직전 09:47 KST 체크포인트를 먼저 확인하고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 직접 조회. 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 설정 유지.
- main JSON 실측: **OKX ETH-USDT-SWAP 단일 거래소 OI 667991.613 ETH**, 관측 `2026-11-13T01:50:50.686Z` (10:50:50.686 KST), 수집 `01:50:50.767199Z`, `status=VERIFIED`, blob SHA `2bce438c37f284837e587af3849b117a2fa3d420`. 이전 09:45 관측 이후 갱신. Binance 또는 전체 시장 OI가 아님.
- 최근 [#43347276065](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43347276065) (01:45:40 UTC), [#43347873868](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43347873868) (01:50:43 UTC)는 모두 **보조 `workflow_run` success**. 각 jobs API에서 수집·신선도 검증·JSON 커밋 단계 success 확인. 독립 `schedule` 2회 연속 성공 증거로 인정하지 않음.
- 별도 환경에서 OKX 공개 API 원시 HTTP 호출 시 DNS 해석 오류로 실패. 이번 실행의 stdout↔저장 JSON SHA 직접 대조, 독립 예약 실행 인접 2회 연속 성공, 완성 ETH ESI 2.0 보고서에 최신 실측 OI 반영은 미검증. JSON의 내부 VERIFIED는 전체 게이트 통과를 뜻하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 09:47 KST
- 최신 08:40 KST 체크포인트를 먼저 읽고 OI 게이트만 재점검. main의 `eth_oi_okx_live.py`와 `.github/workflows/eth-oi-okx.yml` 직접 확인. OKX public ETH-USDT-SWAP `oiCcy`(ETH), 관측시각, 300초 신선도 검사; 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 661973.990 ETH**, 관측 `2026-11-13T00:45:49.792Z` (09:45:49.792 KST), 수집 `00:45:49.879168Z`, 내부 `status=VERIFIED`, blob SHA `8782e0c24d55509644c49155802473339cabeacf`. 직전 08:35 대비 관측시각 갱신. Binance OI나 시장 전체 OI가 아님.
- 최근 [#43338965366](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43338965366) (00:40:48 UTC) 및 [#43339630087](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43339630087) (00:45:44 UTC) 모두 **보조 `workflow_run` success**. jobs API에서 두 실행 모두 API 수집·신선도 검사·JSON 커밋 단계 success 확인. 독립 `schedule`의 연속 성공으로 인정하지 않음.
- 이번 점검에서는 별도 OKX 원시 HTTP 본문 대조, 최신 stdout↔저장 JSON SHA 직접 대조, 독립 `schedule` 인접 2회 연속 성공, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 검증되지 않음. collector 내부 VERIFIED와 보조 workflow 성공만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 08:40 KST
- 최신 07:47 KST 체크포인트를 먼저 확인하고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml` 검증: OKX 공개 API 단일 ETH-USDT-SWAP, `oiCcy` ETH, 거래소 시각 및 300초 신선도 검사, 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run` 병존.
- main 최신 `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 663411.188 ETH**, 거래소 관측 `2026-11-12T23:35:41.422Z` (08:35:41.422 KST), 수집 `23:35:41.505593Z`, 내부 `status=VERIFIED`, blob SHA `c4140d6eb372e4d73f3e2f530a74fd129b5f19d5`. 07:45 대비 갱신. Binance 또는 전체 시장 OI가 아님.
- 최근 OKX 보조 실행 [#43330154133](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43330154133) (23:35:34 UTC) `workflow_run` success. 23:30 UTC 부근 보조 실행들도 success. 이는 독립 예약 실행 검증이 아님.
- GitHub Actions 전체 `event=schedule` 목록을 100건씩 3페이지 확인하고 OKX 워크플로 경로로 필터링: 최근 독립 OKX 예약 실행은 [#43293980765](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43293980765) (19:48:48 UTC, success), 그 이전 [#43213235886](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43213235886) (11:54:59 UTC, success). 독립 `schedule` 인접 2회 연속 성공은 미입증. 다른 워크플로의 `schedule` 성공을 OKX 성공으로 오인하지 않음.
- 별도 OKX 원시 HTTP 응답 직접 교차검증, 이번 실행 stdout↔저장 SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영은 미검증. collector의 `VERIFIED`만으로 OI 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 07:47 KST
- 직전 06:18 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 검증. main의 `.github/workflows/eth-oi-okx.yml`에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존함을 확인.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 663635.226 ETH**, 거래소 관측 `2026-11-12T22:45:54.198Z` (07:45:54.198 KST), 수집 `22:45:54.252066Z`, 내부 `status=VERIFIED`. Binance 또는 시장 전체 OI가 아님. 06:15 관측 이후 갱신.
- [#43322104330](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43322104330) (22:40:42 UTC), [#43322859084](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43322859084) (22:45:39 UTC)는 모두 **보조 `workflow_run` success**. 각각 jobs API에서 API 수집·출력 신선도 검사·JSON 커밋 단계 success 확인. 독립 `schedule`의 인접 2회 연속 성공으로 인정하지 않음.
- 이번 회차 별도 OKX 원시 HTTP 본문 교차검증, job 원문 stdout↔저장 JSON SHA 직접 대조, 완성 보고서의 실측 OI 반영은 미검증. 저장 JSON과 job 단계 성공만으로 전체 OI 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 06:18 KST
- 최신 05:13 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 점검. main의 `eth_oi_okx_live.py`와 `.github/workflows/eth-oi-okx.yml` 직접 재확인: OKX public API code=0, ETH-USDT-SWAP 단일 행, oi/oiCcy/oiUsd, 거래소 관측시각, 300초 신선도 검증; 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 병존.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 668744.491 ETH**, 관측 `2026-11-12T21:15:47.283Z` (06:15:47.283 KST), 수집 `21:15:47.376527Z`, 내부 `status=VERIFIED`. 05:10 관측 이후 갱신. Binance OI 또는 시장 전체 OI 아님.
- Actions 전체 최근 실행 조회: [#43307638256](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43307638256) (21:10:44 UTC), [#43308481756](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43308481756) (21:15:41 UTC) 모두 `workflow_run` success. 보조 실행 연속 성공은 독립 schedule 연속 성공으로 인정하지 않음.
- Actions `event=schedule` 최근 50건 조회: 가장 최근 OKX 독립 schedule 성공은 [#43293980765](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43293980765) (19:48:48 UTC), 이전 OKX schedule 성공은 #43213235886 (11:54:59 UTC). **인접 독립 schedule 2회 연속 성공 미입증**. 이는 조회된 범위의 관찰이며 모든 과거 실행의 부재를 단정하지 않음.
- 이번 회차에는 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영 검증이 이뤄지지 않음. collector 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과. 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 05:13 KST
- 직전 04:54 KST 체크포인트를 먼저 읽고 OI 선행 게이트만 재검증. main의 `eth_oi_okx_live.py`와 `.github/workflows/eth-oi-okx.yml`을 재확인. API `code=0`, ETH-USDT-SWAP 단일 행, `oi`/`oiCcy`/`oiUsd`, 거래소 관측시각 및 300초 신선도 검증 로직과 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run` 구성 유지.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 669070.525 ETH**, 관측 `2026-11-12T20:10:54.520Z` (05:10:54.520 KST), 수집 `20:10:54.573120Z`, `status=VERIFIED`. 직전 04:50 관측 이후 갱신. Binance 또는 시장 전체 OI가 아님.
- GitHub Actions 최신 전체 실행 목록 및 개별 run 상세에서 [#43296809004](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43296809004) (20:05:36 UTC), [#43297673857](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43297673857) (20:10:45 UTC)의 `ETH OKX Live OI` 실행이 모두 **`workflow_run` success**임을 확인. 인접 5분 구간의 성공은 보조 실행이며 독립 `schedule` 2회 연속 성공으로 인정할 수 없음.
- 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 JSON SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 이번 회차에 검증되지 않음. `VERIFIED`는 collector 내부 검증이며 전체 게이트 통과를 의미하지 않음.
- **OI 전체 게이트 미통과. 펀딩비·선물 CVD 복구 단계 미진입, 전체 복구 미완료, 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 04:54 KST
- 최신 03:43 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. main의 `eth_oi_okx_live.py`는 OKX public API 응답의 `code=0`, 단일 `ETH-USDT-SWAP` 행, `oi`·`oiCcy`·`oiUsd`, 거래소 타임스탬프와 300초 신선도를 검사함. `.github/workflows/eth-oi-okx.yml`은 독립 `schedule: 2-59/5 * * * *` 및 보조 `workflow_run`을 정의함.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 668636.490 ETH**, 관측 `2026-11-12T19:50:49.704Z` (04:50:49.704 KST), 수집 `19:50:49.784791Z`, `status=VERIFIED`. Binance OI나 전체 시장 OI가 아님. 직전 03:40 KST 대비 관측시각 진전.
- GitHub Actions 전체 실행 목록에서 **독립 `schedule` 실행 [#43293980765](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43293980765)** (19:48:48 UTC, success)와 보조 `workflow_run` [#43294301966](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43294301966) (19:50:43 UTC, success) 확인. 최근 조회된 OKX 전용 실행에는 독립 schedule 성공 1건만 확인되어 **인접 독립 schedule 2회 연속 성공은 미입증**. 전체 실행 목록의 최근 구간만 조회했으므로 과거 전체 실행 부재를 의미하지 않음.
- OI 파일 저장 커밋 [516743c](https://github.com/changwookseo/eth-cvd-monitor/commit/516743c0fb5652de0edecd3608676c496ba52bcb) (19:45:46 UTC), [eab494c](https://github.com/changwookseo/eth-cvd-monitor/commit/eab494c06a9d0f1539ee451611a931183f2389fb) (19:48:56 UTC), [8d51539](https://github.com/changwookseo/eth-cvd-monitor/commit/8d515397edbcb419a6212bef96b8a4d5d4c1934f) (19:50:50 UTC) 확인. 최신 커밋의 JSON diff와 main JSON의 관측시각·OI가 일치. 연속 저장은 확인되나 실행 원문 로그와 저장 SHA의 이번 회차 직접 대조는 미수행.
- 미검증: 독립 schedule 인접 2회 연속 성공, 별도 OKX 원시 HTTP 응답 직접 대조, 최신 job stdout↔저장 SHA 직접 대조, **실제로 생성된 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영**. 보고서 호출 규칙의 OKX 보조 원천 참조 지침만 확인했으며 보고서 실측 반영 성공으로 간주하지 않음.
- **OI 전체 게이트 미통과. 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 상태 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 03:43 KST
- 직전 02:14 KST 체크포인트를 먼저 읽고 OI 게이트만 재검증. `eth_oi_okx_live.py`는 OKX public API `ETH-USDT-SWAP`의 `oiCcy`(ETH), `oi`(계약), `oiUsd`와 거래소 타임스탬프를 검증하고 300초 신선도 제한을 적용. 워크플로는 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`을 함께 정의함.
- main `eth_oi_okx_latest.json` 실측: **OKX ETH-USDT-SWAP 단일 거래소 OI 676609.442 ETH**, 관측 `2026-11-12T18:40:49.426Z` (03:40:49.426 KST), 수집 `18:40:49.505023Z`, `status=VERIFIED`. Binance OI 또는 전체 시장 OI가 아님. 직전 체크포인트 02:10:52.512 KST보다 관측시각이 진전됨.
- GitHub 커넥터에서 최신 OI 파일과 워크플로 본문을 읽고, OI 저장 커밋 [c9e8c96](https://github.com/changwookseo/eth-cvd-monitor/commit/c9e8c96b502a96651533c5418be245b496efdecf) 및 [687aa5d](https://github.com/changwookseo/eth-cvd-monitor/commit/687aa5dc3e699dfc16067ed8521adcbdb93cd357)의 존재 및 OI JSON 파일 변경을 확인. 다만 이번 점검에서는 최신 개별 실행의 event 종류·성공 여부·job 원문을 조회하지 못했으므로 두 커밋을 독립 예약 실행 2회 성공의 증거로 간주하지 않음.
- **미검증 게이트:** 인접한 독립 `schedule` 2회 연속 성공, 별도 OKX 원시 HTTP 응답 대조, 최신 실행 로그↔저장 JSON SHA 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. 내부 `VERIFIED`만으로 전체 게이트를 통과시키지 않음.
- **OI 전체 게이트 미통과. 펀딩비·선물 CVD 미진입, 전체 복구 미완료, 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` 미등록 체크포인트 유지; 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-11-13 02:14 KST
- 최신 체크포인트(01:14 KST)를 먼저 읽고 OKX OI 선행 게이트 재검증. `eth_oi_okx_live.py`의 OKX public open-interest API, 300초 신선도 검사, `.github/workflows/eth-oi-okx.yml`의 `schedule: 2-59/5 * * * *` 및 `workflow_run` 구성 확인. 실제 최근 두 실행은 독립 `schedule`이 아닌 `workflow_run`.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 682972.325 ETH**, 관측 `2026-11-12T17:10:52.512Z` (02:10:52.512 KST), 수집 `17:10:52.593491Z`, `status=VERIFIED`. Binance OI 또는 전체 시장 OI가 아님.
- [#43265743724](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43265743724) (17:05 UTC)와 [#43266642603](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43266642603) (17:10 UTC)는 모두 `workflow_run` success. jobs API의 API 수집·신선도·JSON 저장 단계 성공과 **원문 job 로그**를 확인. 로그에 출력된 JSON의 관측시각·OI·USD·수집시각·필드가 각각 저장 커밋 [0b7b1e7](https://github.com/changwookseo/eth-cvd-monitor/commit/0b7b1e7) 및 [59cf942](https://github.com/changwookseo/eth-cvd-monitor/commit/59cf942)의 `eth_oi_okx_latest.json` 내용과 일치함을 직접 대조. 5분 간격 연속 갱신 및 실행 출력↔저장 파일 대조 검증 진척.
- 독립 `schedule` 인접 2회 연속 성공은 미확인. 별도 실행환경에서 OKX API 원시 HTTP 직접 호출은 DNS 해석 오류로 실패해 독립 응답 교차검증 미완료. `docs/ETH_ESI_2_0_REPORT_CALL_RULES.md`의 OKX OI 단일 거래소 실측 참조 규칙은 확인했지만 **실제로 생성된 완성 보고서의 최신 OI 반영은 검증하지 못함**. 원문 job 로그는 collector가 출력한 파싱 결과이며 별도 원시 HTTP 응답 본문 자체는 아님.
- **OI 전체 게이트 미통과. 펀딩비 및 선물 CVD 복구 단계로 넘어가지 않음. 전체 복구 미완료, 완료 알림 금지.** Binance Cron `CRONJOB_API_KEY` Secret 미등록 상태 유지, 우회·노출·수정 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.



## 자동 복구 점검 — 2026-11-13 01:14 KST
- 최신 체크포인트(2026-11-13 00:21 KST) 확인 후 OI 선행 게이트만 재검증. main의 OKX 전용 워크플로 `.github/workflows/eth-oi-okx.yml`에 독립 `schedule: 2-59/5 * * * *`와 보조 `workflow_run`이 병존함을 확인.
- main `eth_oi_okx_latest.json`: **OKX ETH-USDT-SWAP 단일 거래소 OI 681220.455 ETH**, 관측 `2026-11-12T16:11:01.816Z` (2026-11-13 01:11:01.816 KST), 수집 `16:11:01.891253Z`, 내부 `status=VERIFIED`. Binance OI 또는 시장 전체 OI 아님.
- 보조 `workflow_run` [#43254892803](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43254892803) (16:05:43 UTC) 및 [#43255825527](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/43255825527) (16:10:53 UTC) 모두 success. 각 실행의 API 수집, 출력·신선도 검증, JSON 저장 단계 success를 jobs API로 직접 확인. 연속 저장 커밋 [555e711](https://github.com/changwookseo/eth-cvd-monitor/commit/555e711ddf52c01eada2d0e9e19e2b4a00062600) (16:05:55 UTC), [a88531d](https://github.com/changwookseo/eth-cvd-monitor/commit/a88531d4a829aa60d715863bb08bd657b92ae7b0) (16:11:11 UTC) 확인. 이는 독립 schedule 연속 성공 증거가 아님.
- 여전히 미검증: 독립 `schedule` 인접 2회 성공, 외부 OKX 원시 HTTP 응답 직접 대조, 실행 stdout ↔ 저장 JSON SHA 직접 대조, 완성 ETH ESI 2.0 보고서의 최신 실측 OI 반영. JSON 내부 VERIFIED만으로 전체 게이트 통과 불가.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 순차 복구 단계 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret 미등록 체크포인트 유지, 우회·노출·등록 없음. 기존 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.


## 자동 복구 점검 — 2026-12-30 19:50 KST
- 최신 18:50 KST 체크포인트를 먼저 읽고 main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`을 다시 조회. 수집기는 OKX public OI 응답의 `code=0`, 단일 `ETH-USDT-SWAP` 행, `oi`/`oiCcy`/`oiUsd`, 거래소 관측시각 및 300초 제한을 검증하고 JSON을 원자적으로 저장하도록 구성됨. 워크플로는 독립 `schedule: 2-59/5 * * * *`, 수동 dispatch, push 및 보조 `workflow_run`을 유지함. 구성 확인은 실제 예약 실행 증거와 구분함.
- 현재 main JSON 값은 **OKX ETH-USDT-SWAP 단일 거래소 OI 685878.9400000018 ETH**, 관측 `2026-12-30T03:10:48.286Z` (12:10:48.286 KST), 수집 `03:10:48.379910Z`. 19:50:05 KST 기준 약 7시간 39분 17초 경과, 300초 신선도 FAIL. 최신 실측값으로 사용 금지. Binance OI 또는 전체 시장 OI가 아님.
- 이전 체크포인트의 마지막 독립 schedule 성공은 [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) (12:10:37 KST)로 기록되어 있으며, 18:50 기준 최근 24시간 독립 OI 성공 3/288회(1.04%)였다. 이번 실행에서 GitHub 커넥터가 제공하는 workflow-run 조회는 특정 commit의 run 또는 이미 알려진 run의 jobs 조회만 지원하며 저장소 전체의 최신 schedule run 목록 조회 기능은 확인되지 않아, 18:50 이후 신규 schedule 실행·연속 갱신 여부를 독립 재검증하지 못함. 따라서 3/288은 이전 체크포인트 값이지 19:50 현재 새 집계가 아님.
- OKX 공식 API 문서는 `GET /api/v5/public/open-interest` 및 `instType`, 선택적 `instId`와 응답 필드 `oi`, `oiCcy`, `oiUsd`, `ts`를 명시함. 다만 이번 회차에서 OKX 원시 API 실시간 HTTP 본문을 직접 확보하지 못했으므로 JSON의 과거 내부 VERIFIED 상태를 독립 원시 응답 검증으로 간주하지 않음. 최신 실행 stdout↔저장 JSON 대조 및 완성 ESI 2.0 보고서의 실측 OI 반영도 미검증.
- GitHub 공식 문서는 schedule 이벤트가 부하 시 지연되거나 일부 큐 작업이 누락될 수 있고, schedule이 계속 멈춘 경우 associated actor 상태가 원인일 수 있다고 설명함. 이는 가능한 일반 원인일 뿐 이 저장소의 누락 원인으로 확정하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록이며 이번에도 우회·노출·등록하지 않음. 상태 문서 외 기존 코드·현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터 변경 없음.

## 자동 복구 점검 — 2026-12-30 20:50 KST
- 최신 19:50 KST 체크포인트를 먼저 읽고 main의 수집기·workflow·JSON을 재조회. 수집기 blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, workflow ID `398939455` 및 active 상태, cron `2-59/5 * * * *` 확인. 구성은 확인했으나 이것만으로 예약 실행 성공을 의미하지 않음.
- main `eth_oi_okx_latest.json`이 이전 체크포인트 이후 갱신됨. **OKX ETH-USDT-SWAP 단일 거래소 OI 700700.2060000013 ETH**, 관측 `2026-12-30T10:52:51.216Z` (19:52:51.216 KST), 수집 `10:52:51.299769Z` (19:52:51.299769 KST), 관측-수집 차이 0.083769초. USD 환산 1,105,599,820.037102. 기준 20:50:05 KST 데이터 나이 약 57분 13.8초로 300초 신선도 FAIL; 최신 실측값으로 사용 금지. Binance OI 또는 전체 시장 OI가 아님.
- 갱신 커밋 [75fc91c](https://github.com/changwookseo/eth-cvd-monitor/commit/75fc91c50ce039d3e0021a8da91adb3e65dc1f6e)을 직접 조회. 작성자는 `github-actions[bot]`, diff는 OI JSON의 관측시각·수집시각·수량·USD 필드만 변경. 커밋 SHA와 main JSON blob을 확인. 다만 해당 commit에 대한 독립 `schedule` workflow-run 조회 결과는 0건이며, 저장소 전체 최근 schedule 실행 목록/최신 job 로그를 제공하는 연결 도구도 이번 실행에서 확인되지 않음. 따라서 자동 예약 실행인지, 연속 schedule 성공인지 확정하지 않음. 확인된 것은 GitHub Actions bot에 의한 JSON 저장 커밋 1건뿐.
- OKX public API URL 및 collector의 응답 검증 로직은 확인했으나 이번 실행에서 원시 HTTP 응답 본문을 별도 경로로 직접 대조하지 못함. 최신 run stdout↔JSON 직접 대조도 미검증. 보고서 호출규칙은 OKX OI를 단일 거래소 보조 원천으로만 표기하고 300초 신선도 통과 시 사용하도록 명시. main tree에서 보고서 정본/호출규칙은 보존되어 있으나 최신 완성 보고서의 실측 OI 반영 증거는 확인되지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 복구 단계 미진입.** 기존 저장소에 펀딩비/선물 CVD 관련 파일 및 별도 업데이트 커밋이 존재하더라도, 순차 게이트 조건상 이번 회차에서 실행·승격하지 않음. Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록; Secret 읽기/쓰기 접근 불가로 현재 등록 상태는 독립 재확인하지 못했으며, 우회·노출·등록 없음.
- 상태 문서 외 기존 수집 코드, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치 및 180일 백데이터는 변경하지 않음. 전체 복구 미완료, 완료 알림 금지.


## 자동 복구 점검 — 2026-12-30 21:50 KST
- 20:50 KST 체크포인트를 먼저 읽고 main의 OI 수집기·workflow·JSON·보고서 호출규칙을 재조회. 수집기 blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, workflow ID `398939455`, cron `2-59/5 * * * *` 및 기존 원자적 JSON 저장 로직 유지. 구성 확인은 실제 예약 실행 증거와 구분함.
- main `eth_oi_okx_latest.json`은 여전히 **OKX ETH-USDT-SWAP 단일 거래소 OI 700700.2060000013 ETH**, 관측 `2026-12-30T10:52:51.216Z` (19:52:51.216 KST), 수집 `10:52:51.299769Z` (19:52:51.299769 KST). 21:50:05 KST 기준 약 1시간 57분 14초 경과, 300초 신선도 FAIL; 현재 실측값으로 사용 금지. Binance OI 또는 전체 시장 OI가 아님.
- 마지막 OI 데이터 커밋 [75fc91c](https://github.com/changwookseo/eth-cvd-monitor/commit/75fc91c50ce039d3e0021a8da91adb3e65dc1f6e)을 재조회. diff는 JSON의 관측시각·수집시각·OI·USD 필드만 변경했고 작성자는 `github-actions[bot]`. 해당 commit SHA와 main JSON blob 일치. 다만 `event=schedule`로 해당 commit에 연결된 workflow-run 조회 결과는 0건. 따라서 이 저장 커밋을 독립 schedule 실행으로 단정하지 않으며, 연속 schedule 성공 미입증. 저장소 전체 최신 Actions run 목록을 제공하는 GitHub 연결 도구가 없어 20:50 이후 전체 예약 실행 이력도 독립 집계 불가.
- 별도 원시 OKX HTTP 응답 본문, 최신 실행 stdout↔JSON 대조, 완성 ETH ESI 2.0 보고서의 최신 OI 실측 반영은 이번 회차에도 확보되지 않음. 공식 OKX 문서의 `GET /api/v5/public/open-interest` 계약은 재확인했으나, 문서 확인은 실제 응답 검증이 아님. 보고서 호출규칙의 300초 신선도 및 OKX 단일 거래소 표기 제한은 유지.
- OKX funding JSON은 존재하나 마지막 관측시각 `2026-12-30T07:02:11.826Z`로 오래되어 현재값으로 사용 불가. OI 게이트가 미통과이므로 펀딩비 수집 복구 단계로 승격하지 않음. 선물 CVD candidate도 provisional 상태로 두며 실행·승격하지 않음.
- **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.** Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록이며 이번에도 우회·노출·등록하지 않음. 현재 연결 도구로 Secret 쓰기/직접 상태 검증 불가.
- 이번 회차에는 상태 문서만 갱신. OI 수집 코드·workflow·JSON, 현물 CVD·기술지표·보고서 정본·7지표 가중치·180일 백데이터는 변경하지 않음.


## 자동 복구 점검 — 2026-12-31 00:50 KST
- 최신 2026-12-30 23:50 KST 체크포인트를 먼저 읽은 뒤 main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`, 보고서 호출규칙을 재조회. 수집기·workflow 내용은 체크포인트의 blob과 동일하며 workflow ID `398939455`는 `active`, cron은 `2-59/5 * * * *`로 유지. 설정/활성 상태만으로 실행 성공을 추정하지 않음.
- 이번 회차 GitHub Actions 전체 schedule 목록을 새로 조회하고 workflow ID `398939455`로 필터링. 최근 24시간(2026-12-29 15:50Z~2026-12-30 15:50Z) 독립 OI schedule 성공 4건/288개 기대 슬롯(1.39%): [#52575148184](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52575148184) 2026-12-29 17:29:13Z, [#52630851649](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52630851649) 22:49:12Z, [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) 2026-12-30 03:10:37Z, [#52734806209](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52734806209) 10:52:39Z. 간격 약 5시간 20분, 4시간 21분, 7시간 42분이며 마지막 실행 후 이번 기준시각까지 약 4시간 57분. 5분 cadence 연속성 FAIL; 이전 23:50 체크포인트의 4/288 결과와 변화 없음.
- 최신 독립 schedule run [#52734806209](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52734806209) 상세와 job #163213087284의 9개 주요 단계 및 원문 로그를 조회. collector가 출력한 OKX 응답 파싱 결과: ETH-USDT-SWAP OI `700700.2060000013 ETH`, 거래소 관측 `2026-12-30T10:52:51.216Z` (19:52:51.216 KST), 수집 `10:52:51.299769Z` (19:52:51.299769 KST), USD 환산 `1105599820.037102`. API 수집, freshness/output validation, commit 단계 모두 success. 같은 값/관측·수집시각이 main JSON과 일치하며 [#75fc91c](https://github.com/changwookseo/eth-cvd-monitor/commit/75fc91c50ce039d3e0021a8da91adb3e65dc1f6e) 커밋이 github-actions[bot]에 의해 10:52:52Z 생성되고 JSON 단일 파일만 변경한 점까지 로그에서 확인. 이로써 해당 단일 schedule 실행→수집 결과→JSON 저장 연결은 증명됨.
- 2026-12-31 00:50:06 KST 기준 저장 관측값 나이는 약 4시간 57분 15초로 300초 신선도 FAIL. 최신 실측으로 사용 금지. 수치는 OKX ETH-USDT-SWAP 단일 거래소 OI이며 Binance OI 또는 전체 시장 OI가 아님.
- OKX 원시 HTTP 응답 본문을 별도 경로로 독립 확보/대조하지 못함. 이번 외부 API URL 직접 열기도 접근 불가로 실패. collector stdout의 파싱된 응답 필드와 JSON 일치는 확인했으나 raw-body 독립 검증은 미완료.
- 보고서 호출규칙은 `status=VERIFIED` 및 300초 신선도 통과 시에만 OKX ETH-USDT-SWAP 단일 거래소 OI로 표기하도록 유지. 실제 생성된 완성 ESI 2.0 보고서가 최신 실측 OI를 반영했다는 산출물/실행 증거는 확인되지 않음. 보고서 실측 반영 게이트 FAIL.
- Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록. 현재 GitHub 연결 도구로 Secret 읽기/쓰기 지원이 확인되지 않아 상태 재검증 또는 등록 불가; 우회·노출·변경 없음.
- OI 전체 게이트는 5분 연속 예약 실행, 현재 신선도, raw response 독립 대조, 보고서 실측 반영이 미통과. 펀딩비·선물 CVD 복구 단계는 미진입. 이번 회차 상태 문서 외 OI 수집기/workflow/JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-31 01:50 KST
- 최신 2026-12-31 00:50 KST 체크포인트를 먼저 읽고 main 파일을 재조회. `eth_oi_okx_live.py` blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, `.github/workflows/eth-oi-okx.yml` blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, `eth_oi_okx_latest.json` blob `242f26b5eb5ac73541a90fcceae225cbacc35488` 확인. Workflow ID 398939455 active, cron `2-59/5 * * * *` 유지. 수집기는 OKX public open-interest endpoint, 단일 ETH-USDT-SWAP 행, code=0, oi/oiCcy/oiUsd, 거래소 ts, 300초 freshness 및 임시파일→os.replace 저장 로직 유지. 설정만으로 실행 성공을 추정하지 않음.
- GitHub Actions schedule 목록을 이번 회차 새로 조회하고 workflow ID 398939455로 필터링. 최근 24시간(2026-12-29 16:50:05Z~2026-12-30 16:50:05Z)에서 해당 OI workflow의 독립 schedule 성공은 기존 4건 [#52575148184](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52575148184) (2026-12-29 17:29:13Z), [#52630851649](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52630851649) (22:49:12Z), [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) (2026-12-30 03:10:37Z), [#52734806209](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52734806209) (10:52:39Z). 288개 기대 슬롯 중 4건(1.39%)으로 5분 연속 실행 실패. 마지막 OI schedule 이후 약 5시간 57분 경과. 00:50 체크포인트 대비 신규 OI schedule run 또는 JSON 갱신 없음.
- 최신 OI schedule run #52734806209 및 job #163213087284에 대한 00:50 체크포인트의 로그 검증 근거는 유지: job 9개 주요 단계 성공, collector stdout의 파싱된 OKX ETH-USDT-SWAP OI 700700.2060000013 ETH, observed_at 2026-12-30T10:52:51.216Z, fetched_at 10:52:51.299769Z, oiUsd 1105599820.037102와 JSON 및 bot 저장 커밋 [75fc91c](https://github.com/changwookseo/eth-cvd-monitor/commit/75fc91c50ce039d3e0021a8da91adb3e65dc1f6e) 일치. 이는 마지막 성공 실행의 근거이며 이번 회차 신규 수집이 아님.
- 2026-12-31 01:50:05 KST 기준 JSON 관측값 나이는 약 5시간 57분 14초로 300초 제한 초과. 현재 OI 실측으로 사용 금지. 수치는 OKX ETH-USDT-SWAP 단일 거래소 OI이며 Binance OI 또는 전체 시장 OI가 아님.
- OKX API endpoint 직접 열기는 이번 회차 웹 접근 도구에서 internal error로 실패. 별도 원시 HTTP 응답 본문을 확보하지 못했으므로 raw-body 독립 대조는 미검증. collector stdout의 파싱 결과와 저장 JSON 일치만 과거 job 로그에서 확인됨.
- 보고서 호출규칙 `docs/ETH_ESI_2_0_REPORT_CALL_RULES.md`는 OKX 단일 거래소 OI를 300초 freshness 통과 시에만 표기하도록 유지. 완성된 최신 ESI 2.0 보고서 산출물/실행 증거가 이번 OI 값을 반영했다는 증거는 없음. 보고서 실측 반영 게이트 FAIL.
- 전체 schedule feed에서 OKX 펀딩비 workflow #52775576858 (2026-12-30 14:59:22Z) 및 선물 CVD candidate #52775310569 (14:57:48Z)의 schedule 실행도 보였으나, OI 전체 게이트 미통과이므로 해당 단계로 진입하거나 결과를 승격하지 않음.
- Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록. 이번 회차에도 Secret 읽기/쓰기 기능을 사용하지 않았으며 우회·노출·등록 없음.
- 이번 회차는 상태 문서만 갱신. OI 수집기/workflow/JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-31 02:50 KST
- 최신 2026-12-31 01:50 KST 체크포인트를 먼저 읽고 main의 OI 수집기·workflow·JSON·보고서 호출규칙을 재조회. 수집기 blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, JSON blob `242f26b5eb5ac73541a90fcceae225cbacc35488`, workflow ID `398939455` active, cron `2-59/5 * * * *` 유지. 코드의 OKX public OI endpoint, code=0, 단일 ETH-USDT-SWAP 행, oi/oiCcy/oiUsd, 거래소 ts, 300초 제한 및 임시파일→os.replace 저장 로직 확인. 구성/활성은 실행 성공과 구분함.
- GitHub Actions 전체 schedule runs endpoint를 이번 회차 새로 조회. 반환된 최신 100건 중 workflow ID 398939455를 직접 필터링. 최근 24시간(2026-12-30 17:50:05Z~2026-12-31 17:50:05Z) 독립 OI schedule 성공은 3건/288개 기대 슬롯(1.04%): [#52630851649](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52630851649) (2026-12-29 22:49:12Z; window 안), [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) (2026-12-30 03:10:37Z), [#52734806209](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52734806209) (2026-12-30 10:52:39Z). [#52575148184](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52575148184) (12/29 17:29:13Z)는 24시간 창 시작 전이므로 제외. 마지막 OI schedule 이후 6시간 57분 이상 경과. 5분 cadence 연속성 FAIL; 01:50 체크포인트의 4/288에서 rolling 24h 창 이동에 따라 3/288로 감소한 것이며 신규 OI 실행은 없음.
- 최신 독립 schedule run [#52734806209](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52734806209), job `163213087284`를 이번 회차에 다시 조회. 9개 주요 단계 모두 success. 원문 job 로그 재조회 결과 collector 출력: OKX ETH-USDT-SWAP OI `700700.2060000013 ETH`, 거래소 관측 `2026-12-30T10:52:51.216Z` (19:52:51.216 KST), 수집 `10:52:51.299769Z` (19:52:51.299769 KST), USD 환산 `1105599820.037102`; API collector·freshness/output validation·commit 단계 success. 로그에 출력된 파싱 결과와 main JSON 값 일치. [#75fc91c](https://github.com/changwookseo/eth-cvd-monitor/commit/75fc91c50ce039d3e0021a8da91adb3e65dc1f6e)에서 github-actions[bot]이 JSON 단일 파일을 저장한 push 로그도 재확인. 이 단일 schedule 실행→collector output→JSON 저장 연결은 증명되나, 반복/연속 예약 성공은 증명하지 못함.
- 2026-12-31 02:50:05 KST (=2026-12-30 17:50:05Z) 기준 JSON 관측값 나이는 약 6시간 57분 14초로 300초 제한 초과. 현재 실측으로 사용 금지. 해당 값은 **OKX ETH-USDT-SWAP 단일 거래소 OI**이며 Binance OI 또는 전체 시장 OI가 아님.
- OKX 원시 HTTP 응답 본문을 별도 외부 경로에서 독립 확보하지 못함. 이번 웹 직접 API 열기는 접근 오류로 실패. Actions job 로그의 collector 파싱 출력과 저장 JSON 일치는 확인했으나 raw-body 독립 대조는 미검증.
- main tree 재조회 결과 보고서 관련 파일은 정본 `docs/ETH_ESI_2_0_CANONICAL_REPORT.md`, 호출규칙, 검증계약 및 상태 문서만 확인. 별도 생성된 완성 보고서 산출물/실행 증거는 확인되지 않아 최신 OI 실측의 보고서 반영은 미검증. 호출규칙은 OKX 단일 거래소 OI를 300초 freshness 통과 시에만 표기하도록 유지.
- 펀딩비 및 선물 CVD workflow의 과거 schedule 성공은 OI 전체 게이트를 통과시키지 않음. OI 전체 게이트가 미통과이므로 펀딩비·선물 CVD 단계는 미진입/미승격. 과거 펀딩 JSON을 현재값으로 사용하지 않음.
- Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록. 현재 GitHub 연결 도구에서 Secret 읽기/쓰기 지원을 확인하지 못했으며 이번에도 우회·노출·등록·변경 없음.
- 이번 회차 상태 문서만 갱신. OI 수집기/workflow/JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-31 03:50 KST
- 최신 체크포인트(02:50 KST)를 먼저 읽은 뒤 main의 OI 수집기, workflow, JSON, 보고서 호출규칙을 재조회. 수집기 blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`로 기존과 동일. workflow 설정은 `schedule: 2-59/5 * * * *`, 구성 확인만으로 예약 실행 성공을 추정하지 않음.
- main JSON은 새 값으로 갱신됨. **OKX ETH-USDT-SWAP 단일 거래소 OI 678342.7250000011 ETH**, 관측 `2026-12-30T18:18:35.903000+00:00` (2026-12-31 03:18:35.903 KST), 수집 `2026-12-30T18:18:35.985275+00:00` (03:18:35.985 KST), `oi_contracts=6783427.250000012`, `oi_usd=1053405201.0797518`, status VERIFIED. 03:50:07 KST 기준 관측값 나이 약 31분 31초로 300초 제한 초과; 최신 실시간값으로 사용 금지. Binance OI 또는 전체 시장 OI가 아님.
- JSON 변경 커밋 [df3a0b6](https://github.com/changwookseo/eth-cvd-monitor/commit/df3a0b6868c7c50457ef6f306d0d5bec90228d60), 생성시각 2026-12-30 18:18:36Z (2026-12-31 03:18:36 KST), 메시지 `Update verified OKX ETH OI`. 해당 commit SHA에 대해 GitHub 연결 도구로 `event=schedule` 및 `event=push` 실행을 각각 조회했으나 둘 다 연결된 run 0건. 따라서 JSON 신규 저장은 확인되지만 이를 독립 예약 실행으로 단정할 수 없음. 저장소 전체 최신 schedule run 목록 조회 기능은 현재 연결 도구 목록에서 제공되지 않아 03:50 기준 rolling 24h 성공률/연속 실행 횟수를 새로 집계할 수 없음.
- 수집기 소스는 OKX public open-interest endpoint에 요청하고 code=0, 단일 ETH-USDT-SWAP row, oi/oiCcy/oiUsd, 거래소 ts, 300초 freshness를 검증한 뒤 임시파일에서 원자적 replace로 JSON 저장하도록 유지. 이번 회차에서 원시 HTTP response body 또는 최신 Actions job stdout을 별도로 확보하지 못함. JSON의 VERIFIED 표시는 파일 내부 상태이며 이번 회차의 독립 raw-response 검증을 뜻하지 않음.
- 보고서 호출규칙은 status=VERIFIED 및 관측시각 300초 신선도 통과 시에만 OKX ETH-USDT-SWAP 단일 거래소 OI를 표기하도록 유지. 현재 JSON은 300초를 초과하고, 완성 ESI 2.0 보고서에 해당 신규값이 실측 반영된 산출물/실행 증거도 확인하지 못함. 보고서 반영 게이트 FAIL.
- OI 전체 게이트는 연속 schedule 성공, 현재 신선도, raw response 독립 대조, 보고서 실측 반영이 여전히 미통과. 펀딩비 및 선물 CVD로 진입하지 않음. Binance Cron importer의 `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록; 이번에도 Secret 우회·노출·수정 없음.
- 이번 회차는 상태 문서만 갱신. OI 수집기/workflow/JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-31 04:50 KST
- 최신 03:50 KST 체크포인트를 먼저 읽은 뒤 main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`, 보고서 호출규칙 및 정본을 재조회. 수집기 blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, JSON blob `c6f2e5dc978be6263fdbad6c22c8fc93e648f24e`, 호출규칙 blob `ef73b0cf2af72ab9f0f0930947df3c2da8254185`, 정본 blob `00f6c12fec65a88cfcdc03e7a7d786d9570478d0` 확인. workflow 소스에는 `schedule: 2-59/5 * * * *`, workflow_dispatch/push/workflow_run 트리거, contents:write 및 JSON 검증·원자적 저장/commit 절차가 있으나 소스 설정은 실제 schedule 실행 성공 증거와 구분함. 이번 연결에서 workflow 활성 메타데이터 및 저장소 전체 최신 run 목록을 반환하는 GitHub 작업은 제공되지 않아 현재 활성 상태와 rolling 24h schedule 성공률은 독립 재검증 불가.
- 최신 main JSON은 **OKX ETH-USDT-SWAP 단일 거래소 OI 678342.7250000011 ETH**, 관측 `2026-12-30T18:18:35.903000+00:00` (2026-12-31 03:18:35.903 KST), 수집 `2026-12-30T18:18:35.985275+00:00` (03:18:35.985 KST), `oi_contracts=6783427.250000012`, `oi_usd=1053405201.0797518`, 파일 내부 status VERIFIED. 04:50:05 KST 기준 관측 나이 약 1시간 31분 29초로 300초 신선도 FAIL; 현재 실시간값으로 사용 금지. Binance OI 또는 전체 시장 OI가 아님.
- JSON 변경 커밋 [df3a0b6](https://github.com/changwookseo/eth-cvd-monitor/commit/df3a0b6868c7c50457ef6f306d0d5bec90228d60)을 commit-scoped workflow run 조회로 재검증: 해당 SHA의 `event=schedule` 결과 0건, `event=push` 결과 0건. 따라서 03:18 KST JSON 저장 커밋을 독립 예약 실행으로 귀속할 수 없음. 03:50 체크포인트에서 확인된 마지막 확정 schedule→collector stdout→JSON 저장 연결은 과거 #52734806209 / job #163213087284 / commit #75fc91c이며, 이번 회차 신규 연결 증거는 없음.
- 수집기 소스는 OKX public open-interest endpoint, 응답 code=0, 단일 ETH-USDT-SWAP 행, oi/oiCcy/oiUsd, 거래소 ts 및 300초 freshness 검사 후 임시파일→os.replace 저장을 유지. 이번 회차 외부 OKX endpoint 직접 조회는 접근 오류로 실패했고 raw HTTP response body를 별도로 확보하지 못함. collector 코드/JSON의 존재 또는 파일 내부 VERIFIED 표시는 새 실제 API 응답 검증을 대체하지 않음.
- 보고서 호출규칙은 status=VERIFIED와 observed_at_utc 300초 신선도 통과 시에만 OKX ETH-USDT-SWAP 단일 거래소 OI를 표기하도록 유지. 최신 JSON은 stale이며, 완성 ESI 2.0 보고서 산출물/실행 로그에서 해당 관측값이 실측 반영된 증거도 이번 회차에 확인되지 않음. 보고서 반영 게이트 FAIL.
- OI 전체 게이트(연속 schedule 성공, 현재 신선도, raw HTTP 응답 독립 대조, 보고서 실측 반영) 미통과. 펀딩비·선물 CVD 단계는 미진입. Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록이며, 현재 연결 도구로 Secret 읽기/쓰기가 지원되지 않음; 우회·노출·등록·수정 없음.
- 이번 회차에는 상태 문서만 변경. OI 수집기/workflow/JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치 및 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-31 05:50 KST
- 최신 체크포인트(04:50 KST)를 먼저 읽고 main의 `eth_oi_okx_live.py`, `.github/workflows/eth-oi-okx.yml`, `eth_oi_okx_latest.json`, 보고서 호출규칙·정본을 재조회. 수집기 blob `74de5125f0c922d5da55940b69c4a2352650b203`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, JSON blob `c6f2e5dc978be6263fdbad6c22c8fc93e648f24e` 확인. Workflow ID 398939455는 GitHub API에서 `state=active`; cron `2-59/5 * * * *` 유지. 활성/설정은 연속 실행 성공과 구분함.
- 이번 회차에 GitHub 전체 schedule runs API를 새로 조회하고 workflow ID 398939455만 필터링. 최근 24시간(2026-12-29 20:50:05Z~2026-12-30 20:50:05Z) 독립 OI schedule 성공 4건/288개 기대 슬롯(1.39%): [#52630851649](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52630851649) (2026-12-29 22:49:12Z), [#52668769905](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52668769905) (2026-12-30 03:10:37Z), [#52734806209](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52734806209) (2026-12-30 10:52:39Z), [#52811439654](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52811439654) (2026-12-30 18:18:26Z). KST로 각각 12/30 07:49:12, 12/30 12:10:37, 12/30 19:52:39, 12/31 03:18:26. 성공 간격 약 4시간 21분, 7시간 42분, 7시간 26분. 5분 cadence 연속 갱신은 FAIL.
- 최신 독립 schedule run [#52811439654](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52811439654), job `163473940813`를 조회. run event=schedule, conclusion=success. Job 9개 주요 단계 모두 성공. 원문 job 로그에서 collector가 OKX ETH-USDT-SWAP 응답을 파싱해 `value=678342.7250000011 ETH`, `oi_contracts=6783427.250000012`, `oi_usd=1053405201.0797518`, 거래소 관측 `2026-12-30T18:18:35.903000+00:00` (2026-12-31 03:18:35.903 KST), 수집 `18:18:35.985275Z` (03:18:35.985275 KST)를 출력. freshness/output validation PASS. 이어 `github-actions[bot]`이 JSON 단일 파일을 [df3a0b6](https://github.com/changwookseo/eth-cvd-monitor/commit/df3a0b6868c7c50457ef6f306d0d5bec90228d60)에 저장했고 push 성공 및 STORED 로그 확인. run→collector parsed response→freshness validation→JSON commit 연결을 이번 회차에서 증명함.
- 현재 main JSON은 위 값과 일치하며 파일 내부 status VERIFIED. 2026-12-31 05:50:05 KST 기준 관측값 나이는 약 2시간 31분 29초로 300초 freshness 제한 초과; 최신 실시간 OI로 사용 금지. 이 수치는 **OKX ETH-USDT-SWAP 단일 거래소 OI**이며 Binance OI나 전체 시장 OI가 아님. Workflow 활성 및 단일 실행 성공은 확인했지만, 최근 24시간 4/288 성공이고 수시간 공백이 있어 연속 예약 실행 게이트 FAIL.
- OKX 공식 문서는 `GET /api/v5/public/open-interest`의 `instId`, `oi`, `oiCcy`, `oiUsd`, `ts` 응답 규격을 명시함. 이번 회차 원문 Actions 로그에는 API에서 파싱된 응답 필드가 출력되어 있으나, 원시 HTTP response body를 별도 외부 경로로 독립 확보하지는 못함(직접 endpoint 열기 접근 오류). parsed collector output과 저장 JSON 일치는 확인; raw-body independent cross-check는 미검증.
- 보고서 호출규칙은 `status=VERIFIED` 및 `observed_at_utc` 300초 freshness 통과 시에만 OKX ETH-USDT-SWAP 단일 거래소 OI를 표기하도록 유지. 현재 JSON은 stale이며 완성 ESI 2.0 보고서 산출물/실행 증거에서 이 관측값이 실제 반영된 증거는 확인되지 않음. 보고서 실측 반영 게이트 FAIL.
- OI 전체 게이트(연속 schedule 성공, 현재 신선도, raw HTTP response 독립 대조, 보고서 실측 반영) 미통과. 펀딩비·선물 CVD 단계는 미진입. Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록; Secret 읽기/쓰기 기능은 이번에도 사용하지 않았으며 우회·노출·등록·수정 없음.
- 이번 회차 상태 문서만 갱신. OI 수집기/workflow/JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-31 06:50 KST
- 최신 원격 체크포인트(05:50 KST)를 먼저 읽고 main 파일을 직접 재조회. 현재 main에서 확인한 `eth_oi_okx_live.py` blob은 `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, `.github/workflows/eth-oi-okx.yml` blob은 `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, `eth_oi_okx_latest.json` blob은 `c6f2e5dc978be6263fdbad6c22c8fc93e648f24e`. 체크포인트에 기록된 collector blob `74de5125...`와 이번 main 직접 조회 blob `6661e379...`가 달라 현재 main 조회 결과를 기준으로 기록. Workflow 소스의 cron은 `2-59/5 * * * *`; 파일 설정만으로 실행 성공을 추정하지 않음.
- OI 최신 JSON은 **OKX ETH-USDT-SWAP 단일 거래소 OI 678342.7250000011 ETH**, 관측 `2026-12-30T18:18:35.903000+00:00` (12/31 03:18:35.903 KST), 수집 `2026-12-30T18:18:35.985275+00:00` (03:18:35.985 KST), 계약 `6783427.250000012`, USD `1053405201.0797518`, 파일 내부 status VERIFIED. 06:50:05 KST 기준 관측 나이 약 3시간 31분 29초로 300초 freshness FAIL; 현재 실시간 OI로 사용 금지. Binance OI 또는 전체 시장 OI가 아님.
- 이전에 확인된 마지막 OI 독립 schedule run [#52811439654](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52811439654), job `163473940813`를 이번 회차에 재조회. Run/job success, collector·freshness/output validation·commit 단계 성공. 원문 로그에 OKX ETH-USDT-SWAP OI `678342.7250000011 ETH`, 관측/수집시각, 계약·USD 값이 출력되고 300초 검증 PASS. 이 run의 JSON 저장은 이전 [df3a0b6](https://github.com/changwookseo/eth-cvd-monitor/commit/df3a0b6868c7c50457ef6f306d0d5bec90228d60)와 연결된 단일 실행 증거임; 이번 회차의 신규 수집은 아님.
- 최근 main 커밋 검색 결과 head 계열 최신 변경은 OKX funding JSON `86e92b3d...` (2026-12-30 21:12:16Z), OKX futures CVD candidate `a6fb818c...` (21:08:37Z) 등. OI workflow의 현재 head 커밋 `86e92b3d...`에 대해 commit-scoped `event=schedule` 조회 결과 0건. 따라서 새 OI 예약 성공 증거 없음. 연결 도구에는 저장소 전체 workflow run 목록을 직접 조회하는 작업이 없어 rolling 24h 전체 schedule 성공률은 이번 회차 새로 산출할 수 없음; 마지막 확인된 OI schedule 이후 3시간 31분 이상 경과했고 5분 연속성 게이트 FAIL.
- 펀딩비 JSON `eth_funding_okx_latest.json`는 OKX ETH-USDT-SWAP 단일 거래소 데이터, 관측 `2026-12-30T21:12:04.894Z`, 수집 `21:12:16.623077Z`, 예상 펀딩 `0.00609137368811\u0025`, 다음 정산 `2026-12-31T08:00:00Z`. 06:50 KST 기준 관측 나이 약 9시간 38분으로 최신값으로 사용 불가. 파일 존재 및 별도 schedule workflow run은 확인되었으나 OI 전체 게이트 미통과이므로 펀딩비 단계로 진입/승격하지 않음.
- 요청한 `eth_futures_cvd_okx_latest.json` 경로는 main에서 404 NOT_FOUND. 별도 commit `a6fb818c...`은 “provisional OKX ETH futures CVD candidate”라는 메시지로 확인되며, 해당 candidate를 검증 완료 데이터로 승격하지 않음. OI 전체 게이트 미통과이므로 선물 CVD 단계 미진입.
- OKX public OI endpoint 직접 웹 조회는 이번 회차에도 접근 오류로 실패. Actions 원문 로그에는 collector가 파싱한 응답 필드가 있으나 raw HTTP response body를 별도 외부 경로로 독립 확보하지 못함. raw-body independent cross-check 미검증.
- 보고서 호출규칙은 300초 freshness 통과 시에만 OKX ETH-USDT-SWAP 단일 거래소 OI로 표시하도록 유지. 최신 JSON은 stale이며, 완성 ESI 2.0 보고서에서 최신 OI 실측이 실제 반영된 산출물/실행 증거 없음. 보고서 실측 반영 게이트 FAIL.
- Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록. Secret 조회/쓰기 지원이 확인되지 않아 우회·노출·등록·변경 없음.
- 이번 회차는 상태 문서만 갱신. OI 수집기/workflow/JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-31 07:50 KST
- 최신 원격 체크포인트(06:50 KST)를 먼저 읽은 뒤 main의 OI 수집기, workflow, JSON, 보고서 호출규칙 및 정본을 직접 재조회. 현재 blob: collector `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, OI JSON `c6f2e5dc978be6263fdbad6c22c8fc93e648f24e`, funding JSON `5837dadb48eff7c46029c13d4dcdb37c5f6aa395`, report call rules `ef73b0cf2af72ab9f0f0930947df3c2da8254185`, canonical report `00f6c12fec65a88cfcdc03e7a7d786d9570478d0`. OI cron은 `2-59/5 * * * *`; workflow 정의의 schedule 설정만으로 실제 실행 성공을 추정하지 않음.
- OI JSON은 여전히 **OKX ETH-USDT-SWAP 단일 거래소 OI 678342.7250000011 ETH**, 거래소 관측 `2026-12-30T18:18:35.903000+00:00` (2026-12-31 03:18:35.903 KST), 수집 `2026-12-30T18:18:35.985275+00:00` (03:18:35.985275 KST), 계약 `6783427.250000012`, USD `1053405201.0797518`, 파일 내부 status VERIFIED. 07:50:04 KST 기준 관측 나이는 약 4시간 31분 28초로 300초 freshness FAIL; 현재 실시간값으로 사용 금지. Binance OI 또는 전체 시장 OI가 아님.
- 이전에 확정된 마지막 독립 OI schedule run [#52811439654](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52811439654), job `163473940813`를 재조회. Job status/conclusion success, checkout·Python setup·collector·freshness/output validation·commit 단계 성공. 원문 job 로그를 재조회하여 collector 출력에 OKX ETH-USDT-SWAP 수치, 관측·수집시각, 계약 및 USD 값이 출력된 것과 성공한 freshness/output validation 확인. 해당 run의 main checkout SHA는 `ff91a21828c32b183a0b72562ebfcec4f076afc2`; 그 SHA의 commit-scoped `event=schedule` 조회 결과 이 run 1건만 확인됨. 저장 커밋 [df3a0b6](https://github.com/changwookseo/eth-cvd-monitor/commit/df3a0b6868c7c50457ef6f306d0d5bec90228d60)와 JSON 값 일치는 이전 체크포인트의 성공 증거. 이번 회차에 신규 schedule run이나 신규 JSON 갱신은 확인되지 않음. 마지막 확인된 schedule 이후 약 4시간 31분 경과하므로 5분 연속성 FAIL. 현재 GitHub 연결 도구에는 저장소 전체 workflow-run 목록을 조회하는 기능이 없어 rolling 24h 성공률을 이번 회차 새로 산출하지 않음.
- collector source는 OKX public open-interest endpoint, code=0, 정확히 하나의 ETH-USDT-SWAP 행, oi/oiCcy/oiUsd/ts, 300초 freshness, 임시 파일 후 원자적 replace를 구현함. 원문 Actions 로그는 파싱된 응답 필드와 검증 결과를 제공하지만 raw HTTP response body를 독립 경로로 확보·대조한 것은 아님. 최신 JSON의 파일 내부 VERIFIED는 이번 회차의 새 API 응답 증거가 아님.
- Funding JSON을 실제 main에서 재조회. OKX ETH-USDT-SWAP 단일 거래소, 관측 `2026-12-30T21:12:04.894Z`, 수집 `21:12:16.623077Z`, 현재 기간 예상 펀딩비 `0.00609137368811%`, 다음 정산 `2026-12-31T08:00:00Z`, 파일 내부 status VERIFIED. 07:50 KST 기준 관측 나이 약 10시간 38분으로 최신값 사용 불가. Binance 또는 전체 시장 펀딩비가 아님. OI 전체 게이트 미통과이므로 funding 복구 단계에 진입/승격하지 않음.
- `eth_futures_cvd_okx_latest.json`은 main에서 404 NOT_FOUND. 이전 candidate commit `a6fb818c...`만으로 검증된 선물 CVD 수집·저장·보고서 반영을 인정하지 않음. OI 전체 게이트 미통과이므로 선물 CVD 단계 미진입.
- 보고서 호출규칙은 OKX OI를 status VERIFIED 및 300초 freshness 통과 시에만 OKX ETH-USDT-SWAP 단일 거래소 OI로 표기하도록 유지. 최신 OI는 stale이며 완성 ESI 2.0 보고서의 실측 반영 산출물/실행 증거도 없음. OI 보고서 반영 게이트 FAIL.
- Binance Cron importer `CRONJOB_API_KEY` Secret은 이전 체크포인트상 미등록. 현재 연결 도구에서 Secret 읽기/쓰기 기능을 확인할 수 없어 우회·노출·등록·수정 없음.
- 이번 회차는 상태 문서만 갱신. OI collector/workflow/JSON, funding JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-31 08:50 KST
- 최신 체크포인트(07:50 KST)와 main 파일을 먼저 재조회. 상태 문서 blob `edc675feaef053bb2f86798e229c4b15c6ffa861`, 최신 main 커밋 `01ba76077efee634121f092ad90b3864847a2bff`. 수집기 blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, OI JSON blob `c6f2e5dc978be6263fdbad6c22c8fc93e648f24e` 유지. 예약 설정 `2-59/5 * * * *`는 코드상 유지되나 설정 자체는 연속 실행 증거가 아님.
- OI JSON 최신 실측은 OKX ETH-USDT-SWAP 단일 거래소 `678342.7250000011 ETH`, `oi_contracts=6783427.250000012`, `oi_usd=1053405201.0797518`, 관측 `2026-12-30T18:18:35.903Z`, 수집 `18:18:35.985275Z`. 2026-12-31 08:50:16 KST 기준 약 5시간 31분 40초 경과, 300초 신선도 FAIL. Binance OI나 전체 시장 OI가 아님. 이번 회차 새 OKX 원시 API body는 확보하지 못했으며 웹 요청도 접근 오류로 실패.
- 최신 main commit `01ba76077efee634121f092ad90b3864847a2bff`에 대한 GitHub commit/event 조회 결과, `event=schedule`로 반환된 것은 별도 Schedule Test workflow ID `395981496`의 run [#52857514585](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52857514585) 하나이며 job #163630454184의 3개 단계 성공. 이것은 OI workflow ID `398939455` 실행이 아니므로 OI 예약 성공으로 집계하지 않음. 현재 연결 도구는 workflow ID별 전체 최근 실행 목록을 제공하지 않아 최근 24시간 OI 성공률을 새로 산출할 수 없음. 마지막으로 직접 확인된 OI schedule 실행은 [#52811439654](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52811439654), job #163473940813, 수집·freshness·JSON commit 단계 success(기존 07:50 체크포인트의 증거)이며 이후 연속 실행은 미입증.
- 펀딩 JSON `eth_funding_okx_latest.json`은 blob `5837dadb48eff7c46029c13d4dcdb37c5f6aa395`; OKX ETH-USDT-SWAP indicative rate `0.00609137368811%`, 관측 `2026-12-30T21:12:04.894Z`, 수집 `21:12:16.623077Z`, 상태 VERIFIED이나 현재 기준 약 11시간 38분 전 관측으로 stale. 직전 정산값과 현재 기간 예상치를 혼동하지 않으며 OI 게이트 미통과라 펀딩비 복구 단계로 승격하지 않음.
- `eth_futures_cvd_okx_latest.json`은 main에서 404 NOT_FOUND. 선물 CVD 수집 복구·저장·보고서 반영 증거 없음.
- 보고서 호출규칙·정본·검증계약을 재조회. 정본의 7지표 가중치 20/15/18/20/12/10/5와 기존 보고서 계약 유지. 최신 완성 보고서가 이번 OI 실측을 반영한 증거 없음. OI 전체 게이트(5분 연속 예약 실행, 300초 최신성, 원시 응답 독립 대조, JSON 및 보고서 실측 반영) 미통과이므로 펀딩비·선물 CVD로 진행하지 않음.
- Binance Cron importer `CRONJOB_API_KEY`는 이전 체크포인트상 미등록. Secret 쓰기/조회는 이번 연결에서도 제공되지 않음; 우회·노출·임의 등록 없음.
- 이번 회차는 이 상태 문서만 갱신. OI 수집기/workflow/JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터 변경 없음. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 미진입; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-31 10:50 KST
- main의 최신 체크포인트를 먼저 읽고, 현재 main head `2ba1acc0637d0bb68228cac7f481f64f74524afa` 및 OI 수집기·workflow·JSON·보고서 계약을 재조회했다. 상태 문서 blob은 `e511cdb88524ce39a4f06426ea16f4a1bd954c72`, collector blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`; workflow ID `398939455`는 active, cron `2-59/5 * * * *` 유지. 코드와 예약 설정이 유지된 사실은 실제 실행 연속성의 증거가 아니다.
- main OI JSON blob `44fbe8965e1869c25817ffc688a20ded77bff710`은 여전히 OKX ETH-USDT-SWAP 단일 거래소 OI `661340.3960000012 ETH`, 계약 `6613403.960000012`, USD `1053925281.8735219`. 거래소 관측 `2026-12-30T23:51:20.137Z` (2026-12-31 08:51:20.137 KST), 수집 `2026-12-30T23:51:20.194725Z`. 2026-12-31 10:50 KST 기준 약 25시간 59분 경과로 300초 freshness FAIL. Binance OI 또는 전체 시장 OI가 아님; 최신 실시간값으로 보고서에 쓰지 않는다.
- OI 파일 경로별 커밋 이력을 다시 조회했으며 마지막 JSON 커밋은 [e744058](https://github.com/changwookseo/eth-cvd-monitor/commit/e74405807e0a5a4e3bd12f26fb356fcb0aff2ef0), 2026-12-30 23:51:20Z의 github-actions[bot] 커밋이다. 해당 커밋의 commit-scoped workflow 조회를 `event=schedule` 및 `event=push`로 재실행했으나 모두 빈 목록. 최신 main head `2ba1acc...`에 대한 schedule/push 조회도 빈 목록. workflow ID별 전체 최근 runs endpoint는 GitHub fetch 도구에서 허용되지 않아 rolling 24h run 집계를 확보하지 못했다. 따라서 새 OI schedule/job 원문 로그와 연속 예약 실행은 미검증이며, 마지막 JSON 저장이 독립 OI schedule 실행에서 발생했다고 단정하지 않는다.
- OI 수집 코드의 OKX public open-interest endpoint, `code=0` 검증, ETH-USDT-SWAP 단일 행, `oi`/`oiCcy`/`oiUsd`/`ts`, 300초 freshness, 원자적 JSON replace를 확인했다. 이번 회차 원시 HTTP response body 및 새 실행 stdout/job log는 확보하지 못했다. OKX API endpoint 직접 웹 조회도 도구 접근 오류로 실패했다. 저장 JSON의 `status=VERIFIED` 필드만으로 이번 시점 API 수집 성공을 주장하지 않는다.
- 펀딩 JSON은 main에서 새로 갱신된 값을 확인했다: OKX ETH-USDT-SWAP 단일 거래소 `funding_rate_pct=0.00814209232882%`, 관측 `2026-12-31T01:42:15.821Z` (10:42:15.821 KST), 수집 `01:43:16.292028Z` (10:43:16.292028 KST), `status=VERIFIED`, `rate_type=indicative_current_period_not_realized`, 다음 정산 `2026-12-31T16:00:00Z`. 현재 기간의 변동 가능한 예상값이며 직전 정산값과 구분한다. 이 파일은 신선한 신규 funding snapshot이지만 OI 전체 게이트가 미통과이므로 펀딩비 복구 단계로 승격하거나 OI 선행조건을 우회하지 않는다. Binance/전체 시장 펀딩비가 아님.
- `eth_futures_cvd_okx_latest.json`은 main에서 404 NOT_FOUND. 선물 CVD 수집·JSON 저장·보고서 반영 증거 없음. OI 전체 게이트 미통과이므로 선물 CVD 단계 미진입.
- 보고서 호출규칙·정본·검증계약을 재조회했다. 고정 7지표 가중치 `20/15/18/20/12/10/5` 유지. 완성 ESI 보고서에서 최신 OI 실측이 반영된 산출물/실행 증거는 확인되지 않았다. OI 전체 게이트(연속 예약 실행, 300초 최신성, 원시 응답 독립 대조, JSON 저장 및 보고서 실측 반영) 미통과.
- Binance Cron importer `CRONJOB_API_KEY`는 이전 체크포인트상 미등록. 현재 GitHub 연결은 Secret 쓰기/조회 기능을 제공하지 않으므로 등록·우회·노출·수정하지 않았다.
- 이번 회차는 이 상태 문서만 갱신한다. OI 수집기/workflow/JSON, funding JSON, 현물 CVD, 기술지표, 보고서 정본, 7지표 가중치, 180일 백데이터는 변경하지 않았다. **OI 전체 게이트 미통과; 펀딩비·선물 CVD 단계 미승격; 전체 복구 미완료; 완료 알림 금지.**


## 자동 복구 점검 — 2026-12-31 11:50 KST
- 최신 체크포인트(09:50 KST)를 먼저 읽은 뒤 main 최신 커밋 목록과 OI collector/workflow/JSON, funding JSON/workflow, futures-CVD 후보 JSON 및 보고서 정본·호출규칙·검증계약을 재조회했다. main 최신 체크포인트 커밋은 `56aa1252c01924c83ef79181bd013148622b793a` (10:50 KST 기록)이며, 이후 자동화 데이터 커밋 두 건이 존재한다: funding `2ba1acc0637d0bb68228cac7f481f64f74524afa`, futures-CVD candidate `2bba6f04c1ba1aa19ebd13a1c5364ed17eb52698`.
- OI collector blob `6661e379f516b2457ab112a5dee3f4a6a1a41c78`, workflow blob `ecf803ff58f48ccf0f25d0615c19d30f6cd77e69`, workflow ID `398939455` active, cron `2-59/5 * * * *` 유지. OI JSON blob `44fbe8965e1869c25817ffc688a20ded77bff710`의 값은 OKX ETH-USDT-SWAP 단일 거래소 OI `661340.3960000012 ETH`, 계약 `6613403.960000012`, `oiUsd=1053925281.8735219`; 거래소 관측 `2026-12-30T23:51:20.137Z` (12/31 08:51:20.137 KST), 수집 `23:51:20.194725Z` (08:51:20.194725 KST). 11:50 KST 기준 약 2시간 59분 5초 경과로 300초 freshness FAIL. 이 값은 Binance OI 또는 전체 시장 OI가 아니다.
- 09:50 체크포인트의 이전 실제 OI schedule run #52811439654 이후 이번 조회에서 신규 OI schedule 실행/job/log 연결을 확인하지 못했다. workflow ID 398939455의 활성 상태와 cron 정의는 재확인했지만 연속 5분 실행은 입증되지 않았다. GitHub 커넥터의 workflow runs 목록 URL 조회는 허용되지 않아 전체 최근 실행목록/24h cadence 집계를 얻지 못했다. OI JSON은 09:50 이전 관측값에서 갱신되지 않았으며 신규 원시 OKX OI HTTP 응답도 확보하지 못했다.
- 신규 funding 자동 실행은 별도로 확인: run [#52880740128](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/52880740128), workflow ID `399672381`, name `ETH OKX Live Funding`, event `schedule`, created `2026-12-31T01:43:06Z` (10:43:06 KST), completed success. Job `163708551968`의 실제 로그에 OKX API 수집 결과, freshness validation PASS, commit step 성공이 기록되어 있다. JSON/commit `2ba1acc`와 로그 값 일치: OKX ETH-USDT-SWAP 현재 기간 예상 펀딩비 `+0.00814209232882%`, 관측 `01:42:15.821Z` (10:42:15.821 KST), 수집 `01:43:16.292028Z` (10:43:16.292 KST), 예정 정산 `08:00Z`, 다음 정산 `16:00Z`; 이전 예상값 +0.00609137368811%에서 갱신. 값은 Binance/시장 전체 펀딩비 또는 실현 정산값이 아니다. 11:50 KST 기준 관측 후 약 1시간 8분 경과하여 현재 300초 freshness 조건은 FAIL. 이는 펀딩 collector의 과거 schedule 성공 증거일 뿐, OI 전체 게이트가 미통과이므로 복구 단계 승격/선행 진행은 하지 않는다.
- 선물 CVD 후보 파일은 `eth_futures_cvd_okx_candidate.json`으로 존재하며 기존에 조회한 `eth_futures_cvd_okx_latest.json`은 여전히 404. 후보 상태 `PROVISIONAL_NOT_REPORT_VERIFIED`, `report_eligible=false`; OKX ETH-USDT-SWAP perpetual swap, 관측 `2026-12-31T01:40:00Z` (10:40 KST), 수집 `01:41:32.098356Z` (10:41:32.098 KST). 24h provisional CVD +158138.511 ETH, 1h +14438.656 ETH, 15m -25786.115 ETH, 5m -3881.028 ETH. 원시 배열 의미는 공식 스키마 기준으로 표기되나 ETH tape 교차검증이 pending이며 lagged 5m 안정성 진단도 `PROVISIONAL_LAGGED_NOT_FINAL`. 따라서 선물 CVD 복구 또는 보고서 사용 가능 데이터로 인정하지 않는다.
- funding workflow file `.github/workflows/eth-funding-okx.yml`의 5분 schedule 및 freshness 검증을 확인했다. CVD 후보는 `eth_futures_cvd_okx_candidate.json` 단일 파일 변경이며, 별도 최종 CVD collector/workflow 및 report-eligible 산출물은 이번 조회에서 확인되지 않았다.
- 보고서 정본·호출규칙·검증계약 재조회. 7지표 가중치 20/15/18/20/12/10/5 유지. 최신 OI 실측을 완성 보고서에 반영한 증거는 없음. 현물 CVD·기술지표·보고서 정본·가중치·180일 백데이터는 변경하지 않았다.
- Binance Cron importer `CRONJOB_API_KEY`는 이전 체크포인트상 미등록이며, 이번에도 Secret 쓰기/조회 기능은 사용하지 않았다. 우회·노출·수정 없음.
- 이번 회차는 상태 문서만 갱신한다. **OI 전체 게이트 미통과; 펀딩비는 독립 schedule/수집/저장 성공 증거가 있으나 OI 선행 게이트로 승격 보류; 선물 CVD는 provisional 후보만 존재; 보고서 실측 반영 미검증; 전체 복구 미완료; 완료 알림 금지.**
