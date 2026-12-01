
from core.complexity_estimator import ComplexityEstimator
from core.graph_planner import GraphPlanner


estimator = ComplexityEstimator()
planner = GraphPlanner()

queries = [
    "What is the capital of India?",

    "Compare supervised and unsupervised learning.",

    "Design and optimize a distributed banking architecture.",

    "Calculate 245 * 378.",

    "Summarize the uploaded PDF document.",

    "What medicine should I take for chest pain?",

    "According to the uploaded financial report, calculate 25000 * 0.18."
]

for query in queries:

    estimation = estimator.estimate(query)

    graph = planner.generate_graph(estimation)

    description = planner.describe_graph(graph)

    print("\n" + "=" * 65)
    print("QUERY:", query)
    print("=" * 65)

    print("Complexity:", estimation["complexity"])
    print("Score:", estimation["score"])

    print("\nGRAPH NODES:")

    for node, attributes in graph.nodes(data=True):
        print(node, ":", attributes)

    print("\nGRAPH EDGES:")

    for source, destination in graph.edges():
        print(source, "->", destination)

    print("\nEXECUTION ORDER:")

    print(
        " -> ".join(
            description["execution_order"]
        )
    )

    print("\nGRAPH METRICS:")

    for key, value in description.items():
        print(f"{key}: {value}")
