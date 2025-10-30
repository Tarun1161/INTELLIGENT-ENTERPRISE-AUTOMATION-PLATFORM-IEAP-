# Mini IEAP - Python AI Microservices

## Overview
Microservices:
- resume_parser_service (FastAPI) - /parse_resume
- invoice_ocr_service (FastAPI) - /extract_invoice
- email_chatbot_service (FastAPI) - /summarize_email
- api_gateway (FastAPI) - /resume/parse, /invoice/extract, /email/summarize

## Run locally (dev)
1. Activate venv:
   venv\Scripts\activate
2. Install:
   pip install -r requirements.txt
3. Start services:
   uvicorn resume_parser_service.main:app --reload --port 8000
   uvicorn invoice_ocr_service.main:app --reload --port 8001
   uvicorn email_chatbot_service.main:app --reload --port 8002
   uvicorn api_gateway.main:app --reload --port 8080

## Docker (optional)
docker-compose up --build

## Endpoints
- POST /resume/parse (multipart form file)
- POST /invoice/extract (multipart form file)
- POST /email/summarize (form field content)

## Demo script
1. curl -F "file=@sample_resume.docx" http://127.0.0.1:8080/resume/parse
2. curl -F "file=@sample_invoice.png" http://127.0.0.1:8080/invoice/extract
3. curl -F "content=Meeting" http://127.0.0.1:8080/email/summarize
