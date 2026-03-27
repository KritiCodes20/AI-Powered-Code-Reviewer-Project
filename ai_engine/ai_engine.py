import json
import os
from openai import OpenAI
from dotenv import load_dotenv

# ✅ Load environment variables
load_dotenv()

# ✅ Get API key from .env
api_key = os.getenv("OPENAI_API_KEY")

# 🔍 Debug (remove later)
print("Loaded API Key:", api_key)

# ❗ Safety check
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env")

# ✅ Initialize client properly
client = OpenAI(api_key=api_key)


def analyze(code):
    prompt = f"""
You are a strict code reviewer.
Return ONLY JSON. No text before or after.
Format:
{{
  "bugs": [],
  "suggestions": [],
  "complexity": ""
}}
Code:
{code}
"""
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        content = response.choices[0].message.content.strip()

        # Remove markdown if present
        if content.startswith("```"):
            content = content.replace("```json", "").replace("```", "").strip()

        return json.loads(content)

    except Exception as e:
        return {
            "bugs": [],
            "suggestions": ["AI analysis failed"],
            "complexity": "N/A",
            "error": str(e)
        }