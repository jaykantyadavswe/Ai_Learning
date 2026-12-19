# Day 7: ReAct Agents and Tool Execution

This exercise demonstrates a ReAct-style shopping agent. The model alternates
between reasoning, requesting tools, receiving observations, and producing a
final answer.

## What you will learn

- How ReAct reasoning loops connect language model turns
- How to parse an action from model text
- How to execute application tools safely
- How observations are passed back to the model
- Why tool loops need limits and validation

## Prerequisites

- Python 3.11 or newer
- [`uv`](https://docs.astral.sh/uv/)
- A Groq API key

## Setup

```powershell
uv sync
```

Create `.env`:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

## Run

```powershell
uv run reAct_chain.py
```

The example asks how much money remains after buying an iPhone 17:

```text
I have 5000 rupees. What is the price of an iphone 17?
and how much money will I have left?
```

## How it works

### 1. Define tools

The example provides two Python functions:

```python
def get_product_price(product):
    if product == "iphone 17":
        return 1000
    if product == "iphone 15":
        return 500
    return 0


def calculator(expression):
    try:
        return eval(expression)
    except:
        return "calc error!"
```

The tool registry maps names to functions:

```python
tools = {
    "get_product_price": get_product_price,
    "calculator": calculator,
}
```

Do not use unrestricted `eval()` in production because it can execute unsafe
Python expressions.

### 2. Define the ReAct prompt

The system prompt instructs the model to produce:

```text
Thought: reasoning about the next step
Action: tool_name(argument)
Observation: result returned by the application
Final Answer: completed answer
```

The prompt also instructs the model to perform one action at a time and wait
for the observation.

### 3. Run the loop

`run_agent()` maintains the message history and performs at most five steps:

1. Send the system and user messages.
2. Request a response with `temperature=0`.
3. Print the model response.
4. Parse an `Action: tool_name(argument)` value.
5. Execute the tool and print the observation.
6. Add both the action response and observation to message history.
7. Repeat until `Final Answer:` is found or the limit is reached.

```python
match = re.search(r"Action:\s*(\w+)\((.*?)\)", answer)
```

### 4. Send observations back

The observation is sent as a user message so the model can continue:

```python
messages.append({
    "role": "user",
    "content": "Observation: " + str(observation),
})
```

## Project structure

```text
day7/
├── reAct_chain.py
├── pyproject.toml
├── uv.lock
├── README.md
└── src/day7/
    └── __init__.py
```

## Potential improvements

- Replace `eval()` with an allow-listed arithmetic parser
- Use typed tool arguments and JSON tool definitions
- Validate and constrain tool names
- Catch malformed model output
- Add tool execution timeouts
- Add authentication and authorization for external tools
- Replace fixed sleep calls with provider retry guidance
- Use provider-native function/tool calling instead of text parsing

## Interview questions and answers

### 1. What is ReAct?

ReAct combines reasoning steps with external actions. The model plans, requests
an action, receives an observation, and repeats until a final answer is reached.

### 2. What is the difference between Thought, Action, and Observation?

Thought represents the model's reasoning, Action requests an external operation,
and Observation is the result returned by the application.

### 3. Why maintain a message history?

The history gives the model context for previous decisions and observations.
Without it, the model may repeat actions or lose track of the task.

### 4. How does this example execute tools?

It searches the response for `Action: tool_name(argument)`, finds the tool in a
Python dictionary, passes the parsed argument, and sends the result back.

### 5. Why set `temperature=0`?

Lower temperature encourages more consistent actions and tool use. It does not
guarantee deterministic provider behavior.

### 6. Why is a step limit necessary?

It prevents loops, excessive cost, repeated tool calls, and unbounded latency.

### 7. What is the security risk of `eval()`?

It can execute arbitrary code supplied through an expression. A calculator
tool should accept a strictly parsed subset of arithmetic syntax.

### 8. What is tool-call argument validation?

Validation checks tool names, required fields, types, allowed values, ranges,
and string formats before execution.

### 9. What is native function calling?

Native function calling uses structured provider features that return tool
names and arguments. It is more reliable than parsing natural-language text.

### 10. What is tool authorization?

Authorization ensures that an identity or model workflow may only execute
approved tools and parameters.

### 11. How should sensitive tool operations be handled?

Sensitive operations need least-privilege credentials, audit logs, confirmation,
rate limits, validation, and possibly human approval.

### 12. What happens if the model does not produce a valid action?

The application should report a parsing error or observation, retry with
corrected instructions, or stop according to a controlled policy.

### 13. What is an observation?

An observation is factual tool output passed back to the model. It should come
from application execution, not be invented by the model.

### 14. What is backpressure in an agent loop?

Backpressure limits agent growth when tool calls or responses become faster
than the application can safely process. It includes rate limits, queue limits,
timeouts, and cancellation.

### 15. How would you test a ReAct agent?

Mock tool functions, test valid and malformed actions, verify unknown tool
handling, ensure step limits terminate the loop, and test provider failures.