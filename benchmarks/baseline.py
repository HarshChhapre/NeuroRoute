import time

from config import HEAVY_MODEL
from core.budget_manager import BudgetManager
from providers.groq_provider import GroqProvider
from providers.budgeted_provider import BudgetedProvider


class FixedModelBaseline:

    def __init__(self, provider=None):
        self.provider = (
            provider if provider is not None
            else GroqProvider()
        )
        self.model = HEAVY_MODEL

    def process(self, query):
        start = time.perf_counter()

        budget = BudgetManager()

        provider = BudgetedProvider(
            provider=self.provider,
            budget_manager=budget,
        )

        try:
            response = provider.generate(
                prompt=query,
                model=self.model,
                system_prompt=(
                    "You are a helpful AI assistant. "
                    "Answer the user's question accurately "
                    "and completely."
                ),
                max_tokens=2048,
            )

            answer = response.get("answer", "")
            finish_reason = response.get("finish_reason")
            summary = budget.get_summary()

            if summary.get("budget_exceeded"):
                status = "budget_exhausted"

            elif not answer.strip():
                status = "failed"

            elif finish_reason == "length":
                status = "unverified"

            else:
                status = "completed"

            return {
                "system": "fixed_baseline",
                "status": status,
                "answer": answer,
                "model": self.model,
                "latency_ms": round(
                    (time.perf_counter() - start) * 1000,
                    2,
                ),
                "total_tokens": (
                    None if summary.get("usage_unknown")
                    else summary.get("used_tokens")
                ),
                "model_calls": summary.get("model_calls", 0),
                "finish_reason": finish_reason,
                "error": None,
                "budget": summary,
            }

        except Exception as error:
            summary = budget.get_summary()

            return {
                "system": "fixed_baseline",
                "status": "failed",
                "answer": "",
                "model": self.model,
                "latency_ms": round(
                    (time.perf_counter() - start) * 1000,
                    2,
                ),
                "total_tokens": (
                    None if summary.get("usage_unknown")
                    else summary.get("used_tokens")
                ),
                "model_calls": summary.get("model_calls", 0),
                "finish_reason": None,
                "error": str(error),
                "budget": summary,
            }