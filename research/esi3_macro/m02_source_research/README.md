# M02 과거 데이터 출처 조사 · 2026-12-02

출처 및 접근성 조사 단계다. 12개 허용 항목만 포함한다. HTTP 실측은 `api_probes.json`에 기록했고 같은 URL은 `python replay_probes.py`로 재조회할 수 있다. 공개 문서 및 현재 빈티지의 데이터 기간은 시점별로 복원 가능한 기간과 구분한다.

| 계약 키 | 출처와 확인 범위 | 접근 및 누락 위험 |
| --- | --- | --- |
| fed | [FOMC 공개 기록](https://www.federalreserve.gov/monetarypolicy/fomc_historical.htm), [발표 캘린더](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm). 장기 기록 제공. 일관된 성명 표본의 시작점은 미확정. | 공개 HTML/PDF 200. 결정문·의사록·전사본의 공개일을 각각 적용한다. 당시 컨센서스와 예상 밖 결정은 별도 자료가 필요하다. |
| us_economic | [CPI](https://fred.stlouisfed.org/data/CPIAUCSL) 1947-01, [PCE](https://fred.stlouisfed.org/data/PCEPI) 1959-01, [고용](https://fred.stlouisfed.org/data/PAYEMS) 1939-01부터 모두 2026-10까지. [BLS](https://www.bls.gov/schedule/news_release/)와 [BEA](https://www.bea.gov/news/schedule)의 발표 일정을 결합한다. | FRED 공개표 200, [FRED/ALFRED API](https://fred.stlouisfed.org/docs/api/fred/series_observations.html)는 키 없이 400. 현재 빈티지로 과거 발표값을 대체하면 개정치가 유입된다. 빈티지 지원 시작일과 당시 컨센서스의 확보 여부는 별도 확인이 필요하다. |
| us10y | [DGS10](https://fred.stlouisfed.org/data/DGS10) 1962-01-02~2026-11-30. [Fed H.15](https://www.federalreserve.gov/releases/h15/)로 공개 시각 확인. | 공개표 200. 거래 휴일과 발표 지연을 구분한다. 정정 빈티지와 초도 공개 시각 보존이 필요하다. |
| dxy | [ICE DXY 방법론](https://www.ice.com/publicdocs/data/ICE_FX_Indexes_Methodology.pdf)에 명시된 역사 데이터는 1985-11부터. | [ICE Data API 및 파일 카탈로그](https://developer.ice.com/fixed-income-data-services/catalog/ice-data-indices-currency-indices) 200. 데이터 권한은 미확인. 선물 DX나 광의 달러지수와 혼용하면 시계열이 바뀐다. |
| boj | [BOJ 결정문](https://www.boj.or.jp/en/mopo/mpmdeci/state_1998/index.htm) 1998년 자료 확인. | 공개 문서 200. 정책 체제 및 정책 수단 변경, 과거 공개 시각 누락, 발표 전 컨센서스 부재가 주요 제약이다. 예상된 정책의 기본 해석은 중립이다. |
| usdjpy | [DEXJPUS](https://fred.stlouisfed.org/data/DEXJPUS) 1971-01-04~2026-11-23, 뉴욕 정오 계열. | 공개표 200. 관측 후 FRED 공개까지 시차가 발생한다. USDJPY와 엔 캐리 청산은 별개이며 FX 변동 자체로 청산을 확정할 수 없다. |
| oil | [EIA WTI](https://www.eia.gov/dnav/pet/hist/rwtcd.htm) 1986년, [Brent](https://www.eia.gov/dnav/pet/hist/rbrted.htm) 1987년부터. | 양쪽 공개표 200. EIA API는 키 없이 403 `API_KEY_MISSING`. 휴일 및 지연 공개와 단위·벤치마크를 구분한다. 두 원유 가격을 별도 독립 가중하지 않는다. |
| geopolitics | [OFAC 공지](https://ofac.treasury.gov/recent-actions) 및 [Federal Register API 문서](https://www.federalregister.gov/developers/documentation/api/v1). 출처별로 기간과 분류 범위가 다르다. | OFAC 공개 페이지 200. 단일 포괄 역사 기간 미확정. 보도·공식 발표·관보 게재·발효는 시점이 다르다. 동일 사건의 후속 공지와 개정 공지를 묶고 실제 공개 시각을 확인한다. |
| eth_etf | [SEC 제출 자료](https://www.sec.gov/Archives/edgar/data/1725210/000095017024085501/etheeth_press_release_7.htm)에서 2024-07-23 현물 거래 개시 확인. [Farside 전체 플로우 표](https://farside.co.uk/ethereum-etf-flow-all-data/)를 후보로 확인. | Farside 공개 HTML 200. 안정적인 공개 API와 당시 첫 게재 시각은 미확인. 미공표, 0, 휴장, 신규 종목, 세부값 정정을 구분한다. |
| rsi | [Coinbase ETH-USD 일봉](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles) 2016-07-01과 2026-11-29 창 실측. 시작점 및 전체 연속성은 미확정. | 무키 API 200. 최대 300개 요청 단위, 빈 캔들 및 요청 범위 밖 반환 가능. 완료된 UTC 일봉에서 주봉을 구성하고 워밍업과 산식 버전을 고정한다. |
| macd | RSI와 동일한 원천·표본. | EMA 초기화 및 신호선 워밍업을 고정한다. 가격에서 파생한 RSI·MACD·SMA를 독립 증거로 계산하지 않는다. |
| sma | RSI와 동일한 원천·표본. 일봉/주봉 20·50·100·200. | 주봉 SMA200에는 연속된 완료 주봉 200개가 필요하다. 200주 워밍업에 따른 공통 평가 시작일은 연속성 검증 이후 정한다. |
 
## 시점 검증 전 남은 작업

역사 조인의 기준은 각 원천에서 평가 시각에 공개된 버전이다. 공개 시각의 입증이 안 되는 레코드는 당일 평가에서 제외한다. 자료를 실제로 받은 시각은 원천 공개 및 당시 이용 가능 시각과 별도로 보존한다. 하나의 원천 관측·발표 또는 파생 주기를 여러 번 독립 평가하지 않도록 시리즈와 관측 기간, 발표 및 개정 버전으로 중복 키를 정의한다. 현재 M01의 구조와 경과 시간 검사가 이 조건을 충족하는지 검증한 이후 본수집을 진행한다.
