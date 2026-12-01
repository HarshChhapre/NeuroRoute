
from core.budget_manager import BudgetManager

from providers.budgeted_provider import (
    BudgetedProvider,
    BudgetExceededError
)


class MockProvider:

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
            "answer": "Mock answer",
            "model": model,
            "finish_reason": "stop",
            "latency_ms": 1.0,
            "input_tokens": 100,
            "output_tokens": max_tokens,
            "total_tokens": 100 + max_tokens
        }


budget = BudgetManager(
    max_total_tokens=1000,
    completion_budget=1000,
    max_model_calls=3
)

mock = MockProvider()

provider = BudgetedProvider(
    provider=mock,
    budget_manager=budget
)


# Test 1: Normal model execution

result = provider.generate(
    prompt="Hello",
    model="test-model",
    max_tokens=512
)

assert result["allocated_tokens"] == 512
assert budget.used_tokens == 612
assert budget.remaining_tokens == 388

print("TEST 1 PASSED: Budget-aware inference")


# Test 2: Adaptive token reduction

result = provider.generate(
    prompt="Hello",
    model="test-model",
    max_tokens=512
)

assert result["allocated_tokens"] < 512
assert result["allocated_tokens"] >= 128
assert budget.used_tokens <= budget.max_total_tokens

assert budget.get_summary()["budget_exceeded"] is False

print("TEST 2 PASSED: Adaptive token reduction")


# Test 3: Block further API calls

try:

    provider.generate(
        prompt="Hello",
        model="test-model",
        max_tokens=512
    )

    raise AssertionError(
        "Expected budget exhaustion"
    )

except BudgetExceededError as error:

    print("Blocked reason:", error.reason)

assert mock.calls == 2
assert budget.get_summary()["budget_exceeded"] is False

print("TEST 3 PASSED: API call blocked")


print("\n--- FINAL BUDGET ---")

for key, value in budget.get_summary().items():
    print(f"{key}: {value}")


print("\nALL BUDGETED PROVIDER TESTS PASSED: 3/3")
