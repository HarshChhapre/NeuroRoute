
from core.multimodal_engine import MultimodalEngine


def display_graph(graph):

    for source, target in graph.edges():
        print(f"{source} -> {target}")


def display_result(result):

    estimation = result["estimation"]
    execution = result["execution"]

    cache = result.get("cache", {})
    cache_hit = cache.get("hit", False)

    media = result.get("multimodal", {})

    print("\n" + "=" * 60)
    print("NEUROROUTE EXECUTION REPORT")
    print("=" * 60)

    # ==========================================
    # INPUT MODALITY
    # ==========================================

    print("\n--- INPUT INFORMATION ---")

    print(
        "Modality:",
        media.get("modality", "text")
    )

    print("Cache Hit:", cache_hit)

    if media.get("enabled", False):

        print("File:", media.get("file_name"))
        print("Media Model:", media.get("model"))

    if cache_hit:

        print(
            "NOTE: Graph, confidence and tool evidence "
            "refer to the original cached execution."
        )

    # ==========================================
    # COMPLEXITY ESTIMATION
    # ==========================================

    print("\n--- COMPLEXITY ESTIMATION ---")

    print("Complexity:", estimation["complexity"])
    print("Score:", estimation["score"])
    print("Reasons:", estimation["reasons"])
    print("Token Budget:", estimation["token_budget"])

    print(
        "High Risk:",
        estimation.get("high_risk", False)
    )

    print(
        "Retrieval Required:",
        estimation.get("needs_retrieval", False)
    )

    print(
        "Calculator Required:",
        estimation.get("needs_calculator", False)
    )

    print(
        "Verification Required:",
        estimation.get("needs_verification", False)
    )

    # ==========================================
    # COMPUTATIONAL GRAPHS
    # ==========================================

    print("\n--- INITIAL EXECUTION GRAPH ---")

    display_graph(result["initial_graph"])

    print("\n--- FINAL EXECUTION GRAPH ---")

    display_graph(result["graph"])

    # ==========================================
    # EXECUTION TRACE
    # ==========================================

    print("\n--- EXECUTION TRACE ---")

    for trace in execution["execution_trace"]:

        print(
            f'{trace["node"]} | '
            f'{trace["type"]} | '
            f'{trace["status"]} | '
            f'{trace["latency_ms"]} ms'
        )

        if "model" in trace:

            print("  Model:", trace["model"])

        if "confidence" in trace:

            print(
                "  Confidence:",
                trace["confidence"]
            )

        if "decision" in trace:

            print(
                "  Decision:",
                trace["decision"]
            )

        if "error" in trace:

            print(
                "  Error:",
                trace["error"]
            )

        if "recovery" in trace:

            print(
                "  Recovery:",
                trace["recovery"]
            )

        if trace.get("parallel_execution"):

            print("  Parallel Execution: True")

    # ==========================================
    # TOOL RESULTS
    # ==========================================

    if execution["tool_results"]:

        print("\n--- TOOL RESULTS ---")

        for name, tool_result in (
            execution["tool_results"].items()
        ):

            print("Tool:", name)
            print("Result:", tool_result)

    # ==========================================
    # FINAL ANSWER
    # ==========================================

    if execution["status"] in (
        "failed",
        "budget_exhausted"
    ):

        print("\n--- EXECUTION FAILED ---")

        print("Status:", execution["status"])
        print("Error:", execution.get("error"))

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

    # ==========================================
    # CONFIDENCE EVALUATION
    # ==========================================

    print("\n--- CONFIDENCE EVALUATION ---")

    if execution["evaluation"] is None:

        print("AI evaluation was not performed.")

    else:

        print(
            "Confidence:",
            execution["confidence"]
        )

        print(
            "Accepted:",
            execution["accepted"]
        )

        print(
            "Feedback:",
            execution["verification"]
        )

        evaluation = execution["evaluation"]

        scores = evaluation.get("scores") or {}

        if scores:

            print("\nIndividual Confidence Scores:")

            for name, score in scores.items():

                print(
                    f"  {name.capitalize()}: {score}"
                )

    # ==========================================
    # CONFIDENCE HISTORY
    # ==========================================

    print("\n--- CONFIDENCE HISTORY ---")

    if not execution["confidence_history"]:

        print("No confidence history available.")

    for item in execution["confidence_history"]:

        print(
            f'{item["model"]} | '
            f'Confidence: {item["confidence"]} | '
            f'Accepted: {item["accepted"]}'
        )

    # ==========================================
    # ESCALATION HISTORY
    # ==========================================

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

        print(
            "Reason:",
            item.get("reason")
        )

    # ==========================================
    # REFINEMENT HISTORY
    # ==========================================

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

    # ==========================================
    # MODEL USAGE
    # ==========================================

    print("\n--- MODEL USAGE ---")

    if not execution["model_calls"]:

        print("No new token-accounted model calls.")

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

    # ==========================================
    # PERFORMANCE METRICS
    # ==========================================

    print("\n--- PERFORMANCE METRICS ---")

    print("Status:", execution["status"])

    print(
        "Final Model:",
        execution["final_model"]
    )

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
        "Refinement Count:",
        execution.get("refinement_count", 0)
    )

    print(
        "Termination Reason:",
        execution["termination_reason"]
    )

    # ==========================================
    # COMPUTATIONAL BUDGET
    # ==========================================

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
            "Completion Token Budget:",
            budget.get("completion_budget")
        )

        print(
            "Used Completion Tokens:",
            budget.get("used_completion_tokens")
        )

        print(
            "Remaining Completion Tokens:",
            budget.get("remaining_completion_tokens")
        )

        print(
            "Token-Accounted Model Calls:",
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

    # ==========================================
    # ADVANCED OPTIMIZATION
    # ==========================================

    print("\n--- ADVANCED OPTIMIZATION ---")

    print(
        "Estimation Method:",
        estimation.get(
            "estimation_method", "rules"
        )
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

    # Parallel execution metrics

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

    # ==========================================
    # RESPONSE CACHE
    # ==========================================

    print("\n--- RESPONSE CACHE ---")

    print("Cache Hit:", cache_hit)

    print(
        "Saved Tokens:",
        cache.get("saved_tokens", 0)
    )

    if cache_hit:

        original_latency = cache.get(
            "original_latency_ms", 0
        )

        current_latency = result[
            "total_latency_ms"
        ]

        print(
            "Original Latency:",
            original_latency,
            "ms"
        )

        print(
            "Cached Latency:",
            current_latency,
            "ms"
        )

        if (
            original_latency > 0
            and current_latency > 0
        ):

            speedup = (
                original_latency
                / current_latency
            )

            reduction = (
                1
                - current_latency
                / original_latency
            ) * 100

            print(
                "Cache Speedup:",
                f"{speedup:.2f}x"
            )

            print(
                "Latency Reduction:",
                f"{reduction:.2f}%"
            )

    # ==========================================
    # EXECUTION HISTORY
    # ==========================================

    print("\n--- EXECUTION HISTORY ---")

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

    # ==========================================
    # RETRIEVAL METRICS
    # ==========================================

    print("\n--- RETRIEVAL METRICS ---")

    retrieval = execution.get(
        "tool_results", {}
    ).get(
        "retrieval", {}
    )

    print(
        "Retrieval Method:",
        retrieval.get(
            "retrieval_method",
            "Not required"
        )
    )

    if retrieval.get("semantic_error"):

        print(
            "Semantic Retrieval Error:",
            retrieval["semantic_error"]
        )

    # ==========================================
    # MULTIMODAL EXECUTION
    # ==========================================

    print("\n--- MULTIMODAL EXECUTION ---")

    print(
        "Modality:",
        media.get("modality", "text")
    )

    if media.get("enabled", False):

        print(
            "File:",
            media.get("file_name")
        )

        print(
            "Media Model:",
            media.get("model")
        )

        print(
            "Original Media Latency:"
            if cache_hit
            else "Media Latency:",
            media.get("media_latency_ms"),
            "ms"
        )

        media_tokens = media.get("media_tokens")

        print(
            "Original Media Tokens:"
            if cache_hit
            else "Media Tokens:",
            media_tokens
            if media_tokens is not None
            else "Not reported"
        )

        print(
            "New Media Calls:",
            media.get("new_media_calls", 0)
        )

        print(
            "Media Cache Hit:",
            media.get("cache_hit", False)
        )

        if media.get("modality") == "audio":

            duration = media.get(
                "audio_duration_seconds"
            )

            if duration is not None:

                print(
                    "Audio Duration:",
                    f"{duration:.2f} seconds"
                )

            print(
                "Language:",
                media.get("language")
            )

            print(
                "Note: Audio transcription is "
                "accounted for separately from "
                "text model calls and tokens."
            )

        print("\n--- EXTRACTED MEDIA EVIDENCE ---")

        print(
            media.get(
                "extracted_evidence",
                "No evidence available"
            )
        )

    else:

        print("Media processing was not required.")

    print("\n" + "=" * 60)
    print("EXECUTION REPORT COMPLETE")
    print("=" * 60)


# ==============================================
# MAIN APPLICATION
# ==============================================

def main():

    engine = MultimodalEngine()

    print("=" * 60)
    print("NeuroRoute - Adaptive Multimodal AI")
    print("Self-Optimizing AI Inference Architecture")
    print("=" * 60)

    while True:

        try:

            print("\nSelect input modality:")

            print("1. Text")
            print("2. Image")
            print("3. Audio")
            print("4. Exit")

            choice = input(
                "\nEnter choice: "
            ).strip()

            if choice.lower() in (
                "4",
                "exit",
                "quit"
            ):

                print("Exiting NeuroRoute.")
                break

            if choice not in ("1", "2", "3"):

                print(
                    "Invalid choice. "
                    "Please select 1, 2, 3 or 4."
                )

                continue

            file_path = None

            # Image or audio input

            if choice in ("2", "3"):

                file_path = input(
                    "Enter file path: "
                ).strip().strip('"').strip("'")

                if not file_path:

                    print(
                        "File path cannot be empty."
                    )

                    continue

                metadata = engine.detector.detect(
                    file_path
                )

                expected_modality = (
                    "image"
                    if choice == "2"
                    else "audio"
                )

                if (
                    metadata["modality"]
                    != expected_modality
                ):

                    print(
                        "Selected modality does not "
                        "match the file format."
                    )

                    continue

                print(
                    "Detected Modality:",
                    metadata["modality"]
                )

                print(
                    "File Name:",
                    metadata["file_name"]
                )

                print(
                    "File Size:",
                    metadata["size_mb"],
                    "MB"
                )

            # User question

            query = input(
                "Enter your question: "
            ).strip()

            if query.lower() in (
                "exit",
                "quit"
            ):

                print("Exiting NeuroRoute.")
                break

            if choice == "1" and not query:

                print("Query cannot be empty.")
                continue

            print("\nProcessing request...")

            result = engine.process(
                query=query,
                file_path=file_path
            )

            display_result(result)

        except KeyboardInterrupt:

            print("\nExecution interrupted.")
            break

        except EOFError:

            print("\nExiting NeuroRoute.")
            break

        except Exception as error:

            print("\n--- ERROR ---")

            print(
                "Error Type:",
                type(error).__name__
            )

            print("Error:", error)


if __name__ == "__main__":

    main()
