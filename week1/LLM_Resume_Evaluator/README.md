# LLM Resume Evaluator

An end-to-end exercise that extracts resume text, converts resumes and job
requirements into structured Pydantic data, compares candidates with a job
description, and ranks them by match score.

## Features

- Reads PDF and DOCX resume files
- Extracts structured resume information with an LLM
- Extracts structured fields from a job description
- Calculates a 0-100 match score
- Lists matching skills, missing skills, experience status, and a verdict
- Displays the top two and lowest two candidates

## Project Structure

```text
LLM_Resume_Evaluator/
├── resume/          # Input PDF and DOCX resumes
├── resume_parser.py # Parsing and candidate ranking workflow
├── pyproject.toml
└── uv.lock
```

## Setup

Create `.env` in this directory:

```env
GROQ_API_KEY=your_api_key_here
```

Install dependencies:

```powershell
uv sync
```

Add PDF or DOCX files to `resume/`, then run:

```powershell
uv run resume_parser.py
```

## How It Works

1. The job description is converted into a `JobD` Pydantic model.
2. PDF or DOCX text is extracted from each resume.
3. The LLM converts resume text into a `Resume` Pydantic model.
4. The job and resume models are sent back to the LLM for comparison.
5. The result is validated as a `MatchResult`.
6. Candidates are sorted and the top and lowest matches are printed.

## Responsible Use

This project is a learning example, not a production recruitment system. Resume
review should not be based only on an automated score. An automated decision
can be affected by incomplete parsing, model bias, and uncertain extraction.

## Interview Questions and Answers

### 1. What problem does this project solve?

It converts unstructured PDF and DOCX resumes into typed data, compares them
with job requirements, and presents candidate match rankings.

### 2. Why use separate Pydantic models?

`JobD`, `Resume`, `Experience`, and `MatchResult` each describe a distinct
data boundary. Separate models improve validation and make parsing or scoring
failures easier to locate.

### 3. How are PDF and DOCX files processed?

PyPDF extracts text from PDF pages, while python-docx extracts text from DOCX
paragraphs and tables.

### 4. Why is parsing text with an LLM useful?

Resumes use inconsistent headings and layouts. The LLM can extract values based
on meaning rather than depending only on exact section names.

### 5. What are the risks of matching candidates automatically?

Risks include missing text, OCR or extraction errors, model hallucinations,
prompt bias, and using an automated score as the sole hiring decision.

### 6. How can the project be improved for production?

Possible improvements include text quality checks, OCR, retries, test fixtures,
deterministic parsing, audit logs, cost controls, explicit confidence scores,
human review, and bias evaluation.

### 7. Why delay API calls with `time.sleep()` in this example?

The delay is intended to reduce the chance of hitting provider rate limits.
Production systems should use proper retry policies, backoff, and rate-limit
handling instead of fixed delays alone.