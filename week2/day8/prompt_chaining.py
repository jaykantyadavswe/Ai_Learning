import os
from time import sleep
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API IS NOT AVAILABLE")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"

JD = """
We are hiring a Backend Python Developer.

Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""

RESUME = """
Name: Jaykant kumar

Experience:
3 years as a Software Developer.

Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery backend using
FastAPI and MySQL.

Deployed applications using Docker.
"""

def ask_llm(system_prompt, user_prompt):
    system_message = {
        "role": "system",
        "content": system_prompt
    }

    user_message = {
        "role": "user",
        "content": user_prompt
    }

    messages = [system_message, user_message]

    response = client.chat.completions.create(model=model, messages=messages)
    answer = response.choices[0].message.content
    return answer


def step1_res_extraction():
    #extract skills from resume
    system_prompt = """
    You are a professional HR assistent. Extract the skills from the candidate resume provided.
    Only return the skills no other information. Do not invent any skills by yourself.
    """

    user_prompt = f"""
    Extract the skills from this resume
    {RESUME}
    """

    return ask_llm(system_prompt, user_prompt)

def step2_JD_extraction():
    #extract skills from resume
    system_prompt = """
    You are a professional HR assistent. Extract the skills from the Job descriptions provided.
    Only return the skills no other information. Do not invent any skills by yourself.

    Output Format:
    Skills should be separated by commas. Just return comma seprated skills do not return any other filler information.
    """

    user_prompt = f"""
    Extract the skills from this JD
    {JD}
    """

    return ask_llm(system_prompt, user_prompt)

def step3_match(candidate, jd):
    system_prompt = """
        You are a professional HR assistent. compare the skills of candidate and the skills required in the JD and produce a final score between 1 and 100. 
        also produce a short verdice whether the candidate is a good fit for the role.
    """

    user_prompt = f"""
    Compare and match the skills JD:
    {jd}
    Candidate: 
    {candidate}
    """

    return ask_llm(system_prompt, user_prompt)

candidate = step1_res_extraction()
sleep(2)
jd=step2_JD_extraction()
sleep(2)
score=step3_match(candidate, jd)

print(score)