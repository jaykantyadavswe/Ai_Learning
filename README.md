# AI Learnings

A collection of hands-on Python and generative AI exercises built while learning LLM
application development. The examples use the Groq API, Pydantic structured outputs,
and document-processing libraries.

## Learning Modules

| Module | Topic | Key concepts |
| --- | --- | --- |
| [Day 1](week1/day1/README.md) | First LLM request | Groq client, environment variables, chat completions |
| [Day 2](week1/day2/README.md) | System prompts | Role-based prompts, temperature, conversational behavior |
| [Day 3](week1/day3/README.md) | Tokens and usage | Token counts, prompt/completion usage, response limits |
| [Day 4](week1/day4/README.md) | Structured JSON | Pydantic models, JSON schemas, validated model output |
| [LLM Resume Evaluator](week1/LLM_Resume_Evaluator/README.md) | Resume ranking project | PDF/DOCX extraction, structured resume parsing, candidate matching |
| [Day 6](week2/day6/README.md) | Prompt engineering | Role, task, constraints, output format, fallback behavior |
| [Day 7](week2/day7/README.md) | ReAct agents | Reasoning loops, actions, observations, tool execution |
| [Day 8](week2/day8/README.md) | Prompt chaining | Sequential LLM calls, resume/job extraction, matching |
| [Day 9](week2/day9/README.md) | Streaming responses | Incremental chat completion output, `stream=True` |

## Tech Stack

- Python 3.11+
- Groq SDK
- Pydantic
- python-dotenv
- PyPDF
- python-docx
- UV package and environment manager

## Repository Structure

```text
Ai_Learnings/
├── week1/
│   ├── day1/                 # Basic chat completion
│   ├── day2/                 # System and user prompts
│   ├── day3/                 # Token usage
│   ├── day4/                 # Structured Pydantic output
│   └── LLM_Resume_Evaluator/
│       ├── resume/           # PDF and DOCX input resumes
│       ├── resume_parser.py  # Parsing and ranking workflow
│       └── pyproject.toml
└── week2/
    ├── day6/                 # Prompt engineering
    ├── day7/                 # ReAct agent with tools
    ├── day8/                 # Prompt chaining
    └── day9/                 # Streaming responses
```

## Week 2 Overview

Week 2 moves from a single prompt to application-level control of the model:

| Exercise | What the example analyzes | Main pattern |
| --- | --- | --- |
| Day 6 | A support complaint | Controlled classification with strict output rules |
| Day 7 | A shopping and calculation request | Iterative reasoning with tool calls and observations |
| Day 8 | A resume and a job description | Sequential extraction and candidate matching |
| Day 9 | An explanation request | Streaming the answer as text chunks arrive |

See [Week 2](week2/README.md) for setup, learning goals, and exercise comparisons.

## Prerequisites

- Python 3.11 or newer
- UV
- A Groq API key

Create a Groq API key and add it to a local `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

Never commit `.env` or other secret files. They are excluded by the workspace
[`.gitignore`](.gitignore).

## Setup

Initialize a module or create a virtual environment:

```powershell
uv init
uv venv --python 3.11
.\.venv\Scripts\Activate.ps1
uv add groq python-dotenv
```

For an existing module, install dependencies from its `pyproject.toml`:

```powershell
cd week1/day1
uv sync
uv run hello_llm.py
```

## Running the Exercises

Run each Python example from its module directory:

```powershell
cd week1/day2
uv run sys_temp.py

cd ../day3
uv run tokens.py

cd ../day4
uv run json_pydantic.py
```

Run the Week 2 exercises from their respective directories:

```powershell
cd week2/day6
uv run prompt_eng.py

cd ../day7
uv run reAct_chain.py

cd ../day8
uv run prompt_chaining.py

cd ../day9
uv run streaming.py
```

The resume evaluator can be run from its project directory:

```powershell
cd week1/LLM_Resume_Evaluator
uv sync
uv run resume_parser.py
```

Place PDF or DOCX resumes in the `resume/` directory before running the evaluator.

## Recommended Learning Flow

1. Send a basic prompt with Groq.
2. Add system prompts and adjust generation settings.
3. Measure prompt and completion token usage.
4. Use Pydantic schemas to validate structured model output.
5. Combine document extraction with LLM parsing for an end-to-end application.
6. Engineer prompts with role, constraints, fallback rules, and strict formats.
7. Use a ReAct loop to let the model request tools and process observations.
8. Chain multiple model calls for extraction, analysis, and decision-making.
9. Stream model output to improve interactive response latency.

## Safety and Data Handling

- Do not store API keys in source code or commit them to Git.
- Use test data instead of sensitive personal or confidential documents.
- Review model output before using it for hiring or recruitment decisions.
- Add generated files, virtual environments, caches, logs, and build output to
  `.gitignore`.

## Interview Questions and Answers

### 1. What is an LLM application?

An LLM application combines a language model with application code, prompts,
external data, APIs, and validation. The model generates text or structured
information, while the application controls inputs, outputs, and integrations.

### 2. What is the difference between an LLM API and a traditional API?

A traditional API usually follows deterministic request and response behavior.
An LLM API generates probabilistic text from natural-language prompts and may
need temperature settings, schema validation, retries, and guardrails.

### 3. Why is structured output important?

Structured output makes model responses predictable enough for application
code. Pydantic models can validate types, required fields, and nested data.

### 4. What security practice is required when using API keys?

API keys should be stored in environment variables or a secret manager and
never committed to source control. The workspace `.env` files are excluded
by `.gitignore`.

### 5. How would you reduce nondeterminism?

Use a lower temperature, clear instructions, constrained output formats,
examples, and schema validation. Even at lower temperatures, external model
providers may still produce variations.
