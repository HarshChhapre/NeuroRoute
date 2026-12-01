
from pathlib import Path
from tempfile import TemporaryDirectory

import networkx as nx

from config import LIGHT_MODEL
from storage.history_store import HistoryStore


with TemporaryDirectory() as temp_dir:

    db_path = Path(temp_dir) / "test_history.db"

    store = HistoryStore(db_path)

    assert db_path.exists()

    print("TEST 1 PASSED: Database initialization")


    graph = nx.DiGraph()

    graph.add_node(
        "inference",
        type="model",
        model=LIGHT_MODEL
    )

    result = {
        "query": "Test query",

        "estimation": {
            "complexity": "easy",
            "score": 0,
            "needs_retrieval": False,
            "needs_calculator": False,
            "high_risk": False
        },

        "initial_graph": graph,

        "total_latency_ms": 500.0,

        "execution": {
            "status": "completed",
            "answer": "Test answer",
            "final_model": LIGHT_MODEL,
            "confidence": 0.95,
            "accepted": True,
            "total_tokens": 150,
            "escalation_count": 0,
            "refinement_count": 0,
            "planned_nodes": 3,
            "final_graph_nodes": 3,
            "executed_nodes": 3,
            "termination_reason": (
                "confidence_satisfied"
            ),
            "budget": {
                "budget_utilization": 2.5,
                "budget_exceeded": False,
                "usage_unknown": False,
                "model_calls": 1
            }
        }
    }


    record_id = store.save_execution(result)

    assert record_id == 1

    print("TEST 2 PASSED: Execution storage")


    history = store.get_recent_history()

    assert len(history) == 1

    assert history[0]["complexity"] == "easy"

    assert history[0]["total_tokens"] == 150

    assert history[0]["initial_model"] == LIGHT_MODEL

    print("TEST 3 PASSED: History retrieval")


    statistics = store.get_statistics()

    assert statistics["total_executions"] == 1

    assert statistics["completed_executions"] == 1

    assert statistics["total_tokens"] == 150

    assert statistics["average_latency_ms"] == 500.0

    print("TEST 4 PASSED: Execution analytics")


    model_stats = store.get_model_statistics()

    assert len(model_stats) == 1

    assert model_stats[0]["initial_model"] == LIGHT_MODEL

    assert model_stats[0]["completion_rate"] == 1.0

    print("TEST 5 PASSED: Model performance analytics")


    reopened_store = HistoryStore(db_path)

    assert len(
        reopened_store.get_recent_history()
    ) == 1

    print("TEST 6 PASSED: Persistent storage")


    assert "query" not in history[0]

    assert "answer" not in history[0]

    print("TEST 7 PASSED: Metadata-only storage")


    print("\n--- EXECUTION STATISTICS ---")

    for key, value in statistics.items():

        print(f"{key}: {value}")


    print("\n--- MODEL STATISTICS ---")

    for model in model_stats:

        print(model)


print("\nALL HISTORY STORE TESTS PASSED: 7/7")
