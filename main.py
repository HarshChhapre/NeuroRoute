
from core.engine import NeuroRouteEngine


def display_graph(graph):

    for source, target in graph.edges():

        print(f"{source} -> {target}")


def display_result(result):

    estimation = result["estimation"]

    execution = result["execution"]

    print("\n--- COMPLEXITY ESTIMATION ---")

    print("Complexity:", estimation["complexity"])
    print("Score:", estimation["score"])
    print("Reasons:", estimation["reasons"])
    print("Token Budget:", estimation["token_budget"])

    print("\n--- INITIAL EXECUTION GRAPH ---")

    display_graph(result["initial_graph"])

    print("\n--- FINAL EXECUTION GRAPH ---")

    display_graph(result["graph"])

    print("\n--- EXECUTION TRACE ---")

    for trace in execution["execution_trace"]:

        print(
            f'{trace["node"]} | '
            f'{trace["type"]} | '
            f'{trace["status"]} | '
            f'{trace["latency_ms"]} ms'
        )

        if "confidence" in trace:

            print(
                "  Confidence:",
                trace["confidence"]
            )

            print(
                "  Decision:",
                trace["decision"]
            )

    if execution["tool_results"]:

        print("\n--- TOOL RESULTS ---")

        for name, tool_result in (
            execution["tool_results"].items()
        ):

            print("Tool:", name)
            print("Result:", tool_result)

    if execution["status"] in (
            "failed",
            "budget_exhausted"
    ):

        print("\nExecution failed:")
        print(execution["error"])

    else:

        print("\n--- FINAL ANSWER ---")

        if execution["status"] == "unverified":

            print(
                "WARNING: This answer did not meet "
                "the confidence acceptance criteria."
            )

        print(execution["answer"])

    print("\n--- CONFIDENCE EVALUATION ---")

    if execution["evaluation"] is None:

        print("AI evaluation was not performed.")

    else:

        print("Confidence:", execution["confidence"])
        print("Accepted:", execution["accepted"])
        print("Feedback:", execution["verification"])

    print("\n--- CONFIDENCE HISTORY ---")

    for item in execution["confidence_history"]:

        print(
            f'{item["model"]} | '
            f'Confidence: {item["confidence"]} | '
            f'Accepted: {item["accepted"]}'
        )

    print("\n--- ESCALATION HISTORY ---")

    if not execution["escalation_history"]:

        print("No escalation performed.")

    for item in execution["escalation_history"]:

        print(
            f'Attempt {item["attempt"]}: '
            f'{item["from_model"]} -> '
            f'{item["to_model"]}'
        )

        print(
            "Previous confidence:",
            item["previous_confidence"]
        )

    print("\n--- MODEL USAGE ---")

    for call in execution["model_calls"]:

        print(
            f'{call["model"]} | '
            f'{call["role"]} | '
            f'{call["latency_ms"]} ms | '
            f'{call["total_tokens"]} tokens'
        )

    print("\n--- PERFORMANCE METRICS ---")

    print("Status:", execution["status"])

    print("Final Model:", execution["final_model"])

    print(
        "Total Tokens:",
        execution["total_tokens"]
    )

    print(
        "Total System Latency:",
        result["total_latency_ms"],
        "ms"
    )

    print(
        "Initial Planned Nodes:",
        execution["planned_nodes"]
    )

    print(
        "Final Graph Nodes:",
        execution["final_graph_nodes"]
    )

    print(
        "Executed Nodes:",
        execution["executed_nodes"]
    )

    print(
        "Escalation Count:",
        execution["escalation_count"]
    )

    print(
        "Termination Reason:",
        execution["termination_reason"]
    )

    budget = execution.get("budget")

    if budget:

        print("\n--- COMPUTATIONAL BUDGET ---")

        print(
            "Total Token Budget:",
            budget["max_total_tokens"]
        )

        print(
            "Used Tokens:",
            budget["used_tokens"]
        )

        print(
            "Remaining Tokens:",
            budget["remaining_tokens"]
        )

        print(
            "Budget Utilization:",
            f'{budget["budget_utilization"]}%'
        )

        print(
            "Model Calls:",
            f'{budget["model_calls"]}/'
            f'{budget["max_model_calls"]}'
        )

        print(
            "Budget Exceeded:",
            budget["budget_exceeded"]
        )

        print(
            "Usage Unknown:",
            budget["usage_unknown"]
        )

        print(
            "Elapsed Seconds:",
            budget["elapsed_seconds"]
        )


def main():

    engine = NeuroRouteEngine()

    print("=" * 60)
    print("NeuroRoute - Adaptive AI Inference System")
    print("=" * 60)

    while True:

        query = input(
            "\nEnter your query (or 'exit'): "
        ).strip()

        if query.lower() == "exit":

            break

        if not query:

            continue

        try:

            result = engine.process(query)

            display_result(result)

        except Exception as error:

            print("Error:", error)


if __name__ == "__main__":

    main()
