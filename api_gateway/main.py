from fastapi import FastAPI, File, UploadFile, Form
import httpx

app = FastAPI(title="Intelligent Enterprise Automation Platform - API Gateway")

# ✅ Resume Parser
@app.post("/resume/parse")
async def parse_resume(file: UploadFile = File(...)):
    try:
        async with httpx.AsyncClient() as client:
            files = {'file': (file.filename, await file.read(), file.content_type)}
            response = await client.post("http://127.0.0.1:8000/parse_resume/", files=files)
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ✅ Invoice OCR
@app.post("/invoice/extract")
async def extract_invoice(file: UploadFile = File(...)):
    try:
        async with httpx.AsyncClient() as client:
            files = {'file': (file.filename, await file.read(), file.content_type)}
            response = await client.post("http://127.0.0.1:8001/extract_invoice/", files=files)
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ✅ Email Summarizer
@app.post("/email/summarize")
async def summarize_email(content: str = Form(...)):
    try:
        async with httpx.AsyncClient() as client:
            data = {"content": content}
            response = await client.post("http://127.0.0.1:8002/summarize_email/", json=data)
        return response.json()
    except Exception as e:
        return {"error": str(e)}

# ✅ Health check route
@app.get("/")
def root():
    return {"message": "API Gateway is running! Routes: /resume/parse, /invoice/extract, /email/summarize"}
