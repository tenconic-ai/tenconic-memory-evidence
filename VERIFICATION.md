# Offline verification

Use Python 3.10 or later. No extra packages are required.

```sh
python -B verify.py --self-test
```

The checker reads the five rows of [data/aggregates.csv](data/aggregates.csv). Each row has a configuration name, completed call count, distinct question count, input-token sum, sum of question-level median first-content times, sum of question-level median completion times, and count of questions judged correct on both answer and source use.

The checker requires the five reported configurations, 48 calls and 16 questions per row, valid numeric ranges, and the reported rounded means, ranks and K=12 comparison. `--self-test` additionally checks that five altered aggregate inputs are rejected. The default command without `--self-test` performs the published-number check.

A passing check establishes arithmetic agreement between the published aggregate rows and the published table. The rows are study-supplied aggregates. They do not expose individual calls or permit independent recalculation of the aggregates from original observations. Answer and source material are absent, so this package cannot reassess correctness labels or reproduce the private engine. No independent certification is claimed.
