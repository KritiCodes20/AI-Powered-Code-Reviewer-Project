from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask AI Service is Running"

@app.route("/health")
def health():
    return {"status": "OK"}

@app.route('/review', methods=['POST'])
def review_code():
    data = request.get_json()

    if not data or 'code' not in data:
        return jsonify({"error": "No input provided or 'code' field missing"}), 400
    
    code = data.get('code', '')
    issues = []

    # --- Rule 1: Check for assignment vs comparison ---
    if "=" in code and "==" not in code:
        issues.append({
            "line": 1,
            "issue": "Possible assignment used instead of comparison",
            "severity": "high",
            "suggestion": "Use '==' or '===' for comparison"
        })

    # --- Rule 2: Check for undefined variables (Mock example) ---
    if "console.log(c)" in code:
        issues.append({
            "line": 1,
            "issue": "Variable 'c' is not defined",
            "severity": "high",
            "suggestion": "Declare variable before use"
        })   
        
    # --- Rule 3: Check for outdated 'var' keyword ---
    if "var " in code:
        issues.append({
            "line": 1,
            "issue": "Use of 'var' instead of 'let/const'",
            "severity": "low",
            "suggestion": "Use 'let' or 'const' for better scoping"
        })        

    # Constructing the response to match what React expects
    mock_response = {
        "summary": "Mock Analysis: Manual checks completed.",
        "issues": issues,
        "improved_code": code.replace("var ", "const ") if "var " in code else code
    }

    return jsonify(mock_response), 200

if __name__ == "__main__":
    # Running on port 8000 to match your Node.js axios call
    app.run(port=8000, debug=True)