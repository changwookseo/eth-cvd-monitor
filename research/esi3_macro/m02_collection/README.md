# M02 과거 원천 수집 및 시점 검증

수집 범위는 2026-06-05~2026-12-01, UTC 완료 일봉 180일이다. ESI 3.0 고정 원본 `aaf637ec879dec6814032c125e99783fe1cc613a`에서 `research/esi3/data/completed_daily_audit.json`의 마지막 완료일 2026-12-01과 `eth_180d_collect.py`의 179일 역산 규칙을 사용했다. 각 근거의 Git blob은 각각 `efed01847acf667a9da6f069d9974dc97ea8c5e1` 및 `47358c9d75bda302beaeea87cdf492e9b3f4b952`다. 이 구간은 원본의 마지막 완료일을 기준으로 재구성한 것이며, 별도 180일 백테스트 실행 ID와의 일치가 확인된 것은 아니다.

## 시점 검증 통과

- [ALFRED](https://alfred.stlouisfed.org/help)의 공개 그래프 다운로드에서 미국 10년물, USDJPY, WTI, Brent, CPI, PCE, 비농업 고용의 날짜별 빈티지 181개를 확보했다. 각 평가일의 다음 날 00:00 UTC를 컷오프로 두고, 평가일 하루 전 날짜의 빈티지만 입력에 사용한다. ALFRED 날짜 정보는 시각을 제공하지 않으므로 시리즈 갱신일이 미국 중부에서 끝나는 시점을 `available_by`로 기록한다. `published_at`은 null이고 실제 수집 시각은 `fetched_at`에 저장했다. 이는 당일 공개된 입력 일부를 늦게 반영하는 보수적 규칙이다.
- 180개 컷오프별 최신 유효값을 저장했다. USDJPY는 최신성 상한을 넘은 4개 컷오프에서 거부됐다. 나머지 6개 시리즈는 180개 컷오프에서 사용 가능했다. 동일 관측·값을 이어받은 날은 `is_new_information=false`로 표시했다. 원유 두 시리즈와 CPI·PCE·고용은 개별 원천으로 보존했고, 동일 계약 키에서 독립 가중하거나 비교 평가하지 않았다.
- 평가 마지막 날의 추가 빈티지는 원천 누락 감사에만 사용했다. 미래에 처음 확인된 값은 원천 커버리지에만 기록되며, 각 평가일의 입력 파일에는 당시 선택한 빈티지만 사용한다. 실제 0은 수치로 보존한다. 빈 행은 수치와 구분했고, 출처가 휴장 여부를 확인해 주지 않는 공란은 판정 보류했다.
- 공식 FOMC 결정문 5개(범위 내 4개, 초기 상태용 1개)는 발표 문서에 명시된 시각을 UTC로 변환해 확인했다. 당시 컨센서스 자료는 포함하지 않았다. [FOMC 일정 및 링크](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)

## 원자료 확보, 시점 검증 보류

- **DXY**는 Yahoo Finance의 실제 ICE US Dollar Index `DX-Y.NYB`를 사용했다. 수치 124개와 원천 공란 26개를 기록했다. 최초 공개 시각 및 해당 시점의 빈티지가 확인되기 전까지 평가 입력에서 제외한다.
- **ETH 현물 ETF**는 Farside 합계 124일과 휴장 56일을 구분했다. 합계가 실제 0인 거래일은 1일이다. 각 운용사 표의 원래 셀 값을 남겼으며 대시는 0으로 변환하지 않았다. 최초 게시 및 정정 이력이 없어 평가 입력에서는 제외한다. [거래소 휴장 달력](https://www.nyse.com/trade/hours-calendars)
- **RSI·MACD·SMA**용 Coinbase ETH-USD 일봉 1,584개를 확보했다. 평가 구간 180개, 이전 워밍업 1,404개이며 워밍업에 월요일 UTC 기준 완결 주봉 200주가 포함된다. 캔들 종료는 공개 가능 시각의 하한이며 실제 공개 시각이나 당시 빈티지를 보증하지 않는다. 따라서 원자료로만 보존했다. 지표 계산 및 정량화는 실행하지 않았다.
- **BOJ**는 공식 발표문 5개(범위 내 4개, 초기 상태용 1개)의 원본 PDF를 보존했다. 시간과 서프라이즈 확인에는 별도 자료가 필요하다. **지정학**은 Federal Register의 관세·제재 검색 14건을 페이지 끝까지 수집해 문서 번호로 합쳤다. 1,604개는 분류 전 후보이며 전쟁·보도 등 전체 목록을 뜻하지 않는다. OFAC 공개 페이지도 보존했다. 후보들은 평가 입력에서 제외한다.

모든 수집 요청은 무키 공개 원천에서 성공했다. 별도 권한이 필요한 ICE 직접 제공 역사 빈티지, 발표 당시 컨센서스, ETF 게시·정정 이력 및 Coinbase 캔들의 당시 버전은 미확보 상태다.

## 파일과 재현

- `manifest.json`에는 URL, 최종 URL, 수집 UTC, 응답 크기, SHA-256과 요청 결과가 있다. `raw/`는 실제 응답이다.
- `asof_alfred.json`은 컷오프별 원천 증거, 실제 공개 시각의 확인 여부, 수집 시각, 게이트 판정 전체를 담는다. `event_candidates.json`, `daily_observation_coverage.json`, `dxy_coverage.json`, `etf_coverage.json`, `coinbase_close_archive.json`에 상세 수집·누락 상태를 분리했다.
- `collection.log`, `validation.log`, `validation_results.json`은 전체 실행 기록이다. `research/esi3_macro`에서 `python m02_collection/verify.py`로 저장된 바이트를 오프라인 재검증한다. `python m02_collection/collect.py`는 매니페스트 해시와 일치하는 자료를 재요청하지 않는다.

M02는 일부 시점 검증 상태다. M03은 시작하지 않았다.
