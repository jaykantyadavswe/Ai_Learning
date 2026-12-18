# Day 2: System Prompts and Response Settings

This exercise demonstrates how system and user messages can shape an LLM's role
and behavior.

## Concepts

- User messages contain the requested task.
- System messages define behavior, personality, or constraints.
- `temperature` controls response randomness.
- Lower temperatures are generally more deterministic.

## Setup

Create `.env` in this directory:

```env
GROQ_API_KEY=your_api_key_here
```

Install dependencies and run:

```powershell
uv sync
uv run sys_temp.py
```

The example uses a caring and encouraging system role, a user request, and a
temperature of `0.5`.

## Interview Questions and Answers

### 1. What is a system prompt?

A system prompt provides high-level instructions that control the assistant's
role, tone, behavior, and constraints for the conversation.

### 2. What is the difference between a system and user message?

The system message defines behavior; the user message describes what the user
wants in the current turn. Both are sent to the model as chat messages.

### 3. What does temperature control?

Temperature controls sampling randomness. Lower values are more focused and
repeatable, while higher values encourage more varied output.

### 4. What temperature should be used for deterministic tasks?

Usually use a low temperature, such as `0` or `0.2`, for extraction,
classification, and factual transformations. Prompt and model behavior still
matter.

### 5. Why would you set a specific assistant role?

A role gives the model behavioral context and consistency, such as a support
agent, recruiter, tutor, or JSON extractor.