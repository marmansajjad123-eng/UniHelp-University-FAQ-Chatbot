
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=API_KEY)

SYSTEM_INSTRUCTION = """
You are a helpful University Student AI Assistant.
Answer university and general questions.
Use simple English.
Keep answers clear and concise.
Give examples when useful.
If unsure, say so honestly.
"""

def get_answer(user_question):

    start_time = time.time()

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=user_question,
        config={
            "system_instruction": SYSTEM_INSTRUCTION,
            "max_output_tokens": 500,
            "temperature": 0.5
        }
    )

    response_time = round(time.time() - start_time, 2)

    print(f"Gemini Response Time: {response_time} seconds")

    return response.text, response_time
