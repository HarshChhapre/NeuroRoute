
import time

from core.complexity_estimator import ComplexityEstimator
from core.graph_planner import GraphPlanner
from core.graph_executor import GraphExecutor


class NeuroRouteEngine:

    def __init__(self, provider=None):

        self.estimator = ComplexityEstimator()

        self.planner = GraphPlanner()

        self.executor = GraphExecutor(
            provider=provider
        )

    def process(self, query):

        if not query.strip():

            raise ValueError(
                "Query cannot be empty"
            )

        start_time = time.perf_counter()

        estimation = self.estimator.estimate(query)

        graph = self.planner.generate_graph(
            estimation
        )

        initial_graph = graph.copy()

        initial_graph_description = (
            self.planner.describe_graph(
                initial_graph
            )
        )

        execution = self.executor.execute(
            graph,
            query
        )

        total_latency = (
            time.perf_counter() - start_time
        ) * 1000

        return {
            "query": query,
            "estimation": estimation,
            "initial_graph": initial_graph,
            "initial_graph_description": (
                initial_graph_description
            ),
            "graph": graph,
            "graph_description": (
                self.planner.describe_graph(graph)
            ),
            "execution": execution,
            "total_latency_ms": round(
                total_latency, 2
            )
        }
