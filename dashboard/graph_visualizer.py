
import graphviz
import streamlit as st


NODE_COLORS = {
    "input": "#64748B",
    "preprocessing": "#14B8A6",
    "planning": "#6366F1",
    "multimodal": "#EC4899",
    "model": "#38BDF8",
    "tool": "#F59E0B",
    "confidence": "#A78BFA",
    "verifier": "#A78BFA",
    "output": "#22C55E",
    "cache": "#10B981",
}


def build_graph(graph, execution_trace=None):

    trace_map = {
        item["node"]: item
        for item in (execution_trace or [])
    }

    dot = graphviz.Digraph("NeuroRoute")

    dot.attr(
        rankdir="TB",
        bgcolor="transparent",
        pad="0.3",
        nodesep="0.45",
        ranksep="0.6",
        splines="ortho",
    )

    dot.attr(
        "node",
        shape="box",
        style="rounded,filled",
        fillcolor="#172033",
        fontcolor="#F1F5F9",
        fontname="Arial",
        fontsize="11",
        penwidth="1.8",
        margin="0.18,0.12",
    )

    dot.attr(
        "edge",
        color="#64748B",
        arrowsize="0.7",
        penwidth="1.5",
    )

    for node, attributes in graph.nodes(data=True):

        node_type = attributes.get("type", "unknown")

        color = NODE_COLORS.get(
            node_type, "#64748B"
        )

        label = attributes.get(
            "label",
            str(node).replace("_", " ").title()
        )

        parts = [str(label)]

        model = attributes.get("model")

        if model:
            parts.append(model.split("/")[-1])

        tool = attributes.get("tool")

        if tool:
            parts.append(f"Tool: {tool}")

        trace = trace_map.get(node)

        if trace:

            status = trace.get("status", "unknown")

            parts.append(status.upper())

            latency = trace.get("latency_ms")

            if latency is not None:
                parts.append(f"{latency:.2f} ms")

            if status in ("failed", "blocked"):
                color = "#EF4444"

        dot.node(
            str(node),
            label=graphviz.escape("\n".join(parts)),
            color=color,
        )

    for source, target in graph.edges():

        dot.edge(str(source), str(target))

    return dot


def render_graph(graph, execution_trace=None):

    dot = build_graph(
        graph,
        execution_trace=execution_trace
    )

    st.graphviz_chart(dot, width="stretch")


def render_graph_comparison(result):

    execution = result["execution"]

    if result.get("cache", {}).get("hit"):

        st.info(
            "These graphs represent the original "
            "execution. The current request was "
            "served from cache."
        )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Initial nodes",
        result["initial_graph"].number_of_nodes()
    )

    col2.metric(
        "Final nodes",
        result["graph"].number_of_nodes()
    )

    col3.metric(
        "Executed nodes",
        execution.get("executed_nodes", 0)
    )

    initial_tab, final_tab = st.tabs([
        "Initial computational graph",
        "Final computational graph"
    ])

    with initial_tab:

        render_graph(result["initial_graph"])

    with final_tab:

        render_graph(
            result["graph"],
            execution.get("execution_trace", [])
        )

    st.caption(
        "Node colors distinguish processing stages. "
        "Red borders indicate failed or blocked nodes."
    )
