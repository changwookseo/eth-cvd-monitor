# ETH ESI 3.0 MACRO 전체 연구 보존 정본

이 문서는 MACRO·LIVE·SHOCK의 통합 호출 및 추가 등록 기준이다. 연구 결과·판정·계산의 권위는 각 고정 원본에 있다. 기존 ETH 정본, 수집, LIVE 보고 및 Cron과 분리된다.

| 호출어 | 조회 파일 |
|---|---|
| 매크로 연구 정본 | MASTER_RESEARCH_INDEX.md 및 현재 등록 상태 |
| 매크로 가설 전체 | HYPOTHESIS_REGISTRY.json |
| 매크로 함수 전체 | FORMULA_REGISTRY.json |
| 매크로 연구 결과 | RESULT_REGISTRY.json |
| 매크로 보류 연구 | RESEARCH_RESUME.md 및 현재 보류 목록 |
| 매크로 결합 후보 | INTEGRATION_MAP.md 및 현재 후보 목록 |
| 매크로 연구 이어서 | RESEARCH_RESUME.md 및 현재 재개 조건 |

저장소 루트의 호출 명령 예시는 `python3 research/esi3_macro_shock/research_archive/archive.py call "매크로 연구 정본"`이다. 호출은 등록 파일을 출력하는 읽기 전용 동작이다.

## 상시 협업 규칙

새 질문을 검토하거나 연구를 재개할 때 [연구 협업 원칙](RESEARCH_COLLABORATION_PROTOCOL.md)을 적용한다.

## 원본 복구와 검색

- `SOURCE_RECEIPTS.json`은 직접 확인한 주요 파일에 Git commit, 원본 경로, blob ID, SHA-256을 제공한다. 원본 링크 형식은 `https://github.com/changwookseo/eth-cvd-monitor/blob/<commit>/<path>`이다. Git에서는 `git show <commit>:<path>`로 조회한다.
- `TREE_INVENTORY.json.gz`에는 두 스냅샷 아래의 모든 추적 파일과 blob ID를 저장했다. 결과 레지스트리의 `source_commit`, `scope_patterns`으로 각 연구의 전체 코드·변수·시계열·로그를 찾을 수 있다. 역할별 링크는 읽기 위한 주요 파일이다. 요약 링크가 비어 있으면 `missing_evidence_roles`에 표시한다. 이 표시는 전체 저장소에서 미발견이라는 판정과 구분한다.
- `MACRO_HISTORY.txt.gz`, `SHOCK_HISTORY.txt.gz`는 고정 스냅샷에서 해당 경로에 이르는 커밋·작성 시각·변경 파일 및 삭제 기록을 보존한다. 수정 이전 바이트가 필요하면 해당 커밋으로 조회한다. 레지스트리의 목적·가설 설명은 원본 문서의 요지다. 원본에 검증된 결과가 없는 가설에는 실행값을 부여하지 않는다.
- MACRO 소스는 `4833ea6abdb54645b9f83b5bca320ba0fb81119f`, SHOCK 소스는 `db2154a5402987a1dd4d1792de7d03c8a25c4bcd`를 고정했다. MACRO R5 완료 커밋 `8950de63eb21a8c542289b92d24807f86b75d021`은 SHOCK에 이미 포함된 조상이다. 이후 MACRO 운영 기록의 Git 객체는 `macro-operational-delta.bundle`에 보존했다. SHOCK의 조상이 가진 R5 객체와 함께 복구할 수 있다. 최신 운영 HEAD를 이 스냅샷으로 강제 변경하지 않는다.
- 이미 존재하는 정본 호출과 연구 단계의 지시를 보존한다. 이 통합 호출은 운영 보고서 호출을 대체하지 않으며 실험이나 자동화를 실행하지 않는다.

## 운영 스냅샷 복구

별도의 복구 저장소에서 기존 SHOCK의 R5 조상 객체를 준비한 뒤 `git bundle verify <bundle 경로>` 및 `git bundle unbundle <bundle 경로>`를 실행한다. 복구한 `4833ea6abdb54645b9f83b5bca320ba0fb81119f`의 트리를 인벤토리와 비교한다. 운영 브랜치에 병합하거나 기존 ref를 재설정할 필요가 없다. 초기 저장 때 R5만 확보한 별도 저장소에서 이 절차를 실행해 MACRO 트리의 동일성을 확인했다.

## 신규 등록 규칙

1. 완료 결과를 해당 연구의 전용 경로에 커밋한다. 원천·시각·단위·산식·코드·변수·표본·결과·불확실성·오류·결측·검증 기록·재개 조건을 보존한다. 수정본에는 새 경로와 기존 결과 참조를 부여한다.
2. 커밋 SHA와 경로를 고정한 기술자 JSON을 작성한다. 필수 구조는 `study_id, commit, scope, hypothesis, formula, result, evidence`다. `hypothesis`는 `parents, purpose, hypothesis, status, resume`, `formula`는 `availability, variables_and_parameters`, `result`는 `status, summary, decision, exclusion_or_limit, resume`를 갖는다. `evidence`는 `method, code, data, samples, results, uncertainty, checks, errors, checkpoint, logs` 배열을 모두 제공한다. 미확보 항목은 빈 배열과 구체적 이유를 남긴다.
3. `archive.py register <기술자.json>`로 세 레지스트리와 출처 영수증에 추가한다. 같은 ID의 후속 기록은 다음 revision으로 추가되고, 이전 결과와 채택 이력은 삭제하지 않는다. 조회 시 모든 revision을 볼 수 있다.
4. `archive.py check --base <직전 보존 커밋>`을 실행한다. 이전 JSON 항목·영수증·판정 기록을 대조하고, 새 파일 또는 새 blob이 등록되지 않았으면 실패한다. 진짜 결측을 다른 값으로 채우지 않는다. `SHA256SUMS`를 갱신해 결과 커밋과 통합 목록 커밋을 원격에서 재조회한다. **원본 저장과 통합 목록 갱신의 원격 검증을 모두 마쳐야 해당 단계가 종료된다.**
5. 기존 SHOCK·MACRO 원본과 운영 설정은 등록 과정에서 변경하지 않는다. 외부 자료는 라이선스와 접근 제약에 맞춰 URL·보존 위치·취득 증거·해시를 기록한다. 인증 자료는 보존 목록에 넣지 않는다.

고정 원본의 전수 경로 검사는 Git 트리를 비교하고, 직접 영수증은 SHA-256으로 확인한다. 아카이브 자체는 `sha256sum -c SHA256SUMS`로 확인한다. 이 검사는 기존 연구 재실행과 분리돼 있다.

## 초기 등록 목록

| ID | 상태 | 판정 |
|---|---|---|
| M00 | 설계 완료 | 설계 승인 |
| M01 | 검증 완료 | 검증 채택 |
| M02 | 부분 검증 | 제한 이용 |
| M03 | 제한 표본 완료 | 제한 이용 |
| M04 | 탐색 완료·부정 결과 | 보정 근거 없음 |
| M05 | 탐색 완료·기각 | A~D 미채택, E·F 보조 |
| M06 | 채택 판정 완료·기각 | 미채택 |
| M07 | 구축 완료·원본 예측 제한 | 수집 도구, 정본 보정 없음 |
| M07-1 | 부분 실행 | 연구 자료 |
| M07-2 | 부분 실행 | 연구 자료 |
| M07-3 | 부분 실행 | 연구 자료 |
| M07-4 | 부분 실행 | 연구 자료 |
| M07-5 | 부분 실행 | 연구 자료 |
| M07-6 | 부분 실행 | 연구 자료 |
| M07-7 | 부분 실행 | 연구 자료 |
| M07-8 | 부분 실행 | 정본 적용 없음 |
| M08 | 보류·미착수 | 미착수 |
| M09 | 미착수 | 미착수 |
| R1 | 검증 완료 | 읽기 전용 |
| R2 | 운영 보고서 검증 | 보고서 활용 |
| R3 | 부분 검증 | 연구 자료 |
| R4 | 탐색 완료·결합 미입증 | 효과 미확정 |
| R5 | 운영 보고서 검증 | 보조 해석만 사용 |
| S00 | 설계 완료 | 설계 |
| S01 | 설계와 검사 완료 | 연구 범위 |
| S02 | 부분 완료 | 제한 연구 표본 |
| S03 | 탐색 완료 | 연구 후보 B |
| S04 | 탐색 완료·개선 미확정 | 운영 미채택 |
| S05 | 탐색 완료·개선 미확정 | 연구 후보, 운영 미채택 |
| S06 | 인터페이스 완료·효과 미입증 | 운영 미채택 |
| S07 | 탐색 완료·독립 미입증 | 운영 미채택 |
| S07-A | 대조 기준 보존 | 대조군 |
| S07-B | 탐색·미채택 | 효과 미입증 |
| S07-C | 탐색·미채택 | 효과 미입증 |
| S07-D | 탐색·미채택 | 효과 미입증 |
| S07-E | 탐색·미채택 | 효과 미입증 |
| S07-F | 탐색·미채택 | 효과 미입증 |
| S07-G | 경보 동작 검증·효과 미입증 | 연구 보조 |
| S08 | 탐색 완료·개선 미입증 | 운영 미채택 |
| S09 | 미착수 | 미착수 |
| S07-8 | 파생 연구 묶음 | 운영 적용 없음 |
| S07-8-1 | 탐색 완료 | 계산식 유지, 운영 미채택 |
| S07-8-2 | 탐색 완료·미개선 | 다음 단계 전달 0 |
| S07-8-3 | 탐색 완료·후보 보류 | 15분 B 독립 검증 후보만 유지 |
| S07-8-4 | 탐색 완료·미개선 | A·15분 B 유지 |
| S07-8-5 | 탐색 완료·신규 함수 없음 | 가설만 유지 |
| H01 | 미실행 가설 | 채택 없음 |
| H02 | 미실행 가설 | 채택 없음 |
| H03 | 미실행 가설 | 채택 없음 |
| H04 | 미실행 가설 | 채택 없음 |
| H05 | 미실행 가설 | 채택 없음 |
| H06 | 미실행 가설 | 채택 없음 |
| H07 | 미실행 가설 | 채택 없음 |
| H08 | 미실행 가설 | 채택 없음 |
| H09 | 미실행 가설 | 채택 없음 |

## 행동재무학 및 행동경제학

[BEHAVIORAL B00~B08 계획](../behavioral/RESEARCH_PLAN.md) · [B00~B02 보고서](../behavioral/REPORT.md) · [ETH 연결](../behavioral/INTEGRATION_MAP.md). B00~B02는 학술 범위에서 완료했고 B03~B08은 미착수다. BH01~BH07은 미검증 가설이다.

[BEHAVIORAL B03 측정 설계](../behavioral/b03/REPORT.md)를 저장했다. B04~B08은 미착수다.

## 행동연구의 검증 목적

심리적 편향을 보완하는 객관적 판단 검증 체계를 구축한다. 판단 시점의 근거와 결과를 분리하고, 반대 증거와 시장 구조의 설명을 함께 대조한다. [B04 문헌·반론 검토](../behavioral/b04/REPORT.md)와 BH08~BH14를 등록했다. B05는 미착수다.
