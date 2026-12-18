# Day 1: First Groq LLM Request

This exercise sends a simple prompt to a Groq-hosted language model and prints
the generated response.

## Concepts

- Loading secrets with `python-dotenv`
- Creating a Groq client
- Sending a chat completion request
- Selecting a model and reading the response

## Setup

Create `.env` in this directory:

```env
GROQ_API_KEY=your_api_key_here
```

Install dependencies and run the exercise:

```powershell
uv sync
uv run hello_llm.py
```

## Example

The script requests a short poem about the beauty of nature. The result is read
from `response.choices[0].message.content` and printed to the terminal.

## Interview Questions and Answers

### 1. What is a chat completion?

A chat completion is a model API call that receives a sequence of role-based
messages and generates an assistant response.

### 2. What is the purpose of `python-dotenv` here?

`python-dotenv` loads environment variables from a local `.env` file. It keeps
the Groq API key out of the source code.

### 3. Why validate that `GROQ_API_KEY` exists?

Failing early provides a clear configuration error instead of attempting an API
request without authentication. It also reduces confusing downstream errors.

### 4. What does `chat.completions.create()` do?

It sends the selected model and messages to the Groq API, which returns a
generated chat response.

### 5. How is an API response accessed in this example?

The generated text is stored at
`response.choices[0].message.content`.