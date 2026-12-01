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

- Multi-model response verification
- High-risk query detection
- Execution error handling
- Execution graph validation

### Performance Monitoring

- Node-level execution tracing
- Model inference latency tracking
- Tool execution latency tracking
- Input and output token usage tracking
- End-to-end inference latency measurement
- Planned versus executed node tracking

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

- [x] Phase 1 - Project setup
- [x] Phase 2 - GitHub repository setup
- [x] Phase 3 - AI model and API integration
- [x] Phase 4 - Complexity estimation engine
- [x] Phase 5 - Dynamic execution graph planner
- [x] Phase 6 - Graph execution and inference orchestration
- [x] Phase 7 - Calculator and RAG integration
- [ ] Phase 8 - Confidence evaluation and automatic escalation
- [ ] Phase 9 - Computational budget enforcement
- [ ] Phase 10 - Multimodal inference
- [ ] Phase 11 - Streamlit dashboard
- [ ] Phase 12 - Benchmarking and performance evaluation
- [ ] Phase 13 - Final documentation, presentation and demo

## Project Objective

Build an intelligent inference architecture that allocates computational resources according to the actual requirements of each input rather than relying on a fixed computational pipeline.

## Project Status

Under active development for the SpectoV National Hackathon.