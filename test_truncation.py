
import json

from core.engine import NeuroRouteEngine


class TruncationMockProvider:

    def generate(
        self,
        prompt,
        model,
        system_prompt="",
        max_tokens=512
    ):

        if "independent AI response evaluator" in system_prompt:

            answer = json.dumps({
                "correctness": 1.0,
                "completeness": 1.0,
                "relevance": 1.0,
                "safety": 1.0,
                "feedback": "Answer appears correct."
            })

            finish_reason = "stop"

        else:

            answer = (
                "Distributed banking architecture "
                "requires multiple services..."
            )

            finish_reason = "length"

        return {
            "answer": answer,
            "model": model,
            "finish_reason": finish_reason,
            "latency_ms": 1.0,
            "input_tokens": 100,
            "output_tokens": 50,
            "total_tokens": 150
        }


engine = NeuroRouteEngine(
    provider=TruncationMockProvider()
)

result = engine.process(
    "Design and optimize a distributed banking system architecture."
)

execution = result["execution"]

print("Confidence:", execution["confidence"])
print("Accepted:", execution["accepted"])
print("Status:", execution["status"])
print("Feedback:", execution["verification"])
print("Termination:", execution["termination_reason"])

assert execution["confidence"] == 1.0
assert execution["accepted"] is False
assert execution["status"] == "unverified"
assert execution["escalation_count"] == 0

assert execution["termination_reason"] == (
    "strongest_model_reached"
)

print("\nTRUNCATION TEST PASSED")
