# Day 9: Streaming Groq Chat Completions

This exercise demonstrates how to receive an LLM response incrementally instead
of waiting for the complete answer. It uses the Groq Python SDK and the
`openai/gpt-oss-120b` chat model.

## What you will learn

- How to configure a Groq API client
- How to load secrets with `python-dotenv`
- How to enable streamed chat completions
- How to process and print response chunks
- How streaming improves perceived response speed

## Prerequisites

- Python 3.11 or newer
- [`uv`](https://docs.astral.sh/uv/) package manager
- A Groq API account and API key

## Setup

From this directory, install the project dependencies:

```powershell
uv sync
```

Create a `.env` file next to `streaming.py`:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Do not commit the `.env` file or paste a real API key into source control.

## Run the example

```powershell
uv run streaming.py
```

The program sends this prompt:

```text
Explain how streaming work?
```

The generated answer is written to the terminal incrementally as it arrives.

## How it works

### 1. Load environment variables

`load_dotenv()` reads configuration from a local `.env` file.

```python
load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
```

If the key is missing, the script raises a clear `ValueError`.

### 2. Create the Groq client

The SDK client is initialized with the API key:

```python
client = Groq(api_key=my_api_key)
```

The example uses:

```python
model = "openai/gpt-oss-120b"
```

### 3. Build the user message

The chat API receives a list of role-based messages:

```python
messages = [
    {
        "role": "user",
        "content": "Explain how streaming work?"
    }
]
```

### 4. Enable streaming

Setting `stream=True` asks the Groq API to return response parts over time:

```python
stream = client.chat.completions.create(
    model=model,
    messages=messages,
    stream=True,
)
```

### 5. Print each available chunk

Each chunk may contain text in `delta.content`. The example skips empty chunks
and prints text immediately:

```python
for chunk in stream:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)
```

## Streaming versus a normal response

| Normal completion | Streaming completion |
| --- | --- |
| Waits for the complete answer | Receives response parts while generation continues |
| Usually printed after the API returns | Can be printed or rendered immediately |
| Simpler for short, buffered output | Better for chat and interactive interfaces |
| Full response is available at once | The application must handle chunks and empty values |

Streaming does not mean the model is faster overall. It reduces the delay before
users see the beginning of the answer.

## Project structure

```text
day9/
├── streaming.py       # Groq streaming example
├── pyproject.toml     # Project metadata and dependencies
├── uv.lock            # Reproducible dependency versions
├── README.md          # Exercise documentation
└── src/day9/
    └── __init__.py    # Current package placeholder
```

## Dependencies

- `groq` - Calls the Groq chat completion API
- `python-dotenv` - Loads environment variables from `.env`

## Example output

```text
Streaming is a technique...
```

The exact generated text and chunk boundaries will vary between runs.

## Potential improvements

- Move the API key, model, prompt, and client setup into separate functions
- Add command-line input for a custom prompt
- Handle network and API errors gracefully
- Check whether a chunk contains choices before reading `delta`
- Print a newline after the stream finishes
- Add retry and rate-limit handling
- Accumulate streamed chunks and store the complete response
- Convert this example into a reusable service or FastAPI endpoint

## Week 2 navigation

- [Week 2 overview](../README.md)
- [Day 6: Prompt engineering](../day6/README.md)
- [Day 7: ReAct agents](../day7/README.md)
- [Day 8: Prompt chaining](../day8/README.md)