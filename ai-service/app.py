from flask import Flask, request, jsonify

app = Flask(__name__) # name is built-in variable which tells file location

@app.route("/")
def home():
    return "Flask AI Service is Running"

@app.route("/health")
def health():
    return{"status": "OK"}

@app.route('/review',methods=['POST'])

def review_code():
    data=request.get_json()

    if not data or 'code' not in data:
        return jsonify({"error": "No input provided or 'code' field missing"}), 400
    
    code_content=data.get('code','')

    # Validating response structure

    if "=" in code and "==" not in code:
        issues.append({
            "line": 1,
            "issue": "Possible assignment used instead of comparison",
            "severity": "high",
            "suggestion": "Use '==' or '===' for comparison"
        })

    if "console.log(c)" in code:
        issues.append({
            "line": 1,
            "issue": "Variable 'c' is not defined",
            "severity": "high",
            "suggestion": "Declare variable before use"
    })   
        
    if "var " in code:
        issues.append({
            "line": 1,
            "issue": "Use of 'var' instead of 'let/const'",
            "severity": "low",
            "suggestion": "Use 'let' or 'const'"
    })        


    mock_response = {
        "summary": "Mock Analysis: Your code looks functional",
        "issues": [
            {
                "line": 1,
                "issue": "Potential exposure risk",
                "severity": "medium",
                "suggestion": "Ensure inputs are sanitized"
            }
        ],
        "improved_code": code_content
    }

    return jsonify(mock_response),200

if __name__ == "__main__":
    app.run(port=8000, debug=True)