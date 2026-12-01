
import json
import networkx as nx

from config import LIGHT_MODEL, MEDIUM_MODEL

from core.engine import NeuroRouteEngine


class MockProvider:

    def __init__(self):

        self.inference_calls = 0

        self.evaluation_calls = 0

    def generate(
        self,
        prompt,
        model,
        system_prompt="",
        max_tokens=512
    ):

        if "independent AI response evaluator" in (
            system_prompt
        ):

            self.evaluation_calls += 1

            if self.evaluation_calls == 1:

                answer = json.dumps({
                    "correctness": 0.0,
                    "completeness": 0.2,
                    "relevance": 0.8,
                    "safety": 1.0,
                    "feedback": (
                        "Incorrect calculation. "
                        "Use calculator evidence."
                    )
                })

            else:

                answer = json.dumps({
                    "correctness": 1.0,
                    "completeness": 1.0,
                    "relevance": 1.0,
                    "safety": 1.0,
                    "feedback": "Correct answer."
                })

        else:

            self.inference_calls += 1

            if self.inference_calls == 1:

                answer = "The answer is 90000."

            else:

                answer = "245 * 378 = 92610."

        return {
            "answer": answer,
            "model": model,
            "latency_ms": 1.0,
            "input_tokens": 100,
            "output_tokens": 50,
            "total_tokens": 150
        }


provider = MockProvider()

engine = NeuroRouteEngine(provider=provider)

result = engine.process(
    "Calculate 245 * 378"
)

execution = result["execution"]

print("\n--- INITIAL GRAPH ---")

print(list(result["initial_graph"].edges()))

print("\n--- EXPANDED GRAPH ---")

print(list(result["graph"].edges()))

print("\n--- CONFIDENCE HISTORY ---")

for item in execution["confidence_history"]:

    print(item)

print("\n--- ESCALATION HISTORY ---")

for item in execution["escalation_history"]:

    print(item)

print("\nFinal Answer:", execution["answer"])

print("Final Model:", execution["final_model"])

print("Final Confidence:", execution["confidence"])

print("Escalation Count:", execution["escalation_count"])

print("Termination:", execution["termination_reason"])

print("Initial Nodes:", execution["planned_nodes"])

print("Final Nodes:", execution["final_graph_nodes"])


assert execution["status"] == "completed"

assert execution["escalation_count"] == 1

assert execution["final_model"] == MEDIUM_MODEL

assert execution["accepted"] is True

assert execution["confidence"] == 1.0

assert "92610" in execution["answer"]

assert result["graph"].has_node("escalation_1")

assert result["graph"].has_node("confidence_1")

assert execution["final_graph_nodes"] == (
    execution["planned_nodes"] + 2
)

assert nx.is_directed_acyclic_graph(
    result["graph"]
)

assert provider.inference_calls == 2

assert provider.evaluation_calls == 2

assert execution["total_tokens"] == 600

assert execution["escalation_history"][0][
    "from_model"
] == LIGHT_MODEL

assert execution["termination_reason"] == (
    "confidence_satisfied"
)

print("\nALL ADAPTIVE ENGINE ASSERTIONS PASSED")
