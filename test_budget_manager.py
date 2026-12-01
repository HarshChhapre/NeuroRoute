
from core.budget_manager import BudgetManager


budget = BudgetManager(
    max_total_tokens=2000,
    completion_budget=1500,
    max_model_calls=3
)

# Test 1: Initial allocation

allocation = budget.allocate(512)

assert allocation["allowed"] is True
assert allocation["allocated_tokens"] == 512

print("TEST 1 PASSED: Initial allocation")


# Test 2: Record model usage

budget.record_usage({
    "model": "test-model",
    "total_tokens": 600,
    "output_tokens": 400
})

assert budget.remaining_tokens == 1400
assert budget.remaining_completion_tokens == 1100

print("TEST 2 PASSED: Usage tracking")


# Test 3: Reduce requested allocation

allocation = budget.allocate(2048)

assert allocation["allowed"] is True
assert allocation["allocated_tokens"] == 1100

print("TEST 3 PASSED: Adaptive allocation")


# Test 4: Insufficient budget

budget.record_usage({
    "model": "test-model",
    "total_tokens": 1300,
    "output_tokens": 1000
})

allocation = budget.allocate(512)

assert allocation["allowed"] is False
assert allocation["reason"] == "insufficient_token_budget"

print("TEST 4 PASSED: Budget exhaustion")


# Test 5: Model call limit

limited_budget = BudgetManager(
    max_model_calls=1
)

limited_budget.record_usage({
    "model": "test-model",
    "total_tokens": 100,
    "output_tokens": 50
})

allocation = limited_budget.allocate(512)

assert allocation["allowed"] is False
assert allocation["reason"] == "model_call_limit_reached"

print("TEST 5 PASSED: Model call limit")


# Test 6: Unknown usage

unknown_budget = BudgetManager()

unknown_budget.record_usage({
    "model": "test-model",
    "total_tokens": None,
    "output_tokens": None
})

allocation = unknown_budget.allocate(512)

assert allocation["allowed"] is False
assert allocation["reason"] == "token_usage_unknown"

print("TEST 6 PASSED: Unknown usage handling")


print("\n--- BUDGET SUMMARY ---")

for key, value in budget.get_summary().items():
    print(f"{key}: {value}")

print("\nALL BUDGET MANAGER TESTS PASSED: 6/6")
