import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def assess_student(user_input, domain):

    prompt = f"""
You are a Placement Assessment Agent.

Domain:
{domain}

Student Response:
{user_input}

Analyze:

1. Current Skill Level
2. Strong Areas
3. Weak Areas
4. Missing Concepts
5. Placement Readiness Percentage

Return a structured assessment.
"""

    response = model.generate_content(prompt)

    return response.text