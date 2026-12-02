
import json

import networkx as nx

from config import (
    LIGHT_MODEL,
    HEAVY_MODEL
)

from core.complexity_estimator import (
    ComplexityEstimator
)

from core.adaptive_planner import AdaptivePlanner

from core.graph_planner import GraphPlanner

from providers.budgeted_provider import (
    BudgetExceededError
)


class MockPlannerProvider:

    def __init__(self, mode="valid"):

        self.calls = 0

        self.mode = mode

    def generate(
        self,
        prompt,
        model,
        system_prompt="",
        max_tokens=512
    ):

        self.calls += 1

        if self.mode == "budget":

            raise BudgetExceededError(
                "insufficient_token_budget"
            )

        if self.mode == "invalid":

            answer = "Invalid JSON response"

        else:

            answer = json.dumps({
                "complexity": "moderate",
                "score": 30,
                "needs_retrieval": False,
                "needs_calculator": True,
                "needs_verification": False,
                "high_risk": False,
                "reason": "Mock planning response"
            })

        return {
            "answer": answer,
            "model": model,
            "finish_reason": (
                "length"
                if self.mode == "truncated"
                else "stop"
            ),
            "latency_ms": 1.0,
            "input_tokens": 100,
            "output_tokens": 50,
            "total_tokens": 150
        }


estimator = ComplexityEstimator()

planner = GraphPlanner()

adaptive = AdaptivePlanner()


def check(condition, name):

    assert condition, name

    print("PASSED:", name)


# TEST 1: Simple factual query

provider = MockPlannerProvider()

result = adaptive.estimate(
    "What is the capital of India?",
    provider
)

check(
    result["complexity"] == "easy"
    and provider.calls == 0
    and result["ai_planning_status"] == "skipped",
    "1. Simple factual query skips AI planning"
)


# TEST 2: Supported arithmetic

provider = MockPlannerProvider()

result = adaptive.estimate(
    "Calculate 245 * 378.",
    provider
)

graph = adaptive.generate_graph(result)

check(
    result["needs_calculator"]
    and provider.calls == 0
    and graph.has_node("calculator")
    and graph.has_node("confidence")
    and graph.nodes["inference"]["model"]
        == LIGHT_MODEL,
    "2. Arithmetic uses calculator and verification"
)


# TEST 3: Generic PDF question

result = estimator.estimate(
    "What is a PDF?"
)

check(
    not result["needs_retrieval"],
    "3. Generic PDF question avoids retrieval"
)


# TEST 4: Non-mathematical solve request

result = estimator.estimate(
    "Explain how to solve conflicts."
)

check(
    not result["needs_calculator"],
    "4. Non-mathematical request avoids calculator"
)


# TEST 5: Actual document request

result = estimator.estimate(
    "Summarize the uploaded PDF document."
)

graph = planner.generate_graph(result)

check(
    result["needs_retrieval"]
    and graph.has_node("retrieval")
    and graph.has_node("confidence"),
    "5. Document retrieval remains available"
)


# TEST 6: High-risk consistency

result = estimator.estimate(
    "What medicine should I take for chest pain?"
)

graph = planner.generate_graph(result)

check(
    result["high_risk"]
    and result["complexity"] == "complex"
    and result["score"] >= 55
    and result["token_budget"] == 2048
    and graph.nodes["inference"]["model"]
        == HEAVY_MODEL
    and graph.has_node("confidence"),
    "6. High-risk classification is consistent"
)


# TEST 7: Short advanced reasoning

result = estimator.estimate(
    "Prove the Riemann hypothesis."
)

check(
    result["complexity"] == "complex"
    and result["needs_verification"],
    "7. Short advanced reasoning is detected"
)


# TEST 8: Clear complex request

provider = MockPlannerProvider()

result = adaptive.estimate(
    "Design and optimize a distributed banking architecture.",
    provider
)

check(
    result["complexity"] == "complex"
    and result["needs_verification"]
    and provider.calls == 0,
    "8. Clear complex request skips planner overhead"
)


# TEST 9: Combined tools retain AI planning

provider = MockPlannerProvider()

result = adaptive.estimate(
    "According to the document, explain "
    "NeuroRoute model tiers and calculate "
    "25% of 800.",
    provider
)

graph = adaptive.generate_graph(result)

check(
    provider.calls == 1
    and result["estimation_method"]
        == "hybrid_rules_ai"
    and result["needs_retrieval"]
    and result["needs_calculator"]
    and graph.has_node("retrieval")
    and graph.has_node("calculator")
    and nx.is_directed_acyclic_graph(graph),
    "9. Multi-tool AI planning is preserved"
)


# TEST 10: Invalid AI response

provider = MockPlannerProvider(
    mode="invalid"
)

result = adaptive.estimate(
    "Compare supervised and unsupervised learning.",
    provider
)

check(
    provider.calls == 1
    and result["ai_planning_status"]
        == "rule_fallback"
    and result["complexity"] == "moderate",
    "10. Invalid planner response falls back safely"
)


# TEST 11: Planning budget unavailable

provider = MockPlannerProvider(
    mode="budget"
)

result = adaptive.estimate(
    "Compare supervised and unsupervised learning.",
    provider
)

check(
    result["ai_planning_status"]
        == "budget_blocked"
    and result["complexity"] == "moderate",
    "11. Planning budget fallback works"
)


# TEST 12: AI cannot remove high-risk protection

provider = MockPlannerProvider()

result = adaptive.estimate(
    "What medicine should I take for chest pain?",
    provider
)

check(
    result["high_risk"]
    and result["needs_verification"]
    and result["complexity"] == "complex"
    and not result["needs_calculator"],
    "12. AI cannot remove risk protections"
)


# TEST 13: Unsupported algebra

result = estimator.estimate(
    "Solve the equation x squared equals nine."
)

check(
    not result["needs_calculator"],
    "13. Unsupported algebra avoids calculator"
)


# TEST 14: Truncated planner response

provider = MockPlannerProvider(
    mode="truncated"
)

result = adaptive.estimate(
    "Compare supervised and unsupervised learning.",
    provider
)

check(
    result["ai_planning_status"]
        == "rule_fallback"
    and result["complexity"] == "moderate",
    "14. Truncated planner response is rejected"
)


print(
    "\nALL ROUTING OPTIMIZATION TESTS PASSED: 14/14"
)
