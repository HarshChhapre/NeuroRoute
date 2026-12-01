
from core.complexity_estimator import ComplexityEstimator

estimator = ComplexityEstimator()

queries = [
    "What is the capital of India?",

    "Compare supervised and unsupervised learning.",

    "Design and optimize a distributed banking architecture.",

    "Calculate 245 * 378.",

    "Summarize the uploaded PDF document.",

    "What medicine should I take for chest pain?"
]

for query in queries:

    result = estimator.estimate(query)

    print("\n" + "=" * 60)
    print("Query:", query)
    print("=" * 60)

    for key, value in result.items():
        print(f"{key}: {value}")
