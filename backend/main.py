from fastapi import FastAPI 
app = FastAPI()
@app.get("/")
def home():
     return {"message": "AI Code Reviewer Backend Running"}


from analyzer.analysis import analyze_code
@app.post("/review")
def review(code: str): 
     result = analyze_code(code)
     return {"analysis": result}

