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

- Rule-based input complexity estimation
- Dynamic directed acyclic graph (DAG) generation
- Adaptive multi-model selection
- Risk-aware inference planning
- Retrieval and calculator requirement detection
- Computational token budget allocation
- Groq API integration
- Dependency-aware graph execution using topological sorting
- Centralized inference orchestration engine
- Multi-model response verification
- Node-level execution tracing
- Execution error handling
- End-to-end inference latency and token usage tracking
- Interactive command-line interface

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

- [x] Project initialization
- [x] API integration
- [x] Model provider
- [x] Complexity estimator
- [x] Dynamic graph planner
- [x] Graph execution engine
- [ ] Calculator integration
- [ ] Retrieval-augmented generation
- [ ] Confidence evaluation
- [ ] Dynamic escalation
- [ ] Computational budget enforcement
- [ ] Multimodal inference
- [ ] Interactive dashboard
- [ ] Performance benchmarking

## Project Objective

Build an intelligent inference architecture that allocates computational resources according to the actual requirements of each input rather than relying on a fixed computational pipeline.

## Project Status

Under active development for the SpectoV National Hackathon.