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

    def generate(
        self,
        prompt,
        model,
        system_prompt="You are a helpful AI assistant.",
        max_tokens=512
    ):

        # Approximate prompt token reservation.
        # This is not an exact model tokenizer.

        prompt_bytes = (
                len(prompt.encode("utf-8"))
                + len(system_prompt.encode("utf-8"))
        )

        prompt_estimate = (
                                  prompt_bytes + PROMPT_BYTES_PER_TOKEN - 1
                          ) // PROMPT_BYTES_PER_TOKEN

        prompt_estimate += PROMPT_TOKEN_SAFETY_MARGIN

        available = (
            self.budget_manager.remaining_tokens
            - prompt_estimate
        )

        requested_tokens = min(
            max_tokens,
            max(0, available)
        )

        allocation = self.budget_manager.allocate(
            requested_tokens
        )

        if not allocation["allowed"]:

            raise BudgetExceededError(
                allocation["reason"]
            )

        role = "inference"

        if "independent AI response evaluator" in system_prompt:
            role = "confidence_evaluation"

        try:

            result = self.provider.generate(
                prompt=prompt,
                model=model,
                system_prompt=system_prompt,
                max_tokens=allocation["allocated_tokens"]
            )

        except Exception:

            # A failed API request may still consume tokens.
            # Stop further calls when usage is unknown.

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
            "estimated_prompt_tokens": prompt_estimate,
            "remaining_budget": (
                self.budget_manager.remaining_tokens
            )
        }
