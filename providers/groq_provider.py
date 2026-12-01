
import time
import re

from groq import Groq, RateLimitError

from config import (
    GROQ_API_KEY,
    MAX_TOKENS,
    TEMPERATURE
)


class GroqProvider:

    def __init__(self):

        if not GROQ_API_KEY:

            raise ValueError(
                "Groq API key is missing"
            )

        self.client = Groq(
            api_key=GROQ_API_KEY,
            timeout=20.0,
            max_retries=0
        )

    def generate(
        self,
        prompt,
        model,
        system_prompt="You are a helpful AI assistant.",
        max_tokens=MAX_TOKENS
    ):

        start_time = time.perf_counter()

        retry_count = 0

        while True:

            try:

                response = (
                    self.client.chat.completions.create(
                        model=model,
                        messages=[
                            {
                                "role": "system",
                                "content": system_prompt
                            },
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        temperature=TEMPERATURE,
                        max_completion_tokens=max_tokens
                    )
                )

                break

            except RateLimitError as error:

                if retry_count >= 1:

                    raise

                retry_after = 3.0

                match = re.search(
                    r"try again in\s+([\d.]+)\s*s",
                    str(error),
                    re.IGNORECASE
                )

                if match:

                    retry_after = float(
                        match.group(1)
                    ) + 0.5

                if retry_after > 5.0:

                    raise

                retry_count += 1

                time.sleep(retry_after)

        end_time = time.perf_counter()

        usage = response.usage

        return {
            "answer": (
                response.choices[0].message.content
                or ""
            ),

            "model": model,

            "finish_reason": (
                response.choices[0].finish_reason
            ),

            "latency_ms": round(
                (end_time - start_time) * 1000,
                2
            ),

            "input_tokens": (
                usage.prompt_tokens
                if usage else None
            ),

            "output_tokens": (
                usage.completion_tokens
                if usage else None
            ),

            "total_tokens": (
                usage.total_tokens
                if usage else None
            ),

            "retry_count": retry_count
        }
