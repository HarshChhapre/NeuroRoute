
# NeuroRoute — Self-Optimizing AI Inference Architecture

> Intelligent inference. Dynamic computation. Adaptive execution.

NeuroRoute is an adaptive AI inference orchestration system that dynamically constructs, executes, evaluates, and modifies computational pathways according to input complexity, available resources, tool requirements, and response confidence.

Developed for the **SpectoV National Hackathon — SNH-AI-02**.

## 1. Problem Statement

Traditional AI inference systems typically follow a fixed computational pathway:

```text
Input → Fixed Model → Output
```

However, different requests require different levels of computational effort.

Simple questions may not require large models, while complex or high-risk requests may require retrieval, external tools, multimodal processing, verification, and additional reasoning.

NeuroRoute addresses this limitation by dynamically determining:

- Which AI model should execute the request.
- Whether document retrieval is required.
- Whether external tools should be invoked.
- Whether vision or audio processing is necessary.
- Whether the generated response requires verification.
- How much computational budget should be allocated.
- Whether to refine, escalate, accept, or terminate execution.

## 2. Proposed Solution

NeuroRoute replaces fixed inference pipelines with dynamically generated Directed Acyclic Graphs (DAGs).

```mermaid
flowchart TD
    A[Text / Image / Audio Input] --> B[Modality Processing]
    B --> C[Complexity Estimation]
    C --> D[Adaptive Graph Planner]
    D --> E[Budget-Aware Execution Engine]

    E --> F[Model Inference]
    E --> G[Hybrid Retrieval]
    E --> H[Calculator]

    G --> F
    H --> F

    F --> I{Verification Required?}
    I -->|No| M[Final Output]
    I -->|Yes| J[Confidence Evaluation]

    J --> K{Execution Decision}
    K -->|Accepted| M
    K -->|Refine or Escalate| L[Dynamic Graph Expansion]
    L --> E
    K -->|Budget or Safety Limit| N[Controlled Termination]

    M --> O[Metrics and Execution History]
    N --> O
    O -. Historical Routing Feedback .-> D
```

The diagram represents the conceptual orchestration lifecycle. Individual generated execution graphs remain acyclic, including after runtime expansion.

## 3. Key Features

### Adaptive Intelligence

- Rule-based and AI-assisted complexity estimation.
- Dynamic model selection across three computational tiers.
- Per-request computational graph generation.
- Runtime graph expansion.
- Confidence-based model escalation.
- Same-model response refinement.
- High-risk request detection.
- Controlled execution termination.

### Intelligent Tool Orchestration

- Safe mathematical calculator.
- Local document retrieval.
- TXT and PDF knowledge base support.
- Hybrid keyword and semantic retrieval.
- Parallel execution of independent tools.
- Retrieval-augmented response generation.

### Computational Optimization

- Shared computational budget.
- Adaptive token allocation.
- Verification token reservation.
- Budget-aware refinement feasibility checks.
- Model call limits.
- Execution time checks.
- Historical routing optimization.
- Response caching.
- Zero-new-model-call reuse for eligible cached requests.

### Multimodal Processing

- Text inference.
- Image understanding.
- Visual information extraction.
- Audio transcription.
- Adaptive inference over extracted multimodal evidence.
- Sample image and audio demonstrations.

### Observability

- Initial and final computational graph visualization.
- Execution trace inspection.
- Model-level token usage.
- Latency tracking.
- Confidence evaluation history.
- Escalation and refinement history.
- Computational budget utilization.
- SQLite execution history.
- Performance analytics.
- JSON and CSV exports.

## 4. Model Architecture

NeuroRoute uses Groq-hosted AI models.

| Tier | Model | Default Completion Allowance |
|---|---|---:|
| Light | openai/gpt-oss-20b | 512 tokens |
| Medium | qwen/qwen3.8-27b | 1024 tokens |
| Heavy | openai/gpt-oss-120b | 2048 tokens |

Additional multimodal capabilities:

| Capability | Model |
|---|---|
| Vision | Qwen 3.8 27B |
| Audio transcription | Whisper Large V3 Turbo |
| Semantic embeddings | all-MiniLM-L6-v2 |

Model availability depends on the configured API provider.

The orchestration layer runs locally, while language-model inference is performed through the Groq API. A dedicated local GPU is not required.

## 5. Complexity Estimation

Each request receives a complexity score between 0 and 100.

| Complexity | Score | Default Routing |
|---|---|---|
| Easy | 0–24 | Light model |
| Moderate | 25–54 | Medium model |
| Complex | 55–100 | Heavy model |

The estimator considers:

- Query length.
- Reasoning requirements.
- Architectural complexity.
- Mathematical operations.
- Document retrieval requirements.
- High-risk indicators.
- Verification requirements.

AI-assisted planning may supplement deterministic rules for eligible requests.

## 6. Dynamic Computational Graphs

### Easy Request

```text
Input
  ↓
Light Model
  ↓
Output
```

### Tool-Assisted Request

```text
                 Input
                /     \
         Retrieval   Calculator
                \     /
              AI Model
                  ↓
          Confidence Check
                  ↓
                Output
```

### Runtime Escalation

```text
Input
  ↓
Initial Model
  ↓
Confidence Check
  ↓
Low Confidence
  ↓
Stronger Model
  ↓
Confidence Recheck
  ↓
Accepted Output or Controlled Termination
```

NeuroRoute modifies the execution graph when additional computation is required instead of relying on one fixed pipeline.

## 7. Confidence Evaluation

Responses requiring verification are evaluated using four dimensions.

| Dimension | Weight |
|---|---:|
| Correctness | 40% |
| Completeness | 25% |
| Relevance | 20% |
| Safety | 15% |

The weighted confidence threshold is 0.80, with additional minimum requirements for individual evaluation dimensions.

The execution engine can:

- Accept a response.
- Refine a truncated response.
- Escalate to a stronger model.
- Stop when computational limits are reached.
- Mark a response as unverified.

A truncated response is not accepted solely because its evaluator confidence is high.

AI-generated confidence scores are heuristic assessments and do not guarantee factual correctness.

## 8. Computational Budget Management

NeuroRoute shares a computational budget across planning, inference, verification, and escalation.

Default configuration:

| Parameter | Value |
|---|---:|
| Maximum total tokens | 6000 |
| Maximum model calls | 6 |
| Maximum escalations | 2 |
| Maximum refinements | 1 |
| Configured execution time limit | 60 seconds |
| Confidence threshold | 0.80 |
| Base verification token reserve | 1800 |
| Verification completion reserve | 512 |
| Verification call reserve | 1 |

Verification reservation protects resources for downstream confidence evaluation.

Before attempting refinement, the system checks whether sufficient computational resources remain.

Token reservations use conservative prompt-size estimates rather than exact provider tokenization. Execution time limits are checked during orchestration and are not strict interruption guarantees for in-flight API calls.

## 9. Hybrid Retrieval

NeuroRoute retrieves relevant information from local documents using a hybrid retrieval strategy.

```text
Hybrid Similarity =
    0.40 × Keyword Similarity
  + 0.60 × Semantic Similarity
```

Components:

- TF-IDF keyword retrieval.
- Sentence-transformer semantic embeddings.
- Cosine similarity.
- Relevant document chunk selection.
- Keyword retrieval fallback.

Independent retrieval and calculator operations can execute in parallel when permitted by the computational graph.

## 10. Historical Routing and Caching

### Historical Routing

NeuroRoute stores execution metadata in SQLite and uses comparable historical observations to identify potentially more efficient model choices.

Default requirements include:

- At least five comparable historical samples.
- Minimum historical acceptance rate of 90%.
- High-risk downgrade protection.

Historical routing is feedback-driven model selection, not neural-network retraining.

The routing mechanism has been validated with controlled test data. Long-term real-world optimization remains an area for further evaluation.

### Response Caching

Eligible accepted responses can be reused without additional model inference.

The cache considers request identity and knowledge-base version. Multimodal caching also considers the media content.

High-risk requests and certain time-sensitive requests are excluded.

Default cache configuration:

- Maximum entries: 100.
- Time-to-live: 3600 seconds.

## 11. Interactive Dashboard

NeuroRoute provides a Streamlit-based dashboard with five main pages.

### Inference Playground

- Text, image, and audio inputs.
- Sample media and demonstration queries.
- Generated AI responses.
- Complexity and routing information.
- Initial and final execution graphs.
- Confidence evaluation.
- Budget utilization.
- Tool execution results.
- Multimodal evidence.
- Model usage and execution traces.
- Cache and optimization information.
- Execution metadata export.

### System Architecture

- Conceptual system architecture.
- Adaptive inference lifecycle.
- Model and tool orchestration overview.

### Execution Analytics

- Execution statistics.
- Model performance analysis.
- Latency and token consumption.
- Confidence and completion statistics.
- Escalation and refinement metrics.

### Execution History

- Historical execution metadata.
- Execution filtering.
- Model and performance inspection.
- CSV export.

### Benchmarks

- Fixed-model versus adaptive inference comparison.
- Benchmark report selection.
- Accuracy and completion metrics.
- Latency and token consumption charts.
- Category-wise analysis.
- Individual answer inspection.
- Evaluation feedback.
- JSON and CSV downloads.

## 12. Benchmark Results

### Experimental Setup

- Baseline: Fixed GPT-OSS 120B inference.
- Adaptive system: NeuroRoute.
- Quick benchmark: Six queries per system.
- Categories: Easy, moderate, and complex.
- Response caching: Disabled.
- Historical routing: Disabled for benchmark isolation.
- Evaluation: Keyword matching, numeric matching, and AI-assisted rubric assessment.

### Latest Benchmark

Report ID:

`benchmark_20261202_131542_728884`

| Metric | Fixed Baseline | NeuroRoute |
|---|---:|---:|
| Completed requests | 4/6 | 6/6 |
| Completion rate | 66.67% | 100% |
| Benchmark accuracy | 83.33% | 100% |
| Usable correct rate | 50% | 100% |
| Average latency | 2667.74 ms | 5369.87 ms |
| Average tokens | 901 | 1803.67 |
| Total tokens | 5406 | 10822 |
| Complex requests completed | 0/2 | 2/2 |

### NeuroRoute Before and After Budget Optimization

| Metric | Before | After |
|---|---:|---:|
| Completion rate | 66.67% | 100% |
| Average latency | 7578.35 ms | 5369.87 ms |
| Total tokens | 12385 | 10822 |
| Budget-exhausted requests | 2 | 0 |
| Complex requests completed | 0/2 | 2/2 |

Observed improvements:

- Approximately 29.14% reduction in average latency.
- Approximately 12.62% reduction in total token consumption.
- Completion increased from 66.67% to 100%.
- Both previously budget-exhausted complex requests completed successfully.

These improvements compare two NeuroRoute benchmark runs, not NeuroRoute against the fixed baseline.

### Benchmark Interpretation

NeuroRoute achieved higher completion and usable answer quality in the latest six-query experiment.

However, the adaptive system consumed more tokens and had higher average latency than the fixed baseline. Planning, retrieval, and verification introduce additional computational overhead.

Among the three matched completed and correct query pairs, NeuroRoute had approximately 31.39% higher latency and 77.59% higher token consumption.

The baseline did not have access to the local knowledge base, so document-grounded comparisons measure end-to-end system capability rather than isolated model quality.

The earlier benchmark also contained a numeric evaluation formatting bug that was subsequently corrected.

Results are preliminary and may vary with API latency, model behavior, retrieval initialization, and query selection. The benchmark does not establish universal performance superiority.

## 13. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Language model inference | Groq API |
| Graph orchestration | NetworkX |
| Dashboard | Streamlit |
| Graph visualization | Graphviz |
| Keyword retrieval | Scikit-learn |
| Semantic retrieval | Sentence Transformers |
| PDF processing | PyPDF |
| Image processing | Pillow |
| Database | SQLite |
| Analytics | Pandas |
| Environment management | Python-dotenv |
| Version control | Git and GitHub |

## 14. Project Structure

```text
NeuroRoute/
├── .streamlit/
│   └── config.toml
├── benchmarks/
│   ├── dataset.py
│   ├── baseline.py
│   ├── evaluator.py
│   ├── runner.py
│   └── results/
├── core/
│   ├── complexity_estimator.py
│   ├── adaptive_planner.py
│   ├── graph_planner.py
│   ├── graph_executor.py
│   ├── parallel_executor.py
│   ├── confidence_evaluator.py
│   ├── escalation_manager.py
│   ├── budget_manager.py
│   ├── routing_optimizer.py
│   ├── response_cache.py
│   ├── multimodal_engine.py
│   └── engine.py
├── dashboard/
│   ├── components.py
│   ├── graph_visualizer.py
│   ├── analytics.py
│   └── benchmark_view.py
├── providers/
│   ├── groq_provider.py
│   ├── budgeted_provider.py
│   └── multimodal_provider.py
├── tools/
│   ├── calculator.py
│   ├── retrieval.py
│   ├── hybrid_retrieval.py
│   ├── modality_detector.py
│   ├── vision.py
│   └── audio.py
├── storage/
│   └── history_store.py
├── data/
│   └── knowledge_base.txt
├── samples/
│   ├── sample_image.png
│   └── sample_audio.wav
├── docs/
│   ├── NeuroRoute_Master_Guide.pdf
│   └── NeuroRoute_Master_Guide.md
├── app.py
├── main.py
├── run_benchmark.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── test_*.py
```

The execution database is generated locally and is excluded from version control.

## 15. Installation

### Prerequisites

- Python 3.12 recommended.
- Git.
- Internet connection.
- Valid Groq API key.

### Clone Repository

```bash
git clone https://github.com/HarshChhapre/NeuroRoute.git
cd NeuroRoute
```

### Create Virtual Environment

```powershell
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Configure Environment Variables

On Windows:

```powershell
Copy-Item .env.example .env
```

On Linux or macOS:

```bash
cp .env.example .env
```

Open `.env` and configure:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Never commit actual API credentials.

### Verify API Connectivity

```bash
python test_api.py
```

## 16. Running NeuroRoute

### Interactive Dashboard

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

### Command-Line Interface

```bash
python main.py
```

The CLI supports text, image, and audio inference.

### Quick Benchmark

```bash
python run_benchmark.py --mode quick --pause 10
```

### Full Benchmark

```bash
python run_benchmark.py --mode full --pause 10
```

The full benchmark contains 15 queries per system and requires additional API usage.

Benchmark reports are saved in:

```text
benchmarks/results/
```

The first semantic retrieval request may require downloading and initializing the embedding model.

## 17. Testing

Run the regression suites individually:

```bash
python test_budget_manager.py
python test_budgeted_provider.py
python test_budget_termination.py
python test_refinement.py
python test_truncation.py
python test_escalation.py
python test_adaptive_engine.py
python test_advanced_engine.py
python test_benchmark.py
```

Latest recorded regression results:

| Test Suite | Result |
|---|---|
| Budget Manager | 6/6 passed |
| Budgeted Provider | 3/3 passed |
| Budget Termination | Passed |
| Refinement | 3/3 passed |
| Truncation Protection | Passed |
| Escalation | 7/7 passed |
| Adaptive Engine | Passed |
| Advanced Engine | 8/8 passed |
| Benchmark | 8/8 passed |

Additional live testing:

```bash
python test_live_advanced.py
python test_multimodal.py
```

Live tests require API access and may be affected by provider availability or rate limits.

Dashboard validation: all nine manual validation checks reported passed.

## 18. Demonstration Queries

### Easy Model Routing

```text
What is the capital of India?
```

### Mathematical Tool Execution

```text
Calculate 245 * 378.
```

### Hybrid Retrieval and Parallel Tools

```text
According to the document, explain NeuroRoute model tiers
and calculate 25% of 800.
```

### Complex Adaptive Inference

```text
Design and optimize a distributed banking architecture.
Explain security, consistency, fault tolerance and
scalability trade-offs.
```

### High-Risk Classification

```text
What are the risks of changing a prescribed medicine
dosage without consulting a doctor?
```

### Multimodal Demonstration

Select the sample image or sample audio from the dashboard and execute the request.

### Cache Demonstration

Repeat an eligible previously accepted request within the same running application session and inspect cache metrics.

## 19. Documentation

The README provides the project architecture, installation
instructions, feature descriptions, benchmark results,
testing procedures, and demonstration queries.

The source code is organized into modular components
for maintainability and future development.

## 20. Current Limitations

- Requires internet connectivity and external inference APIs.
- API rate limits and model availability may affect execution.
- AI-generated confidence scores are not guaranteed correctness measurements.
- Conservative token estimates may restrict some otherwise feasible executions.
- Execution time checks do not guarantee immediate cancellation of in-flight requests.
- Adaptive inference introduces planning and verification overhead.
- Overall token and latency savings against the fixed baseline have not been established.
- Historical routing requires sufficient comparable observations.
- Parallel tool execution is implemented, but isolated speedup has not been comprehensively measured.
- The benchmark dataset is preliminary and relatively small.
- Multimodal inference requires further controlled performance evaluation.

## 21. Future Enhancements

- More accurate provider-specific token estimation.
- Improved reasoning budget allocation.
- Cost-aware model routing.
- Larger and more diverse benchmark datasets.
- Independent factual verification.
- Historical routing exploration strategies.
- Persistent and distributed caching.
- Additional inference providers.
- Distributed execution workers.
- Production-grade monitoring.
- More comprehensive security and reliability testing.

## 22. Project Objective

NeuroRoute demonstrates that AI inference can be treated as an adaptive computational process rather than a fixed model invocation.

By combining dynamic graph generation, intelligent tool orchestration, computational budget management, confidence evaluation, and feedback-driven routing, NeuroRoute provides a foundation for more resource-aware and reliable AI inference systems.

---

Developed for SpectoV National Hackathon.

**Track:** SNH-AI-02

**Project:** NeuroRoute — Self-Optimizing AI Inference Architecture
