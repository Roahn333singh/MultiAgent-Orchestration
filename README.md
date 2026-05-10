# Mega AI: Real-Time Multi-Agent Orchestration System

> **Note:** This project is actively being built as part of an LLM Engineer Take-Home Assessment.

## Overview

Mega AI is a containerized, production-grade multi-agent system built with FastAPI and LangGraph. It features dynamic tool orchestration, a self-improving evaluation loop, and adversarial robustness testing. The system moves beyond hardcoded LLM chains by utilizing a master orchestrator that dynamically routes tasks based on structured reasoning and strict context budgets.

## Architecture & Data Flow

![alt text](image.png)

## Current Implementation Status

We have successfully established the **foundational architecture**, prioritizing clean separation of concerns and production constraints:

1. **Dockerized Environment:** `docker-compose.yml` defining the FastAPI API, Background Worker, and PostgreSQL database.
2. **Context Manager (`app/core/context_manager.py`):** Enforces strict token budgets per agent, implementing lossless compression for structured data and lossy compression for conversational filler.
3. **Robust Tool Contracts (`app/tools/`):** Implemented explicit failure contracts (timeouts, malformed inputs) for Web Search, Code Execution, SQL Lookup, and Self-Reflection, allowing the Orchestrator to gracefully handle retries.
4. **Agent State & Orchestrator (`app/agents/`):** Defined the shared LangGraph state schema to ensure agents don't communicate directly. Created the Orchestrator's dynamic routing logic that manages task dependencies and agent handoffs.
5. **Database Schemas (`app/models/database.py`):** SQLAlchemy models set up for end-to-end auditability (Job Runs, Agent Logs, Eval Runs, Prompt Rewrites).
6. **Concept Documentation (`docs/`):** Educational write-ups explaining the architectural decisions behind each phase.

## Setup Instructions

To spin up the system locally (zero manual steps):

```bash
# Clone the repository
git clone https://github.com/YOUR_GITHUB_USERNAME/mega-ai.git
cd mega-ai

# Start all services
docker compose up --build
```

The API will be available at `http://localhost:8000`.

## Next Steps (Further Implementation)

1. **Sub-Agent Prompts & Parsers:** Inject the exact prompt logic and structured Pydantic output parsers for the Decomposition, RAG, Critique, and Synthesis agents.
2. **Evaluation Harness (The "Judge"):** Implement the Python scripts to run the 15 test cases (baseline, ambiguous, adversarial) and score the pipeline on multiple dimensions (Correctness, Tool Efficiency, Citation Accuracy).
3. **Meta-Agent Loop:** Build the self-improving logic that analyzes failed evals and generates a `diff` proposing a prompt rewrite for human approval.
4. **Full SSE Streaming:** Wire the LangGraph state events directly into the FastAPI StreamingResponse to stream token-by-token outputs to the client.

## Known Limitations

- The tools (Web Search, Code Sandbox, SQL) are currently stubbed/mocked to return structured data formats. They require integration with actual external APIs or robust isolation layers (e.g., Firecracker for Python execution) for production readiness.
