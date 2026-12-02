
import tempfile
from pathlib import Path

import graphviz
import streamlit as st

from config import (
    LIGHT_MODEL,
    MEDIUM_MODEL,
    HEAVY_MODEL,
    VISION_MODEL,
    AUDIO_MODEL,
    MAX_TOTAL_TOKENS,
    MAX_MODEL_CALLS,
    MAX_ESCALATIONS,
    MAX_IMAGE_SIZE_MB,
    MAX_AUDIO_SIZE_MB,
    SUPPORTED_IMAGE_FORMATS,
    SUPPORTED_AUDIO_FORMATS,
)

from core.multimodal_engine import MultimodalEngine

from dashboard.components import (
    apply_styles,
    render_header,
    render_result,
)

from dashboard.analytics import (
    render_analytics,
    render_history,
)


BASE_DIR = Path(__file__).resolve().parent


st.set_page_config(
    page_title="NeuroRoute | Adaptive AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


DEMO_QUERIES = {

    "Custom query": "",

    "Simple factual question":
        "What is the capital of India?",

    "Mathematical calculation":
        "Calculate 245 * 378.",

    "Percentage calculation":
        "Calculate 25% of 800.",

    "Hybrid RAG + calculator":
        "According to the document, explain "
        "NeuroRoute model tiers and calculate "
        "25% of 800.",

    "Moderate reasoning":
        "Compare adaptive AI inference with "
        "fixed model inference and explain "
        "their advantages and disadvantages.",

    "Complex architecture":
        "Design and optimize a fault-tolerant "
        "distributed banking architecture. "
        "Explain scalability, security, "
        "consistency and architectural trade-offs.",

}


def initialize_session():

    if "engine" not in st.session_state:

        st.session_state.engine = None

    if "last_result" not in st.session_state:

        st.session_state.last_result = None

    if "session_requests" not in st.session_state:

        st.session_state.session_requests = 0

    if "session_cache_hits" not in st.session_state:

        st.session_state.session_cache_hits = 0

    if "session_tokens" not in st.session_state:

        st.session_state.session_tokens = 0


def get_engine():

    if st.session_state.engine is None:

        st.session_state.engine = MultimodalEngine()

    return st.session_state.engine


def render_sidebar():

    with st.sidebar:

        st.markdown("## NeuroRoute")

        st.caption("Adaptive Intelligence Engine")

        st.divider()

        page = st.radio(
            "Workspace",
            [
                "Inference playground",
                "System architecture",
                "Execution analytics",
                "Execution history",
                "Benchmarks",
            ],
            label_visibility="collapsed"
        )

        st.divider()

        st.markdown("**Model registry**")

        st.caption("LIGHT · Lightweight reasoning")
        st.code(LIGHT_MODEL, language=None)

        st.caption("MEDIUM · Adaptive reasoning")
        st.code(MEDIUM_MODEL, language=None)

        st.caption("HEAVY · Complex reasoning")
        st.code(HEAVY_MODEL, language=None)

        with st.expander("Multimodal models"):

            st.write("Vision")
            st.code(VISION_MODEL, language=None)

            st.write("Audio")
            st.code(AUDIO_MODEL, language=None)

        st.divider()

        st.markdown("**Computational limits**")

        st.write(
            "Token budget:",
            MAX_TOTAL_TOKENS
        )

        st.write(
            "Model-call limit:",
            MAX_MODEL_CALLS
        )

        st.write(
            "Maximum escalations:",
            MAX_ESCALATIONS
        )

        st.divider()

        st.markdown("**Session statistics**")

        st.metric(
            "Requests",
            st.session_state.session_requests
        )

        st.metric(
            "Cache hits",
            st.session_state.session_cache_hits
        )

        st.metric(
            "Reported tokens",
            st.session_state.session_tokens
        )

        if st.button(
            "Clear displayed result",
            width="stretch"
        ):

            st.session_state.last_result = None
            st.rerun()

        if st.button(
            "Reset inference session",
            width="stretch"
        ):

            st.session_state.engine = None

            st.session_state.last_result = None

            st.session_state.session_requests = 0

            st.session_state.session_cache_hits = 0

            st.session_state.session_tokens = 0

            st.rerun()

        st.caption(
            "Reset clears the session engine and "
            "in-memory cache, not SQLite history."
        )

        st.divider()

        st.caption(
            "SpectoV National Hackathon"
        )

        st.caption("Problem statement: SNH-AI-02")

        return page


def render_media_input(modality):

    if modality == "Image":

        formats = SUPPORTED_IMAGE_FORMATS

        maximum_size = MAX_IMAGE_SIZE_MB

        sample_path = (
            BASE_DIR / "samples" / "sample_image.png"
        )

    else:

        formats = SUPPORTED_AUDIO_FORMATS

        maximum_size = MAX_AUDIO_SIZE_MB

        sample_path = (
            BASE_DIR / "samples" / "sample_audio.wav"
        )

    use_sample = st.checkbox(
        f"Use bundled sample {modality.lower()}",
        value=False,
        key=f"sample_{modality}"
    )

    if use_sample:

        if not sample_path.is_file():

            st.error(
                "Bundled sample file not found."
            )

            return None, None

        data = sample_path.read_bytes()

        name = sample_path.name

    else:

        uploaded = st.file_uploader(
            f"Upload {modality.lower()} file",
            type=[
                extension.lstrip(".")
                for extension in formats
            ],
            key=f"upload_{modality}"
        )

        if uploaded is None:

            return None, None

        data = uploaded.getvalue()

        name = uploaded.name

    size_mb = len(data) / (1024 * 1024)

    if not data:

        st.error("The selected file is empty.")

        return None, None

    if size_mb > maximum_size:

        st.error(
            f"Maximum supported file size "
            f"is {maximum_size} MB."
        )

        return None, None

    st.caption(
        f"File: {name} · {size_mb:.3f} MB"
    )

    if modality == "Image":

        st.image(
            data,
            caption="Selected image",
            width="stretch"
        )

    else:

        audio_formats = {
            ".wav": "audio/wav",
            ".mp3": "audio/mpeg",
            ".m4a": "audio/mp4",
            ".flac": "audio/flac",
            ".ogg": "audio/ogg",
            ".webm": "audio/webm",
        }

        st.audio(
            data,
            format=audio_formats.get(
                Path(name).suffix.lower(),
                "audio/wav"
            )
        )

    return data, name


def execute_request(query, media_data=None, name=None):

    engine = get_engine()

    if media_data is None:

        return engine.process(query=query)

    suffix = Path(name).suffix.lower()

    supported_formats = (
        tuple(SUPPORTED_IMAGE_FORMATS)
        + tuple(SUPPORTED_AUDIO_FORMATS)
    )

    if suffix not in supported_formats:

        raise ValueError(
            "Unsupported media file extension."
        )

    # TemporaryDirectory automatically removes
    # uploaded files after processing completes.

    with tempfile.TemporaryDirectory(
        prefix="neuroroute_"
    ) as temporary_directory:

        safe_name = Path(name).name

        file_path = (
            Path(temporary_directory) / safe_name
        )

        file_path.write_bytes(media_data)

        return engine.process(
            query=query,
            file_path=str(file_path)
        )


def render_playground():

    render_header()

    st.subheader("Inference playground")

    modality = st.radio(
        "Input modality",
        ["Text", "Image", "Audio"],
        horizontal=True
    )

    media_data = None

    media_name = None

    if modality == "Text":

        example = st.selectbox(
            "Select a demonstration query",
            list(DEMO_QUERIES.keys())
        )

        query = st.text_area(
            "Enter your query",
            value=DEMO_QUERIES[example],
            height=120,
            key=f"query_{example}",
            placeholder=(
                "Ask a question or provide "
                "a complex reasoning task..."
            )
        )

    else:

        st.info(
            "Media is sent to the configured cloud "
            "inference provider for processing. "
            "Avoid uploading confidential files."
        )

        media_data, media_name = (
            render_media_input(modality)
        )

        default_question = (
            "Solve the mathematical question "
            "in the image."
            if modality == "Image"
            else "Solve the mathematical question "
                 "in the audio."
        )

        query = st.text_area(
            "Question about the media",
            value=default_question,
            height=100,
            key=f"media_query_{modality}"
        )

    ready = (
        bool(query.strip())
        if modality == "Text"
        else media_data is not None
    )

    execute = st.button(
        "Execute adaptive inference",
        type="primary",
        width="stretch",
        disabled=not ready
    )

    if execute:

        st.session_state.last_result = None

        try:

            with st.spinner(
                "Planning computational pathway, "
                "executing required tools and models..."
            ):

                result = execute_request(
                    query=query.strip(),
                    media_data=media_data,
                    name=media_name
                )

            st.session_state.last_result = result

            st.session_state.session_requests += 1

            st.session_state.session_tokens += (
                result["execution"].get(
                    "total_tokens", 0
                ) or 0
            )

            if result.get("cache", {}).get("hit"):

                st.session_state.session_cache_hits += 1

            st.rerun()

        except Exception as error:

            st.error(
                f"{type(error).__name__}: {error}"
            )

    result = st.session_state.last_result

    if result is not None:

        st.caption(
            "Showing the most recent execution. "
            "Changing inputs does not execute "
            "a new request automatically."
        )

        render_result(result)

    else:

        st.divider()

        st.subheader("Adaptive inference capabilities")

        col1, col2, col3 = st.columns(3)

        with col1:

            with st.container(border=True):

                st.markdown("### Dynamic routing")

                st.write(
                    "Selects computational pathways "
                    "according to complexity, risk "
                    "and historical performance."
                )

        with col2:

            with st.container(border=True):

                st.markdown("### Tool intelligence")

                st.write(
                    "Invokes retrieval, mathematical "
                    "tools and multimodal processing "
                    "when required."
                )

        with col3:

            with st.container(border=True):

                st.markdown("### Self-optimization")

                st.write(
                    "Uses confidence evaluation, "
                    "refinement, escalation, caching "
                    "and computational budgets."
                )


def render_architecture():

    st.title("System architecture")

    st.caption(
        "Logical architecture of the adaptive "
        "inference pipeline."
    )

    dot = graphviz.Digraph("Architecture")

    dot.attr(
        rankdir="TB",
        bgcolor="transparent",
        nodesep="0.4",
        ranksep="0.5"
    )

    dot.attr(
        "node",
        shape="box",
        style="rounded,filled",
        fillcolor="#172033",
        color="#38BDF8",
        fontcolor="#F1F5F9",
        fontname="Arial",
        fontsize="11",
        margin="0.2"
    )

    dot.attr(
        "edge",
        color="#64748B",
        fontcolor="#CBD5E1",
        fontsize="10"
    )

    nodes = {
        "input": "User Input",
        "modality": "Modality Detection",
        "vision": "Vision Processing",
        "audio": "Speech-to-Text",
        "estimator": "Complexity Estimator",
        "planning": "AI-Assisted Planning",
        "routing": "Historical Routing",
        "dag": "Dynamic DAG Generation",
        "retrieval": "Hybrid RAG",
        "calculator": "Calculator",
        "inference": "Adaptive Model Execution",
        "verification": "Confidence Evaluation",
        "decision": "Acceptance Decision",
        "adaptation": "Refinement / Escalation",
        "output": "Final Response",
        "termination": "Controlled Termination",
        "analytics": "Execution Analytics",
        "history": "SQLite History",
        "cache": "Verified Response Cache",
    }

    for key, label in nodes.items():

        dot.node(key, label)

    dot.edge("input", "modality")

    dot.edge("modality", "estimator", label="Text")

    dot.edge("modality", "vision", label="Image")

    dot.edge("modality", "audio", label="Audio")

    dot.edge("vision", "estimator")

    dot.edge("audio", "estimator")

    dot.edge("estimator", "planning")

    dot.edge("planning", "routing")

    dot.edge("routing", "dag")

    dot.edge("dag", "inference")

    dot.edge("dag", "retrieval")

    dot.edge("dag", "calculator")

    dot.edge("retrieval", "inference")

    dot.edge("calculator", "inference")

    dot.edge(
        "inference",
        "output",
        label="Direct response"
    )

    dot.edge(
        "inference",
        "verification",
        label="If required"
    )

    dot.edge("verification", "decision")

    dot.edge(
        "decision",
        "output",
        label="Accepted"
    )

    dot.edge(
        "decision",
        "adaptation",
        label="Retry allowed"
    )

    dot.edge(
        "decision",
        "termination",
        label="Limit reached"
    )

    dot.edge(
        "adaptation",
        "inference",
        label="New execution stage"
    )

    dot.edge("output", "analytics")

    dot.edge("termination", "analytics")

    dot.edge("analytics", "history")

    dot.edge(
        "analytics",
        "cache",
        label="If eligible"
    )

    st.graphviz_chart(
        dot,
        width="stretch"
    )

    st.info(
        "This is the conceptual control-flow "
        "architecture. Actual per-request "
        "computational graphs remain acyclic; "
        "escalation adds new execution nodes."
    )

    st.subheader("Adaptive model hierarchy")

    st.table([
        {
            "Tier": "Light",
            "Model": LIGHT_MODEL,
            "Purpose": "Simple requests"
        },
        {
            "Tier": "Medium",
            "Model": MEDIUM_MODEL,
            "Purpose": "Moderate reasoning"
        },
        {
            "Tier": "Heavy",
            "Model": HEAVY_MODEL,
            "Purpose": "Complex and high-risk requests"
        },
    ])

    st.subheader("Execution principles")

    st.markdown("""
    - Generate request-specific computational graphs.
    - Execute independent tool branches concurrently.
    - Allocate resources according to input requirements.
    - Verify responses selectively.
    - Refine or escalate within configured limits.
    - Reuse eligible verified responses.
    - Record execution metadata for historical routing.
    """)


def render_benchmarks():

    st.title("Performance benchmarks")

    st.info(
        "Controlled fixed-model versus adaptive "
        "benchmarking will be integrated in Phase 12."
    )

    st.subheader("Initial observed live results")

    st.table([
        {
            "Execution": "Simple factual query",
            "Latency (ms)": 724.00,
            "Tokens": 162
        },
        {
            "Execution": "Calculator query",
            "Latency (ms)": 837.66,
            "Tokens": 666
        },
        {
            "Execution": "Hybrid RAG cold start",
            "Latency (ms)": 12704.65,
            "Tokens": 2473
        },
        {
            "Execution": "Cached RAG request",
            "Latency (ms)": 2.56,
            "Tokens": 0
        },
        {
            "Execution": "Audio reasoning",
            "Latency (ms)": 3978.40,
            "Tokens": 1886
        },
        {
            "Execution": "Cached audio reasoning",
            "Latency (ms)": 6.12,
            "Tokens": 0
        },
    ])

    st.caption(
        "Previously recorded individual live test "
        "results. These are reference observations, "
        "not newly executed benchmarks."
    )

    st.subheader("Planned controlled evaluation")

    st.markdown("""
    The next development phase will compare:

    - Fixed heavy-model inference.
    - NeuroRoute adaptive inference.
    - End-to-end execution latency.
    - Total token consumption.
    - Task correctness.
    - Completion and failure rates.
    - Cache performance as a separate experiment.
    """)


def main():

    initialize_session()

    apply_styles()

    page = render_sidebar()

    if page == "Inference playground":

        render_playground()

    elif page == "System architecture":

        render_architecture()

    elif page == "Execution analytics":

        try:

            render_analytics(get_engine())

        except Exception as error:

            st.error(
                f"Engine initialization failed: {error}"
            )

    elif page == "Execution history":

        try:

            render_history(get_engine())

        except Exception as error:

            st.error(
                f"Engine initialization failed: {error}"
            )

    elif page == "Benchmarks":

        render_benchmarks()


if __name__ == "__main__":

    main()
