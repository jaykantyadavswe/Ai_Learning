# Day 4: Pydantic Structured Output

This exercise asks an LLM to extract customer ticket details and validates the
JSON response with a Pydantic model.

## Concepts

- Generate a JSON schema from Pydantic with `model_json_schema()`
- Request JSON output from the model
- Parse JSON safely with `json.loads()`
- Validate response fields through a Pydantic model

## Pydantic Model

`CustomerTicket` contains:

- Name
- Address
- Email
- Phone
- Issue

## Run

Create `.env`, sync dependencies, and execute:

```powershell
uv sync
uv run json_pydantic.py
```

Invalid or missing JSON fields should raise a validation or parsing error instead
of silently continuing.

## Interview Questions and Answers

### 1. Why validate LLM-generated JSON?

LLM output is probabilistic and may contain invalid JSON, wrong types, missing
fields, or invented values. Validation prevents untrusted data from silently
entering application logic.

### 2. What does `model_json_schema()` do?

It generates a JSON Schema representation of a Pydantic model that can be used
in prompts or structured-output configurations.

### 3. What is Pydantic?

Pydantic is a Python library for defining typed data models and validating
runtime values against them.

### 4. How does `CustomerTicket(**data_file)` work?

Pydantic reads the dictionary and creates a `CustomerTicket` instance after
checking that all required fields exist and match their declared types.

### 5. What should an application do when validation fails?

It should detect the failure, log or report the parsing issue, avoid using
unvalidated fields, and retry or return a safe error according to the product
requirements.