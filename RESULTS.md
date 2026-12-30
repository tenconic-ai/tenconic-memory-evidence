# Recorded aggregate results

Each configuration has 48 completed calls across 16 questions with three repeats. Input token means divide the published token sum by 48. Timing values divide the published sum of 16 question-level medians by 16. Each question counts once in the review totals.

| Configuration | Mean input tokens | First content (ms) | Completion (ms) | Whole-answer and source review |
|---|---:|---:|---:|---:|
| Tenconic | 309.25 | 163.44 | 543.25 | 15/16 |
| Chroma K=1 | 364.56 | 236.92 | 549.94 | 9/16 |
| Chroma K=4 | 646.19 | 265.11 | 759.67 | 13/16 |
| Chroma K=12 | 1,083.81 | 384.49 | 897.15 | 14/16 |
| Eligible originals | 1,097.94 | 349.17 | 853.06 | 14/16 |

| Configuration | Input rank | First-content rank | Completion rank | Whole-review rank |
|---|---:|---:|---:|---:|
| Tenconic | 1 | 1 | 1 | 1 |
| Chroma K=1 | 2 | 2 | 2 | 5 |
| Chroma K=4 | 3 | 3 | 3 | 4 |
| Chroma K=12 | 4 | 5 | 5 | 2 (tie) |
| Eligible originals | 5 | 4 | 4 | 2 (tie) |

Lower tokens and times rank better. Higher whole-review counts rank better. Ties share a rank. Against Chroma K=12, Tenconic recorded 71.5% fewer input tokens, 2.35× faster time to first content and 39.4% shorter completion time. These are comparisons within this recorded workload.

Completion time includes answer generation and may depend on generated length. The review labels are internal study judgments. The aggregate file supports numerical checks of this table but cannot establish whether each original answer or source-use judgment was correct.
