# System Architecture

This document describes the architecture of a secure AI-enabled application.

The system represents a **customer support AI assistant** that integrates with an LLM service.

## Architecture Diagram

```mermaid
flowchart TD

User[User Client]

APIGW[API Gateway]

Backend[Application Backend]

Guardrails[Security Guardrails]

LLM[LLM Provider]

VectorDB[Vector Database]

Monitoring[Security Monitoring]

User --> APIGW
APIGW --> Backend
Backend --> Guardrails
Guardrails --> LLM
Backend --> VectorDB
Backend --> Monitoring
```

## Components

### User Client
Interface used by users to submit prompts.

Security considerations:
- Authentication
- Input validation

---

### API Gateway

Handles incoming requests.

Security controls:
- Authentication
- Rate limiting
- Request validation

---

### Application Backend

Responsible for:

- prompt processing
- context retrieval
- communication with LLM

Security controls:
- prompt sanitization
- policy enforcement

---

### Security Guardrails

A middleware layer protecting the LLM.

Responsibilities:

- prompt injection detection
- policy validation
- output filtering

---

### LLM Provider

External AI service used for inference.

Risks:

- prompt injection
- sensitive data leakage

---

### Vector Database

Stores knowledge base documents for retrieval.

Risks:

- RAG data poisoning
- unauthorized document insertion

---

### Security Monitoring

Tracks abnormal usage.

Examples:

- prompt injection attempts
- excessive requests
- policy violations