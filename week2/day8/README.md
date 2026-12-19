# Day 8: Prompt Chaining

This exercise breaks a resume matching workflow into three focused LLM calls:
extract candidate skills, extract job-description skills, and compare them.

## What you will learn

- How to chain prompts and pass intermediate output
- How to use system and user messages for separate tasks
- How to reduce a broad workflow into focused model calls
- How throttling and provider limits affect chained requests
- How to validate and improve matching output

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
uv run prompt_chaining.py
```

The script prints the final candidate match score and verdict.

## How it works

### 1. Define resume and job inputs

The `RESUME` and `JD` variables contain sample text:

```python
JD = """
We are hiring a Backend Python Developer.
Requirements include Python, FastAPI, PostgreSQL, Docker,
AWS, REST APIs, and 2+ years of experience.
"""

RESUME = """
Jaykant Kumar has 3 years of software experience.
Skills include Python, FastAPI, MySQL, Docker, REST APIs, and Git.
"""
```

### 2. Create a reusable LLM function

`ask_llm()` sends a system prompt and user prompt:

```python
messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_prompt},
]
response = client.chat.completions.create(
    model=model,
    messages=messages,
)
return response.choices[0].message.content
```

### 3. Extract resume skills

The first step asks the model to extract only skills from the resume.

### 4. Extract job skills

The second step asks for a comma-separated skill list from the job description.

### 5. Compare and score

The final call compares the candidate and job skills and returns a score from
1 to 100 plus a short fit verdict.

```python
candidate = step1_res_extraction()
sleep(2)
jd = step2_JD_extraction()
sleep(2)
score = step3_match(candidate, jd)
print(score)
```

The `sleep()` calls are simple demonstrations of throttling, not production
rate-limit handling.

## Project structure

```text
day8/
├── prompt_chaining.py
├── pyproject.toml
├── uv.lock
├── README.md
└── src/day8/
    └── __init__.py
```

## Potential improvements

- Parse the final score into Pydantic fields
- Return normalized lists of resume and job skills
- Accept PDF or DOCX resume input
- Avoid fixed sleep calls and implement retry-after handling
- Compare required and preferred qualifications separately
- Detect missing or unrelated skills
- Add grounding and hallucination checks
- Save intermediate results for debugging

## Interview questions and answers

### 1. What is prompt chaining?

Prompt chaining connects multiple focused model calls. Output from one step
becomes input to a later step, allowing a complex task to be divided into
understandable stages.

### 2. Why chain prompts instead of using one prompt?

Chaining improves modularity, debugging, prompt evaluation, and intermediate
validation. It can also make each prompt more focused.

### 3. What are the disadvantages of chaining?

Chaining increases latency and API cost and can propagate errors. Later prompts
may receive incomplete or inaccurate intermediate output.

### 4. What is a system prompt?

A system prompt defines role and behavior. Here it tells the model to act as an
HR assistant and follow extraction or matching instructions.

### 5. What is a user prompt?

A user prompt contains the task-specific input for a model turn. It supplies
the resume or job text in this example.

### 6. How are intermediate results passed?

The `candidate` and `jd` variables hold the model's text output. They are
formatted into the user prompt for the final comparison.

### 7. Why extract candidate and job skills separately?

Separate extraction creates focused tasks and makes intermediate results easier
to inspect and validate before matching.

### 8. What is output grounding?

Grounding means the answer is supported by supplied source text. Resume matching
must not invent experience or skills absent from the resume.

### 9. How should comma-separated output be validated?

The application should split on commas, trim whitespace, remove empty values,
normalize duplicates and aliases, and reject unexpected formatting.

### 10. How would structured resume matching be implemented?

Use Pydantic schemas for skills, experience, required qualifications, match
score, missing skills, and verdict. Validate the model output before using it.

### 11. How can hallucinations be reduced?

Use source-only instructions, grounded evidence fields, strict schemas,
confidence indicators, and post-generation checks against extracted source text.

### 12. Why are `sleep()` calls used?

They add a fixed delay between requests to demonstrate basic throttling. They
do not implement provider-aware rate limiting or retries.

### 13. How should rate limits be handled in production?

Read retry guidance from provider responses, retry with exponential backoff and
jitter, limit concurrency, and surface persistent failures clearly.

### 14. How can this workflow be tested?

Mock the Groq client and test extraction, comparison, malformed output,
missing API keys, empty documents, provider timeouts, and rate-limit responses.

### 15. What are fairness concerns in resume scoring?

The model should not infer protected characteristics or use sensitive personal
attributes. HR decisions require human review, transparent criteria, bias
testing, source grounding, and applicable legal compliance.