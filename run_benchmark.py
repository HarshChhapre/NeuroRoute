import argparse

from benchmarks.runner import BenchmarkRunner


def main():

    parser = argparse.ArgumentParser(
        description="NeuroRoute Performance Benchmark"
    )

    parser.add_argument(
        "--mode",
        choices=["quick", "full"],
        default="quick",
        help="Quick: 6 questions. Full: 15 questions.",
    )

    parser.add_argument(
        "--pause",
        type=float,
        default=5,
        help="Pause between API operations in seconds.",
    )

    args = parser.parse_args()

    if args.pause < 0:
        parser.error("--pause cannot be negative")

    runner = BenchmarkRunner(
        pause_seconds=args.pause,
    )

    try:
        runner.run(mode=args.mode)

    except KeyboardInterrupt:
        print("\nBenchmark interrupted.")
        print("Completed records remain saved in benchmarks/results.")


if __name__ == "__main__":
    main()