# Code	Purpose
# class GroqProvider	Groups related AI functionality
# __init__	Initializes the API connection
# self.client	Stores the Groq client
# generate()	Sends a request to an AI model
# system_prompt	Defines AI behavior
# time.perf_counter()	Measures execution time
# response.usage	Retrieves actual token consumption
# return {...}	Returns structured results
# Unlike a normal chatbot, NeuroRoute collects performance metrics every time it calls a model.
# Those metrics will help us demonstrate our project's computational efficiency to the judges.

import time

from groq import Groq

from config import (
    GROQ_API_KEY,
    MAX_TOKENS,
    TEMPERATURE
)


class GroqProvider:

    def __init__(self):
        if not GROQ_API_KEY:
            raise ValueError("Groq API key is missing")

        self.client = Groq(
            api_key=GROQ_API_KEY,
            timeout=30.0,
            max_retries=1
        )

    def generate(
        self,
        prompt,
        model,
        system_prompt="You are a helpful AI assistant.",
        max_tokens=MAX_TOKENS
    ):
        start_time = time.perf_counter()

        response = self.client.chat.completions.create(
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

        end_time = time.perf_counter()

        latency_ms = (end_time - start_time) * 1000

        usage = response.usage

        return {
            "finish_reason": response.choices[0].finish_reason,
            "answer": response.choices[0].message.content or "",
            "model": model,
            "latency_ms": round(latency_ms, 2),
            "input_tokens": usage.prompt_tokens if usage else None,
            "output_tokens": usage.completion_tokens if usage else None,
            "total_tokens": usage.total_tokens if usage else None

        }
