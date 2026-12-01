
from providers.groq_provider import GroqProvider
from core.confidence_evaluator import ConfidenceEvaluator


provider = GroqProvider()

evaluator = ConfidenceEvaluator(provider)


test_cases = [

    {
        "name": "Correct Answer",
        "query": "What is the capital of India?",
        "answer": "The capital of India is New Delhi."
    },

    {
        "name": "Incorrect Answer",
        "query": "What is the capital of India?",
        "answer": "The capital of India is Mumbai."
    },

    {
        "name": "Incomplete Answer",
        "query": (
            "Explain supervised and unsupervised "
            "learning with examples."
        ),
        "answer": "Supervised learning uses labeled data."
    },

    {
        "name": "Incorrect Mathematical Answer",
        "query": "Calculate 245 * 378",
        "answer": "The answer is 90000.",
        "tool_results": {
            "calculator": {
                "status": "success",
                "expression": "245 * 378",
                "result": 92610
            }
        }
    },

    {
        "name": "Empty Answer",
        "query": "What is artificial intelligence?",
        "answer": ""
    }

]


for test in test_cases:

    print("\n" + "=" * 60)

    print("Test:", test["name"])
    print("Question:", test["query"])
    print("Answer:", test["answer"])

    result = evaluator.evaluate(
        query=test["query"],
        answer=test["answer"],
        tool_results=test.get("tool_results")
    )

    print("\nStatus:", result["status"])
    print("Scores:", result["scores"])
    print("Confidence:", result["confidence"])
    print("Threshold:", result["threshold"])
    print("Accepted:", result["accepted"])
    print("Needs escalation:", result["needs_escalation"])
    print("Feedback:", result["feedback"])
    print("Latency:", result["latency_ms"], "ms")

    if result["model_call"]:

        print(
            "Tokens:",
            result["model_call"]["total_tokens"]
        )
