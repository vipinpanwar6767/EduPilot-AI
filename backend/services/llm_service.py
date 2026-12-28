from prompts.system_prompt import SYSTEM_PROMPT
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

client = genai.Client(api_key=api_key)


def generate_response(prompt):

    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        system_instruction=SYSTEM_PROMPT,
        input=prompt,
        generation_config={
            "max_output_tokens": 500
        }
    )

    return response.output_text