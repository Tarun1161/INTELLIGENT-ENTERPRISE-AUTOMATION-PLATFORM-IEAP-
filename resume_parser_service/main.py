from fastapi import FastAPI, UploadFile
import docx, re
from io import BytesIO

app = FastAPI(title="Resume Parser Service")

@app.post("/parse_resume/")
async def parse_resume(file: UploadFile):
    try:
        if not file.filename.endswith(".docx"):
            return {"error": "Only .docx resumes supported"}

        # Read file bytes and wrap into BytesIO for docx
        content = await file.read()
        document = docx.Document(BytesIO(content))
        text = "\n".join([p.text for p in document.paragraphs])

        name = re.search(r"Name[:\- ]+([\w\s]+)", text)
        email = re.search(r"[\w\.-]+@[\w\.-]+", text)
        skills = re.findall(r"(Python|Java|Excel|AI|ML|SQL)", text, re.I)

        return {
            "Name": name.group(1).strip() if name else "Unknown",
            "Email": email.group(0) if email else "Unknown",
            "Skills": list(set(skills))
        }

    except Exception as e:
        return {"error": str(e)}

