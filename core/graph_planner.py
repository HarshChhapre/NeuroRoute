# Function	Purpose
# nx.DiGraph()	Creates a directed graph
# graph.add_node()	Adds a computational operation
# graph.add_edge()	Defines dependencies
# model_registry	Maps complexity to available models
# dependencies	Tracks operations required before inference
# is_directed_acyclic_graph()	Checks graph validity
# topological_sort()	Determines a valid execution order
import time
import networkx as nx


from config import (
    LIGHT_MODEL,
    MEDIUM_MODEL,
    HEAVY_MODEL
)


class GraphPlanner:

    def __init__(self):

        self.model_registry = {
            "easy": LIGHT_MODEL,
            "moderate": MEDIUM_MODEL,
            "complex": HEAVY_MODEL
        }

    def generate_graph(self, estimation):

        start_time = time.perf_counter()

        graph = nx.DiGraph()

        # Store graph-level metadata
        graph.graph["complexity"] = estimation["complexity"]
        graph.graph["score"] = estimation["score"]

        # Every graph starts with an input node
        graph.add_node(
            "input",
            type="input",
            label="User Input"
        )

        dependencies = ["input"]

        # Dynamically add retrieval
        if estimation["needs_retrieval"]:

            graph.add_node(
                "retrieval",
                type="tool",
                tool="retrieval",
                label="Document Retrieval"
            )

            graph.add_edge("input", "retrieval")
            dependencies.append("retrieval")

        # Dynamically add calculator
        if estimation["needs_calculator"]:

            graph.add_node(
                "calculator",
                type="tool",
                tool="calculator",
                label="Calculator"
            )

            graph.add_edge("input", "calculator")
            dependencies.append("calculator")

        # Select an appropriate model
        complexity = estimation["complexity"]

        model = self.model_registry[complexity]

        # High-risk requests use the stronger model
        if estimation["high_risk"]:
            model = HEAVY_MODEL

        # Add the inference operation
        graph.add_node(
            "inference",
            type="model",
            model=model,
            label="AI Inference",
            max_tokens=estimation["token_budget"]
        )

        # Connect all required dependencies
        for dependency in dependencies:
            graph.add_edge(dependency, "inference")


        last_node = "inference"

        requires_evaluation = (
            estimation["needs_verification"]
            or estimation["needs_retrieval"]
            or estimation["needs_calculator"]
            or estimation["complexity"] != "easy"
        )

        graph.graph["requires_evaluation"] = (
            requires_evaluation
        )

        if requires_evaluation:

            evaluation_model = (
                MEDIUM_MODEL
                if estimation["needs_verification"]
                else LIGHT_MODEL
            )

            graph.add_node(
                "confidence",
                type="confidence",
                model=evaluation_model,
                label="Confidence Evaluation",
                max_tokens=512
            )

            graph.add_edge(
                last_node,
                "confidence"
            )

            last_node = "confidence"

        graph.add_node(
            "output",
            type="output",
            label="Final Output"
        )

        graph.add_edge(last_node, "output")


        # Validate the generated graph
        if not nx.is_directed_acyclic_graph(graph):
            raise ValueError(
                "Invalid execution graph"
            )

        graph.graph["planning_latency_ms"] = round(
            (time.perf_counter() - start_time) * 1000,
            3
        )

        return graph

    def get_execution_order(self, graph):

        return list(
            nx.topological_sort(graph)
        )

    def describe_graph(self, graph):

        return {
            "complexity": graph.graph["complexity"],
            "total_nodes": graph.number_of_nodes(),
            "total_edges": graph.number_of_edges(),
            "execution_order": self.get_execution_order(graph),
            "planning_latency_ms":
                graph.graph["planning_latency_ms"]
        }
