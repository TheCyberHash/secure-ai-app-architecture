# Data Flow Diagram

This diagram shows how data flows through the AI system.

```mermaid
sequenceDiagram

participant User
participant API
participant Backend
participant Guardrails
participant LLM

User->>API: Send prompt
API->>Backend: Forward request
Backend->>Guardrails: Validate prompt
Guardrails->>LLM: Safe prompt
LLM->>Backend: Response
Backend->>Guardrails: Validate output
Guardrails->>User: Safe response
```

## Security Observations

Security checks occur at two points:

1. Prompt validation
2. Response validation

This ensures that:

- malicious prompts are blocked
- unsafe responses are filtered