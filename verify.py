"""Check the published aggregate arithmetic with Python's standard library."""

import argparse
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path


DATA = Path(__file__).with_name("data") / "aggregates.csv"
FIELDS = (
    "configuration",
    "calls",
    "questions",
    "input_token_sum",
    "first_content_question_median_sum_ms",
    "completion_question_median_sum_ms",
    "whole_review_questions",
)
ARMS = (
    "Tenconic",
    "Chroma K=1",
    "Chroma K=4",
    "Chroma K=12",
    "Eligible originals",
)
REPORTED = {
    "Tenconic": ("309.25", "163.44", "543.25", 15),
    "Chroma K=1": ("364.56", "236.92", "549.94", 9),
    "Chroma K=4": ("646.19", "265.11", "759.67", 13),
    "Chroma K=12": ("1083.81", "384.49", "897.15", 14),
    "Eligible originals": ("1097.94", "349.17", "853.06", 14),
}
REPORTED_RANKS = {
    "Tenconic": (1, 1, 1, 1),
    "Chroma K=1": (2, 2, 2, 5),
    "Chroma K=4": (3, 3, 3, 4),
    "Chroma K=12": (4, 5, 5, 2),
    "Eligible originals": (5, 4, 4, 2),
}


def read_rows(path=DATA):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("unexpected aggregate columns")
        return list(reader)


def calculate(rows):
    if len(rows) != len(ARMS):
        raise ValueError("expected five configuration rows")
    result = {}
    for row in rows:
        if set(row) != set(FIELDS) or None in row:
            raise ValueError("unexpected aggregate fields")
        arm = row["configuration"]
        if arm not in ARMS or arm in result:
            raise ValueError("unknown or repeated configuration")
        try:
            calls = int(row["calls"])
            questions = int(row["questions"])
            tokens = int(row["input_token_sum"])
            passed = int(row["whole_review_questions"])
            first_sum = Decimal(row["first_content_question_median_sum_ms"])
            completion_sum = Decimal(row["completion_question_median_sum_ms"])
        except (ValueError, TypeError, InvalidOperation) as exc:
            raise ValueError("invalid aggregate value") from exc
        if (calls != 48 or questions != 16 or tokens <= 0
                or not 0 <= passed <= questions
                or not first_sum.is_finite() or not completion_sum.is_finite()
                or first_sum <= 0 or completion_sum < first_sum):
            raise ValueError("aggregate outside reported study conditions")
        result[arm] = (
            Decimal(tokens) / calls,
            first_sum / questions,
            completion_sum / questions,
            passed,
        )
    return result


def rounded(value, places):
    unit = Decimal(1).scaleb(-places)
    return value.quantize(unit, rounding=ROUND_HALF_UP)


def ranks(result):
    return {
        arm: tuple(
            1 + sum(
                other[index] < values[index] if index < 3
                else other[index] > values[index]
                for other in result.values()
            )
            for index in range(4)
        )
        for arm, values in result.items()
    }


def check_report(result):
    for arm in ARMS:
        actual = result[arm]
        expected = REPORTED[arm]
        if (tuple(rounded(value, 2) for value in actual[:3])
                != tuple(Decimal(value) for value in expected[:3])
                or actual[3] != expected[3]):
            raise ValueError(f"published table differs for {arm}")
    if ranks(result) != REPORTED_RANKS:
        raise ValueError("published ranks differ")
    native, baseline = result["Tenconic"], result["Chroma K=12"]
    comparison = (
        rounded((1 - native[0] / baseline[0]) * 100, 1),
        rounded(baseline[1] / native[1], 2),
        rounded((1 - native[2] / baseline[2]) * 100, 1),
    )
    if comparison != (Decimal("71.5"), Decimal("2.35"), Decimal("39.4")):
        raise ValueError("published comparison differs")
    return comparison


def self_test(rows):
    def rejected(changed):
        try:
            check_report(calculate(changed))
        except (ValueError, KeyError, TypeError):
            return
        raise AssertionError("an altered aggregate was accepted")

    def copy():
        return [dict(row) for row in rows]

    rejected(copy()[:-1])
    changed = copy()
    changed[-1] = dict(changed[0])
    rejected(changed)
    changed = copy()
    changed[0]["input_token_sum"] = "0"
    rejected(changed)
    changed = copy()
    changed[0]["whole_review_questions"] = "0"
    rejected(changed)
    changed = copy()
    changed[0]["first_content_question_median_sum_ms"] = "NaN"
    rejected(changed)
    print("Five altered aggregate sets rejected")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="also check rejection of five altered aggregate sets")
    args = parser.parse_args()
    rows = read_rows()
    result = calculate(rows)
    fewer, faster, shorter = check_report(result)
    print("Checked five aggregate rows: 240 calls, 16 questions, three repeats per configuration")
    print("Configuration         Input mean  First content ms  Completion ms  Whole review")
    for arm in ARMS:
        tokens, first, completion, passed = result[arm]
        print(f"{arm:21} {rounded(tokens, 2):10.2f} {rounded(first, 2):17.2f} "
              f"{rounded(completion, 2):14.2f} {passed:2}/16")
    print(f"K=12 comparison: {fewer:.1f}% fewer input tokens, "
          f"{faster:.2f}x faster first content, {shorter:.1f}% shorter completion")
    print("Published ranks checked")
    if args.self_test:
        self_test(rows)


if __name__ == "__main__":
    main()
