
from tools.retrieval import RetrievalTool


retrieval = RetrievalTool()

queries = [
    "Which model tiers does NeuroRoute use?",
    "How does the graph execution engine work?",
    "What technologies are used in NeuroRoute?",
    "What is the purpose of the complexity estimator?"
]

for query in queries:

    print("\nQuery:", query)

    result = retrieval.run(query)

    print("Status:", result["status"])

    for item in result.get("results", []):

        print("\nSource:", item["source"])
        print("Similarity:", item["similarity"])
        print("Content:", item["text"])

    print("-" * 60)
