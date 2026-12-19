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

### 1. What does prompt engineering control?

Prompt engineering controls role, task scope, context, constraints, examples,
fallback behavior, and the expected output format. It improves behavior but
does not eliminate the need for application validation.

### 2. What is the purpose of a system prompt?

A system prompt establishes the model's role, behavior, restrictions, and
response conventions for a conversation or task. It is not a security boundary
and must be combined with application-level validation.

### 3. What makes a prompt effective?

An effective prompt clearly defines the role, task, inputs, constraints,
fallback behavior, and expected format. Relevant examples can improve consistency,
while unnecessary instructions can increase cost or ambiguity.

### 4. What is role prompting?

Role prompting tells the model to follow the behavior of a specific type of
assistant, such as a support agent or HR assistant. The role provides context
but does not guarantee that the model will follow every instruction.

### 5. Why use constrained output formats?

Constrained formats make output easier for application code to parse and
validate. Closed categories and single-word or JSON responses reduce variations,
but the application should still normalize or validate the result.

### 6. What is zero-shot prompting?

Zero-shot prompting asks the model to perform a task without task examples.
The prompt relies on clear instructions and the model's existing knowledge.

### 7. What is few-shot prompting?

Few-shot prompting includes representative input and output examples in the
prompt. Examples can improve format and classification consistency, but should
be reviewed for bias and kept within the context limit.

### 8. What is prompt injection?

Prompt injection is an attempt to make a model ignore instructions or expose
restricted behavior through untrusted text. Applications must treat documents,
uploaded content, tool output, and user input as untrusted data.

### 9. What is a ReAct agent?

A ReAct agent alternates between model reasoning and external actions. The
model identifies an action, the application executes it, and the observation
is added to the next model turn.

### 10. What are Thought, Action, and Observation in ReAct?

- Thought explains the model's next reasoning step.
- Action asks the application to execute a tool.
- Observation contains the tool's result and becomes context for the next step.

### 11. How does the Day 7 ReAct loop work?

The model receives a system prompt and user request, generates a response, and
the application parses an action. It executes the matching Python function,
appends the observation to the message history, and starts another model turn.
The loop ends at a final answer or the configured step limit.

### 12. Why should agent loops have a maximum step count?

A step limit prevents a model from looping indefinitely or using tools
unnecessarily. It is a cost, latency, and reliability guardrail.

### 13. What is the risk of using `eval()` for tools?

`eval()` can execute arbitrary Python code if user input is not strictly
controlled. Production calculators should use a validated expression parser or
allow-listed arithmetic operations.

### 14. What is tool calling?

Tool calling is a pattern where a model requests an external function or API
instead of pretending to know the result. The application validates the call,
executes approved tools, and returns observations to the model.

### 15. What is the difference between tool calling and ReAct?

Tool calling describes model-to-application function execution. ReAct is a
broader loop that combines reasoning steps, actions, observations, and repeated
turns until an answer is produced.

### 16. What are common tool-calling security risks?

Risks include unauthorized actions, excessive privileges, prompt injection,
argument manipulation, sensitive data exposure, and denial-of-service loops.
Use authentication, allow-lists, schema validation, least privilege, limits,
logging, and human approval for risky operations.

### 17. Why chain prompts?

Chaining divides a complex task into focused steps. It improves inspectability,
debugging, and reusability, but adds latency and requires explicit state
passed between steps.

### 18. What is the difference between prompt chaining and prompt routing?

Prompt chaining runs a sequence of model steps in a fixed or conditional order.
Prompt routing chooses the next prompt or model based on intent or input type.
They can be combined.

### 19. What is an example of a prompt chain in Week 2?

Day 8 extracts skills from a resume, extracts requirements from a job
description, and performs a third model call to compare the two and produce a
score and verdict.

### 20. How does chaining improve reliability?

Focused prompts reduce unrelated instructions and make intermediate results
observable. Structured outputs, explicit schemas, validation, and failure
handling can then be added at each step.

### 21. What are the disadvantages of prompt chaining?

Chaining adds latency and provider cost, propagates errors between steps, and
requires state management. A smaller workflow may be faster and less complex
as one direct prompt.

### 22. What is a grounding problem in resume matching?

Grounding means basing an answer on the supplied resume and job description.
The model should not invent candidate experience or requirements that are not
present in the inputs.

### 23. What is temperature, and how is it used here?

Temperature controls response randomness. Lower temperatures make output more
consistent and are suitable for deterministic tasks such as extraction or tool
selection. The Day 7 agent sets temperature to `0`.

### 24. Does temperature `0` guarantee deterministic output?

No. It reduces sampling randomness but provider behavior, model changes,
defaults, and external state can still produce variation. Validation remains
necessary.

### 25. What is streamed output?

Streaming sends response text in chunks as the model generates it. The client
can render or process the chunks immediately instead of waiting for a complete
response.

### 26. How does `stream=True` change an application?

The application receives an iterable response instead of only a final response
object. It must iterate chunks, skip empty content, accumulate text when needed,
and handle stream errors or cancellation.

### 27. What is time-to-first-token?

Time-to-first-token is the delay before the first useful output arrives. It
measures perceived responsiveness but not the total generation time.

### 28. Is streaming always faster?

Streaming usually does not reduce total generation time. It improves perceived
latency because output appears while the answer is still being generated.

### 29. What validation should an LLM application include?

Validation should check required fields, types, allowed values, output lengths,
schema compatibility, and domain constraints. It should also handle missing
API keys, provider failures, rate limits, unsafe content, and partial responses.

### 30. How can prompts support reproducible testing?

Store prompts in constants or files, use fixed inputs and lower temperatures,
mock the model client in tests, validate expected schemas and categories, and
test success, missing-input, fallback, and provider-failure paths.
