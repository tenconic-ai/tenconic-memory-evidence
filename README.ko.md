# Tenconic Memory · 고객지원 실험 측정값

[English](README.md) · [벤치마크 결과 페이지](https://tenconic-ai.github.io/benchmark-results/memory-evidence/)

이 저장소는 가상 고객지원 실험의 설정별 집계값을 공개합니다. 다섯 설정에서 동일한 로컬 답변 모델과 장비로 16개 질문에 각각 세 번씩 응답하여 완료된 호출 240회를 측정했습니다.

| 항목 | Tenconic | Chroma K=12 | 기록상 비교 |
|---|---:|---:|---:|
| 호출당 평균 입력 토큰 | 309.25 | 1,083.81 | 71.5% 적음 |
| 질문별 첫 콘텐츠 시간 중앙값의 평균 | 163.44 ms | 384.49 ms | 2.35배 빠름 |
| 질문별 완료 시간 중앙값의 평균 | 543.25 ms | 897.15 ms | 39.4% 짧음 |
| 답변 전체와 출처가 모두 정확하다는 판정 | 15/16 | 14/16 | 실험 내부 판정 |

## 공개 수치 검산

[오프라인 ZIP](https://github.com/tenconic-ai/tenconic-memory-evidence/releases/download/v2-20261230/tenconic-memory-evidence-aggregate-v2-20261230.zip)을 내려받아 압축을 풀고 해당 폴더에서 Python 3.10 이상으로 다음 명령을 실행합니다. 표준 라이브러리만 사용하며 인터넷 연결은 필요하지 않습니다.

```sh
python -B verify.py --self-test
```

[data/aggregates.csv](data/aggregates.csv)는 다섯 설정의 집계 행만 포함합니다. 검산기는 이 값으로 표시된 평균·순위·비교 수치를 다시 계산합니다. 개별 호출, 출처 선택, 답변 내용 또는 비공개 엔진은 검증하지 못합니다. 정확성 판정은 실험 내부에서 이루어졌으며 독립적인 재판정은 아닙니다.

세부 사항은 [결과](RESULTS.md), [측정 방법](PROTOCOL.md), [검산 범위](VERIFICATION.md)를 참고하세요.
