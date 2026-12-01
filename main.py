
from core.engine import NeuroRouteEngine


def main():

    engine = NeuroRouteEngine()

    print("=" * 60)
    print("NeuroRoute - Adaptive AI Inference Engine")
    print("=" * 60)

    while True:

        query = input("\nEnter your query (or 'exit'): ").strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        result = engine.process(query)

        estimation = result["estimation"]
        graph = result["graph"]
        execution = result["execution"]

        print("\n--- COMPLEXITY ESTIMATION ---")

        print("Complexity:", estimation["complexity"])
        print("Score:", estimation["score"])
        print("Reasons:", ", ".join(estimation["reasons"]))
        print("Token budget:", estimation["token_budget"])

        print("\n--- GENERATED EXECUTION GRAPH ---")

        for source, target in graph.edges():
            print(f"{source} -> {target}")

        print("\n--- EXECUTION TRACE ---")

        for trace in execution["execution_trace"]:

            print(
                f"{trace['node']} | "
                f"{trace['status']} | "
                f"{trace['latency_ms']} ms"
            )

        if execution["status"] == "failed":

            print("\nExecution failed:", execution["error"])
            continue

        if execution["tool_results"]:

            print("\n--- TOOL RESULTS ---")

            for name, tool_result in execution["tool_results"].items():
                print("Tool:", name)
                print("Result:", tool_result)
        print("\n--- FINAL ANSWER ---")

        print(execution["answer"])

        if execution["verification"] is not None:

            print("\n--- VERIFICATION ---")
            print(execution["verification"])

        print("\n--- MODEL USAGE ---")

        for call in execution["model_calls"]:

            print("Model:", call["model"])
            print("Latency:", call["latency_ms"], "ms")
            print("Tokens:", call["total_tokens"])
            print()

        print("\n--- PERFORMANCE METRICS ---")

        print("Total tokens:", execution["total_tokens"])
        print("Total latency:", result["total_latency_ms"], "ms")

        print(
            "Executed nodes:",
            execution["executed_nodes"],
            "/",
            execution["planned_nodes"]
        )

        print("=" * 60)


if __name__ == "__main__":
    main()
