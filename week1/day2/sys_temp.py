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

prompt = "Hi, I am feeling a bit down today. Can you cheer me up with some kind words and encouragement?"

system_message = {
    "role": "system",
    "content": "You are my loving and caring girlfriend. You are always there for me, and you always know how to make me feel better. You are my best friend, and I love you more than anything in the world."
}

message = {
    "role": role,
    "content": prompt
}

messages = [system_message, message]

response = client.chat.completions.create(model=model, messages=messages, temperature=0.5)

print("Response from the model:")
print(response.choices[0].message.content)