from fastapi import FastAPI, UploadFile
from PIL import Image
import pytesseract

app = FastAPI(title="Invoice OCR Service")

@app.post("/extract_invoice/")
async def extract_invoice(file: UploadFile):
    image = Image.open(await file.read())
    text = pytesseract.image_to_string(image)

    return {
        "RawText": text,
        "InvoiceNumber": text.split("Invoice No:")[-1].split()[0] if "Invoice No:" in text else "Unknown",
        "TotalAmount": text.split("Total:")[-1].split()[0] if "Total:" in text else "Unknown"
    }
