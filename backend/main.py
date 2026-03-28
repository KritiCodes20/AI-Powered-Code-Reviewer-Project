from fastapi import FastAPI
from analyzer.analysis import analyze_code
from ai_engine.ai_engine import analyze
from models import CodeRequest

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Code Reviewer Backend Running 🚀"}

@app.post("/review")
def review(request: CodeRequest):
    code = request.code

    rule_based = analyze_code(code)
    ai_based = analyze(code)

    return {
        "rule_based": rule_based,
        "ai_based": ai_based
    }