# Threat Model

## Assets
- **Candidate Data**: PII, resume, interview performance.
- **Employer Data**: Proprietary questions, rubrics, hiring criteria.
- **System Integrity**: Deterministic execution, accurate scoring.

## Threats
1.  **Prompt Injection**:
    - *Risk*: Candidate tricks LLM into revealing hidden tests or giving full score.
    - *Mitigation*: Separate "System" and "User" prompts. Use "SafetyAgent" to filter inputs.
2.  **Dataset Leakage**:
    - *Risk*: RAG retrieving employer secrets from other tenants.
    - *Mitigation*: STRICT Org-ID filtering on ALL queries.
3.  **Code Execution**:
    - *Risk*: Malicious code running in backend.
    - *Mitigation*: Judge0 sandbox (no network, limited resource).
4.  **Credential Theft**:
    - *Mitigation*: No secrets in code. Environment variables only.

## Isolation Strategies
- **Database**: Row-level security (via application application logic enforcing org_id).
- **Files**: MinIO buckets scoped by Org/Session.
