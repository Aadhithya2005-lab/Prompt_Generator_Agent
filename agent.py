import google.generativeai as genai
import os
from dotenv import load_dotenv
from schema import InstructionSchema
import json

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

def generate_instruction(user_input: str) -> dict:
    prompt = f"""You're a prompt engineer. Based on this request:
---
{user_input}
---
Generate a structured prompt with the following fields:
- target
- purpose
- context
- constraints
- instruction

Return ONLY valid JSON."""

    response = model.generate_content(prompt)
    try:
        content = response.text
        # Optional: parse JSON using `json.loads(content)` if needed
        return content
    except Exception as e:
        return {"error": str(e)}
