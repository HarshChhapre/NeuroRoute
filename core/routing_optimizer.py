
from config import (
    LIGHT_MODEL,
    MEDIUM_MODEL,
    HEAVY_MODEL,
    MODEL_TOKEN_BUDGETS,
    MIN_HISTORY_SAMPLES,
    MIN_HISTORICAL_ACCEPTANCE
)


class RoutingOptimizer:

    def __init__(self, history_store):

        self.history_store = history_store

        self.models = [
            LIGHT_MODEL,
            MEDIUM_MODEL,
            HEAVY_MODEL
        ]

    def optimize(self, estimation):

        estimation = dict(estimation)

        default_model = {
            "easy": LIGHT_MODEL,
            "moderate": MEDIUM_MODEL,
            "complex": HEAVY_MODEL
        }[estimation["complexity"]]

        decision = {
            "default_model": default_model,
            "selected_model": default_model,
            "optimized": False,
            "reason": "Default complexity routing",
            "samples": 0
        }

        if estimation.get("high_risk"):

            decision["selected_model"] = HEAVY_MODEL
            decision["reason"] = "High-risk protection"

            return decision

        if self.history_store is None:

            return decision

        rows = self.history_store.get_recent_history(
            limit=500
        )

        candidates = []

        for model in self.models:

            if self.models.index(model) > (
                self.models.index(default_model)
            ):

                continue

            matching = [
                row for row in rows

                if row["initial_model"] == model

                and row["complexity"] ==
                estimation["complexity"]

                and bool(row["needs_retrieval"]) ==
                estimation.get("needs_retrieval", False)

                and bool(row["needs_calculator"]) ==
                estimation.get("needs_calculator", False)

                and not row["high_risk"]

                and abs(
                    row["complexity_score"]
                    - estimation["score"]
                ) <= 10

                and row["accepted"] is not None
            ]

            if len(matching) < MIN_HISTORY_SAMPLES:

                continue

            successful = [
                row for row in matching

                if row["status"] == "completed"

                and row["accepted"] == 1

                and row["final_model"] == model

                and row["escalation_count"] == 0

                and not row["budget_exceeded"]

                and not row["usage_unknown"]
            ]

            acceptance_rate = (
                len(successful) / len(matching)
            )

            if acceptance_rate < (
                MIN_HISTORICAL_ACCEPTANCE
            ):

                continue

            average_tokens = sum(
                row["total_tokens"]
                for row in successful
            ) / len(successful)

            average_latency = sum(
                row["latency_ms"]
                for row in successful
            ) / len(successful)

            candidates.append({
                "model": model,
                "samples": len(matching),
                "acceptance_rate": acceptance_rate,
                "average_tokens": average_tokens,
                "average_latency_ms": average_latency
            })

        if not candidates:

            decision["reason"] = (
                "Insufficient verified historical evidence"
            )

            return decision

        best = min(
            candidates,
            key=lambda item: (
                item["average_tokens"],
                item["average_latency_ms"]
            )
        )

        decision.update({
            "selected_model": best["model"],
            "optimized": (
                best["model"] != default_model
            ),
            "reason": "Historical performance analysis",
            "samples": best["samples"],
            "acceptance_rate": best["acceptance_rate"],
            "average_tokens": best["average_tokens"],
            "average_latency_ms": (
                best["average_latency_ms"]
            )
        })

        return decision

    def apply(self, graph, decision):

        model = decision["selected_model"]

        graph.nodes["inference"]["model"] = model

        graph.nodes["inference"]["max_tokens"] = (
            MODEL_TOKEN_BUDGETS[model]
        )

        graph.graph["routing_decision"] = decision

        return graph
