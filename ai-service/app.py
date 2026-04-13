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

    mock_response= { 
        "summary":"Mock Analysis: Your code looks functional, but check the suggestions below",
        "rating":99,
        "suggestions":[
            {
                "type": "security",
                "line": 1,
                "issue": "Potential exposure risk.",
                "fix": "Ensure all inputs are sanitized.",
                "severity": "medium"
            }
        ]
    }
    return jsonify(mock_response),200

if __name__ == "__main__":
    app.run(port=8000, debug=True)