import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"
role = "user"

prompt = "Explain what tokens are in the context of language models and how they are used."
prompt2 = "What is the difference between tokens and words in natural language processing?"
prompt3 = "How do language models handle tokenization and what are some common tokenization techniques?"

prompts = [prompt, prompt2, prompt3]

for prompt in prompts:
    message = {
        "role": role,
        "content": prompt
    }
    messages = [message]

    response = client.chat.completions.create(
    model=model, messages=messages, temperature=0.5, max_tokens=1024)
    usage = response.usage
    print(f"Prompt: {prompt} -> Tokens used: {usage.total_tokens}, Prompt tokens: {usage.prompt_tokens}, Completion tokens: {usage.completion_tokens} finish reason: {response.choices[0].finish_reason}")

# Prompt: Explain what tokens are in the context of language models and how they are used. -> Tokens used: 2495, Prompt tokens: 87, Completion tokens: 2408
# Prompt: What is the difference between tokens and words in natural language processing? -> Tokens used: 2651, Prompt tokens: 84, Completion tokens: 2567
# Prompt: How do language models handle tokenization and what are some common tokenization techniques? -> Tokens used: 3159, Prompt tokens: 87, Completion tokens: 3072