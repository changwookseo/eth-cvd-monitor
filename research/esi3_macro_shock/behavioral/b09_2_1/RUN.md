# B09-2-1 실행

통합 호출은 `행동 수급 최신 검증`이다. 다음은 관찰 보고서를 재현한 고정 입력이다.

```sh
PYTHONDONTWRITEBYTECODE=1 python research/esi3_macro_shock/behavioral/b09_2_1/check.py \
  --eth 3447de60bc3fe3fa96edd0c05555ebe9f34fbf29 \
  --macro 2a925ca8f3c37b45fff6d8b47d58f0216171ff0a \
  --as-of 2026-12-04T00:28:17+00:00 --output /tmp/b09_2_1.json
```

B09-2의 기존 관찰 함수는 그대로 사용한다. 이전 CLI는 변경이 예상되는 통합 정본의 작업 파일을 과거 스냅샷과 직접 비교하여 후속 커밋에서 실행이 중단됐다. 이 단계는 정본을 커밋에서 읽으며 기존 관찰 함수만 불러오는 별도 명령으로 그 문제를 피했다. 부분 체크아웃에서는 지정 원격 Git 객체를 읽기 전용으로 먼저 확보한다. 거래소에 새 요청을 보내지 않는다.
