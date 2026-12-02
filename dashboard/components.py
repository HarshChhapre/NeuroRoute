
import json

import networkx as nx
import pandas as pd
import streamlit as st

from dashboard.graph_visualizer import (
    render_graph_comparison
)


def format_number(value, decimals=2):

    if value is None:
        return "N/A"

    return f"{value:,.{decimals}f}"


def render_header():

    st.markdown("""
        <div class="hero">
            <div class="eyebrow">
                SPECTOV NATIONAL HACKATHON · SNH-AI-02
            </div>
            <h1>NeuroRoute</h1>
            <p>Self-Optimizing AI Inference Architecture</p>
            <div class="hero-tags">
                Adaptive Routing · Dynamic DAG ·
                Multimodal AI · Resource Optimization
            </div>
        </div>
    """, unsafe_allow_html=True)


def apply_styles():

    st.markdown("""
        <style>

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1500px;
        }

        .hero {
            padding: 28px;
            margin-bottom: 24px;
            border: 1px solid #263B55;
            border-radius: 18px;
            background: linear-gradient(
                120deg, #101D35, #172B42, #101D35
            );
        }

        .hero h1 {
            font-size: 3rem;
            color: #38BDF8;
            margin: 5px 0;
            letter-spacing: -1.5px;
        }

        .hero p {
            color: #E2E8F0;
            font-size: 1.1rem;
            margin-bottom: 12px;
        }

        .eyebrow {
            color: #94A3B8;
            font-size: 0.72rem;
            letter-spacing: 2px;
            font-weight: 600;
        }

        .hero-tags {
            color: #7DD3FC;
            font-size: 0.8rem;
        }

        [data-testid="stMetric"] {
            background: #172033;
            border: 1px solid #29384D;
            padding: 16px;
            border-radius: 12px;
        }

        [data-testid="stMetricValue"] {
            color: #38BDF8;
            font-size: 1.65rem;
        }

        [data-testid="stSidebar"] {
            border-right: 1px solid #263449;
        }

        .stButton > button {
            border-radius: 9px;
            min-height: 44px;
            font-weight: 600;
        }

        div[data-testid="stExpander"] {
            border-radius: 10px;
        }

        </style>
    """, unsafe_allow_html=True)


def render_summary_metrics(result):

    execution = result["execution"]
    estimation = result["estimation"]

    confidence = execution.get("confidence")

    confidence_display = (
        f"{confidence:.1%}"
        if confidence is not None
        else "Not evaluated"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Complexity",
        estimation["complexity"].title()
    )

    col2.metric(
        "System latency",
        f'{result["total_latency_ms"]:,.2f} ms'
    )

    col3.metric(
        "Total tokens",
        execution.get("total_tokens", 0)
    )

    col4.metric(
        "AI confidence",
        confidence_display
    )

    col5, col6, col7, col8 = st.columns(4)

    model = execution.get("final_model") or "N/A"

    col5.metric(
        "Final model",
        model.split("/")[-1]
    )

    col6.metric(
        "Escalations",
        execution.get("escalation_count", 0)
    )

    col7.metric(
        "Refinements",
        execution.get("refinement_count", 0)
    )

    col8.metric(
        "Cache",
        "HIT"
        if result.get("cache", {}).get("hit")
        else "MISS"
    )


def render_answer(result):

    execution = result["execution"]
    estimation = result["estimation"]

    status = execution.get("status")

    st.subheader("Final response")

    if status in ("failed", "budget_exhausted"):

        st.error(
            execution.get("error")
            or f"Execution terminated: {status}"
        )

        return

    if (
        estimation.get("high_risk")
        and execution.get("accepted") is not True
    ):

        st.warning(
            "High-risk response withheld because "
            "confidence acceptance criteria "
            "were not satisfied."
        )

        return

    if status == "unverified":

        st.warning(
            "This response did not satisfy all "
            "confidence acceptance criteria."
        )

    elif execution.get("accepted") is True:

        st.success(
            "Response passed AI confidence evaluation."
        )

    else:

        st.info(
            "Response generated without additional "
            "AI confidence evaluation."
        )

    with st.container(border=True):

        st.markdown(
            execution.get("answer")
            or "No answer available."
        )

    st.caption(
        "Termination reason: "
        + str(execution.get("termination_reason"))
    )


def render_estimation(result):

    estimation = result["estimation"]

    st.subheader("Complexity analysis")

    score = estimation.get("score", 0)

    st.metric("Complexity score", f"{score}/100")

    st.progress(
        min(max(score / 100, 0.0), 1.0)
    )

    col1, col2 = st.columns(2)

    with col1:

        st.write(
            "Estimation method:",
            estimation.get("estimation_method", "rules")
        )

        st.write(
            "AI planning:",
            estimation.get("ai_planning_status")
        )

        st.write(
            "Inference token allocation:",
            estimation.get("token_budget")
        )

    with col2:

        flags = {
            "Document retrieval":
                estimation.get("needs_retrieval"),

            "Calculator":
                estimation.get("needs_calculator"),

            "Verification":
                estimation.get("needs_verification"),

            "High risk":
                estimation.get("high_risk"),
        }

        for label, enabled in flags.items():

            st.write(
                f"**{label}:** "
                f"{'Required' if enabled else 'No'}"
            )

    st.markdown("**Routing reasons**")

    for reason in estimation.get("reasons", []):

        st.write("-", reason)


def render_confidence(result):

    execution = result["execution"]

    st.subheader("Confidence evaluation")

    evaluation = execution.get("evaluation")

    if evaluation is None:

        st.info(
            "Additional confidence evaluation "
            "was not performed for this request."
        )

        return

    confidence = execution.get("confidence")

    if confidence is not None:

        st.metric(
            "Weighted AI confidence",
            f"{confidence:.1%}"
        )

        st.progress(
            min(max(float(confidence), 0.0), 1.0)
        )

    scores = evaluation.get("scores") or {}

    weights = {
        "correctness": "40%",
        "completeness": "25%",
        "relevance": "20%",
        "safety": "15%",
    }

    for criterion, value in scores.items():

        if not isinstance(value, (int, float)):
            continue

        st.write(
            f"**{criterion.title()}** "
            f"— {value:.1%} "
            f"(Weight: {weights.get(criterion, 'N/A')})"
        )

        st.progress(
            min(max(float(value), 0.0), 1.0)
        )

    if execution.get("accepted") is True:

        st.success("Acceptance criteria satisfied.")

    else:

        st.warning("Acceptance criteria not satisfied.")

    feedback = evaluation.get("feedback")

    if feedback:

        st.write("**Evaluator feedback**")
        st.write(feedback)

    history = execution.get("confidence_history", [])

    if history:

        st.markdown("**Confidence history**")

        df = pd.DataFrame(history)

        columns = [
            name for name in [
                "model",
                "evaluator_model",
                "confidence",
                "accepted",
                "status"
            ]
            if name in df.columns
        ]

        st.dataframe(
            df[columns],
            width="stretch",
            hide_index=True
        )

        if "confidence" in df.columns:

            chart_data = df[["confidence"]].copy()

            chart_data.index = range(
                1, len(chart_data) + 1
            )

            chart_data.index.name = "Evaluation"

            st.line_chart(chart_data)

    st.caption(
        "AI confidence is an evaluator assessment, "
        "not independently measured factual accuracy."
    )


def render_budget(result):

    execution = result["execution"]

    budget = execution.get("budget") or {}

    st.subheader("Computational budget")

    if not budget:

        st.info("Budget information unavailable.")
        return

    maximum = budget.get("max_total_tokens", 0)
    used = budget.get("used_tokens", 0)
    remaining = budget.get("remaining_tokens", 0)

    col1, col2, col3 = st.columns(3)

    col1.metric("Token limit", maximum)
    col2.metric("Used tokens", used)
    col3.metric("Remaining", remaining)

    utilization = used / maximum if maximum else 0

    st.progress(
        min(max(utilization, 0.0), 1.0),
        text=f"Budget utilization: {utilization:.2%}"
    )

    calls = budget.get("model_calls", 0)

    max_calls = budget.get("max_model_calls", 0)

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Model calls",
        f"{calls}/{max_calls}"
    )

    col5.metric(
        "Completion tokens",
        budget.get("used_completion_tokens", 0)
    )

    col6.metric(
        "Elapsed time",
        f'{budget.get("elapsed_seconds", 0):.2f} s'
    )

    if budget.get("budget_exceeded"):

        st.error("Computational budget exceeded.")

    elif budget.get("usage_unknown"):

        st.warning(
            "Some model token usage is unknown."
        )

    else:

        st.success(
            "Reported token usage is within budget."
        )

    st.caption(
        "Audio transcription is accounted for "
        "separately. Time checks are not a strict "
        "end-to-end execution deadline."
    )

    history = budget.get("history", [])

    if history:

        with st.expander("Budget allocation history"):

            st.dataframe(
                pd.DataFrame(history),
                width="stretch",
                hide_index=True
            )


def render_timeline(result):

    execution = result["execution"]

    st.subheader("Execution timeline")

    trace = execution.get("execution_trace", [])

    if not trace:

        st.info("No execution trace available.")
        return

    for index, item in enumerate(trace, start=1):

        status = item.get("status", "unknown")

        icon = {
            "completed": "✓",
            "failed": "✕",
            "blocked": "!",
        }.get(status, "•")

        with st.container(border=True):

            col1, col2 = st.columns([4, 1])

            with col1:

                st.markdown(
                    f'**{index:02d} · {icon} '
                    f'{item["node"]}**'
                )

                st.caption(
                    f'{item.get("type")} · {status}'
                )

                if item.get("model"):

                    st.caption(item["model"])

            with col2:

                st.metric(
                    "Latency",
                    f'{item.get("latency_ms", 0):.2f} ms'
                )

            if item.get("error"):

                st.error(str(item["error"]))

            if item.get("decision"):

                st.write(
                    "Decision:",
                    item["decision"]
                )

            if item.get("recovery"):

                st.write(
                    "Recovery:",
                    item["recovery"]
                )

    df = pd.DataFrame(trace)

    if "latency_ms" in df.columns:

        st.markdown("**Node latency comparison**")

        st.bar_chart(
            df.set_index("node")["latency_ms"]
        )

    st.caption(
        "Parallel tool durations may overlap. "
        "Node latencies should not be summed "
        "to estimate total system latency."
    )


def render_model_usage(result):

    calls = result["execution"].get(
        "model_calls", []
    )

    st.subheader("Model usage")

    if not calls:

        st.info(
            "No new token-accounted model calls."
        )

        return

    df = pd.DataFrame(calls)

    columns = [
        name for name in [
            "role",
            "model",
            "latency_ms",
            "input_tokens",
            "output_tokens",
            "total_tokens",
            "finish_reason",
            "retry_count"
        ]
        if name in df.columns
    ]

    st.dataframe(
        df[columns],
        width="stretch",
        hide_index=True
    )

    if "total_tokens" in df.columns:

        chart_data = df.copy()

        chart_data["total_tokens"] = pd.to_numeric(
            chart_data["total_tokens"],
            errors="coerce"
        )

        chart_data = chart_data.dropna(
            subset=["total_tokens"]
        )

        if not chart_data.empty:

            st.bar_chart(
                chart_data.groupby("role")[
                    "total_tokens"
                ].sum()
            )


def render_optimization(result):

    execution = result["execution"]

    routing = result.get("routing", {})

    cache = result.get("cache", {})

    parallel = execution.get(
        "parallel_execution", {}
    )

    st.subheader("Historical routing")

    if routing.get("optimized"):

        st.success(
            "Historical routing optimization applied."
        )

    else:

        st.info(
            "Default or risk-aware routing applied."
        )

    st.write(
        "**Default model:**",
        routing.get("default_model")
    )

    st.write(
        "**Selected model:**",
        routing.get("selected_model")
    )

    st.write(
        "**Decision:**",
        routing.get("reason")
    )

    st.metric(
        "Historical samples",
        routing.get("samples", 0)
    )

    st.divider()

    st.subheader("Parallel execution")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Parallel batches",
        parallel.get("parallel_batches", 0)
    )

    col2.metric(
        "Parallel tools",
        parallel.get("parallel_tools", 0)
    )

    col3.metric(
        "Batch latency",
        f'{parallel.get("parallel_latency_ms", 0):.2f} ms'
    )

    st.divider()

    st.subheader("Response cache")

    if cache.get("hit"):

        st.success(
            "Cached response reused successfully."
        )

        original = cache.get("original_latency_ms") or 0

        current = result.get("total_latency_ms") or 0

        speedup = original / current if current else 0

        reduction = (
            (1 - current / original) * 100
            if original else 0
        )

        col4, col5, col6 = st.columns(3)

        col4.metric(
            "Saved tokens",
            cache.get("saved_tokens", 0)
        )

        col5.metric(
            "Cache speedup",
            f"{speedup:.2f}x"
        )

        col6.metric(
            "Latency reduction",
            f"{reduction:.2f}%"
        )

        st.bar_chart(
            pd.DataFrame({
                "Latency (ms)": [original, current]
            }, index=["Original", "Cached"])
        )

        st.caption(
            "This comparison applies only to the "
            "original request and its cached reuse."
        )

    else:

        st.info(
            "Cache miss: a new execution was required."
        )

    st.divider()

    st.subheader("Runtime adaptation")

    escalations = execution.get(
        "escalation_history", []
    )

    refinements = execution.get(
        "refinement_history", []
    )

    if escalations:

        st.markdown("**Model escalations**")

        st.dataframe(
            pd.DataFrame(escalations),
            width="stretch",
            hide_index=True
        )

    else:

        st.write("No model escalation performed.")

    if refinements:

        st.markdown("**Response refinements**")

        st.dataframe(
            pd.DataFrame(refinements),
            width="stretch",
            hide_index=True
        )

    else:

        st.write("No response refinement performed.")


def render_tools(result):

    execution = result["execution"]

    tools = execution.get("tool_results", {})

    st.subheader("Tool execution")

    if not tools:

        st.info(
            "No external tools were required."
        )

        return

    for name, tool_result in tools.items():

        with st.expander(
            name.replace("_", " ").title(),
            expanded=True
        ):

            if name == "calculator":

                st.write(
                    "Expression:",
                    tool_result.get("expression")
                )

                if tool_result.get("status") == "success":

                    st.metric(
                        "Calculated result",
                        tool_result.get("result")
                    )

            elif name == "retrieval":

                st.write(
                    "Retrieval method:",
                    tool_result.get("retrieval_method")
                )

                st.write(
                    "Retrieved chunks:",
                    tool_result.get("retrieved_chunks")
                )

                for chunk in tool_result.get(
                    "results", []
                ):

                    with st.container(border=True):

                        st.caption(
                            str(chunk.get("source"))
                        )

                        st.write(chunk.get("text"))

                        st.write(
                            "Similarity:",
                            chunk.get("similarity")
                        )

            with st.expander("Raw tool result"):

                st.json(tool_result)


def render_multimodal(result):

    media = result.get("multimodal", {})

    st.subheader("Multimodal processing")

    if not media.get("enabled"):

        st.info("Text-only execution.")
        return

    cache_hit = media.get("cache_hit", False)

    if cache_hit:

        st.info(
            "Media evidence was reused from cache."
        )

    st.write("**Modality:**", media.get("modality"))

    st.write("**File:**", media.get("file_name"))

    st.write("**Media model:**", media.get("model"))

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Original media latency"
        if cache_hit else "Media latency",
        f'{media.get("media_latency_ms", 0):.2f} ms'
    )

    tokens = media.get("media_tokens")

    col2.metric(
        "Original media tokens"
        if cache_hit else "Media tokens",
        tokens if tokens is not None else "N/A"
    )

    col3.metric(
        "New media calls",
        media.get("new_media_calls", 0)
    )

    if media.get("modality") == "audio":

        duration = media.get("audio_duration_seconds")

        if duration is not None:

            st.metric(
                "Audio duration",
                f"{duration:.2f} seconds"
            )

        st.write(
            "Detected language:",
            media.get("language")
        )

    st.markdown("**Extracted media evidence**")

    with st.container(border=True):

        st.write(
            media.get("extracted_evidence")
            or "No evidence available."
        )

    st.caption(
        "Verification evaluates extracted evidence, "
        "not the original media independently."
    )


def make_export(result):

    execution = result["execution"]

    # Export metadata only.
    # Do not export prompts, answers or media evidence.

    payload = {
        "complexity": result["estimation"].get(
            "complexity"
        ),
        "complexity_score": result["estimation"].get(
            "score"
        ),
        "status": execution.get("status"),
        "final_model": execution.get("final_model"),
        "total_tokens": execution.get("total_tokens"),
        "total_latency_ms": result.get(
            "total_latency_ms"
        ),
        "confidence": execution.get("confidence"),
        "accepted": execution.get("accepted"),
        "escalation_count": execution.get(
            "escalation_count"
        ),
        "refinement_count": execution.get(
            "refinement_count"
        ),
        "termination_reason": execution.get(
            "termination_reason"
        ),
        "budget": execution.get("budget"),
        "cache": result.get("cache"),
        "routing": result.get("routing"),
        "parallel_execution": execution.get(
            "parallel_execution"
        ),
        "initial_graph": nx.node_link_data(
            result["initial_graph"]
        ),
        "final_graph": nx.node_link_data(
            result["graph"]
        ),
    }

    return json.dumps(
        payload,
        indent=2,
        default=str
    )


def render_result(result):

    st.divider()

    st.subheader("Execution overview")

    if result.get("cache", {}).get("hit"):

        st.info(
            "Cache hit. Original graph, routing, "
            "tool evidence and confidence are "
            "reused. Current latency and token "
            "metrics describe this cached request."
        )

    render_summary_metrics(result)

    render_answer(result)

    tabs = st.tabs([
        "Computational graph",
        "Execution trace",
        "Confidence",
        "Budget",
        "Optimization",
        "Tools & media",
        "Model usage",
    ])

    with tabs[0]:

        render_estimation(result)

        st.divider()

        render_graph_comparison(result)

    with tabs[1]:

        render_timeline(result)

    with tabs[2]:

        render_confidence(result)

    with tabs[3]:

        render_budget(result)

    with tabs[4]:

        render_optimization(result)

    with tabs[5]:

        render_tools(result)

        st.divider()

        render_multimodal(result)

    with tabs[6]:

        render_model_usage(result)

    st.divider()

    st.caption(
        "History status: "
        + str(result.get("history_status"))
        + " | Record ID: "
        + str(result.get("history_id"))
    )

    st.download_button(
        "Download execution report",
        data=make_export(result),
        file_name="neuroroute_execution.json",
        mime="application/json",
        width="stretch"
    )
