# Tenconic Memory · Customer support measurements

[한국어](README.ko.md) · [Benchmark results page](https://tenconic-ai.github.io/benchmark-results/memory-evidence/)

This repository publishes aggregate measurements from a focused synthetic customer-support study. Five configurations each answered 16 questions three times using the same local answer model and machine, for a total of 240 completed calls.

| Measure | Tenconic | Chroma K=12 | Recorded comparison |
|---|---:|---:|---:|
| Mean input tokens per call | 309.25 | 1,083.81 | 71.5% fewer |
| Mean of question-level median time to first content | 163.44 ms | 384.49 ms | 2.35× faster |
| Mean of question-level median completion time | 543.25 ms | 897.15 ms | 39.4% shorter |
| Whole-answer and source review | 15/16 | 14/16 | Internal study labels |

## Recalculate the published numbers

[Download the offline ZIP](https://github.com/tenconic-ai/tenconic-memory-evidence/releases/download/v2-20261230/tenconic-memory-evidence-aggregate-v2-20261230.zip), extract it and run the following command from the extracted folder using Python 3.10 or later. The checker uses only the Python standard library and requires no network connection.

```sh
python -B verify.py --self-test
```

The five rows in [data/aggregates.csv](data/aggregates.csv) contain configuration-level totals only. The checker recalculates the displayed means, ranks and comparison from those totals. It does not validate individual calls, source selection, answer content or the private engine. The review labels were assigned within the study and were not independently adjudicated.

See [results](RESULTS.md), [protocol](PROTOCOL.md) and [verification limits](VERIFICATION.md).
