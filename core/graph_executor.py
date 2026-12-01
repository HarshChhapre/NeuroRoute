
import time
import networkx as nx

from providers.groq_provider import GroqProvider
from tools.calculator import CalculatorTool
from tools.retrieval import RetrievalTool


class GraphExecutor:

    def __init__(self):
        self.provider = GroqProvider()
        self.tools = {
            "calculator": CalculatorTool(),
            "retrieval": RetrievalTool()
        }

        self.handlers = {
            "input": self.execute_input,
            "model": self.execute_model,
            "tool": self.execute_tool,
            "verifier": self.execute_verifier,
            "output": self.execute_output
        }

    def execute_input(self, node, state):
        return state["query"]

    def execute_model(self, node, state):
        prompt = state["query"]

        if state["tool_results"]:
            prompt += "\n\nTool results:\n"

            for name, result in state["tool_results"].items():
                prompt += f"{name}: {result}\n"

        result = self.provider.generate(
            prompt=prompt,
            model=node["model"],
            max_tokens=node["max_tokens"]
        )

        state["answer"] = result["answer"]
        state["model_calls"].append(result)

        return result

    def execute_tool(self, node, state):

        tool_name = node["tool"]

        tool = self.tools.get(tool_name)

        if tool is None:
            raise ValueError(
                f"Unknown tool: {tool_name}"
            )

        result = tool.run(state["query"])

        state["tool_results"][tool_name] = result

        if result["status"] == "failed":
            raise ValueError(
                result.get("error", "Tool execution failed")
            )

        return result

    def execute_verifier(self, node, state):
        prompt = f"""
Review the following AI-generated answer.

Question:
{state["query"]}

Answer:
{state["answer"]}

Check the answer for correctness, completeness,
logical consistency and safety.

Identify any important errors or missing information.
Provide a concise assessment.
"""

        result = self.provider.generate(
            prompt=prompt,
            model=node["model"],
            system_prompt="You are an independent AI response reviewer.",
            max_tokens=node["max_tokens"]
        )

        state["verification"] = result["answer"]
        state["model_calls"].append(result)

        return result

    def execute_output(self, node, state):
        return state["answer"]

    def execute(self, graph, query):

        start_time = time.perf_counter()

        state = {
            "query": query,
            "answer": "",
            "verification": None,
            "tool_results": {},
            "model_calls": [],
            "execution_trace": [],
            "node_results": {}
        }

        execution_order = list(nx.topological_sort(graph))

        status = "completed"
        error_message = None

        for node_id in execution_order:

            node = graph.nodes[node_id]
            node_type = node["type"]

            node_start = time.perf_counter()

            trace = {
                "node": node_id,
                "type": node_type,
                "status": "running"
            }

            try:
                handler = self.handlers.get(node_type)

                if handler is None:
                    raise ValueError(
                        f"Unknown node type: {node_type}"
                    )

                result = handler(node, state)

                state["node_results"][node_id] = result
                trace["status"] = "completed"

            except Exception as error:

                trace["status"] = "failed"
                trace["error"] = str(error)

                status = "failed"
                error_message = str(error)

            trace["latency_ms"] = round(
                (time.perf_counter() - node_start) * 1000,
                3
            )

            state["execution_trace"].append(trace)

            if status == "failed":
                break

        total_latency = (
            time.perf_counter() - start_time
        ) * 1000

        total_tokens = sum(
            call["total_tokens"] or 0
            for call in state["model_calls"]
        )

        return {
            "status": status,
            "error": error_message,
            "answer": state["answer"],
            "verification": state["verification"],
            "model_calls": state["model_calls"],
            "tool_results": state["tool_results"],
            "execution_trace": state["execution_trace"],
            "total_tokens": total_tokens,
            "total_latency_ms": round(total_latency, 2),
            "planned_nodes": graph.number_of_nodes(),
            "executed_nodes": len(state["execution_trace"])
        }
