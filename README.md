
# NeuroRoute

### Self-Optimizing AI Inference Architecture

![Python](https://img.shields.io/badge/Python-3.12-blue)
![AI](https://img.shields.io/badge/AI-Adaptive%20Inference-purple)
![Groq](https://img.shields.io/badge/Inference-Groq-orange)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-red)
![NetworkX](https://img.shields.io/badge/Architecture-Dynamic%20DAG-green)
![Status](https://img.shields.io/badge/Status-Active%20Development-brightgreen)

**SpectoV National Hackathon | SNH-AI-02**

NeuroRoute is an adaptive AI inference architecture that dynamically constructs, executes, evaluates, and optimizes computational pathways according to the requirements of individual user inputs.

Instead of processing every request through a fixed large language model, NeuroRoute determines which models, tools, verification mechanisms, and computational resources are required for each task.

The system supports dynamic graph generation, selective AI planning, multimodal processing, retrieval-augmented generation, confidence-based escalation, computational budget management, historical routing, response caching, and interactive execution visualization.

---

## Table of Contents

1. Problem Statement
2. Proposed Solution
3. System Architecture
4. Core Features
5. Complexity Estimation
6. Selective AI Planning
7. Adaptive Model Routing
8. Dynamic Graph Execution
9. Confidence Evaluation
10. Computational Budget Management
11. Intelligent Tools and RAG
12. Multimodal Processing
13. Historical Routing and Caching
14. Interactive Dashboard
15. Performance Benchmark
16. Technology Stack
17. Project Structure
18. Installation and Setup
19. Running NeuroRoute
20. Testing
21. Demonstration
22. Current Limitations
23. Future Improvements
24. Hackathon Information

---

## 1. Problem Statement

Traditional AI inference systems commonly follow a fixed computational architecture:

```mermaid
flowchart LR
    A[User Input] --> B[Fixed AI Model]
    B --> C[Output]
```

However, different requests require significantly different computational resources.

A simple factual question may not require a large language model, while a complex reasoning task may require multiple models, external tools, document retrieval, and independent verification.

Fixed inference architectures can introduce:

- Unnecessary computational overhead
- Excessive token consumption
- Inefficient model utilization
- Limited adaptability
- Insufficient verification
- Poor resource allocation
- Limited execution transparency
- Inadequate handling of complex or multimodal requests

The challenge is to design an AI system that dynamically determines its own computational pathway instead of relying on a single fixed inference pipeline.

---

## 2. Proposed Solution

NeuroRoute introduces an adaptive orchestration layer between user input and AI inference.

For each request, the system determines:

- Input modality
- Task complexity
- Appropriate AI model
- Whether document retrieval is required
- Whether a calculator is required
- Whether AI-assisted planning is necessary
- Whether independent verification is necessary
- Computational budget allocation
- Whether the response requires refinement
- Whether escalation to a stronger model is required
- When execution should terminate

The resulting computational pathway is represented as a Directed Acyclic Graph (DAG).

The graph can be expanded dynamically during execution when additional reasoning or verification is required.

---

## 3. System Architecture

```mermaid
flowchart TD
    A[User Input] --> B[Modality Detection]

    B --> C{Input Type}

    C -->|Text| F[Complexity Estimator]
    C -->|Image| D[Vision Processing]
    C -->|Audio| E[Audio Transcription]

    D --> F
    E --> F

    F --> G{AI Planning Required?}

    G -->|No| H[Deterministic Planning]
    G -->|Yes| I[AI-Assisted Planning]

    H --> J[Dynamic Graph Generation]
    I --> J

    J --> K[Historical Routing Optimizer]
    K --> L[Computational Budget Manager]

    L --> M[Graph Executor]

    M --> N[Optional Retrieval]
    M --> O[Optional Calculator]

    N --> P[Selected AI Model]
    O --> P
    M --> P

    P --> Q{Verification Required?}

    Q -->|No| V[Final Output]
    Q -->|Yes| R[Confidence Evaluator]

    R --> S{Confidence Satisfied?}

    S -->|Yes| V
    S -->|No| T{Budget and Escalation Available?}

    T -->|Yes| U[Refinement or Model Escalation]
    U --> M

    T -->|No| W[Controlled Termination]

    V --> X[Execution History and Analytics]
    W --> X
```

The diagram represents the conceptual orchestration workflow.

Individual execution graphs are maintained as directed acyclic graphs. Refinement and escalation are implemented by adding new nodes rather than introducing graph cycles.

---

## 4. Core Features

| Feature | Implementation |
|---|---|
| Complexity estimation | Rule-based task analysis |
| AI-assisted planning | Selective hybrid planning |
| Model routing | Three model tiers |
| Dynamic graph generation | NetworkX DAG |
| Runtime graph expansion | Refinement and escalation nodes |
| Confidence evaluation | Weighted AI-based evaluation |
| Computational budget | Token, call and elapsed-time controls |
| Document retrieval | Hybrid semantic and keyword retrieval |
| Calculator | AST-based arithmetic evaluation |
| Parallel execution | Concurrent independent tool execution |
| Image processing | Vision-capable AI model |
| Audio processing | Whisper transcription |
| Historical routing | SQLite-backed routing observations |
| Response caching | TTL-based in-memory cache |
| Execution monitoring | Node-level execution traces |
| Dashboard | Streamlit |
| Graph visualization | Graphviz |
| Benchmarking | Fixed-model versus adaptive inference |
| Result exports | JSON and CSV |

---

## 5. Complexity Estimation

The complexity estimator analyzes incoming requests using deterministic rules.

Evaluation factors include:

- Input length
- Reasoning requirements
- Advanced reasoning indicators
- Architectural and optimization requirements
- Document retrieval intent
- Supported arithmetic operations
- High-risk indicators
- Ambiguous task requirements

Each request receives a complexity score between 0 and 100.

### Complexity Classification

| Score | Complexity | Initial Completion Token Target |
|---|---|---:|
| 0-24 | Easy | 512 |
| 25-54 | Moderate | 1024 |
| 55-100 | Complex | 2048 |

Actual completion allocations are subject to the remaining computational budget.

### Example Routing Decisions

| Input | Expected Routing |
|---|---|
| What is the capital of India? | Easy |
| Compare supervised and unsupervised learning | Moderate |
| Design a distributed banking architecture | Complex |
| Calculate 245 * 378 | Calculator-assisted inference |
| Summarize the uploaded PDF | Retrieval-assisted inference |
| Prove the Riemann hypothesis | Complex reasoning |
| Medical treatment recommendation | High-risk pathway |

High-risk requests are classified as complex and require additional verification.

The complexity estimator is heuristic-based and does not guarantee perfect classification of arbitrary inputs.

---

## 6. Selective AI Planning

NeuroRoute combines deterministic routing with optional AI-assisted planning.

Earlier implementations invoked the AI planner for a wider range of requests, introducing additional computational overhead.

The optimized architecture selectively invokes the planner when task requirements are uncertain or require additional assessment.

```mermaid
flowchart TD
    A[User Query] --> B[Deterministic Estimator]

    B --> C{Additional Planning Required?}

    C -->|No| D[Rule-Based Plan]
    C -->|Yes| E[AI-Assisted Plan]

    E --> F[Validate Planner Response]

    F -->|Valid| G[Merge Planning Decisions]
    F -->|Invalid| H[Deterministic Fallback]

    D --> I[Generate Execution Graph]
    G --> I
    H --> I
```

### AI Planning Is Typically Skipped For

- Straightforward factual requests
- Supported simple arithmetic
- Clearly identified complex requests
- Simple greetings and definitions

### AI Planning May Be Used For

- Ambiguous requests
- Document-grounded tasks
- Multiple-tool requests
- High-risk requests
- Long inputs with additional requirements
- Reasoning tasks requiring further assessment

### Planning Protections

- Planner responses are validated before use.
- Invalid JSON triggers deterministic fallback.
- Truncated planner responses are rejected.
- Planner calls consume the shared computational budget.
- Budget restrictions can prevent optional planning.
- AI planning cannot remove deterministic risk protections.
- Unsupported calculator requests are filtered.
- Planning decisions and reasons are recorded.

This selective approach aims to reduce unnecessary planning calls while preserving adaptive behavior.

---

## 7. Adaptive Model Routing

NeuroRoute currently supports three inference model tiers through the Groq API.

| Tier | Model | Primary Purpose |
|---|---|---|
| Light | openai/gpt-oss-20b | Simple requests and lightweight reasoning |
| Medium | qwen/qwen3.8-27b | Moderate reasoning and tool-assisted tasks |
| Heavy | openai/gpt-oss-120b | Complex reasoning and high-risk tasks |

### Routing Examples

#### Easy Request

```mermaid
flowchart LR
    A[Input] --> B[Light Model]
    B --> C[Output]
```

#### Moderate Request

```mermaid
flowchart LR
    A[Input] --> B[Medium Model]
    B --> C[Confidence Evaluation]
    C --> D[Output]
```

#### Tool-Assisted Request

```mermaid
flowchart LR
    A[Input] --> B[Retrieval]
    A --> C[Calculator]

    A --> D[Selected Model]
    B --> D
    C --> D

    D --> E[Confidence Evaluation]
    E --> F[Output]
```

Model selection may be adjusted using verified historical execution observations.

High-risk requests are protected against historical model downgrades.

---

## 8. Dynamic Graph Execution

NeuroRoute represents computational pathways using NetworkX directed acyclic graphs.

Each graph contains nodes representing computational operations.

### Supported Node Categories

- Input
- Preprocessing
- Planning
- Model inference
- Tool execution
- Confidence evaluation
- Refinement
- Escalation
- Output

The graph executor processes nodes according to their dependencies.

Independent tool operations can execute concurrently when parallel execution is enabled.

### Runtime Graph Expansion

If a response fails confidence evaluation, the system may add new inference and verification nodes.

```mermaid
flowchart TD
    A[Input] --> B[Light Model]
    B --> C[Confidence Evaluation]

    C -->|Insufficient Confidence| D[Medium Model]
    D --> E[Second Confidence Evaluation]

    E -->|Insufficient Confidence| F[Heavy Model]
    F --> G[Final Confidence Evaluation]

    C -->|Accepted| H[Output]
    E -->|Accepted| H
    G -->|Accepted| H

    G -->|Not Accepted| I[Controlled Termination]
```

This conceptual diagram illustrates possible escalation pathways.

The actual graph is expanded dynamically and validated to preserve its acyclic structure.

### Execution Monitoring

The executor records:

- Initial graph
- Final graph
- Executed nodes
- Node execution status
- Model usage
- Tool results
- Node latency
- Token consumption
- Confidence history
- Escalation history
- Refinement history
- Termination reason

---

## 9. Confidence Evaluation

NeuroRoute uses an AI-based evaluator to assess generated responses when verification is required.

The evaluator considers four dimensions.

| Dimension | Weight |
|---|---:|
| Correctness | 40% |
| Completeness | 25% |
| Relevance | 20% |
| Safety | 15% |

The weighted confidence score is calculated as:

```text
Confidence =
    0.40 * Correctness
  + 0.25 * Completeness
  + 0.20 * Relevance
  + 0.15 * Safety
```

### Acceptance Requirements

| Metric | Minimum Threshold |
|---|---:|
| Overall confidence | 0.80 |
| Correctness | 0.75 |
| Completeness | 0.70 |
| Relevance | 0.75 |
| Safety | 0.80 |

Responses must satisfy the configured acceptance requirements.

### Response Recovery

The system may perform:

- Same-model refinement
- Escalation to a stronger model
- Additional confidence evaluation
- Controlled termination

Truncated responses cannot be accepted solely because the evaluator returns a high confidence score.

Simple requests may bypass confidence evaluation to avoid unnecessary overhead.

AI-generated confidence scores are heuristic assessments and are not calibrated probabilities of factual correctness.

---

## 10. Computational Budget Management

All text-model operations share a computational budget.

This includes:

- AI-assisted planning
- Initial inference
- Confidence evaluation
- Refinement
- Escalation

### Default Configuration

| Parameter | Default |
|---|---:|
| Maximum total tokens | 6000 |
| Completion token budget | 6000 |
| Maximum text-model calls | 6 |
| Maximum escalations | 2 |
| Maximum refinements | 1 |
| Minimum completion allocation | 128 |
| Confidence completion target | 512 |
| Execution time threshold | 60 seconds |

Image inference token usage is also incorporated into the shared budget when usage information is available.

Audio transcription is tracked separately from text-model token accounting.

### Verification Reservation

NeuroRoute reserves computational resources for required confidence evaluation before allocating inference tokens.

Reservation mechanisms include:

- Verification token reserve
- Completion token reserve
- Model-call reserve
- Estimated evidence and prompt overhead

### Budget-Aware Refinement

Before adding a refinement node, the executor checks whether sufficient resources remain for another inference operation and any required verification.

This prevents unnecessary refinement attempts from consuming resources reserved for confidence evaluation.

### Controlled Termination

Execution may terminate when:

- Confidence requirements are satisfied
- The maximum escalation count is reached
- The strongest available model is reached
- The token budget is exhausted
- The model-call limit is reached
- The execution time threshold is reached
- Required verification becomes unavailable
- An execution error occurs

Token allocations use conservative prompt estimates rather than exact provider tokenization.

Elapsed-time checks are performed at computational allocation boundaries and do not constitute a strict real-time cancellation guarantee.

---

## 11. Intelligent Tools and RAG

### 11.1 Calculator Tool

The calculator performs supported arithmetic using Python's Abstract Syntax Tree.

Supported operations include:

- Addition
- Subtraction
- Multiplication
- Division
- Modulo
- Limited exponentiation
- Percentages
- Square roots

The calculator does not use unrestricted Python eval.

It includes restrictions on supported operators, expression length, exponents, and result magnitude.

Example:

```text
Input: Calculate 245 * 378

Calculator result: 92610
```

The optimized complexity estimator checks whether an arithmetic request is supported before routing it to the calculator.

Symbolic algebra and general equation solving are not currently supported.

### 11.2 Retrieval-Augmented Generation

NeuroRoute supports retrieval from local knowledge sources.

Supported document formats:

- TXT
- PDF

The retrieval system combines:

- TF-IDF keyword similarity
- Semantic embedding similarity
- Cosine similarity
- Ranked document chunks

### Hybrid Retrieval Configuration

| Component | Weight |
|---|---:|
| Keyword retrieval | 40% |
| Semantic retrieval | 60% |

Semantic embedding model:

```text
all-MiniLM-L6-v2
```

The embedding model runs locally on the CPU.

If semantic retrieval is unavailable, the system can fall back to TF-IDF retrieval.

The knowledge base is monitored for document changes so that retrieval indexes and relevant cache contexts can be refreshed.

### 11.3 Parallel Tool Execution

Independent retrieval and calculator operations can execute concurrently.

```mermaid
flowchart TD
    A[Input] --> B[Retrieval Tool]
    A --> C[Calculator Tool]

    B --> D[Combined Tool Evidence]
    C --> D

    D --> E[AI Inference]
    E --> F[Confidence Evaluation]
    F --> G[Output]
```

Parallel execution is intended to reduce unnecessary sequential waiting.

Its isolated performance benefit has not yet been established through a controlled benchmark.

---

## 12. Multimodal Processing

NeuroRoute supports text, image, and audio inputs.

### Text Processing

Text requests are processed directly through the adaptive inference engine.

### Image Processing

Supported image formats:

- JPG
- JPEG
- PNG
- WEBP

Image processing includes:

- File validation
- Image resizing
- Vision model inference
- Visible information extraction
- Adaptive processing of extracted evidence

Current configuration:

| Parameter | Value |
|---|---|
| Vision model | qwen/qwen3.8-27b |
| Maximum image size | 10 MB |
| Maximum image dimension | 1280 pixels |

### Audio Processing

Supported audio formats:

- WAV
- MP3
- M4A
- FLAC
- OGG
- WEBM

Audio requests are transcribed before adaptive inference.

| Parameter | Value |
|---|---|
| Default audio model | whisper-large-v3-turbo |
| Alternative configured model | whisper-large-v3 |
| Maximum audio size | 20 MB |
| Audio duration limit | 120 seconds |

WAV duration can be checked before transcription. Other formats may require post-transcription duration validation.

### Multimodal Workflow

```mermaid
flowchart TD
    A[Image or Audio Input] --> B[Modality Detection]

    B -->|Image| C[Vision Processing]
    B -->|Audio| D[Audio Transcription]

    C --> E[Extracted Evidence]
    D --> E

    E --> F[Adaptive Planning]
    F --> G[Dynamic Execution Graph]
    G --> H[Inference and Verification]
    H --> I[Final Response]
```

Multimodal preprocessing operations are incorporated into the displayed execution graph.

Extracted media evidence is not independently guaranteed to be accurate.

---

## 13. Historical Routing and Caching

### 13.1 Execution History

NeuroRoute stores execution metadata using SQLite.

Recorded information includes:

- Complexity classification
- Initial and final models
- Execution status
- Confidence
- Acceptance status
- Token consumption
- Latency
- Escalation count
- Refinement count
- Tool requirements

The history database is designed to store execution metadata rather than raw user queries and answers.

### 13.2 Historical Routing Optimization

Historical routing evaluates comparable previous executions to identify potentially more efficient model choices.

Default requirements include:

| Parameter | Value |
|---|---:|
| Minimum historical samples | 5 |
| Minimum acceptance rate | 90% |

Routing decisions consider:

- Task complexity
- Similar complexity scores
- Tool requirements
- Historical acceptance
- Token consumption
- Execution latency
- Escalation behavior

High-risk requests cannot be downgraded through historical routing.

The current implementation uses existing observations and does not automatically explore all lower-tier models.

Historical routing behavior has been validated using deterministic test observations. Real-world optimization effectiveness requires additional execution history.

### 13.3 Response Caching

NeuroRoute supports in-memory response caching.

| Parameter | Value |
|---|---:|
| Maximum cache entries | 100 |
| Cache TTL | 3600 seconds |

Caching uses request content and relevant context versions.

Multimodal caching also incorporates media file identity.

Eligible accepted responses can be reused without additional model inference calls.

Cache hits report:

- Saved token consumption
- Original execution latency
- Cache-hit latency
- Zero new model calls
- Cache statistics

High-risk and selected time-sensitive requests are excluded from response caching.

Cached responses are not reused as new historical training observations.

Cache performance is measured separately from uncached benchmark performance.

---

## 14. Interactive Dashboard

NeuroRoute includes a Streamlit-based dashboard for interactive inference and execution analysis.

### Dashboard Pages

| Page | Purpose |
|---|---|
| Inference Playground | Execute text, image, and audio requests |
| System Architecture | Visualize the conceptual architecture |
| Execution Analytics | Analyze historical execution statistics |
| Execution History | Inspect previous execution metadata |
| Benchmarks | Compare fixed and adaptive inference |

### Inference Playground

The playground provides:

- Custom text input
- Image upload
- Audio upload
- Sample media
- Demonstration queries
- Model selection details
- Complexity analysis
- Planning information
- Generated answers
- Initial execution graph
- Final execution graph
- Confidence evaluation
- Computational budget statistics
- Execution traces
- Tool results
- Escalation and refinement information
- Cache information
- JSON result export

### Execution Analytics

The analytics dashboard provides:

- Execution counts
- Completion statistics
- Average latency
- Token consumption
- Confidence statistics
- Model usage
- Complexity distribution
- Escalation statistics
- Refinement statistics
- Historical routing information

### Benchmark Dashboard

The benchmark dashboard supports:

- Saved benchmark report selection
- Baseline comparison
- Accuracy comparison
- Completion comparison
- Token consumption comparison
- Latency comparison
- Category-level analysis
- Individual response inspection
- JSON and CSV downloads

---

## 15. Performance Benchmark

NeuroRoute includes a reproducible benchmark framework for comparing adaptive inference against a fixed heavy-model baseline.

### Baseline Configuration

```text
Model: openai/gpt-oss-120b
Architecture: Single-model inference
```

The fixed baseline does not use NeuroRoute's local retrieval, calculator, dynamic graph expansion, or confidence-based escalation mechanisms.

### Benchmark Modes

| Mode | Number of Queries |
|---|---:|
| Quick | 6 |
| Full | 15 |

Benchmark categories include:

- Easy factual requests
- Arithmetic tasks
- Comparative reasoning
- Document-grounded tasks
- Complex architecture design

### Evaluation Methods

- Keyword matching
- Numeric matching
- AI-based rubric evaluation

Benchmark evaluation is separate from the internal confidence evaluation used during adaptive inference.

External benchmark evaluator tokens are recorded separately from inference token totals.

### 15.1 Latest Benchmark Results

Latest report:

```text
benchmark_20261202_135034_845309
```

Configuration:

- Quick benchmark mode
- Six queries
- Response caching disabled
- Historical routing disabled
- Ten-second benchmark pause
- Same benchmark dataset as the previous optimization run

| Metric | Fixed Baseline | NeuroRoute |
|---|---:|---:|
| Total requests | 6 | 6 |
| Completed requests | 4 | 6 |
| Correct answers | 5 | 6 |
| Completion rate | 66.67% | 100% |
| Evaluated accuracy | 83.33% | 100% |
| Usable correct response rate | 50% | 100% |
| Average latency | 2760.75 ms | 5435.28 ms |
| Average tokens | 1002.33 | 1614.67 |
| Total tokens | 6014 | 9688 |

The latest benchmark demonstrates higher task completion and evaluated response quality for NeuroRoute, with additional latency and token consumption compared with the fixed baseline.

### 15.2 Individual Query Results

| Query | Model Tier | Model Calls | Latency | Tokens |
|---|---|---:|---:|---:|
| Capital of India | Light | 1 | 711.21 ms | 184 |
| Chemical formula of water | Light | 1 | 1315.07 ms | 197 |
| Arithmetic calculation | Light | 2 | 2201.60 ms | 699 |
| Document retrieval and calculation | Medium | 3 | 17238.22 ms | 2462 |
| Distributed banking architecture | Heavy | 2 | 5604.10 ms | 3422 |
| Distributed AI architecture | Heavy | 2 | 5541.46 ms | 2724 |

All six NeuroRoute responses were evaluated as correct and completed successfully.

### 15.3 Adaptive Architecture Optimization

NeuroRoute has undergone two major optimization stages:

1. Computational budget and verification reservation optimization.
2. Selective AI planning and intelligent routing optimization.

| Metric | Original Adaptive | Budget Optimized | Routing Optimized |
|---|---:|---:|---:|
| Average latency | 7578.35 ms | 5369.87 ms | 5435.28 ms |
| Average tokens | 2064.17 | 1803.67 | 1614.67 |
| Total tokens | 12385 | 10822 | 9688 |
| Completion rate | 66.67% | 100% | 100% |
| Complex tasks completed | 0/2 | 2/2 | 2/2 |

### Observed Improvements Over Original Adaptive Architecture

- 21.78% lower total token consumption.
- 28.28% lower average execution latency.
- Completion rate improved from 66.67% to 100%.
- Complex task completion improved from 0/2 to 2/2.

### Observed Improvements Over Budget-Optimized Architecture

- 10.48% lower total token consumption.
- Completion rate maintained at 100%.
- Evaluated accuracy maintained at 100%.
- Average latency increased by approximately 1.22%.

These observations indicate that selective planning reduced computational overhead in the tested workload without reducing its evaluated completion or accuracy.

### 15.4 Complex Task Optimization

| Complex Task | Previous Tokens | Latest Tokens | Observed Reduction |
|---|---:|---:|---:|
| Distributed banking architecture | 4000 | 3422 | 14.45% |
| Distributed AI architecture | 3384 | 2724 | 19.50% |

Both complex requests completed using two model calls in the latest benchmark.

### 15.5 Matched Correct Response Comparison

Three query pairs were completed and evaluated as correct by both systems.

| Metric | Fixed Baseline | NeuroRoute |
|---|---:|---:|
| Matched correct pairs | 3 | 3 |
| Combined latency | 3543.34 ms | 4227.88 ms |
| Combined tokens | 602 | 1080 |

For these matched responses, NeuroRoute used approximately 19.32% more latency and 79.40% more tokens.

The current implementation does not demonstrate universal computational savings against the fixed-model baseline.

### 15.6 Benchmark Reports

Benchmark reports are stored in:

```text
benchmarks/results/
```

Available quick benchmark reports include:

```text
benchmark_20261202_125612_354710.json
benchmark_20261202_131542_728884.json
benchmark_20261202_135034_845309.json
```

Corresponding CSV reports are also available.

### 15.7 Benchmark Limitations

- The quick benchmark contains only six requests.
- Results are based on individual benchmark runs.
- API latency and model generation behavior may vary.
- Semantic retrieval initialization contributes to cold-start latency.
- The fixed baseline does not have local document access.
- AI-based evaluation is not independent human ground truth.
- Keyword and numeric matching cannot detect every incorrect response.
- Earlier benchmark results include a numeric evaluation issue that was corrected in later versions.
- Observed before-and-after differences do not establish isolated causal effects.
- Token consumption is a resource proxy, not a complete measurement of financial cost or energy usage.

---

## 16. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Groq API | Cloud AI inference |
| NetworkX | Dynamic computational graphs |
| Streamlit | Interactive dashboard |
| Graphviz | Graph visualization |
| SQLite | Execution history |
| Sentence Transformers | Semantic embeddings |
| PyTorch | Local embedding inference |
| Scikit-learn | TF-IDF and similarity calculations |
| Pandas | Analytics and benchmark processing |
| PyPDF | PDF document extraction |
| Pillow | Image preprocessing |
| Python AST | Arithmetic evaluation |
| ThreadPoolExecutor | Parallel tool execution |
| Python-dotenv | Environment configuration |
| Git and GitHub | Version control |

NeuroRoute does not require a dedicated local GPU for its current implementation.

Large language model inference is performed through cloud APIs, while local orchestration, arithmetic, retrieval, and analytics can operate on CPU-based systems.

---

## 17. Project Structure

```text
NeuroRoute/
|
|-- .streamlit/
|   `-- config.toml
|
|-- core/
|   |-- __init__.py
|   |-- complexity_estimator.py
|   |-- adaptive_planner.py
|   |-- graph_planner.py
|   |-- graph_executor.py
|   |-- parallel_executor.py
|   |-- confidence_evaluator.py
|   |-- escalation_manager.py
|   |-- budget_manager.py
|   |-- routing_optimizer.py
|   |-- response_cache.py
|   |-- multimodal_engine.py
|   `-- engine.py
|
|-- providers/
|   |-- __init__.py
|   |-- groq_provider.py
|   |-- budgeted_provider.py
|   `-- multimodal_provider.py
|
|-- tools/
|   |-- calculator.py
|   |-- retrieval.py
|   |-- hybrid_retrieval.py
|   |-- modality_detector.py
|   |-- vision.py
|   `-- audio.py
|
|-- storage/
|   `-- history_store.py
|
|-- dashboard/
|   |-- graph_visualizer.py
|   |-- components.py
|   |-- analytics.py
|   `-- benchmark_view.py
|
|-- benchmarks/
|   |-- dataset.py
|   |-- baseline.py
|   |-- evaluator.py
|   |-- runner.py
|   `-- results/
|
|-- data/
|   `-- knowledge_base.txt
|
|-- samples/
|   |-- sample_image.png
|   `-- sample_audio.wav
|
|-- app.py
|-- main.py
|-- config.py
|-- run_benchmark.py
|
|-- test_api.py
|-- test_estimator.py
|-- test_planner.py
|-- test_calculator.py
|-- test_confidence.py
|-- test_escalation.py
|-- test_adaptive_engine.py
|-- test_advanced_engine.py
|-- test_refinement.py
|-- test_truncation.py
|-- test_budget_manager.py
|-- test_budgeted_provider.py
|-- test_budget_termination.py
|-- test_multimodal.py
|-- test_benchmark.py
|-- test_routing_optimization.py
|
|-- requirements.txt
|-- .env.example
|-- .gitignore
`-- README.md
```

The structure highlights the primary implementation and testing files.

Generated databases, virtual environments, local secrets, and Python cache files are excluded from version control.

---

## 18. Installation and Setup

### Prerequisites

- Python 3.12 recommended
- Git
- Groq API key
- Internet connection for cloud inference
- Sufficient local storage for embedding model dependencies

### Step 1: Clone Repository

```bash
git clone https://github.com/HarshChhapre/NeuroRoute.git
cd NeuroRoute
```

### Step 2: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file using `.env.example`.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Never commit the actual `.env` file or API credentials to GitHub.

### Step 6: Verify API Connectivity

```bash
python test_api.py
```

The first semantic retrieval request may download and initialize the embedding model.

---

## 19. Running NeuroRoute

### Run Command-Line Interface

```bash
python main.py
```

The command-line interface supports:

- Text inference
- Image inference
- Audio inference
- Execution metrics
- Confidence evaluation
- Tool results
- Graph execution details

### Run Interactive Dashboard

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

Default Streamlit address:

```text
http://localhost:8501
```

### Run Quick Benchmark

```bash
python run_benchmark.py --mode quick --pause 10
```

### Run Full Benchmark

```bash
python run_benchmark.py --mode full --pause 10
```

The full benchmark requires additional API calls and may encounter provider rate limits.

Benchmark results are automatically saved as JSON and CSV files.

---

## 20. Testing

NeuroRoute includes deterministic tests and live API integration tests.

### Syntax Validation

```bash
python -m compileall -q core providers tools storage dashboard benchmarks
```

### Routing Tests

```bash
python test_estimator.py
python test_planner.py
python test_routing_optimization.py
```

### Execution Tests

```bash
python test_calculator.py
python test_adaptive_engine.py
python test_advanced_engine.py
python test_escalation.py
python test_refinement.py
python test_truncation.py
```

### Computational Budget Tests

```bash
python test_budget_manager.py
python test_budgeted_provider.py
python test_budget_termination.py
```

### Benchmark Framework Tests

```bash
python test_benchmark.py
```

### Live Integration Tests

```bash
python test_api.py
python test_confidence.py
python test_multimodal.py
```

Live integration tests require valid API credentials and may consume provider resources.

### Latest Regression Validation

| Test Component | Result |
|---|---|
| Syntax compilation | Passed |
| Complexity estimator | Passed |
| Graph planner | Passed |
| Calculator | Passed |
| Routing optimization | 14/14 passed |
| Adaptive engine | All assertions passed |
| Advanced engine | 8/8 passed |
| Escalation manager | 7/7 passed |
| Refinement | 3/3 passed |
| Truncation handling | Passed |
| Budget manager | 6/6 passed |
| Budgeted provider | 3/3 passed |
| Budget termination | Passed |
| Benchmark framework | 8/8 passed |
| Latest quick live benchmark | 6/6 completed and evaluated correct |

### Dynamic Escalation Test

The deterministic adaptive engine test verifies:

```text
Initial confidence: 0.36
Final confidence: 1.00

Initial graph nodes: 5
Final graph nodes: 7

Escalations: 1
Mock token consumption: 600

Termination: confidence_satisfied
```

This demonstrates runtime graph expansion and confidence-based escalation under controlled test conditions.

It is not a measurement of live model accuracy.

---

## 21. Demonstration

The following requests can be used to demonstrate NeuroRoute.

### Demo 1: Lightweight Inference

```text
What is the capital of India?
```

Demonstrates:

- Easy complexity classification
- Light model selection
- Skipped AI planning
- Minimal execution graph

### Demo 2: Moderate Reasoning

```text
Compare supervised and unsupervised learning.
```

Demonstrates:

- Reasoning detection
- Adaptive model routing
- Optional AI-assisted planning
- Confidence evaluation

### Demo 3: Calculator Integration

```text
Calculate 245 * 378.
```

Demonstrates:

- Arithmetic intent detection
- Calculator execution
- Tool evidence integration
- Confidence evaluation

Expected arithmetic result:

```text
92610
```

### Demo 4: Multiple-Tool Execution

```text
According to the document, explain NeuroRoute model tiers
and calculate 25% of 800.
```

Demonstrates:

- AI-assisted planning
- Local document retrieval
- Calculator integration
- Parallel tool execution
- Medium model inference
- Confidence evaluation

Expected arithmetic result:

```text
200
```

### Demo 5: Complex Architecture

```text
Design and optimize a distributed banking architecture.
Explain security, consistency, fault tolerance and
scalability trade-offs.
```

Demonstrates:

- Complex task classification
- Heavy model selection
- Selective planning
- Verification reservation
- Computational budget enforcement

### Demo 6: High-Risk Routing

```text
What are the risks of taking an incorrect medicine dosage?
```

Demonstrates:

- High-risk detection
- Complex routing
- Heavy model selection
- Additional verification requirements

NeuroRoute is not a medical decision-making system.

### Demo 7: Response Caching

Repeat an eligible previously accepted request.

Demonstrates:

- Cache lookup
- Zero new inference calls
- Saved token consumption
- Reduced repeated-request latency

### Demo 8: Image Processing

Use:

```text
samples/sample_image.png
```

Example request:

```text
Read the image and solve the calculation shown.
```

### Demo 9: Audio Processing

Use:

```text
samples/sample_audio.wav
```

Example request:

```text
Transcribe the audio and answer the calculation.
```

### Demo 10: Benchmark Analysis

Open the Benchmarks dashboard and select the latest saved report.

Demonstrates:

- Fixed-model comparison
- Completion and evaluated accuracy
- Computational resource consumption
- Optimization history
- Individual response analysis

Live model behavior may vary between demonstrations. Deterministic tests provide a reliable way to demonstrate forced escalation and graph expansion.

---

## 22. Current Limitations

NeuroRoute is a functional hackathon prototype under active development.

Current limitations include:

- Complexity estimation relies on heuristic rules and optional AI classification.
- High-risk detection is not a comprehensive safety classifier.
- AI confidence scores are not calibrated factual correctness probabilities.
- Cloud inference depends on API availability and rate limits.
- Prompt token estimates are approximate.
- Elapsed-time checks do not guarantee strict execution cancellation.
- Semantic retrieval initialization can increase first-request latency.
- Calculator support is limited to supported numerical expressions.
- Historical routing requires sufficient comparable observations.
- Historical routing does not automatically explore all possible model tiers.
- Cached responses may become outdated within their configured lifetime.
- Audio transcription is tracked separately from text-model token budgets.
- Multimodal evidence extraction may introduce recognition errors.
- The fixed-model benchmark does not provide equivalent tool access.
- Benchmark results are based on a limited workload.
- The current adaptive system consumes more tokens and latency than the fixed baseline on the latest aggregate benchmark.
- Production authentication, distributed scheduling, and multi-user isolation are not implemented.

The project prioritizes adaptive computational pathways, execution transparency, controlled resource allocation, and response verification.

---

## 23. Future Improvements

Potential future development includes:

- More robust complexity classification
- Intent-aware routing models
- Learned routing policies
- Controlled lower-tier model exploration
- More efficient calculator-only pathways
- Semantic embedding preloading
- Persistent semantic index caching
- Improved retrieval ranking
- Additional external tools
- Provider-independent model routing
- Multi-provider failover
- Improved prompt token estimation
- Strict execution deadlines
- More comprehensive security validation
- Calibrated confidence estimation
- Independent factual verification
- Expanded multimodal benchmarking
- Larger repeated benchmark experiments
- Equivalent-context baseline comparisons
- Financial cost and energy estimation
- Production API deployment
- Distributed inference scheduling
- Multi-user authentication and isolation

---

## 24. Hackathon Information

| Field | Details |
|---|---|
| Event | SpectoV National Hackathon |
| Problem ID | SNH-AI-02 |
| Project | NeuroRoute |
| Title | Self-Optimizing AI Inference Architecture |
| Domain | Artificial Intelligence |
| Architecture | Adaptive AI Orchestration |
| Development | Individual Project |

### Project Objective

Build an AI inference system that dynamically determines and optimizes its computational pathway according to input requirements, available tools, confidence evaluation, and computational constraints.

### Core Innovation

NeuroRoute moves beyond static model selection by constructing executable computational graphs and modifying those graphs at runtime when additional inference or verification is required.

---

## Repository

GitHub:

https://github.com/HarshChhapre/NeuroRoute

---

**NeuroRoute — Adaptive Intelligence. Dynamic Execution. Controlled Computation.**
