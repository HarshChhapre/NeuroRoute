
import time

from concurrent.futures import ThreadPoolExecutor

from config import (
    ENABLE_PARALLEL_EXECUTION,
    MAX_PARALLEL_WORKERS
)

from core.graph_executor import GraphExecutor


class ParallelGraphExecutor(GraphExecutor):

    def execute(self, graph, query, budget_manager=None):

        self.active_graph = graph

        self.prefetched_results = {}

        self.parallel_metrics = {
            "enabled": ENABLE_PARALLEL_EXECUTION,
            "parallel_batches": 0,
            "parallel_tools": 0,
            "parallel_latency_ms": 0
        }

        result = super().execute(
            graph,
            query,
            budget_manager=budget_manager
        )

        result["parallel_execution"] = (
            self.parallel_metrics
        )

        return result

    def run_tool(self, tool_name, query):

        start_time = time.perf_counter()

        try:

            result = self.tools[tool_name].run(query)

        except Exception as error:

            result = {
                "status": "failed",
                "error": str(error)
            }

        return {
            "result": result,
            "latency_ms": round(
                (time.perf_counter() - start_time)
                * 1000,
                3
            )
        }

    def execute_input(self, node, state):

        query = super().execute_input(node, state)

        if not ENABLE_PARALLEL_EXECUTION:

            return query

        independent_tools = []

        for node_id in (
            self.active_graph.successors("input")
        ):

            attributes = self.active_graph.nodes[
                node_id
            ]

            predecessors = list(
                self.active_graph.predecessors(node_id)
            )

            if (
                attributes.get("type") == "tool"
                and predecessors == ["input"]
                and attributes.get("tool") in self.tools
            ):

                independent_tools.append(
                    attributes["tool"]
                )

        independent_tools = list(
            dict.fromkeys(independent_tools)
        )

        if len(independent_tools) < 2:

            return query

        start_time = time.perf_counter()

        with ThreadPoolExecutor(
            max_workers=MAX_PARALLEL_WORKERS
        ) as pool:

            futures = {
                name: pool.submit(
                    self.run_tool,
                    name,
                    query
                )

                for name in independent_tools
            }

            for name, future in futures.items():

                self.prefetched_results[name] = (
                    future.result()
                )

        self.parallel_metrics.update({
            "parallel_batches": 1,
            "parallel_tools": len(independent_tools),
            "parallel_latency_ms": round(
                (time.perf_counter() - start_time)
                * 1000,
                3
            )
        })

        return query

    def execute_tool(self, node, state):

        tool_name = node["tool"]

        if tool_name not in self.prefetched_results:

            return super().execute_tool(node, state)

        prefetched = self.prefetched_results.pop(
            tool_name
        )

        result = dict(prefetched["result"])

        result["parallel_execution"] = True

        result["tool_latency_ms"] = (
            prefetched["latency_ms"]
        )

        state["tool_results"][tool_name] = result

        if result["status"] == "failed":

            raise ValueError(
                result.get("error", "Tool failed")
            )

        return result
