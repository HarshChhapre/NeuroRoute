import csv
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean

from benchmarks.dataset import get_dataset
from benchmarks.baseline import FixedModelBaseline
from benchmarks.evaluator import BenchmarkEvaluator
from core.engine import NeuroRouteEngine


RESULTS_DIR = Path(__file__).resolve().parent / "results"


class BenchmarkRunner:

    def __init__(
        self,
        engine=None,
        baseline=None,
        evaluator=None,
        pause_seconds=5,
    ):
        self.engine = (
            engine if engine is not None
            else NeuroRouteEngine(enable_history=False)
        )

        self.baseline = (
            baseline if baseline is not None
            else FixedModelBaseline()
        )

        self.evaluator = (
            evaluator if evaluator is not None
            else BenchmarkEvaluator()
        )

        self.pause_seconds = pause_seconds

    def pause(self):
        if self.pause_seconds > 0:
            time.sleep(self.pause_seconds)

    def run_adaptive(self, query):

        start = time.perf_counter()

        try:
            result = self.engine.process(
                query,
                use_cache=False,
            )

            execution = result["execution"]
            budget = execution.get("budget", {})

            return {
                "system": "neuroroute",
                "status": execution.get("status"),
                "answer": execution.get("answer", ""),
                "model": execution.get("final_model"),
                "latency_ms": round(
                    (time.perf_counter() - start) * 1000,
                    2,
                ),
                "total_tokens": (
                    None if budget.get("usage_unknown")
                    else execution.get("total_tokens")
                ),
                "model_calls": budget.get("model_calls", 0),
                "confidence": execution.get("confidence"),
                "accepted": execution.get("accepted"),
                "escalations": execution.get(
                    "escalation_count", 0
                ),
                "refinements": execution.get(
                    "refinement_count", 0
                ),
                "predicted_complexity": result[
                    "estimation"
                ].get("complexity"),
                "error": execution.get("error"),
            }

        except Exception as error:
            return {
                "system": "neuroroute",
                "status": "failed",
                "answer": "",
                "model": None,
                "latency_ms": round(
                    (time.perf_counter() - start) * 1000,
                    2,
                ),
                "total_tokens": None,
                "model_calls": None,
                "error": str(error),
            }

    def build_record(self, item, result):

        evaluation = self.evaluator.evaluate(
            item,
            result.get("answer", ""),
        )

        return {
            "query_id": item["id"],
            "category": item["category"],
            "query": item["query"],
            "system": result["system"],
            "status": result.get("status"),
            "model": result.get("model"),
            "latency_ms": result.get("latency_ms"),
            "total_tokens": result.get("total_tokens"),
            "model_calls": result.get("model_calls"),
            "confidence": result.get("confidence"),
            "accepted": result.get("accepted"),
            "escalations": result.get("escalations", 0),
            "refinements": result.get("refinements", 0),
            "predicted_complexity": result.get(
                "predicted_complexity"
            ),
            "evaluation_score": evaluation["score"],
            "correct": evaluation["correct"],
            "evaluation_method": evaluation["method"],
            "evaluation_feedback": evaluation["feedback"],
            "evaluation_tokens": evaluation.get(
                "evaluation_tokens"
            ),
            "error": result.get("error"),
            "answer": result.get("answer", ""),
        }

    @staticmethod
    def summarize(records):

        summary = {}

        for system in ("fixed_baseline", "neuroroute"):

            rows = [
                row for row in records
                if row["system"] == system
            ]

            completed = [
                row for row in rows
                if row["status"] == "completed"
            ]

            scored = [
                row for row in rows
                if row["correct"] is not None
            ]

            correct = [
                row for row in scored
                if row["correct"] is True
            ]

            usable = [
                row for row in completed
                if row["correct"] is True
            ]

            latencies = [
                row["latency_ms"] for row in rows
                if row["latency_ms"] is not None
            ]

            tokens = [
                row["total_tokens"] for row in rows
                if row["total_tokens"] is not None
            ]

            summary[system] = {
                "total_requests": len(rows),
                "completed_requests": len(completed),
                "failed_or_incomplete_requests": (
                    len(rows) - len(completed)
                ),
                "completion_rate": (
                    round(len(completed) / len(rows), 4)
                    if rows else None
                ),
                "evaluated_requests": len(scored),
                "correct_answers": len(correct),
                "accuracy": (
                    round(len(correct) / len(scored), 4)
                    if scored else None
                ),
                "usable_correct_rate": (
                    round(len(usable) / len(rows), 4)
                    if rows else None
                ),
                "average_latency_ms": (
                    round(mean(latencies), 2)
                    if latencies else None
                ),
                "average_tokens": (
                    round(mean(tokens), 2)
                    if tokens else None
                ),
                "known_token_requests": len(tokens),
                "total_known_tokens": sum(tokens),
            }

        # Compare only matched, completed, correct answers.
        pairs = []

        query_ids = sorted({
            row["query_id"] for row in records
        })

        for query_id in query_ids:

            baseline = next(
                (
                    row for row in records
                    if row["query_id"] == query_id
                    and row["system"] == "fixed_baseline"
                ),
                None,
            )

            adaptive = next(
                (
                    row for row in records
                    if row["query_id"] == query_id
                    and row["system"] == "neuroroute"
                ),
                None,
            )

            if baseline is None or adaptive is None:
                continue

            if (
                baseline["status"] != "completed"
                or adaptive["status"] != "completed"
                or baseline["correct"] is not True
                or adaptive["correct"] is not True
            ):
                continue

            pairs.append((baseline, adaptive))

        baseline_latency = sum(
            pair[0]["latency_ms"] for pair in pairs
        )

        adaptive_latency = sum(
            pair[1]["latency_ms"] for pair in pairs
        )

        token_pairs = [
            pair for pair in pairs
            if pair[0]["total_tokens"] is not None
            and pair[1]["total_tokens"] is not None
        ]

        baseline_tokens = sum(
            pair[0]["total_tokens"] for pair in token_pairs
        )

        adaptive_tokens = sum(
            pair[1]["total_tokens"] for pair in token_pairs
        )

        summary["comparison"] = {
            "matched_correct_pairs": len(pairs),
            "matched_token_pairs": len(token_pairs),
            "baseline_latency_ms": baseline_latency,
            "adaptive_latency_ms": adaptive_latency,
            "baseline_tokens": baseline_tokens,
            "adaptive_tokens": adaptive_tokens,
            "latency_reduction_percent": (
                round(
                    (baseline_latency - adaptive_latency)
                    / baseline_latency * 100,
                    2,
                )
                if baseline_latency > 0 else None
            ),
            "token_reduction_percent": (
                round(
                    (baseline_tokens - adaptive_tokens)
                    / baseline_tokens * 100,
                    2,
                )
                if baseline_tokens > 0 else None
            ),
        }

        return summary

    @staticmethod
    def save_results(report, output_dir=None):

        output_dir = (
            Path(output_dir)
            if output_dir is not None
            else RESULTS_DIR
        )

        output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        run_id = report["run_id"]

        json_path = output_dir / f"{run_id}.json"
        csv_path = output_dir / f"{run_id}.csv"

        with json_path.open(
            "w",
            encoding="utf-8",
        ) as file:
            json.dump(
                report,
                file,
                indent=2,
                ensure_ascii=False,
            )

        records = report["records"]

        if records:
            with csv_path.open(
                "w",
                newline="",
                encoding="utf-8-sig",
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=list(records[0].keys()),
                )

                writer.writeheader()
                writer.writerows(records)

        return {
            "json": str(json_path),
            "csv": str(csv_path),
        }

    def run(self, mode="quick", output_dir=None):

        dataset = get_dataset(mode)

        run_id = datetime.now(timezone.utc).strftime(
            "benchmark_%Y%m%d_%H%M%S_%f"
        )

        records = []

        report = {
            "run_id": run_id,
            "mode": mode,
            "query_count": len(dataset),
            "cache_enabled": False,
            "history_enabled": False,
            "state": "running",
            "records": records,
            "summary": {},
        }

        print("=" * 65)
        print("NeuroRoute Performance Benchmark")
        print("=" * 65)
        print(f"Mode: {mode}")
        print(f"Questions: {len(dataset)}")
        print("Cache: disabled")
        print("Baseline: fixed heavy model")

        for index, item in enumerate(dataset, start=1):

            print("\n" + "=" * 65)
            print(f"[{index}/{len(dataset)}] {item['id']}")
            print(f"Category: {item['category']}")
            print(f"Query: {item['query']}")

            # Alternate execution order to reduce order bias.
            systems = (
                ["fixed_baseline", "neuroroute"]
                if index % 2
                else ["neuroroute", "fixed_baseline"]
            )

            for system in systems:

                print(f"\nRunning: {system}")

                if system == "fixed_baseline":
                    result = self.baseline.process(
                        item["query"]
                    )
                else:
                    result = self.run_adaptive(
                        item["query"]
                    )

                self.pause()

                record = self.build_record(
                    item,
                    result,
                )

                records.append(record)

                print(f"Status: {record['status']}")
                print(f"Model: {record['model']}")
                print(f"Latency: {record['latency_ms']} ms")
                print(f"Tokens: {record['total_tokens']}")
                print(f"Correct: {record['correct']}")

                if record["error"]:
                    print(f"Error: {record['error']}")

                # Save after each execution so partial results
                # remain available if the benchmark is interrupted.
                report["summary"] = self.summarize(records)

                self.save_results(
                    report,
                    output_dir=output_dir,
                )

                self.pause()

        report["state"] = "finished"
        report["summary"] = self.summarize(records)

        paths = self.save_results(
            report,
            output_dir=output_dir,
        )

        print("\n" + "=" * 65)
        print("BENCHMARK SUMMARY")
        print("=" * 65)

        print(json.dumps(
            report["summary"],
            indent=2,
        ))

        print("\nSaved results:")
        print(paths["json"])
        print(paths["csv"])

        return report