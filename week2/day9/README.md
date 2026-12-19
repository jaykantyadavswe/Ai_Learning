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

## Interview questions and answers

### 1. What is LLM streaming?

LLM streaming delivers the generated response in small chunks while the model is
still producing it. The client can display or process each chunk immediately
instead of waiting for one complete response.

### 2. How do you enable streaming in this example?

Pass `stream=True` to `client.chat.completions.create()`:

```python
stream = client.chat.completions.create(
    model=model,
    messages=messages,
    stream=True,
)
```

### 3. What is the difference between streaming and a normal chat completion?

A normal completion waits until generation finishes before the complete answer
is returned. A streaming completion returns partial chunks as generation
progresses. Streaming improves responsiveness but requires incremental handling
and defensive parsing.

### 4. What does `delta.content` represent?

`delta.content` contains the new text contributed by a streaming chunk. It can
be empty or `None`, especially for metadata, role updates, or chunks that only
contain finish information.

### 5. Why does the example check `if content`?

The check prevents empty chunk values from being printed. It also keeps
whitespace-only or `None` content from introducing unnecessary output.

### 6. Why does the example use `end=""` and `flush=True`?

`end=""` prevents Python from adding a newline after every chunk.
`flush=True` writes the text immediately instead of waiting for the terminal
output buffer to fill or the program to finish.

### 7. Is streaming faster than a normal response?

Streaming usually does not reduce the model's total generation time. It reduces
time to first token and makes an application feel faster because users see
partial output as soon as it is available.

### 8. What is a time-to-first-token?

Time-to-first-token is the delay between submitting a request and receiving the
first useful generated token or text chunk. Streaming can make this latency
visible to users while the rest of the answer is being generated.

### 9. What can be in a streaming chunk?

A chunk can contain text content, model metadata, usage information in some
implementations, tool information, or an empty delta. Applications should use
the SDK types and safely handle chunks that have no choices or content.

### 10. How can an application process streamed output safely?

Common approaches include:

- Accumulate chunks into a complete response
- Safely parse JSON only after the stream finishes
- Validate text or structured output before storage or display
- Handle network, timeout, and provider errors
- Prevent partial or invalid output from being exposed as final
- Provide cancellation or timeout controls

### 11. How would you implement streaming in a web application?

The backend can forward generated chunks through Server-Sent Events or a
streaming HTTP/WebSocket response. The frontend updates the UI incrementally,
shows an error or cancellation state when needed, and marks the response
complete after receiving the end-of-stream event.

### 12. What is the difference between server-side and client-side streaming?

Server-side streaming sends provider chunks through the application backend.
The backend can add authentication, validation, logging, and content filtering.
Client-side streaming concerns rendering, buffering, and incrementally updating
the browser or terminal.

### 13. How is streaming useful for chat applications?

Streaming provides immediate feedback, helps users understand that the system
is working, reduces perceived waiting time, and supports progressive rendering
of text. It is especially useful for long answers.

### 14. What are the disadvantages of streaming?

Streaming adds response lifecycle complexity and makes buffered operations
harder. Applications must handle partial text, interrupted connections,
cancellation, token limits, and provider-specific chunk formats.

### 15. How should API keys be managed in this exercise?

Store the key in an environment variable or local `.env` file and load it with
`python-dotenv`. Never hardcode, log, or commit real credentials.

### 16. What causes `GROQ_API_KEY environment variable is not set`?

The script cannot find `GROQ_API_KEY` in the process environment or in a loaded
`.env` file. Verify the file location, variable name, and that `load_dotenv()`
is running before reading the key.

### 17. Why use environment variables for configuration?

Environment variables keep secrets outside source code and allow the same code
to run with different keys or settings in development, testing, and production.

### 18. What is backpressure?

Backpressure occurs when a producer generates chunks faster than a consumer can
process or display them. Streaming systems should limit, queue, or cancel work
so the application does not overload its UI, network, memory, or downstream API.

### 19. How would you stream an answer and show it as Markdown?

Accumulate chunks and render the partial text through a Markdown component that
supports incremental updates. Add a final rendering pass after completion to
avoid incorrect formatting from unfinished links or code blocks.

### 20. How would you stop or cancel a streaming response?

Expose a cancellation control and cancel the client request or close the network
connection. The application should clean up output resources and clearly mark
that the response ended because it was cancelled.

## Week 2 navigation

- [Week 2 overview](../README.md)
- [Day 6: Prompt engineering](../day6/README.md)
- [Day 7: ReAct agents](../day7/README.md)
- [Day 8: Prompt chaining](../day8/README.md)