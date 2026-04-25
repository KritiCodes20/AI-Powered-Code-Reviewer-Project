from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL_NAME = "meta-llama/llama-3-8b-instruct"

@app.route("/")
def home():
    return "Flask AI Service is Running"
if not OPENROUTER_API_KEY:
    raise ValueError("Missing OPENROUTER_API_KEY in .env")


# ✅ -------- Schema Validation --------
def validate_schema(data):  
    if not isinstance(data, dict):
        return False

    if "issues" not in data or not isinstance(data["issues"], list):
        return False

    for issue in data["issues"]:
        if not isinstance(issue, dict):
            return False
        required = ["line", "issue", "severity", "suggestion"]
        if not all(k in issue for k in required):
            return False

    return True


# ✅ -------- Safe JSON Parse --------
def safe_json_parse(text):
    try:
        return json.loads(text)
    except:
        return None


# ✅ -------- Static Checks with Line Detection --------
def static_checks(code):
    issues = []
    lines = code.split("\n")

    for i, line in enumerate(lines, start=1):
        if "eval(" in line:
            issues.append({
                "line": i,
                "issue": "Use of eval() (security risk)",
                "severity": "high",
                "suggestion": "Replace eval(...) with direct expression (e.g., result * 2)",
                "source": "static"
            })

        if "var " in line:
            issues.append({
                "line": i,
                "issue": "Usage of 'var' (outdated)",
                "severity": "low",
                "suggestion": "Use let or const instead",
                "source": "static"
            })

    return issues


# ✅ -------- Deduplicate Issues --------
def deduplicate_issues(issues):
    seen = set()
    unique = []

    for issue in issues:
        key = (issue.get("issue").lower(), issue.get("line"))
        if key not in seen:
            seen.add(key)
            unique.append(issue)

    return unique


@app.route("/review", methods=["POST"])
def review_code():
    try:
        data = request.get_json()

        if not data or "code" not in data:
            return jsonify({"error": "Missing code input"}), 400

        code_content = data.get("code", "")
        language = data.get("language", "javascript")

        # 🔥 FINAL STRONG PROMPT
        prompt = f"""
Analyze this {language} code as a strict senior engineer.

RETURN STRICT JSON ONLY:
{{
  "summary": "2-3 sentence explanation including code quality, major issues (if any), and improvement suggestion",
  "issues": [
    {{
      "line": 1,
      "issue": "Description",
      "severity": "low|medium|high",
      "suggestion": "Fix"
    }}
  ],
  "improved_code": "Full corrected code"
}}

RULES:
1. Analyze ONLY the given code.
2. Report ONLY real, visible issues.
3. If NO critical issues:
   - Still suggest minor improvements (readability, best practices).
4. Always provide a meaningful summary (at least 1–2 sentences).
5. Avoid generic phrases like "code looks fine".
6. If code is correct:
   - issues = []
   - BUT improved_code should still enhance readability or best practices.
7. Fix ALL detected issues in improved_code.
8. Prefer modern best practices (e.g., let/const over var).
9. Do NOT invent undefined variables or runtime assumptions.
10. Suggestions must be specific and actionable.


CODE:
{code_content}
"""

        # ✅ Retry API
        response = None
        for _ in range(2):
            try:
                response = requests.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": MODEL_NAME,
                        "messages": [
                            {"role": "system", "content": "Return only valid JSON."},
                            {"role": "user", "content": prompt}
                        ],
                        "temperature": 0.0,
                        "response_format": {"type": "json_object"}
                    },
                    timeout=20
                )
                break
            except requests.exceptions.Timeout:
                continue

        if not response or response.status_code != 200:
            return jsonify({"error": "API failed"}), 500

        result = response.json()

        choices = result.get("choices", [])
        if not choices:
            raise ValueError("No response from AI")

        ai_output = choices[0].get("message", {}).get("content", "")

        parsed_output = safe_json_parse(ai_output)
        if not parsed_output:
            raise ValueError("Invalid JSON from AI")

        if not validate_schema(parsed_output):
            raise ValueError("Invalid schema from AI")

        # ✅ Merge AI + Static
        ai_issues = parsed_output.get("issues", [])
        for issue in ai_issues:
            issue["source"] = "ai"

        static_issues = static_checks(code_content)

        issues = ai_issues + static_issues

        # ✅ Deduplicate
        issues = deduplicate_issues(issues)

        # ✅ Normalize severity
        for issue in issues:
            if issue.get("severity") not in ["low", "medium", "high"]:
                issue["severity"] = "medium"

        return jsonify({
    "summary": parsed_output.get("summary") or "Code analyzed successfully",
    "issues": issues or [],
    "issue_count": len(issues),
    "improved_code": parsed_output.get("improved_code") or code_content
})

    except Exception as e:
     print("AI ERROR:", str(e))  # for debugging

    return jsonify({
        "summary": "AI could not generate full analysis",
        "issues": [],
        "issue_count": 0,
        "improved_code": "",
        "error": str(e)
    }), 200   # 👈 IMPORTANT: send 200, not 500

if __name__ == "__main__":
    app.run(port=8000, debug=True)