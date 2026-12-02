# M07 전향적 표본 수집

Python 표준 라이브러리와 Git을 사용한다. 출력은 연구 브랜치의 prospective/ledger에 저장한다. 기존 운영 워크플로우 실행이나 변경, 거래소 직접 재수집, 원본 모델 재계산을 하지 않는다.

## 실행

저장소 루트에서 research/esi3_macro로 들어간다.

```sh
PYTHONDONTWRITEBYTECODE=1 python prospective/collect.py collect
PYTHONDONTWRITEBYTECODE=1 python prospective/collect.py audit
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s prospective -v
```

collect는 원본 브랜치의 HEAD를 한 번 가져온 후 동일 커밋의 원본 보고서·실시간 현물·선물 자료를 읽는다. 바뀌지 않은 원본 바이트는 최초 관측 기록을 유지한다. 기존 보고서가 실제 그 시점에 발행된 원본인지 확인되기 전에는 report로 보관한다. 운영 JSON과 Actions 재생 ZIP 전체를 그대로 저장하므로 실제 포함된 방향, 시간·공간·수급·순간 기울기·시장형태, A–H 확률, 목표 가격의 원래 구조와 한계를 유지한다. 최초 테스트의 재생 ZIP은 11월 29일 원점의 제한 복원/감사 산출물이다. 12월 2일 09시 발행물로 승격하지 않았다.

일별 슬롯은 09시 KST 기준으로 잠근다. 당시 최초 관측이 확인되면 슬롯에 연결하고, 늦게 발행 또는 관측된 실제 일별 보고서는 별도 daily_issued 항목에 남긴다. 이벤트의 예정 슬롯과 실제 공개 기준 슬롯을 분리하며, 공개 기준 슬롯은 7·3·1일, 4·1시간 전, 직전, 5·15·30·60·120분 후, 다음 09시다. 비정기 뉴스는 예정 및 선행 슬롯을 만들지 않는다. 슬롯은 최초 확정 이후 변경하지 않는다. 실제 공개시각이 나중에 확인되는 경우에도 과거 시점에 이미 관측된 자료만 연결한다. 이벤트 단계별 시장 반응은 동일 출처의 발표 전후 원본 스냅샷 참조로 저장한다. 유효한 두 관측이 없으면 반응을 비우며 가격·수급을 보간하지 않는다.

## 추가 원천 등록

`python prospective/collect.py ingest KIND PAYLOAD METADATA`는 신뢰 가능한 공식/상류 출처에서 확인한 원본을 추가하는 관리자 인터페이스다. 메타데이터는 증거 확인 책임을 대체하지 않는다. 원본과 영속 출처를 대조한 뒤 등록한다. 파일 본문은 바이트 그대로 저장한다.

- 공통 필드는 source, source_version이며 source_commit과 원본 공개·생성·관측 시각을 알려진 범위에 기록한다. published_at에는 publication_evidence가 필요하다. first_seen_at과 ingested_at은 실행기가 실제 시각으로 기록하며 외부 입력으로 소급할 수 없다.
- forecast는 검증한 공식 산출물에 한해 provenance=original, original_qualification_evidence, origin_at, input_cutoff_at, generated_at, targets를 제공한다. targets는 target_id, definition_id, horizon_days, end_at의 배열이다. 슬롯은 같은 origin_at 또는 상류가 명시한 nominal_slot_at의 자료만 별도 실제 원본으로 분류한다. 상류 확률 및 목표 가격을 변경하지 않는다.
- event는 scheduled 또는 breaking의 event_type과 고유 event_id를 제공한다. scheduled에는 scheduled_at, 시각이 확인된 실제 공개에는 release_at과 release_evidence가 필요하다. 당시 예상치는 expectation_at 및 expectation_evidence를 같이 기록한다. 서술적 발표 본문, 실제 수치, 최초 공개 증거는 원본 파일과 메타데이터에 보존한다. 정정은 이전 receipt ID를 revision_of로 가리킨다. 초기 자동 원천은 기존 공식 일정에서 확인한 **2026-12-09 FOMC**이고, 성명 어댑터는 예정 시각 이후에만 공식 문서를 요청한다. 기자회견의 실제 시작 증거, 다른 기관의 발표 및 비정기 뉴스는 이 인터페이스로 등록할 수 있다. 아직 범용 자동 뉴스/컨센서스 소스는 설정돼 있지 않다.
- outcome은 forecast_id, target_id, definition_id, horizon_days, end_at, label, label_available_at, label_evidence를 제공한다. 1·3·7·10·30일의 상류 확정 라벨만 쓰며, 기간 만료 전에 라벨을 넣거나 기간 만료 후 처음 확보한 예측을 검증 목적으로 연결할 수 없다. 기존 라벨 정정은 이전 receipt를 참조한다. mature·missing 상태는 seal 출력의 unlinked_targets에서 확인한다. 원본 사건의 확정 정의가 없으면 임의 라벨을 생성하지 않는다.
- archive-report는 공식 GitHub 아티팩트 메타데이터의 SHA-256을 ZIP과 대조하고 전체 ZIP을 보관한다. 이 명령은 사후 재생을 forecast로 올리지 않는다.

ledger의 objects는 내용 해시, receipts는 출처·버전·해시·최초 관측, slots는 동일 원본 전망의 ETH 단독과 MACRO 보조 증거를 각각 가리킨다. 불변 파일과 로컬 단일 쓰기 잠금으로 재시도·충돌을 처리한다. 기존 M07 표본과 독립 검증 채택은 후속 사전 확정 기준에 따라 분리한다.

## 자동 실행 상태

**수집 명령의 실제 실행과 원격 저장은 완료됐다. 예약 실행은 배치하지 않았다.** 지속 실행에는 이 연구 브랜치 전용 체크아웃을 유지하는 runner/cron, 읽기용 원본 접근과 연구 브랜치에 대한 제한된 쓰기 인증, 슬롯 근처를 포착할 주기와 안정된 UTC 시스템 시계가 필요하다. 하나의 외부 쓰기 작업에서 collect → audit → 연구 브랜치 커밋 → 일반 fast-forward push → 원격 재조회로 운용한다. 두 runner가 같은 이름의 원격 분기를 동시에 쓸 경우 로컬 파일 잠금만으로 조정할 수 없으므로 단일 writer 또는 푸시 충돌 감지·재수집 없는 재병합을 구성해야 한다. GitHub Actions 일정 실행은 기본 브랜치가 필요하며 이번 범위에서 기본 브랜치에 워크플로우를 추가하지 않았다. 기존 ETH 수집 워크플로우는 그대로다. 인증된 동시대 예측/실현 라벨의 자동 upstream 피드도 별도 확인이 필요하다.

최초 실행은 시장 3건, 보관 보고서 2건, 예정 성명·회견 2건이다. 수집 시작 전 해당 09시 슬롯은 결측으로 보존했다. 실제 원본 예측, 공개된 해당 FOMC 결과, 성숙한 실사건 라벨 연결은 각각 0건이다. 테스트의 시각과 라벨은 별도 임시 디렉터리의 픽스처다. M08·M09는 미착수다.
