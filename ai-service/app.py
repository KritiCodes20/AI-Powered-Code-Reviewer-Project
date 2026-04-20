# from flask import Flask, request, jsonify

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return "Flask AI Service is Running"

# @app.route("/health")
# def health():
#     return {"status": "OK"}

# @app.route('/review', methods=['POST'])
# def review_code():
#     data = request.get_json()

#     if not data or 'code' not in data:
#         return jsonify({"error": "No input provided or 'code' field missing"}), 400
    
#     code = data.get('code', '')
#     issues = []

#     # --- Rule 1: Check for assignment vs comparison ---
#     if "=" in code and "==" not in code:
#         issues.append({
#             "line": 1,
#             "issue": "Possible assignment used instead of comparison",
#             "severity": "high",
#             "suggestion": "Use '==' or '===' for comparison"
#         })

#     # --- Rule 2: Check for undefined variables (Mock example) ---
#     if "console.log(c)" in code:
#         issues.append({
#             "line": 1,
#             "issue": "Variable 'c' is not defined",
#             "severity": "high",
#             "suggestion": "Declare variable before use"
#         })   
        
#     # --- Rule 3: Check for outdated 'var' keyword ---
#     if "var " in code:
#         issues.append({
#             "line": 1,
#             "issue": "Use of 'var' instead of 'let/const'",
#             "severity": "low",
#             "suggestion": "Use 'let' or 'const' for better scoping"
#         })        

#     # Constructing the response to match what React expects
#     mock_response = {
#         "summary": "Mock Analysis: Manual checks completed.",
#         "issues": issues,
#         "improved_code": code.replace("var ", "const ") if "var " in code else code
#     }

#     return jsonify(mock_response), 200

# if __name__ == "__main__":
#     app.run(port=8000, debug=True)

from flask import Flask, request, jsonify
import requests
import os
import json
import re
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")


@app.route("/")
def home():
    return "Flask AI Service is Running"


@app.route("/health")
def health():
    return {"status": "OK"}


@app.route("/review", methods=["POST"])
def review_code():

    data = request.get_json()

    if not data or "code" not in data:
        return jsonify({"error": "Missing code input"}), 400

    code_content = data.get("code")
    language = data.get("language", "javascript")

    prompt = f"""
You are an AI code reviewer.

Analyze the following {language} code and return ONLY valid JSON.

Rules:
- Detect undefined variables as HIGH severity
- Detect syntax errors as HIGH severity
- Detect unused variables as LOW severity
- Detect style issues as LOW severity
- Detect performance issues as MEDIUM severity
- Always classify severity correctly
- Ensure JSON is strictly valid
- Escape newline characters properly
- Do NOT include markdown
- Include briefly explained summarisation

Format:

{{
  "summary": "Brief summarisation of issues and improvements",
  "issues": [
    {{
      "line": number,
      "issue": "descirption",
      "severity": "low|medium|high",
      "suggestion": "recommended fix"
    }}
  ],
  "improved_code": "escaped string version"
}}

Code:
{code_content}
"""

    try:

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "meta-llama/llama-3-8b-instruct",
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "response_format": {"type": "json_object"}
            }
        )

        result = response.json()

        ai_output = result["choices"][0]["message"]["content"]

        try:
            parsed_output = json.loads(ai_output)

        except json.JSONDecodeError:
            print("Raw AI output:", ai_output)

            parsed_output = {
                "summary": "AI formatting issue occurred",
                "issues": [],
                "improved_code": code_content
            }

        return jsonify(parsed_output)

    except Exception as e:

        print("OpenRouter error:", str(e))

        return jsonify({
            "summary": "AI response formatting issue occurred",
            "issues": [],
            "improved_code": code_content
        }), 200

if __name__ == "__main__":
    app.run(port=8000, debug=True)