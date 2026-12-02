# M07 원본 공급 사실 확인

- 읽기 전용 ETH 3.0 기준 SHA는 `8c63ea804256be1e1a45410c11f0740e7f5aa36e`다. `research/esi3/esi3_provisional_integration.py`는 방향과 Part 6 A–H·목표가를 `research/esi3/ESI3_ASOF_PROVISIONAL_<date>.json`에 쓴다. 실행 결과 상태는 `LIMITED_RECONSTRUCTION_EXECUTED`다. `.github/workflows/esi3-date-replay.yml`은 `esi3-date-replay` 아티팩트를 보관한다. 실제 성공 run 46814710672, artifact 15572727764, ZIP SHA256 `3ccc3157042cc582de7587d9a47fd0f4693f2adf0e011a62b11a4d94b851722f`를 확인했다. 생성 시각은 재생 아티팩트의 업로드 기록이다.
- 운영 보고서 `research/esi3/ETH_ESI3_OPERATIONS_20261202.json`은 upstream 커밋 `79049c30d76452fa020289e6ea3f331c9e5d937f`에 저장됐다. KST 09:00 일일 기준, 모델 기준일 11월 30일 09:00, 실제 보고서 생성 12월 2일 14:22:01 KST가 분리된다. 커밋 시각은 최초 공개 증거로 채택하지 않는다. MACRO 수집기는 앞으로 이 파일 계열의 원본 바이트와 해시, 처음 관측한 시각, 생성·일일 기준을 따로 보존한다. 제한 재현은 운영 보고서 영수증으로 유지한다.
- 동시대 정본 산출물의 자동 게시 경로와 검증된 확정 라벨 출처는 확인되지 않았다. 원본을 연결하려면 실제 운영 모델이 산출 직후 바이트·커밋·발행 증거를 보존하는 읽기 전용 공개 경로, 대상별 확정 결과와 확정 시각이 필요하다. 이 단계에 필요한 upstream 변경은 수행하지 않았다.
- MACRO의 기존 검증 입력은 해당 공급원이 생기면 예측 영수증과 원래 대상 정의로 만기 결과를 연결한다. 별도 fixture로 최초 관측과 실제 생성·발행 시각을 나누고, 1·3·7·10·30일 다섯 건이 처음에 모두 미성숙이며 각 만기가 확정될 때만 원본 ID에 연결됨을 검증했다. 실제 정본 예측·만기 연결은 0건이다.
- GitHub-hosted BLS 전용 run `46939823304`에서 세 API 시계열을 모두 수집했다. 시장 수집 작업은 실행하지 않았다. 아티팩트 `15638772200` ZIP의 SHA256을 API 메타데이터와 대조했고 영수증 3건을 보존했다.
