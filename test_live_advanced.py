
import json

from core.engine import NeuroRouteEngine


engine = NeuroRouteEngine()

queries = [
    "What is the capital of India?",

    "Calculate 245 * 378",

    "According to the document, explain "
    "NeuroRoute model tiers and calculate "
    "25% of 800.",

    "According to the document, explain "
    "NeuroRoute model tiers and calculate "
    "25% of 800.",

    "Compare adaptive AI inference with "
    "fixed model inference and explain "
    "their advantages and disadvantages."
]


for index, query in enumerate(queries, 1):

    print("\n" + "=" * 70)

    print(f"QUERY {index}: {query}")

    print("=" * 70)

    try:

        result = engine.process(query)

        execution = result["execution"]

        estimation = result["estimation"]

        summary = {
            "status": execution["status"],

            "complexity": estimation["complexity"],

            "estimation_method": estimation.get(
                "estimation_method"
            ),

            "ai_planning_status": estimation.get(
                "ai_planning_status"
            ),

            "routing": result.get("routing"),

            "final_model": execution["final_model"],

            "confidence": execution["confidence"],

            "accepted": execution["accepted"],

            "total_tokens": execution["total_tokens"],

            "latency_ms": result["total_latency_ms"],

            "model_calls": execution["budget"][
                "model_calls"
            ],

            "budget_exceeded": execution["budget"][
                "budget_exceeded"
            ],

            "parallel_execution": execution.get(
                "parallel_execution"
            ),

            "cache": result.get("cache"),

            "history_status": result.get(
                "history_status"
            ),

            "history_id": result.get("history_id"),

            "retrieval_method": execution.get(
                "tool_results", {}
            ).get(
                "retrieval", {}
            ).get(
                "retrieval_method"
            ),

            "escalations": execution[
                "escalation_count"
            ],

            "refinements": execution[
                "refinement_count"
            ],

            "termination_reason": execution[
                "termination_reason"
            ],

            "error": execution.get("error")
        }

        print("\n--- ADVANCED METRICS ---")

        print(json.dumps(
            summary,
            indent=4,
            default=str
        ))

        print("\n--- FINAL ANSWER ---")

        if execution["status"] == "completed":

            print(execution["answer"])

        else:

            print("No confirmed final answer.")

            print(execution.get("error"))

    except Exception as error:

        print("TEST ERROR:", str(error))


print("\n" + "=" * 70)

print("PERSISTENT EXECUTION HISTORY")

print("=" * 70)

if engine.history_store is not None:

    print(json.dumps(
        engine.history_store.get_statistics(),
        indent=4
    ))

    print("\n--- MODEL STATISTICS ---")

    print(json.dumps(
        engine.history_store.get_model_statistics(),
        indent=4
    ))


print("\n--- CACHE STATISTICS ---")

print(json.dumps(
    engine.cache.get_statistics(),
    indent=4
))

print("\nLIVE INTEGRATION TEST FINISHED")
