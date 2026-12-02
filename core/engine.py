
import time
import copy

from config import (
    ENABLE_EXECUTION_HISTORY,
    ENABLE_HISTORICAL_ROUTING,
    ENABLE_RESPONSE_CACHE
)

from core.adaptive_planner import AdaptivePlanner

from core.routing_optimizer import RoutingOptimizer

from core.parallel_executor import ParallelGraphExecutor

from core.response_cache import ResponseCache

from core.budget_manager import BudgetManager

from providers.budgeted_provider import BudgetedProvider

from storage.history_store import HistoryStore

from tools.hybrid_retrieval import HybridRetrievalTool


class NeuroRouteEngine:

    def __init__(
        self,
        provider=None,
        history_store=None,
        enable_history=None,
        enable_ai_planning=None
    ):

        self.adaptive_planner = AdaptivePlanner()

        self.estimator = (
            self.adaptive_planner.estimator
        )

        self.planner = (
            self.adaptive_planner.planner
        )

        self.executor = ParallelGraphExecutor(
            provider=provider
        )

        self.executor.tools["retrieval"] = (
            HybridRetrievalTool()
        )

        self.cache = ResponseCache()

        self.enable_ai_planning = (
            enable_ai_planning
            if enable_ai_planning is not None
            else provider is None
        )

        self.enable_history = (
            enable_history
            if enable_history is not None
            else ENABLE_EXECUTION_HISTORY
            and provider is None
        )

        self.history_store = history_store

        self.history_error = None

        if (
            self.enable_history
            and self.history_store is None
        ):

            try:

                self.history_store = HistoryStore()

            except Exception as error:

                self.history_error = str(error)

        self.routing_optimizer = RoutingOptimizer(
            self.history_store
        )

    def process(
            self,
            query,
            budget_manager=None,
            use_cache=True
    ):

        if not query.strip():

            raise ValueError("Query cannot be empty")

        start_time = time.perf_counter()

        if budget_manager is None:
            budget_manager = BudgetManager()

        retrieval = self.executor.tools["retrieval"]

        retrieval.refresh_index()

        context_version = retrieval.index_version

        # ------------------------------------------
        # Cache Lookup
        # ------------------------------------------

        if ENABLE_RESPONSE_CACHE and use_cache:

            cached = self.cache.get(
                query,
                context_version
            )

            if cached is not None:

                result = copy.deepcopy(cached)

                execution = result["execution"]

                saved_tokens = execution["total_tokens"]

                original_latency = result[
                    "total_latency_ms"
                ]

                execution["total_tokens"] = 0

                execution["model_calls"] = []

                execution["budget"] = (
                    budget_manager.get_summary()
                )

                execution["execution_trace"] = [{
                    "node": "cache",
                    "type": "cache",
                    "status": "completed",
                    "latency_ms": round(
                        (
                            time.perf_counter()
                            - start_time
                        ) * 1000,
                        3
                    )
                }]

                execution["executed_nodes"] = 0

                execution["escalation_count"] = 0

                execution["escalation_history"] = []

                execution["refinement_count"] = 0

                execution["refinement_history"] = []

                execution["termination_reason"] = (
                    "cache_hit"
                )

                execution["parallel_execution"] = {
                    "enabled": False,
                    "parallel_batches": 0,
                    "parallel_tools": 0,
                    "parallel_latency_ms": 0
                }

                result["cache"] = {
                    "hit": True,
                    "saved_tokens": saved_tokens,
                    "original_latency_ms": (
                        original_latency
                    )
                }

                result["total_latency_ms"] = round(
                    (
                        time.perf_counter()
                        - start_time
                    ) * 1000,
                    2
                )

                execution["total_latency_ms"] = (
                    result["total_latency_ms"]
                )

                result["history_id"] = None

                result["history_status"] = (
                    "cache_hit_not_used_for_training"
                )

                return result

        # ------------------------------------------
        # Hybrid Complexity Estimation
        # ------------------------------------------

        planning_provider = BudgetedProvider(
            provider=self.executor.base_provider,
            budget_manager=budget_manager
        )

        if self.enable_ai_planning:

            estimation = (
                self.adaptive_planner.estimate(
                    query,
                    planning_provider
                )
            )

        else:

            estimation = self.estimator.estimate(
                query
            )

            estimation["estimation_method"] = "rules"

            estimation["ai_planning_call"] = None

            estimation["ai_planning_status"] = (
                "disabled"
            )

        # ------------------------------------------
        # Dynamic Graph Planning
        # ------------------------------------------

        graph = (
            self.adaptive_planner.generate_graph(
                estimation
            )
        )

        # ------------------------------------------
        # Historical Routing
        # ------------------------------------------

        routing = {
            "default_model": graph.nodes[
                "inference"
            ]["model"],
            "selected_model": graph.nodes[
                "inference"
            ]["model"],
            "optimized": False,
            "reason": "Default graph routing",
            "samples": 0
        }

        if (
            ENABLE_HISTORICAL_ROUTING
            and self.history_store is not None
        ):

            try:

                routing = (
                    self.routing_optimizer.optimize(
                        estimation
                    )
                )

                graph = self.routing_optimizer.apply(
                    graph,
                    routing
                )

            except Exception as error:

                routing["reason"] = (
                    "Historical routing fallback: "
                    + str(error)
                )

        initial_graph = graph.copy()

        initial_graph_description = (
            self.planner.describe_graph(
                initial_graph
            )
        )

        # ------------------------------------------
        # Budget-aware Parallel Execution
        # ------------------------------------------

        execution = self.executor.execute(
            graph,
            query,
            budget_manager=budget_manager
        )

        planning_call = estimation.get(
            "ai_planning_call"
        )

        if planning_call is not None:

            execution["model_calls"].insert(
                0,
                {
                    **planning_call,
                    "role": "ai_planning"
                }
            )

        result = {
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

            "routing": routing,

            "cache": {
                "hit": False,
                "saved_tokens": 0
            },

            "total_latency_ms": round(
                (
                    time.perf_counter()
                    - start_time
                ) * 1000,
                2
            )
        }

        # ------------------------------------------
        # Persistent Execution History
        # ------------------------------------------

        result["history_id"] = None

        result["history_status"] = "disabled"

        if self.history_store is not None and use_cache:

            try:

                result["history_id"] = (
                    self.history_store.save_execution(
                        result
                    )
                )

                result["history_status"] = "saved"

            except Exception as error:

                result["history_status"] = "failed"

                result["history_error"] = str(error)

        elif self.history_error:

            result["history_status"] = "unavailable"

            result["history_error"] = (
                self.history_error
            )

        # ------------------------------------------
        # Cache Successful Verified Responses
        # ------------------------------------------

        if ENABLE_RESPONSE_CACHE and use_cache:

            self.cache.put(
                query,
                result,
                context_version
            )

        result["cache_statistics"] = (
            self.cache.get_statistics()
        )

        return result
