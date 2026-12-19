# Week 2: Prompting and LLM Application Patterns

Week 2 builds on direct Groq chat completions and introduces patterns for
controlling model behavior and structuring multi-step applications.

## Learning goals

By the end of Week 2, you should understand:

- How prompt roles, constraints, examples, and fallback rules affect output
- How to separate reasoning, tool actions, observations, and final answers
- How to chain focused model calls instead of asking for an entire workflow at once
- How streamed responses differ from buffered, one-time responses
- Where to add validation and guardrails between model steps

## Exercises

| Day | Example | Pattern | Primary concepts |
| --- | --- | --- | --- |
| [Day 6](day6/README.md) | Support ticket classification | Single structured prompt | Role prompting, task instructions, constraints, output format |
| [Day 7](day7/README.md) | Shopping assistant agent | ReAct loop | Thought, action, observation, tool dispatch, final answer |
| [Day 8](day8/README.md) | Resume and job matching | Prompt chaining | Sequential calls, extraction, comparison, sleep throttling |
| [Day 9](day9/README.md) | Streaming explanation | Streamed completion | Chunk iteration, incremental output, `stream=True` |

## Prompt engineering: Day 6

Day 6 asks the model to classify a support complaint as `billing`, `technical`,
`return`, or `OTHER`. The prompt combines:

- A role for the model
- A single classification task
- A closed set of allowed categories
- A strict one-word output format
- A return/refund example
- An unrelated-input fallback

This pattern is useful when the model needs to produce small, predictable
labels. Application code should still validate or normalize the response.

## ReAct agents: Day 7

Day 7 demonstrates a ReAct-style loop:

1. The model receives the user question and available tools.
2. It writes a thought and one action.
3. The application parses the action and executes a Python function.
4. The result is sent back as an observation.
5. The loop repeats until the model returns a final answer.

The example supports:

- `get_product_price(product)`
- `calculator(expression)`

For production use, avoid unrestricted expression evaluation and replace
`eval()` with a validated parser or allow-listed operations.

## Prompt chaining: Day 8

Day 8 splits a matching workflow into three model calls:

1. Extract skills from the resume.
2. Extract requirements from the job description.
3. Compare both lists and score the candidate.

Separating calls makes individual prompts easier to test and reduces unrelated
output. The sleep calls are simple throttling, but a production application
should use provider retry guidance and rate-limit handling.

## Streaming: Day 9

Day 9 enables streaming with `stream=True`. The client receives response chunks
and prints each available content value immediately. Streaming reduces the
time until the user sees output, but it does not replace validation: applications
should still handle incomplete responses, content-free chunks, API failures,
and final structured parsing.

## Setup

From the repository root, enter the exercise directory and install its
dependencies:

```powershell
cd week2/day6
uv sync
```

Create a `.env` file in the exercise directory or export the key in the shell:

```env
GROQ_API_KEY=your_api_key_here
```

Each script uses this environment variable to create a Groq client.

## Running the examples

```powershell
cd day6
uv run prompt_eng.py

cd ../day7
uv run reAct_chain.py

cd ../day8
uv run prompt_chaining.py

cd ../day9
uv run streaming.py
```

## Comparison of patterns

| Need | Recommended pattern |
| --- | --- |
| Generate or classify one response | Direct prompt |
| Force a narrow response format | Prompt constraints and schema validation |
| Access application data or functions | ReAct/tool-calling loop |
| Produce several intermediate artifacts | Prompt chain |
| Reduce perceived response latency | Streaming |
| Combine extraction and analysis | Prompt chain plus structured output |

## Interview questions

### What does prompt engineering control?

Prompt engineering controls role, task scope, context, constraints, examples,
fallback behavior, and the expected output format. It improves behavior but
does not eliminate the need for application validation.

### What is a ReAct agent?

A ReAct agent alternates between model reasoning and external actions. The
model identifies an action, the application executes it, and the observation
is added to the next model turn.

### Why chain prompts?

Chaining divides a complex task into focused steps. It improves inspectability,
debugging, and reusability, but adds latency and requires explicit state
passed between steps.

### What is streamed output?

Streaming sends response text in chunks as the model generates it. The client
can render or process the chunks immediately instead of waiting for a complete
response.
