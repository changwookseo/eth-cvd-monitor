# M02 잔여 검증 및 연구 표본 확정

기준 커밋은 `fc97ee7198d0362cace4ee48cde9ce7785ab9f88`이다. 기존 232개 응답, M01 계약 및 이전 시점 검증 파일은 읽기 전용 입력으로 재사용했다. 새로 확보한 증거의 URL, 수집 시각, 크기와 SHA-256은 `evidence_manifest.json`에 있다. 원본 응답은 `raw/`에 있다. GitHub Actions ZIP은 커넥터로 받았으며 GitHub가 공개한 SHA-256과 일치한다. ZIP 내 기존 백테스트의 평가 시각·행 개수만 비교에 사용했다.

## 평가 날짜와 이용 가능 표본

- [원본 GitHub Actions 실행 40331234871](https://github.com/changwookseo/eth-cvd-monitor/actions/runs/40331234871)의 수집 구간은 2026-04-29~10-25이다. 실제 신호 날짜는 4월 29일~10월 24일 179일이다. MACRO의 6월 5일~12월 1일 180일과 정확히 일치하지 않는다. 공통 달력 날짜는 6월 5일~10월 24일 142일이다. 이는 180일 탐색적 백테스트의 실측 비교이며, 별개 A–H 장기 평가 실행의 전체 시간표를 확인한 결과는 아니다.
- 원본 신호 시각과 비교할 때는 그 시각 이하인 최근 자정 컷오프의 MACRO 행만 연결한다. 6월 5일 당일 자정에는 보관된 앞선 MACRO 평가 행이 없다. 최종 시각 조인 표본은 141일, 고유 신호 시각 2,733개(원본 중복 조건·예측기간 행 15,129개)다. 동일 시각의 여러 행을 독립 표본으로 사용하지 않는다. `backtest_date_comparison.json`에 원본/공통/차집합 날짜와 시간표를 전부 저장했다.
- `validated_sample.json`은 MACRO 단독 연구용 일별 180개 행이다. 미국 10년물, WTI/Brent, CPI/PCE/고용은 모두 사용 가능하고 USDJPY는 176일이다. 각 평가 컷오프까지 공개된 공식 FOMC 성명, BOJ 결과 보도, 검증된 통상 문서, ETF 역사 합계의 참조만 붙였다. 공개 시각을 입증한 사건은 새로 이용 가능해진 구간에만 표시했다. 원유와 경제지표의 하위 시리즈는 독립 가중하지 않았다. 별도 `verification_by_observation.json`에 관측일 기준 미검증 상태를 남겼다.

## 아홉 가지 잔여 항목

1. **DXY 124개.** [ICE 공지](https://www.ice.com/publicdocs/equity_indices/notices/DXY_ICE_FX_Indices_Methodology_Updates_20210311.pdf)는 공표 종료 시각을 일반 평일 19:15 ET, 금요일 17:00 ET로 설명한다. 이 근거만으로 Yahoo 일봉의 집계 기준, 해당 값의 배포 시각, 최초 빈티지 또는 정정 이력을 확인할 수 없어 124개 모두 시점 표본에서 제외했다.
2. **ETF 124일.** 9월 2·10·18·21일의 Farside 귀속 재게시본은 당시 공개 페이지의 타임스탬프와 당시 합계를 보존한다. 네 합계 모두 저장된 이후 표와 일치한다. 재게시 시각부터 해당 합계를 사용할 수 있다. Farside 최초 게시나 두 관측 사이 정정 여부는 입증되지 않았다. 나머지 120일은 미검증이다. Wayback 인덱스의 스냅샷 메타데이터는 확인했으나 본문 요청은 503이었다. [9월 2일 재게시 자료](https://www.kucoin.com/fil/news/insight/ETH/6a990d5c5acca50007b9607b)
3. **기술지표.** Coinbase 일봉 1,584개로 180일 기준 일봉과 완결 주봉(고유 27주)의 RSI·MACD·SMA를 계산했다. 첫 평가일까지 완결 주봉 200개를 사용했고 각 컷오프에서 이후 봉을 모두 제거해 동일한 값을 재현했다. 일봉은 다음 날 00:00 UTC 종료, 주봉은 월요일 00:00 UTC 종료이며 주봉 종가는 마지막 일요일 종가다. 계산의 시간 순서는 확인했으나, 당시 API에 노출된 정확한 캔들 버전·시각을 입증하지 못해 시점 확정 표본에는 포함하지 않았다. [Coinbase 공용 캔들 문서](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles)
4. **BOJ.** 범위 내 4회 모두 사전 예상 근거를 확보했다. 6·9월은 Reuters 설문, 7월은 Newsquawk(동결 96%, 1.00%), 10월은 Reuters 소식통의 1.25% 동결 전망이다. 10월 당일 프리뷰의 OIS 1% 인상 확률은 분 단위 공개 시각을 확인하지 못해 별도 보존했다. InTouch가 기록한 6·7·9월 결정 시각은 12:19·12:11·11:54 JST다. 7·10월은 타임스탬프가 있는 결과 보도 시각으로 공개 상한을 확인했다. 10월 공식 발표 분과 6·9월의 독립 동시 공개 타임스탬프는 미확인이다. [7월 사전 자료](https://www.newsquawk.com/headlines/preview-boj-policy-announcement-due-31st-july-2026-during-the-tokyo-lunch-break)
5. **Fed.** 뉴욕 연은 사전 응답 마감일과 회의별 금리 중간값 전망, 샌프란시스코 연은 금리 서프라이즈 MP1·MP2, 공식 목표 범위를 4회 연결했다. MP1은 6월 +3.00bp, 7월 −6.50bp, 9월 +2.946429bp, 10월 −1.50bp다. 성명 발표 전 10분~후 20분을 사용한 사후 자료다. 당시 시장 예상의 증거로 보존하되 후일 공개된 설문 집계와 서프라이즈 파일을 실시간 입력에 넣지 않았다. [뉴욕 연은 설문](https://www.newyorkfed.org/markets/market-intelligence/survey-of-market-expectations) · [SF 연은 이벤트 연구](https://www.frbsf.org/research-and-insights/data-and-indicators/us-monetary-policy-event-study-database/)
6. **지정학.** 문서 번호로 중복을 제거하고 1,604개를 통상 조치, 제재 통지, 비상사태·법적 조치, 정정, 기타 미검토로 분류했다. 정정 문서는 분리하고 번호로 연결 가능한 원문을 기록했다. 통상 조치 5건은 GovInfo의 접수 기재, 공공 열람본 ID, 국립문서기록관리청 공개 열람 절차를 맞춰 공개 열람 시각을 확인했다. 이 시각은 최초 언론 보도 시각과 별개다. 다른 문서 사이의 의미상 사건 중복과 최초 공개는 확인되지 않아 시점 표본에 넣지 않았다. [NARA 공개 열람 절차](https://www.archives.gov/federal-register/public-inspection/about.html)
7. **USDJPY.** 6월 29일, 7월 13일, 9월 8일, 10월 13일은 전일 ALFRED 빈티지에서 최신 관측이 260시간 경과해 240시간 상한을 넘었다. H.10 주간 공표로 최신 관측이 같은 날 공개 예정이었으며, 9월과 10월에는 월요일 휴일로 화요일에 발표됐다. 네 공식 H.10 문서의 공개 날짜는 확인했으나 실제 분 단위 공표는 문서에 없다. 공개 날짜만으로 보수적으로 입증할 수 있는 상한은 기존 UTC 컷오프보다 늦으므로 제외 상태를 유지했다. [Fed H.10 공표 일정](https://www.federalreserve.gov/releases/h10/)
8. **휴장·미발표·누락·0.** 기존 원천 공란을 거래소 휴장, Fed 휴일과 일치한 공란, 원인 미확인 공란, 마지막 빈티지에도 확인되지 않은 관측으로 나눴다. 이후 빈티지에서 값이 확인된 관측은 원래 컷오프의 미확인 상태를 유지했다. ETF의 0은 수치로 보존했다. `coverage_states.json`에 일별 근거와 상태가 있다.
9. **기간 일치.** 실제 Actions 자료에서 날짜 불일치와 142일 교집합을 확인했다. 같은 날 뒤늦은 정보를 회피하는 시간 조인은 위 141일 2,733개 시각으로 확정했다.

## 산식 및 재현

- RSI(14)는 변화량의 양·음 부분을 나눠 최초 14개 평균으로 시드하고 Wilder 방식 `(이전 평균 × 13 + 현재 값) / 14`로 갱신한다. RSI는 `100 × 평균 상승 / (평균 상승 + 평균 하락)`이다. 변동이 없는 경우 50, 하락이 없는 양의 추세는 100이다.
- MACD는 EMA(12) − EMA(26), 신호선은 MACD의 EMA(9), 히스토그램은 MACD − 신호선이다. EMA는 최초 n개 평균으로 시드하고 `이전 EMA + 2/(n+1) × (현재 값 − 이전 EMA)`로 갱신한다. SMA는 최근 20/50/100/200개 종가의 산술 평균이다.
- `PYTHONDONTWRITEBYTECODE=1 python m02_remaining/verify.py`는 네트워크 없이 새 증거의 해시, 원본 ZIP 해시, 표본·산식·컷오프를 검증하고 전체 결과를 다시 생성한다. Python 3.12, openpyxl, pdftotext를 사용했다. `collect_evidence.py`는 기존 232개 응답을 다루지 않는다. 실행 로그는 `collection.log`와 `verification.log`에 있다.
