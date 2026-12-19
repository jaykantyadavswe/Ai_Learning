# Day 6: Prompt Engineering

This exercise demonstrates prompt engineering with a Groq chat completion.
The model receives a support-assistant role, strict classification categories,
a fallback rule, and an example, then classifies one complaint.

## What you will learn

- How role, task, constraints, examples, and fallback rules shape output
- How to instruct a model to return one allowed value
- How to use environment variables for an API key
- How to validate model output in application code
- When prompt engineering is not sufficient for a production system

## Prerequisites

- Python 3.11 or newer
- [`uv`](https://docs.astral.sh/uv/)
- A Groq API key

## Setup

From this directory:

```powershell
uv sync
```

Create `.env`:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Do not commit the API key or `.env` file.

## Run

```powershell
uv run prompt_eng.py
```

The script prints a category for the complaint:

```text
technical
```

The exact run is deterministic because the task is constrained, but model
output should still be validated.

## How it works

### 1. Configure the API

The script loads `.env`, reads `GROQ_API_KEY`, and creates a Groq client:

```python
load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
```

### 2. Create a constrained prompt

The `good_prompt` includes:

- **Role:** A support assistant
- **Task:** Classify the issue
- **Constraints:** Only billing, technical, or return
- **Example:** Refund means return
- **Fallback:** OTHER for unrelated issues
- **Output format:** One word only

```text
#ROLE:
you are a support assistent at a mobile/laptop company
#TASK:
you have to classify the issue in a category
#CONSTRAINT:
use only billing, technical, return, or OTHER
#OUTPUT FORMAT:
return one word only
```

### 3. Send the chat message

The prompt is placed in a user message:

```python
message = {
    "role": "user",
    "content": prompt,
}
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[message],
)
```

### 4. Return the model answer

The application reads `response.choices[0].message.content` and prints it.

## Project structure

```text
day6/
├── prompt_eng.py
├── pyproject.toml
├── uv.lock
├── README.md
└── src/day6/
    └── __init__.py
```

## Potential improvements

- Normalize case and whitespace before validation
- Reject values outside the allowed category set
- Replace sample complaints with command-line or API input
- Add Pydantic output validation
- Add several test cases, including the fallback category
- Keep instructions in a reusable prompt template
- Add retries and provider error handling

## Interview questions and answers

### 1. What is prompt engineering?

Prompt engineering is the process of designing clear instructions, context,
constraints, examples, and output rules to influence model behavior.

### 2. Why include a role in the prompt?

A role gives the model behavioral context and narrows the style of its answer.
It helps but does not replace explicit requirements or validation.

### 3. What is the purpose of constraints?

Constraints limit what the model may output, reducing ambiguity and making
responses easier to consume in application code.

### 4. Why specify a strict output format?

A strict format reduces post-processing and makes the response predictable.
For example, returning one allowed category enables direct application checks.

### 5. What is a fallback rule?

A fallback defines output for inputs that do not fit the normal categories.
This example uses `OTHER` instead of forcing an unrelated complaint into one of
three business categories.

### 6. What is zero-shot prompting?

Zero-shot prompting provides instructions without demonstrations. This example
is primarily zero-shot but also includes a short return/refund example.

### 7. What is few-shot prompting?

Few-shot prompting provides representative input-output examples. Examples can
show the model the desired format and reasoning pattern.

### 8. What is prompt injection?

Prompt injection occurs when untrusted content tries to override instructions,
disclose system information, or change the model's behavior. User text and
uploaded documents must be treated as untrusted.

### 9. Why validate model output in code?

Models can miss formatting or produce unexpected text. Code should normalize
whitespace and case, verify allowed values, and handle invalid or empty output.

### 10. How can prompts reduce hallucination?

Use clear task boundaries, supplied context, closed categories, and fallback
rules. State that the model should not invent missing information. Retrieval
and post-generation validation provide additional safeguards.

### 11. What is temperature in prompt-based classification?

Temperature controls randomness. A lower temperature is generally preferred
for consistent classification, although provider or model changes can still
produce variation.

### 12. When should structured output be used?

Use structured output or Pydantic schemas when the result contains more than a
single label or must pass through typed application fields.