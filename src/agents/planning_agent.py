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


def generate_plan(
        assessment,
        domain):

    prompt = f"""
You are a Placement Preparation Planner.

Assessment:
{assessment}

Domain:
{domain}

Generate:

1. Today's Study Plan
2. Time Allocation
3. Practice Questions
4. Weakness Focus
5. Expected Outcome

Be specific.
"""

    response = model.generate_content(prompt)

    return response.text