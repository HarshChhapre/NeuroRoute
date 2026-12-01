
from core.engine import NeuroRouteEngine
from config import MAX_TOTAL_TOKENS


class BudgetTerminationMockProvider:

    def __init__(self):
        self.calls = 0

    def generate(
        self,
        prompt,
        model,
        system_prompt="",
        max_tokens=512
    ):

        self.calls += 1

        return {
            "answer": "Incomplete response...",
            "model": model,
            "finish_reason": "length",
            "latency_ms": 1.0,
            "input_tokens": MAX_TOTAL_TOKENS - 150,
            "output_tokens": 100,
            "total_tokens": MAX_TOTAL_TOKENS - 50
        }


provider = BudgetTerminationMockProvider()

engine = NeuroRouteEngine(provider=provider)

result = engine.process(
    "What is the capital of India?"
)

execution = result["execution"]
budget = execution["budget"]


print("\n--- BUDGET TERMINATION TEST ---")

print("Status:", execution["status"])

print(
    "Termination:",
    execution["termination_reason"]
)

print("Accepted:", execution["accepted"])

print("Provider Calls:", provider.calls)

print("Used Tokens:", budget["used_tokens"])

print(
    "Remaining Tokens:",
    budget["remaining_tokens"]
)

print(
    "Budget Exceeded:",
    budget["budget_exceeded"]
)

print("\n--- EXECUTION TRACE ---")

for trace in execution["execution_trace"]:
    print(trace)


assert execution["status"] == "budget_exhausted"

assert execution["termination_reason"] == (
    "insufficient_token_budget"
)

assert execution["accepted"] is False

assert provider.calls == 1

assert budget["model_calls"] == 1

assert budget["remaining_tokens"] == 50

assert budget["budget_exceeded"] is False

assert any(
    trace["status"] == "blocked"
    for trace in execution["execution_trace"]
)


print("\nALL BUDGET TERMINATION ASSERTIONS PASSED")
