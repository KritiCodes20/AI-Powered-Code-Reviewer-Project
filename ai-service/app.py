from flask import Flask, request, jsonify

app = Flask(__name__) # name is built-in variable which tells file location

@app.route("/")
def home():
    return "Flask AI Service is Running"

@app.route("/health")
def health():
    return{"status": "OK"}

@app.route("/review", methods=["POST"])
def review_code():
    return jsonify({"message":"Mock response"})

if __name__ == "__main__":
    app.run(port=8000, debug=True)