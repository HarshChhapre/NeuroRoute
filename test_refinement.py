
import json
import networkx as nx

from core.engine import NeuroRouteEngine
from config import LIGHT_MODEL, HEAVY_MODEL


class RefinementMockProvider:

    def __init__(self, always_truncate=False):

        self.inference_calls = 0
        self.always_truncate = always_truncate

    def generate(
        self,
        prompt,
        model,
        system_prompt="",
        max_tokens=512
    ):

        if (
            "independent AI response evaluator"
            in system_prompt
        ):

            answer = json.dumps({
                "correctness": 1.0,
                "completeness": 1.0,
                "relevance": 1.0,
                "safety": 1.0,
                "feedback": "Correct and complete."
            })

            finish_reason = "stop"

        else:

            self.inference_calls += 1

            if (
                self.inference_calls == 1
                or self.always_truncate
            ):

                answer = "Incomplete response..."
                finish_reason = "length"

            else:

                answer = "Complete refined response."
                finish_reason = "stop"

        return {
            "answer": answer,
            "model": model,
            "finish_reason": finish_reason,
            "latency_ms": 1.0,
            "input_tokens": 100,
            "output_tokens": 50,
            "total_tokens": 150
        }


# TEST 1: Easy query truncation recovery

provider = RefinementMockProvider()

engine = NeuroRouteEngine(provider=provider)

result = engine.process(
    "What is the capital of India?"
)

execution = result["execution"]

assert execution["status"] == "completed"
assert execution["refinement_count"] == 1
assert execution["escalation_count"] == 0
assert execution["final_model"] == LIGHT_MODEL
assert provider.inference_calls == 2

assert execution["answer"] == (
    "Complete refined response."
)

assert result["graph"].has_node(
    "refinement_1"
)

assert nx.is_directed_acyclic_graph(
    result["graph"]
)

assert execution["budget"]["model_calls"] == 2

print("TEST 1 PASSED: Easy query recovery")


# TEST 2: Strongest model refinement

provider = RefinementMockProvider()

engine = NeuroRouteEngine(provider=provider)

result = engine.process(
    "Design and optimize a distributed banking "
    "system architecture."
)

execution = result["execution"]

assert execution["status"] == "completed"
assert execution["refinement_count"] == 1
assert execution["final_model"] == HEAVY_MODEL
assert execution["escalation_count"] == 0
assert execution["accepted"] is True

assert execution["budget"]["model_calls"] == 3

assert nx.is_directed_acyclic_graph(
    result["graph"]
)

print("TEST 2 PASSED: Strongest model recovery")


# TEST 3: Repeated truncation

provider = RefinementMockProvider(
    always_truncate=True
)

engine = NeuroRouteEngine(provider=provider)

result = engine.process(
    "What is the capital of India?"
)

execution = result["execution"]

assert execution["status"] == "unverified"
assert execution["accepted"] is False
assert execution["refinement_count"] == 1
assert provider.inference_calls == 2

assert execution["termination_reason"] == (
    "truncation_unresolved"
)

print("TEST 3 PASSED: Bounded retry termination")


print("\nALL REFINEMENT TESTS PASSED: 3/3")
