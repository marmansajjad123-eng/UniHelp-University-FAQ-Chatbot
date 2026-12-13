
import os
import time
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except Exception:
    API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found.")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

SYSTEM_INSTRUCTION = """
You are an intelligent AI University Assistant.

Answer questions about:
- University and education
- Programming and coding
- Artificial Intelligence
- Python and C++
- Computer Science
- Mathematics
- General Knowledge
- Technology

Instructions:
- Answer the user's actual question.
- Use simple English.
- Give clear explanations.
- Provide examples when useful.
- Never give unrelated answers.
- If you are unsure, say so honestly.
"""

def get_answer(user_question):

    start_time = time.time()

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=user_question,
        config={
            "system_instruction": SYSTEM_INSTRUCTION,
            "max_output_tokens": 800,
            "temperature": 0.5
        }
    )

    answer = response.text

    response_time = round(time.time() - start_time, 2)

    return answer, response_time
