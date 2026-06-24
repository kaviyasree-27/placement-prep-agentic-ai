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


def classify_domain(user_input):

    prompt = f"""
Classify the student's placement topic.

Possible Domains:

DSA
DBMS
OS
CN
SQL
Aptitude
HR
Resume
Mixed

Student Input:
{user_input}

Return ONLY the domain name.
"""

    response = model.generate_content(prompt)

    return response.text.strip()