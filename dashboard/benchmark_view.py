import json
from pathlib import Path

import pandas as pd
import streamlit as st


RESULTS_DIR = (
    Path(__file__).resolve().parent.parent
    / "benchmarks"
    / "results"
)


def format_value(value, suffix=""):

    if value is None:
        return "N/A"

    return f"{value:,.2f}{suffix}"


def format_rate(value):

    if value is None:
        return "N/A"

    return f"{value * 100:.1f}%"


def load_reports():

    if not RESULTS_DIR.exists():
        return []

    return sorted(
        RESULTS_DIR.glob("benchmark_*.json"),
        reverse=True,
    )


def render_benchmarks():

    st.title("Performance Benchmarks")

    st.caption(
        "Measured comparison between fixed-model inference "
        "and NeuroRoute adaptive inference."
    )

    reports = load_reports()

    if not reports:

        st.info(
            "No benchmark results are available yet. "
            "Run the benchmark from the project terminal."
        )

        st.code(
            "python run_benchmark.py --mode quick --pause 5",
            language="powershell",
        )

        return

    selected = st.selectbox(
        "Select benchmark run",
        options=reports,
        format_func=lambda path: path.stem,
    )

    try:
        report = json.loads(
            selected.read_text(encoding="utf-8")
        )

    except Exception as error:
        st.error(f"Unable to load benchmark: {error}")
        return

    records = report.get("records", [])
    summary = report.get("summary", {})

    if not records:
        st.warning("This benchmark contains no records.")
        return

    if report.get("state") != "finished":
        st.warning(
            "This benchmark run is incomplete. "
            "The results below are preliminary."
        )

    st.caption(
        f"Mode: {report.get('mode')} | "
        f"Recorded executions: {len(records)} | "
        f"Cache: disabled"
    )

    comparison = summary.get("comparison", {})

    st.subheader("Matched Performance Comparison")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Latency reduction",
        format_value(
            comparison.get("latency_reduction_percent"),
            "%",
        ),
    )

    col2.metric(
        "Token reduction",
        format_value(
            comparison.get("token_reduction_percent"),
            "%",
        ),
    )

    col3.metric(
        "Matched correct pairs",
        comparison.get("matched_correct_pairs", 0),
    )

    st.caption(
        "Savings are calculated only for paired requests "
        "where both systems completed and passed evaluation. "
        "Negative savings indicate additional overhead."
    )

    baseline = summary.get("fixed_baseline", {})
    adaptive = summary.get("neuroroute", {})

    st.subheader("Overall Results")

    comparison_table = pd.DataFrame([
        {
            "Metric": "Total requests",
            "Fixed baseline": baseline.get("total_requests"),
            "NeuroRoute": adaptive.get("total_requests"),
        },
        {
            "Metric": "Completed requests",
            "Fixed baseline": baseline.get("completed_requests"),
            "NeuroRoute": adaptive.get("completed_requests"),
        },
        {
            "Metric": "Completion rate",
            "Fixed baseline": format_rate(
                baseline.get("completion_rate")
            ),
            "NeuroRoute": format_rate(
                adaptive.get("completion_rate")
            ),
        },
        {
            "Metric": "Average latency",
            "Fixed baseline": format_value(
                baseline.get("average_latency_ms"), " ms"
            ),
            "NeuroRoute": format_value(
                adaptive.get("average_latency_ms"), " ms"
            ),
        },
        {
            "Metric": "Average known tokens",
            "Fixed baseline": format_value(
                baseline.get("average_tokens")
            ),
            "NeuroRoute": format_value(
                adaptive.get("average_tokens")
            ),
        },
        {
            "Metric": "Evaluation accuracy",
            "Fixed baseline": format_rate(
                baseline.get("accuracy")
            ),
            "NeuroRoute": format_rate(
                adaptive.get("accuracy")
            ),
        },
        {
            "Metric": "Usable correct response rate",
            "Fixed baseline": format_rate(
                baseline.get("usable_correct_rate")
            ),
            "NeuroRoute": format_rate(
                adaptive.get("usable_correct_rate")
            ),
        },
        {
            "Metric": "Evaluated requests",
            "Fixed baseline": baseline.get("evaluated_requests"),
            "NeuroRoute": adaptive.get("evaluated_requests"),
        },
        {
            "Metric": "Requests with known token usage",
            "Fixed baseline": baseline.get("known_token_requests"),
            "NeuroRoute": adaptive.get("known_token_requests"),
        },
    ])

    st.dataframe(
        comparison_table.astype(str),
        width="stretch",
        hide_index=True,
    )

    frame = pd.DataFrame(records)

    frame["latency_ms"] = pd.to_numeric(
        frame["latency_ms"],
        errors="coerce",
    )

    frame["total_tokens"] = pd.to_numeric(
        frame["total_tokens"],
        errors="coerce",
    )

    frame["evaluation_score"] = pd.to_numeric(
        frame["evaluation_score"],
        errors="coerce",
    )

    st.subheader("Performance by Query")

    tab1, tab2, tab3, tab4 = st.tabs([
        "Latency",
        "Token usage",
        "Answer quality",
        "Completion status",
    ])

    with tab1:

        chart = frame.pivot_table(
            index="query_id",
            columns="system",
            values="latency_ms",
            aggfunc="mean",
        )

        st.bar_chart(chart)

        st.caption("End-to-end latency in milliseconds.")

    with tab2:

        chart = frame.pivot_table(
            index="query_id",
            columns="system",
            values="total_tokens",
            aggfunc="mean",
        )

        st.bar_chart(chart)

        st.caption(
            "All reported inference, planning, verification "
            "and escalation tokens are included."
        )

    with tab3:

        chart = frame.pivot_table(
            index="query_id",
            columns="system",
            values="evaluation_score",
            aggfunc="mean",
        )

        st.bar_chart(chart)

        st.caption(
            "Scores range from 0 to 1. "
            "Rubric scores are AI-assisted estimates."
        )

    with tab4:

        chart = pd.crosstab(
            frame["system"],
            frame["status"],
        )

        st.bar_chart(chart)

    st.subheader("Performance by Complexity")

    grouped = frame.groupby(
        ["category", "system"]
    ).agg(
        average_latency_ms=("latency_ms", "mean"),
        average_tokens=("total_tokens", "mean"),
        average_quality=("evaluation_score", "mean"),
        requests=("query_id", "count"),
    ).reset_index()

    st.dataframe(
        grouped.round(3),
        width="stretch",
        hide_index=True,
    )

    st.subheader("Individual Benchmark Records")

    categories = ["All"] + sorted(
        frame["category"].unique().tolist()
    )

    category = st.selectbox(
        "Filter complexity",
        categories,
        key="benchmark_category",
    )

    filtered = frame.copy()

    if category != "All":
        filtered = filtered[
            filtered["category"] == category
        ]

    columns = [
        "query_id",
        "category",
        "system",
        "status",
        "model",
        "latency_ms",
        "total_tokens",
        "evaluation_score",
        "correct",
    ]

    st.dataframe(
        filtered[columns],
        width="stretch",
        hide_index=True,
    )

    with st.expander("Inspect answers and evaluation feedback"):

        for row in filtered.to_dict("records"):

            st.markdown(
                f"**{row['query_id']} — {row['system']}**"
            )

            st.write(row["query"])
            st.write(row["answer"])

            st.caption(
                f"Evaluation: {row['evaluation_feedback']}"
            )

            if row.get("error"):
                st.error(row["error"])

            st.divider()

    st.subheader("Export Benchmark Results")

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            "Download CSV results",
            data=frame.to_csv(index=False).encode("utf-8"),
            file_name=f"{report['run_id']}.csv",
            mime="text/csv",
            width="stretch",
        )

    with col2:

        st.download_button(
            "Download JSON report",
            data=json.dumps(
                report,
                indent=2,
                ensure_ascii=False,
            ),
            file_name=f"{report['run_id']}.json",
            mime="application/json",
            width="stretch",
        )

    st.info(
        "Benchmark results depend on the selected questions, "
        "provider latency, rate limits and model behavior. "
        "The evaluator is not a substitute for human review."
    )