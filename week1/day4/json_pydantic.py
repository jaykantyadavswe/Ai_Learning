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

# Structured data 
from pydantic import BaseModel
class CustomerTicket(BaseModel):
    name: str
    address: str
    email: str
    phone: str
    issue: str

schema = CustomerTicket.model_json_schema()

response_format = {
    "type": "json_object",
}

system_prompt = f"""You are a helpful assistant that extracts relevant information from customer tickets.
You will be provided with a customer ticket text, and your task is to extract the relevant information and return it in a structured json format according to the following schema:
{schema}"""

message_system = {
    "role": "system",
    "content": system_prompt
}

text = "Hi, i'm purchasing a new car, but after the purchase, I'm not sure if I made the right choice. my address is 123 Main Street, email: john.doe@example.com, phone: 555-1234."

prompt = f"""This is a customer ticket. please extract the relevant information: {text}"""

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]

response = client.chat.completions.create(model=model, messages=messages, response_format=response_format, temperature=0.5)

answer = response.choices[0].message.content

import json
raw_json = answer
data_file = json.loads(raw_json)

ticket = CustomerTicket(**data_file)

print("Extracted Customer Ticket:")
print(f"Name: {ticket.name}")
print(f"Address: {ticket.address}")
print(f"Email: {ticket.email}")
print(f"Phone: {ticket.phone}")
print(f"Issue: {ticket.issue}")
print("Raw JSON Response:")
print(raw_json)