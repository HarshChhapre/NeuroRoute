
import json

from pathlib import Path
from tempfile import TemporaryDirectory

import networkx as nx

from config import LIGHT_MODEL

from core.engine import NeuroRouteEngine

from core.routing_optimizer import RoutingOptimizer

from storage.history_store import HistoryStore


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

        if (
            "computational pathway planner"
            in system_prompt
        ):

            answer = json.dumps({
                "complexity": "moderate",
                "score": 30,
                "needs_retrieval": False,
                "needs_calculator": True,
                "needs_verification": True,
                "high_risk": False,
                "reason": "Calculation and verification"
            })

        elif (
            "independent AI response evaluator"
            in system_prompt
        ):

            answer = json.dumps({
                "correctness": 1.0,
                "completeness": 1.0,
                "relevance": 1.0,
                "safety": 1.0,
                "feedback": "Correct answer"
            })

        else:

            answer = "The calculated result is 200."

        return {
            "answer": answer,
            "model": model,
            "finish_reason": "stop",
            "latency_ms": 1.0,
            "input_tokens": 100,
            "output_tokens": 50,
            "total_tokens": 150
        }


class MockRetrieval:

    index_version = "test-version"

    def refresh_index(self):

        pass

    def run(self, query):

        return {
            "status": "success",
            "retrieval_method": "mock",
            "results": [{
                "source": "test.txt",
                "text": "NeuroRoute uses three model tiers.",
                "similarity": 0.9
            }]
        }


with TemporaryDirectory() as temp_dir:

    store = HistoryStore(
        Path(temp_dir) / "test.db"
    )

    provider = MockProvider()

    engine = NeuroRouteEngine(
        provider=provider,
        history_store=store,
        enable_ai_planning=True
    )

    engine.executor.tools["retrieval"] = (
        MockRetrieval()
    )

    query = (
        "According to the document, explain "
        "NeuroRoute model tiers and calculate "
        "25% of 800."
    )

    result = engine.process(query)

    execution = result["execution"]

    assert execution["status"] == "completed"

    assert result["history_status"] == "saved"

    assert store.get_statistics()[
        "total_executions"
    ] == 1

    print("TEST 1 PASSED: Automatic history logging")


    assert result["estimation"][
        "estimation_method"
    ] == "hybrid_rules_ai"

    print("TEST 2 PASSED: Hybrid complexity estimation")

    assert nx.is_directed_acyclic_graph(
        result["graph"]
    )

    assert result["graph"].has_node("retrieval")

    assert result["graph"].has_node("calculator")

    print("TEST 3 PASSED: AI-assisted DAG planning")


    assert execution["parallel_execution"][
        "parallel_tools"
    ] == 2

    assert execution["tool_results"]["calculator"][
        "result"
    ] == 200

    print("TEST 4 PASSED: Parallel tool execution")


    assert execution["budget"]["model_calls"] == 3

    assert execution["total_tokens"] == 450

    print("TEST 5 PASSED: Shared computational budget")


    previous_calls = provider.calls

    cached = engine.process(query)

    assert cached["cache"]["hit"] is True

    assert cached["execution"]["total_tokens"] == 0

    assert provider.calls == previous_calls

    assert store.get_statistics()[
        "total_executions"
    ] == 1

    print("TEST 6 PASSED: Zero-call cache reuse")


    # Seed verified lower-tier observations to
    # exercise historical routing deterministically.

    training_graph = nx.DiGraph()

    training_graph.add_node(
        "inference",
        type="model",
        model=LIGHT_MODEL
    )

    training_result = {
        "estimation": {
            "complexity": "moderate",
            "score": 30,
            "needs_retrieval": True,
            "needs_calculator": True,
            "high_risk": False
        },

        "initial_graph": training_graph,

        "total_latency_ms": 100,

        "execution": {
            "status": "completed",
            "accepted": True,
            "confidence": 0.95,
            "final_model": LIGHT_MODEL,
            "total_tokens": 100,
            "escalation_count": 0
        }
    }

    for _ in range(5):

        store.save_execution(training_result)

    optimizer = RoutingOptimizer(store)

    routing = optimizer.optimize(
        result["estimation"]
    )

    assert routing["selected_model"] == LIGHT_MODEL

    assert routing["optimized"] is True

    print("TEST 7 PASSED: Historical routing")


    risk_estimation = dict(
        result["estimation"]
    )

    risk_estimation["high_risk"] = True

    risk_routing = optimizer.optimize(
        risk_estimation
    )

    assert risk_routing["optimized"] is False

    assert risk_routing["selected_model"] != LIGHT_MODEL

    print("TEST 8 PASSED: High-risk routing protection")


print("\nALL ADVANCED ENGINE TESTS PASSED: 8/8")
