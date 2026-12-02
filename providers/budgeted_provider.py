from config import (
    PROMPT_TOKEN_SAFETY_MARGIN,
    PROMPT_BYTES_PER_TOKEN
)


class BudgetExceededError(Exception):

    def __init__(self, reason):
        self.reason = reason
        super().__init__(reason)


class BudgetedProvider:

    def __init__(self, provider, budget_manager):
        self.provider = provider
        self.budget_manager = budget_manager

    @staticmethod
    def estimate_prompt_tokens(
        prompt,
        system_prompt=""
    ):
        prompt_bytes = (
            len(prompt.encode("utf-8"))
            + len(system_prompt.encode("utf-8"))
        )

        return (
            (
                prompt_bytes
                + PROMPT_BYTES_PER_TOKEN - 1
            ) // PROMPT_BYTES_PER_TOKEN
            + PROMPT_TOKEN_SAFETY_MARGIN
        )

    def preview_allocation(
        self,
        prompt,
        system_prompt="",
        max_tokens=512,
        reserved_tokens=0,
        reserved_completion_tokens=0,
        reserved_calls=0,
        minimum_tokens=128
    ):
        prompt_estimate = self.estimate_prompt_tokens(
            prompt,
            system_prompt
        )

        allocation = self.budget_manager.allocate(
            requested_tokens=max_tokens,
            prompt_tokens=prompt_estimate,
            reserved_tokens=reserved_tokens,
            reserved_completion_tokens=(
                reserved_completion_tokens
            ),
            reserved_calls=reserved_calls,
            minimum_tokens=minimum_tokens
        )

        allocation["estimated_prompt_tokens"] = (
            prompt_estimate
        )

        return allocation

    def generate(
        self,
        prompt,
        model,
        system_prompt="You are a helpful AI assistant.",
        max_tokens=512,
        reserved_tokens=0,
        reserved_completion_tokens=0,
        reserved_calls=0,
        role=None
    ):
        allocation = self.preview_allocation(
            prompt=prompt,
            system_prompt=system_prompt,
            max_tokens=max_tokens,
            reserved_tokens=reserved_tokens,
            reserved_completion_tokens=(
                reserved_completion_tokens
            ),
            reserved_calls=reserved_calls
        )

        if not allocation["allowed"]:
            raise BudgetExceededError(
                allocation["reason"]
            )

        if role is None:

            role = "inference"

            if (
                "independent AI response evaluator"
                in system_prompt
            ):
                role = "confidence_evaluation"

            elif (
                "computational pathway planner"
                in system_prompt
            ):
                role = "ai_planning"

        try:

            result = self.provider.generate(
                prompt=prompt,
                model=model,
                system_prompt=system_prompt,
                max_tokens=allocation["allocated_tokens"]
            )

        except Exception:

            self.budget_manager.record_usage({
                "model": model,
                "total_tokens": None,
                "output_tokens": None
            }, role=role)

            raise

        self.budget_manager.record_usage(
            result,
            role=role
        )

        return {
            **result,
            "requested_tokens": max_tokens,
            "allocated_tokens": (
                allocation["allocated_tokens"]
            ),
            "estimated_prompt_tokens": (
                allocation["estimated_prompt_tokens"]
            ),
            "reserved_tokens": reserved_tokens,
            "reserved_completion_tokens": (
                reserved_completion_tokens
            ),
            "reserved_calls": reserved_calls,
            "remaining_budget": (
                self.budget_manager.remaining_tokens
            )
        }