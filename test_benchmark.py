import tempfile
from pathlib import Path

from benchmarks.dataset import get_dataset
from benchmarks.evaluator import BenchmarkEvaluator
from benchmarks.runner import BenchmarkRunner


def test_dataset():

    quick = get_dataset("quick")
    full = get_dataset("full")

    assert len(quick) == 6
    assert len(full) == 15

    assert len({
        item["id"] for item in full
    }) == 15

    assert {
        item["category"] for item in quick
    } == {"easy", "moderate", "complex"}

    print("PASS: Benchmark dataset")


def test_keyword_evaluation():

    evaluator = BenchmarkEvaluator()

    item = {
        "evaluation": "keywords",
        "expected": ["New Delhi"],
    }

    result = evaluator.evaluate(
        item,
        "The capital of India is New Delhi.",
    )

    assert result["correct"] is True

    wrong = evaluator.evaluate(
        item,
        "Mumbai",
    )

    assert wrong["correct"] is False

    print("PASS: Keyword evaluation")


def test_numeric_evaluation():

    evaluator = BenchmarkEvaluator()

    item = {
        "evaluation": "numeric",
        "expected": ["92610"],
    }

    result = evaluator.evaluate(
        item,
        "The answer is 92,610.",
    )

    assert result["correct"] is True

    wrong = evaluator.evaluate(
        item,
        "The answer is 926100.",
    )

    assert wrong["correct"] is False

    print("PASS: Numeric evaluation")


def test_empty_answer():

    evaluator = BenchmarkEvaluator()

    result = evaluator.evaluate(
        {
            "evaluation": "keywords",
            "expected": ["Mars"],
        },
        "",
    )

    assert result["correct"] is False
    assert result["score"] == 0

    print("PASS: Empty answer handling")


def make_record(
    system,
    latency,
    tokens,
    status="completed",
    correct=True,
    query_id="E01",
):

    return {
        "query_id": query_id,
        "system": system,
        "status": status,
        "correct": correct,
        "latency_ms": latency,
        "total_tokens": tokens,
    }


def test_comparison():

    records = [
        make_record(
            "fixed_baseline",
            1000,
            500,
        ),
        make_record(
            "neuroroute",
            500,
            200,
        ),
    ]

    summary = BenchmarkRunner.summarize(records)

    comparison = summary["comparison"]

    assert comparison["matched_correct_pairs"] == 1
    assert comparison["latency_reduction_percent"] == 50
    assert comparison["token_reduction_percent"] == 60

    print("PASS: Performance comparison")


def test_failed_requests():

    records = [
        make_record(
            "fixed_baseline",
            1000,
            500,
        ),
        make_record(
            "neuroroute",
            200,
            None,
            status="failed",
            correct=False,
        ),
    ]

    summary = BenchmarkRunner.summarize(records)

    assert summary["comparison"][
        "matched_correct_pairs"
    ] == 0

    assert summary["neuroroute"][
        "completion_rate"
    ] == 0

    assert summary["neuroroute"][
        "known_token_requests"
    ] == 0

    print("PASS: Failed request handling")


def test_negative_savings():

    records = [
        make_record(
            "fixed_baseline",
            500,
            200,
        ),
        make_record(
            "neuroroute",
            1000,
            400,
        ),
    ]

    summary = BenchmarkRunner.summarize(records)

    assert summary["comparison"][
        "latency_reduction_percent"
    ] == -100

    assert summary["comparison"][
        "token_reduction_percent"
    ] == -100

    print("PASS: Negative savings handling")


def test_export():

    records = [
        make_record(
            "fixed_baseline",
            1000,
            500,
        ),
        make_record(
            "neuroroute",
            500,
            200,
        ),
    ]

    report = {
        "run_id": "test_benchmark",
        "records": records,
        "summary": BenchmarkRunner.summarize(records),
    }

    with tempfile.TemporaryDirectory() as directory:

        paths = BenchmarkRunner.save_results(
            report,
            output_dir=directory,
        )

        assert Path(paths["json"]).exists()
        assert Path(paths["csv"]).exists()

    print("PASS: JSON and CSV export")


def main():

    print("=" * 60)
    print("NeuroRoute Benchmark Tests")
    print("=" * 60)

    test_dataset()
    test_keyword_evaluation()
    test_numeric_evaluation()
    test_empty_answer()
    test_comparison()
    test_failed_requests()
    test_negative_savings()
    test_export()

    print("\nAll benchmark tests passed: 8/8")


if __name__ == "__main__":
    main()