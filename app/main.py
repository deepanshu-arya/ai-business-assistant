from fastapi import FastAPI, UploadFile, File
from app.ai.client import ask_ai
from app.ai.prompts import sales_analysis_prompt
from app.services.sales_analysis import analyze_sales_data
from app.services.insights import generate_business_insights
from app.ai.prompts import build_sales_prompt

app = FastAPI(title="AI Business Assistant")

@app.post("/analyze-sales")
def analyze_sales(data: str):
    messages = sales_analysis_prompt(data)
    result = ask_ai(messages)
    return {"insights": result}

@app.post("/upload-sales")
async def upload_sales(file: UploadFile = File(...)):

    result = analyze_sales_data(file.file)

    return {
        "sales_summary": result
    }

@app.post("/upload1-sales")
async def upload1_sales(file: UploadFile = File(...)):

    result = analyze_sales_data(file.file)

    insights = generate_business_insights(result)

    return {
        "sales_summary": result,
        "ai_insights": insights
    }

@app.post("/upload2-sales")
async def upload2_sales(file: UploadFile = File(...)):

    result = analyze_sales_data(file.file)

    prompt = build_sales_prompt(result)

    messages = [
        {"role": "user", "content": prompt}
    ]

    ai_response = ask_ai(messages)

    return {
        "sales_summary": result,
        "ai_insights": ai_response
    }

@app.get("/ask-business-ai")
def ask_business_ai(question: str):

    messages = [
        {"role": "user", "content": question}
    ]

    result = ask_ai(messages)

    return {"answer": result}
