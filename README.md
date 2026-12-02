# NeuroRoute

### Self-Optimizing AI Inference Architecture

**SpectoV National Hackathon | SNH-AI-02**

## Overview

NeuroRoute is an adaptive AI inference system designed to dynamically construct computational pathways based on the complexity, requirements, and risk level of user inputs.

Instead of using a fixed AI model for every request, NeuroRoute aims to optimize model selection, tool usage, computational resources, response quality, and inference latency.

## Problem Statement

Traditional AI inference systems follow a fixed computational architecture regardless of input complexity. This can lead to unnecessary computational costs, increased latency, and inefficient resource utilization.

NeuroRoute addresses this problem through dynamic execution graph generation and adaptive inference.

## Target Architecture

```text
User Input
    |
Complexity Estimator
    |
Dynamic Graph Planner
    |
Model and Tool Execution
    |
Confidence Evaluation
    |
Escalation or Termination
    |
Final Response
```
## Implemented Features
### Advanced Self-Optimization Engine

- Persistent SQLite execution history
- Metadata-only performance storage
- Historical performance-based model routing
- Confidence-aware routing optimization
- Hybrid rule-based and AI-assisted complexity estimation
- Validated dynamic computational graph generation
- Shared planning and inference token budget
- Parallel execution of independent tools
- Verified response caching with TTL and LRU eviction
- Knowledge base change detection
- Hybrid TF-IDF and semantic retrieval
- CPU-based sentence transformer embeddings
- Automatic keyword retrieval fallback
- Bounded API rate-limit recovery
- Execution analytics and optimization metrics

### Initial Live Performance Results

| Execution Type | Latency | Tokens |
|---|---:|---:|
| Simple factual query | 724 ms | 162 |
| Calculator query | 837.66 ms | 666 |
| Hybrid RAG cold-start query | 12704.65 ms | 2473 |
| Repeated cached query | 2.56 ms | 0 |

The repeated cached query achieved approximately
99.98% lower latency and 100% model token savings
compared with its original cold-start execution.

These are initial observations, not aggregate
benchmark results.


### Core Inference Architecture

- Rule-based input complexity estimation
- Dynamic Directed Acyclic Graph (DAG) generation
- Adaptive multi-model selection (Light, Medium, Heavy)
- Risk-aware inference planning
- Automatic retrieval and calculator requirement detection
- Complexity-based computational token budget allocation
- Groq API integration for multi-model inference
- Dependency-aware graph execution using topological sorting
- Centralized inference orchestration engine

### Tool Integration

- Safe AST-based mathematical calculator
- Basic arithmetic, percentage, power and square root operations
- TF-IDF based document retrieval
- TXT and PDF document loading support
- Document chunking and indexing
- Cosine similarity based context selection
- Retrieval-Augmented Generation (RAG)
- Dynamic multi-tool graph generation and execution
- Structured tool execution results

### Response Verification and Reliability

- Structured AI-based confidence evaluation
- Weighted multi-criteria confidence scoring
- Correctness, completeness, relevance and safety evaluation
- Individual criterion acceptance thresholds
- Evidence-aware response verification
- Selective verification based on query complexity and risk
- Automatic model escalation (Light → Medium → Heavy)
- Feedback-driven answer refinement
- Runtime execution graph expansion
- Confidence-based early termination
- Maximum escalation limits
- Empty answer recovery
- Truncated response detection during confidence evaluation
- Unverified response status handling
- Deterministic mock-provider testing
- Execution error handling and DAG validation

### Performance Monitoring

- Node-level execution tracing
- Model inference latency tracking
- Tool execution latency tracking
- Input and output token usage tracking
- Confidence evaluation latency and token tracking
- End-to-end inference latency measurement
- Initial and final execution graph comparison
- Planned versus executed node tracking
- Confidence score history
- Model escalation history
- Final model identification
- Execution termination reason tracking


### Computational Budget Management

- Per-query computational budget allocation
- Adaptive model completion token limits
- Prompt token estimation with safety margins
- Real-time token consumption tracking
- Remaining budget calculation
- Budget-aware inference and confidence evaluation
- Automatic blocking of insufficient-budget requests
- Maximum model call limits
- Execution time checks before model calls
- Unknown token usage handling
- Actual budget overflow detection
- Same-model response refinement
- Automatic truncated response recovery
- Bounded refinement attempts
- Graceful budget exhaustion handling
- Budget utilization analytics
- Deterministic budget and recovery testing

## Multimodal Adaptive Inference

NeuroRoute supports text, image, and audio inputs through a modality-aware orchestration layer.

### Features

- Automatic modality detection and file validation
- Vision-based information extraction and OCR
- Multilingual speech-to-text transcription
- Dynamic graph generation using extracted multimodal evidence
- Adaptive model selection and external tool invocation
- Shared vision and text token accounting
- Separate audio duration tracking
- File-content-aware response caching using SHA-256
- Confidence evaluation and adaptive escalation
- Persistent execution analytics

### Observed Live Performance

| Operation | Latency | Token Usage |
|---|---:|---:|
| Vision extraction | 2115.18 ms | 939 |
| Audio transcription | 1451.44 ms | Not reported |
| End-to-end audio reasoning | 3978.40 ms | 1886 |
| Cached audio reasoning | 6.12 ms | 0 |

The repeated audio request demonstrated approximately 99.85% latency reduction and eliminated new model calls.

These measurements represent individual live test runs, not aggregate benchmark results.

### Current Limitations

Multimodal preprocessing is orchestrated before adaptive text graph execution. The combined graph records both stages. Confidence evaluation assesses extracted evidence rather than independently verifying the original media. Audio processing is measured separately from text token consumption.
### User Interface

- Interactive command-line interface (CLI)
- Complexity score and routing explanations
- Generated execution graph display
- Tool results and final answer display
- Model usage and performance metrics display

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core development |
| Groq API | AI inference |
| NetworkX | Dynamic execution graphs |
| Streamlit | Planned interactive dashboard |
| Scikit-learn | Planned document retrieval |
| Graphviz | Planned graph visualization |
| Git and GitHub | Version control |

## Installation

Clone the repository:

```bash
git clone https://github.com/HarshChhapre/NeuroRoute.git
cd NeuroRoute
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` and provide your Groq API key.

Run the application:

```bash
python main.py
```

## Development Roadmap

### Foundation and Core Architecture

- [x] Phase 1 - Project setup
- [x] Phase 2 - GitHub repository setup
- [x] Phase 3 - AI model and API integration
- [x] Phase 4 - Complexity estimation engine
- [x] Phase 5 - Dynamic execution graph planner
- [x] Phase 6 - Graph execution and inference orchestration
- [x] Phase 7 - Calculator and RAG integration
- [x] Phase 8 - Confidence evaluation and automatic escalation

### Advanced Self-Optimization

- [x] Phase 9 - Computational budget enforcement
- [x] Phase 9.1 - SQLite execution history
- [x] Phase 9.2 - Historical performance-based routing
- [x] Phase 9.3 - Hybrid complexity estimation
- [x] Phase 9.4 - AI-assisted dynamic graph generation
- [x] Phase 9.5 - Parallel graph execution
- [x] Phase 9.6 - Intelligent caching
- [x] Phase 9.7 - Hybrid semantic retrieval

### Multimodal and User Interface

- [ ] Phase 10 - Multimodal inference (Vision and Audio)
- [ ] Phase 11 - Advanced Streamlit dashboard

### Evaluation and Submission

- [ ] Phase 12 - Benchmarking and comparative performance evaluation
- [ ] Phase 13 - Final documentation, presentation and demo

## Project Objective

Build an intelligent inference architecture that allocates computational resources according to the actual requirements of each input rather than relying on a fixed computational pipeline.

## Project Status

Under active development for the SpectoV National Hackathon.