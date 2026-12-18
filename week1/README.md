# Week 1: Introduction to LLM Applications

This week covers the fundamentals of calling an LLM, controlling responses,
measuring token usage, generating structured JSON, and applying the concepts to
resume evaluation.

## Modules

| Module | Description |
| --- | --- |
| [Day 1](day1/README.md) | Groq setup and a basic chat completion |
| [Day 2](day2/README.md) | System prompts and response control |
| [Day 3](day3/README.md) | Tokens and usage metrics |
| [Day 4](day4/README.md) | Pydantic and structured JSON |
| [LLM Resume Evaluator](LLM_Resume_Evaluator/README.md) | End-to-end resume parsing and ranking |

## Interview Questions and Answers

### 1. What are the core components of a generative AI application?

The main components are prompts, an LLM provider or model, application logic,
data sources, structured output validation, security controls, and observability.

### 2. Why are system and user messages separate?

The system message defines behavior or constraints, while the user message
contains the current task. This separation makes it easier to control the
assistant consistently across requests.

### 3. What is token usage and why is it important?

Token usage describes the amount of model input and generated output consumed
by a request. It affects API cost, latency, context limits, and rate limits.

### 4. Why use Pydantic with an LLM?

Pydantic validates that model-generated JSON matches the application's expected
types and fields. It converts untrusted model output into a safer application
model.

### 5. What is prompt injection?

Prompt injection is an attempt to override instructions by placing conflicting
instructions in a prompt or external document. Applications should treat
retrieved content as untrusted data and isolate it from privileged instructions.
