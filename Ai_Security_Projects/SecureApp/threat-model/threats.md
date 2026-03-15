# Threat Model

## Prompt Injection

Attackers manipulate prompts to override system instructions.

Impact:
Sensitive prompt disclosure.

Mitigation:
Input filtering
Structured prompts
Output validation

## Data Leakage

LLM returns sensitive information.

Mitigation:
Context filtering
Output monitoring

## Model Abuse

Attackers send excessive requests.

Mitigation:
Rate limiting
Authentication
Usage monitoring

## RAG Data Poisoning

Malicious documents inserted into knowledge base.

Mitigation:
Document validation
Access control