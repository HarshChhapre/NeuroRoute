
import pandas as pd
import streamlit as st


def get_history_store(engine):

    text_engine = getattr(engine, "engine", None)

    if text_engine is None:
        return None

    return getattr(
        text_engine,
        "history_store",
        None
    )


def load_history(engine, limit=500):

    store = get_history_store(engine)

    if store is None:
        return pd.DataFrame()

    rows = store.get_recent_history(limit=limit)

    if not rows:
        return pd.DataFrame()

    df = pd.DataFrame(rows)

    numeric_columns = [
        "complexity_score",
        "confidence",
        "accepted",
        "total_tokens",
        "latency_ms",
        "escalation_count",
        "refinement_count",
        "budget_utilization",
        "model_calls",
    ]

    for column in numeric_columns:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

    return df


def render_analytics(engine):

    st.title("Execution analytics")

    st.caption(
        "Historical performance derived from "
        "persistent SQLite execution records."
    )

    try:

        df = load_history(engine)

    except Exception as error:

        st.error(f"History unavailable: {error}")
        return

    if df.empty:

        st.info(
            "No execution records available. "
            "Run inference from the playground first."
        )

        return

    st.caption(
        f"Analytics scope: {len(df)} most recent "
        "stored executions."
    )

    total = len(df)

    completed = int(
        (df["status"] == "completed").sum()
    )

    average_latency = df["latency_ms"].mean()

    total_tokens = df["total_tokens"].sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Executions", total)

    col2.metric(
        "Completion rate",
        f"{completed / total:.1%}"
    )

    col3.metric(
        "Average latency",
        f"{average_latency:,.2f} ms"
    )

    col4.metric(
        "Reported tokens",
        f"{total_tokens:,.0f}"
    )

    verified = df["accepted"].dropna()

    acceptance_rate = (
        verified.mean()
        if not verified.empty
        else None
    )

    confidence = df["confidence"].dropna()

    average_confidence = (
        confidence.mean()
        if not confidence.empty
        else None
    )

    col5, col6, col7, col8 = st.columns(4)

    col5.metric(
        "Evaluator acceptance",
        f"{acceptance_rate:.1%}"
        if acceptance_rate is not None else "N/A"
    )

    col6.metric(
        "Average AI confidence",
        f"{average_confidence:.1%}"
        if average_confidence is not None else "N/A"
    )

    col7.metric(
        "Escalations",
        int(df["escalation_count"].sum())
    )

    col8.metric(
        "Refinements",
        int(df["refinement_count"].sum())
    )

    st.divider()

    col_left, col_right = st.columns(2)

    with col_left:

        st.subheader("Complexity distribution")

        st.bar_chart(
            df["complexity"].value_counts()
        )

        st.subheader("Execution outcomes")

        st.bar_chart(
            df["status"].value_counts()
        )

    with col_right:

        st.subheader("Initial model distribution")

        st.bar_chart(
            df["initial_model"].value_counts()
        )

        st.subheader("Final model distribution")

        st.bar_chart(
            df["final_model"].value_counts()
        )

    st.divider()

    st.subheader("Performance trends")

    trend = df.sort_values("id").set_index("id")

    st.markdown("**Execution latency**")

    st.line_chart(trend[["latency_ms"]])

    st.markdown("**Token consumption**")

    st.line_chart(trend[["total_tokens"]])

    st.divider()

    st.subheader("Model performance")

    store = get_history_store(engine)

    try:

        model_statistics = (
            store.get_model_statistics()
        )

        if model_statistics:

            st.dataframe(
                pd.DataFrame(model_statistics),
                width="stretch",
                hide_index=True
            )

        else:

            st.info(
                "Insufficient model history."
            )

    except Exception as error:

        st.warning(
            f"Model statistics unavailable: {error}"
        )

    st.caption(
        "Historical executions include different "
        "queries, complexities and outcomes. "
        "These are observational statistics, "
        "not controlled model benchmarks."
    )


def render_history(engine):

    st.title("Execution history")

    st.caption(
        "Persistent metadata-only execution records."
    )

    limit = st.selectbox(
        "Maximum records",
        [25, 50, 100, 250, 500],
        index=1
    )

    try:

        df = load_history(engine, limit=limit)

    except Exception as error:

        st.error(f"Unable to load history: {error}")
        return

    if df.empty:

        st.info("No execution history available.")
        return

    col1, col2 = st.columns(2)

    with col1:

        complexities = st.multiselect(
            "Filter by complexity",
            sorted(
                df["complexity"].dropna().unique()
            )
        )

    with col2:

        statuses = st.multiselect(
            "Filter by status",
            sorted(
                df["status"].dropna().unique()
            )
        )

    filtered = df.copy()

    if complexities:

        filtered = filtered[
            filtered["complexity"].isin(complexities)
        ]

    if statuses:

        filtered = filtered[
            filtered["status"].isin(statuses)
        ]

    st.write(f"Showing {len(filtered)} records")

    columns = [
        name for name in [
            "id",
            "timestamp",
            "complexity",
            "complexity_score",
            "initial_model",
            "final_model",
            "status",
            "confidence",
            "accepted",
            "total_tokens",
            "latency_ms",
            "escalation_count",
            "refinement_count",
            "budget_utilization",
            "termination_reason"
        ]
        if name in filtered.columns
    ]

    display_df = filtered[columns]

    st.dataframe(
        display_df,
        width="stretch",
        hide_index=True
    )

    st.download_button(
        "Export history as CSV",
        data=display_df.to_csv(index=False),
        file_name="neuroroute_history.csv",
        mime="text/csv",
        width="stretch"
    )

    st.caption(
        "Cached requests are excluded from "
        "historical routing training records."
    )
