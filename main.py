
from config import LIGHT_MODEL
from providers.groq_provider import GroqProvider


def main():
    print("=" * 50)
    print("NeuroRoute - Adaptive AI Inference Engine")
    print("=" * 50)

    provider = GroqProvider()

    query = input("\nEnter your question: ").strip()

    if not query:
        print("Please enter a valid question.")
        return

    print("\nProcessing your request...")

    try:
        result = provider.generate(
            prompt=query,
            model=LIGHT_MODEL
        )

        print("\nAI Response:")
        print(result["answer"])

        print("\n" + "=" * 50)
        print("PERFORMANCE METRICS")
        print("=" * 50)

        print("Model:", result["model"])
        print("Latency:", result["latency_ms"], "ms")
        print("Input tokens:", result["input_tokens"])
        print("Output tokens:", result["output_tokens"])
        print("Total tokens:", result["total_tokens"])

    except Exception as error:
        print("Inference failed:", error)


if __name__ == "__main__":
    main()
