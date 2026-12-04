# B09-2-2 호출과 수집 비용

통합 호출 `행동 수급 공급 검증`은 저장된 최신 보고서를 조회한다. 검증에 사용한 공식 요청은 `https://data-api.binance.vision/api/v3/klines`의 ETHUSDT·1m·480봉이다. 직전과 현재 4시간 수급을 함께 계산하는 데 480개가 필요하고, 가격 방어력에는 최대 301개, P3에는 81개가 필요하다.

수동 수집만 실행하려면 아래 첫 명령을 쓴다. 같은 완료 시각 경로가 이미 있으면 요청 전에 중단해 기존 바이트를 재사용한다. 나머지 두 명령은 읽기 전용 연결과 계산이다. Git 부분 체크아웃은 대상 커밋과 원본 객체를 먼저 읽기 전용으로 확보한다.

```sh
D=research/esi3_macro_shock/behavioral/b09_2_2
PYTHONDONTWRITEBYTECODE=1 python "$D/capture.py" --output-dir /tmp/b09_2_2_captures
PYTHONDONTWRITEBYTECODE=1 python research/esi3_macro_shock/behavioral/b09_2_1/check.py \
  --eth a28354bad3d4762bea3d9ba4477f61fb18541ec9 \
  --macro 9b872e5bcf1f1add511d18bdc9c494a9195d9c50 \
  --as-of 2026-12-04T00:38:37.503553+00:00 --output /tmp/b09_2_2_collector.json
PYTHONDONTWRITEBYTECODE=1 python "$D/connect.py" \
  --capture "$D/captures/20261204T0035Z" \
  --read-only-observation /tmp/b09_2_2_collector.json --output /tmp/b09_2_2_result.json
```

성공 1회는 공개 API 요청 1건, 공식 요청 가중치 2다. API 키가 필요하지 않았다. 자동 재시도하지 않는다. 가령 별도 승인 후 5분마다 실행하면 하루 288요청·가중치 576, 15분이면 96요청·가중치 192다. 실제 원문과 영수증은 약 82 KB였다. 압축·중복 제거 없이 30일 보존하면 5분 방식 약 708 MB, 15분 방식 약 236 MB의 원문과 영수증을 쓴다. 보고서와 Git 메타데이터는 별도다. 이번 수동 실행의 추가 유료 서비스는 없었다. 지속 배치의 호스팅 실행 시간과 저장 비용은 선택한 환경·요금제에 달려 있으므로 활성화 승인 전 산정한다. 원문을 요청 컷오프별 경로에 덮어쓰기 없이 저장하고, 인벤토리의 SHA256과 커밋으로 재조회한다. [Binance 공식 Kline 문서](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints#klinecandlestick-data)
