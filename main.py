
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
            print("  Confidence:", trace["confidence"])

        if "decision" in trace:
            print("  Decision:", trace["decision"])

        if "error" in trace:
            print("  Error:", trace["error"])

        if "recovery" in trace:
            print("  Recovery:", trace["recovery"])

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

    elif (
        estimation.get("high_risk")
        and execution.get("accepted") is not True
    ):

        print("\n--- RESPONSE WITHHELD ---")
        print(
            "High-risk response did not pass "
            "confidence verification."
        )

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

    print("\n--- REFINEMENT HISTORY ---")

    if not execution.get("refinement_history"):

        print("No refinement performed.")

    for item in execution.get(
        "refinement_history", []
    ):

        print(
            f'Attempt {item["attempt"]} | '
            f'Model: {item["model"]} | '
            f'Reason: {item["reason"]}'
        )

    print("\n--- MODEL USAGE ---")

    if not execution["model_calls"]:

        print("No new model calls.")

    for call in execution["model_calls"]:

        print(
            f'{call["model"]} | '
            f'{call["role"]} | '
            f'{call["latency_ms"]} ms | '
            f'{call["total_tokens"]} tokens'
        )

        if call.get("retry_count", 0):

            print(
                "  API retries:",
                call["retry_count"]
            )

    print("\n--- PERFORMANCE METRICS ---")

    print("Status:", execution["status"])
    print("Final Model:", execution["final_model"])
    print("Total Tokens:", execution["total_tokens"])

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
        "Refinement Count:",
        execution.get("refinement_count", 0)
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

    # Advanced optimization metrics

    print("\n--- ADVANCED OPTIMIZATION ---")

    cache = result.get("cache", {})
    cache_hit = cache.get("hit", False)

    if cache_hit:

        print(
            "Note: Planning, routing and retrieval "
            "details below refer to the original "
            "cached execution."
        )

    print(
        "Estimation Method:",
        estimation.get("estimation_method", "rules")
    )

    print(
        "AI Planning:",
        estimation.get("ai_planning_status")
    )

    routing = result.get("routing", {})

    print(
        "Historical Optimization:",
        routing.get("optimized", False)
    )

    print(
        "Default Model:",
        routing.get("default_model")
    )

    print(
        "Selected Model:",
        routing.get("selected_model")
    )

    print(
        "Routing Reason:",
        routing.get("reason")
    )

    print(
        "Historical Samples:",
        routing.get("samples", 0)
    )

    parallel = execution.get(
        "parallel_execution", {}
    )

    print(
        "Parallel Batches:",
        parallel.get("parallel_batches", 0)
    )

    print(
        "Parallel Tools:",
        parallel.get("parallel_tools", 0)
    )

    print(
        "Parallel Latency:",
        parallel.get("parallel_latency_ms", 0),
        "ms"
    )

    print("Cache Hit:", cache_hit)

    print(
        "Saved Tokens:",
        cache.get("saved_tokens", 0)
    )

    if cache_hit:

        print(
            "Original Latency:",
            cache.get("original_latency_ms"),
            "ms"
        )

    print(
        "History Status:",
        result.get("history_status")
    )

    print(
        "History Record ID:",
        result.get("history_id")
    )

    if result.get("history_error"):

        print(
            "History Error:",
            result["history_error"]
        )

    print(
        "Retrieval Method:",
        execution.get(
            "tool_results", {}
        ).get(
            "retrieval", {}
        ).get(
            "retrieval_method", "Not required"
        )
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

            print("Exiting NeuroRoute.")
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
