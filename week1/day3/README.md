# Day 3: Tokens and Usage

This exercise sends several prompts and reports token usage for each response.

## Concepts

- Tokens are pieces of text used for model input and output.
- `prompt_tokens` measures input size.
- `completion_tokens` measures generated output size.
- `total_tokens` is the sum of input and output tokens.
- `finish_reason` indicates why generation ended.

## Run

Create `.env`, sync dependencies, and execute:

```powershell
uv sync
uv run tokens.py
```

The script loops over multiple prompts and prints token counts and the finish
reason returned by the API.

## Interview Questions and Answers

### 1. What is a token?

A token is a model-dependent piece of text that may represent a word, word
fragment, punctuation, or whitespace. It is not exactly the same as a word.

### 2. What is the difference between prompt and completion tokens?

Prompt tokens measure the input messages sent to the model. Completion tokens
measure generated output text.

### 3. How is total token usage calculated?

`total_tokens` is generally the prompt token count plus the completion token
count.

### 4. What does `max_tokens` control?

`max_tokens` limits the number of generated completion tokens. It does not
reduce the context needed for the input prompt.

### 5. What is `finish_reason`?

`finish_reason` explains why generation ended, such as reaching the token
limit or producing a natural stop. It helps applications detect truncated output.