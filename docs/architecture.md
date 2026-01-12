# Architecture

## System Overview

The Agentic Interview Platform orchestrates technical interviews using LLM agents, a deterministic state machine, and code execution sandboxes.

## Components

```mermaid
graph TD
    Client[Frontend Client] -->|HTTP/REST| API[FastAPI Backend]
    API -->|Read/Write| DB[(Postgres + pgvector)]
    API -->|Queue| Redis[(Redis)]
    
    subgraph Workers
        Worker[Arq Worker] -->|Fetch Job| Redis
        Worker -->|Execute Code| Judge0[Judge0 Sandbox]
        Worker -->|LLM Inference| LLM[LLM Provider]
        Worker -->|RAG| DB
    end
    
    subgraph Storage
        DB
        Redis
    end
```

## Data Flow
1. **Template Creation**: Employer creates a job description and requirements. `SpecInterpreterAgent` parses this into a structured JSON spec.
2. **Session Start**: Candidate joins a room. A `Session` is created with a snapshot of the template.
3. **Submission**: Candidate submits an answer.
4. **Processing (Async)**:
    - Code is sent to `Judge0`.
    - `SafetyAgent` checks the submission.
    - `RetreivalService` fetches relevant docs.
    - `EvaluatorAgent` grades the submission against the rubric.
5. **Orchestrator**: Updates the session state and determines the next step.

## Security & Isolation
- **Tenant Isolation**: All queries for employer resources are scoped by `org_id`.
- **Sandboxing**: Code execution happens in isolated containers (Judge0).
- **Prompt Safety**: All LLM inputs are sanitized; outputs are validated against JSON schemas.
