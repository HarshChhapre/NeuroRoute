import time

from config import (
    MAX_TOTAL_TOKENS,
    DEFAULT_COMPLETION_BUDGET,
    MIN_COMPLETION_TOKENS,
    MAX_MODEL_CALLS,
    MAX_EXECUTION_TIME_SECONDS
)


class BudgetManager:

    def __init__(
        self,
        max_total_tokens=MAX_TOTAL_TOKENS,
        completion_budget=DEFAULT_COMPLETION_BUDGET,
        max_model_calls=MAX_MODEL_CALLS,
        max_execution_time=MAX_EXECUTION_TIME_SECONDS
    ):
        self.max_total_tokens = max_total_tokens
        self.completion_budget = completion_budget
        self.max_model_calls = max_model_calls
        self.max_execution_time = max_execution_time

        self.used_tokens = 0
        self.used_completion_tokens = 0
        self.model_calls = 0
        self.usage_unknown = False

        self.start_time = time.perf_counter()
        self.history = []

    @property
    def remaining_tokens(self):
        return max(
            0,
            self.max_total_tokens - self.used_tokens
        )

    @property
    def remaining_completion_tokens(self):
        return max(
            0,
            self.completion_budget
            - self.used_completion_tokens
        )

    @property
    def remaining_model_calls(self):
        return max(
            0,
            self.max_model_calls - self.model_calls
        )

    @property
    def elapsed_seconds(self):
        return time.perf_counter() - self.start_time

    def allocate(
        self,
        requested_tokens,
        prompt_tokens=0,
        reserved_tokens=0,
        reserved_completion_tokens=0,
        reserved_calls=0,
        minimum_tokens=MIN_COMPLETION_TOKENS
    ):
        allocation = {
            "allowed": False,
            "requested_tokens": requested_tokens,
            "allocated_tokens": 0,
            "reserved_tokens": reserved_tokens,
            "reserved_completion_tokens": (
                reserved_completion_tokens
            ),
            "reserved_calls": reserved_calls,
            "reason": None
        }

        if self.usage_unknown:
            allocation["reason"] = "token_usage_unknown"
            return allocation

        if self.remaining_model_calls <= reserved_calls:
            allocation["reason"] = (
                "model_call_limit_reached"
            )
            return allocation

        if self.elapsed_seconds >= self.max_execution_time:
            allocation["reason"] = (
                "execution_time_limit_reached"
            )
            return allocation

        available = min(
            requested_tokens,
            self.remaining_tokens
            - prompt_tokens
            - reserved_tokens,
            self.remaining_completion_tokens
            - reserved_completion_tokens
        )

        if available < minimum_tokens:
            allocation["reason"] = (
                "insufficient_token_budget"
            )
            return allocation

        allocation.update({
            "allowed": True,
            "allocated_tokens": available,
            "reason": "budget_available"
        })

        return allocation

    def record_usage(
        self,
        model_result,
        role="inference"
    ):
        total_tokens = model_result.get("total_tokens")
        output_tokens = model_result.get("output_tokens")

        self.model_calls += 1

        if total_tokens is None or output_tokens is None:
            self.usage_unknown = True

        if total_tokens is not None:
            self.used_tokens += total_tokens

        if output_tokens is not None:
            self.used_completion_tokens += output_tokens

        self.history.append({
            "model": model_result.get("model"),
            "role": role,
            "total_tokens": total_tokens,
            "output_tokens": output_tokens,
            "remaining_tokens": self.remaining_tokens
        })

    def get_summary(self):

        utilization = (
            self.used_tokens / self.max_total_tokens
        ) * 100 if self.max_total_tokens > 0 else 0

        return {
            "max_total_tokens": self.max_total_tokens,
            "used_tokens": self.used_tokens,
            "remaining_tokens": self.remaining_tokens,
            "completion_budget": self.completion_budget,
            "used_completion_tokens": (
                self.used_completion_tokens
            ),
            "remaining_completion_tokens": (
                self.remaining_completion_tokens
            ),
            "budget_utilization": round(utilization, 2),
            "model_calls": self.model_calls,
            "max_model_calls": self.max_model_calls,
            "remaining_model_calls": (
                self.remaining_model_calls
            ),
            "usage_unknown": self.usage_unknown,
            "budget_exceeded": (
                self.used_tokens > self.max_total_tokens
                or self.used_completion_tokens
                > self.completion_budget
            ),
            "elapsed_seconds": round(
                self.elapsed_seconds, 3
            ),
            "history": self.history
        }