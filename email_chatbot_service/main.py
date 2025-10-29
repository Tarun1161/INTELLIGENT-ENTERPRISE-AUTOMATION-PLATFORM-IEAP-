from fastapi import FastAPI
from pydantic import BaseModel
import openai

openai.api_key = "your_openai_api_key"  # Use env variable in real use

app = FastAPI(title="Email Summarization / Chatbot Service")

class EmailText(BaseModel):
    content: str

@app.post("/summarize_email/")
async def summarize(email: EmailText):
    prompt = f"Summarize this email professionally:\n{email.content}"
    response = openai.Completion.create(engine="text-davinci-003", prompt=prompt, max_tokens=80)
    return {"summary": response.choices[0].text.strip()}
