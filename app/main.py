
from fastapi import FastAPI, UploadFile, File, HTTPException
from pypdf import PdfReader
from io import BytesIO

app = FastAPI(
    title="CloudMate AI Assistant",
    description="An AI-powered study assistant",
    version="1.0"
)

@app.get("/")
def home():
    return {"message": "Welcome to CloudMate"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    content = await file.read()

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    try:
        reader = PdfReader(BytesIO(content))

        if reader.is_encrypted:
            raise HTTPException(
                status_code=400,
                detail="Encrypted PDFs are not supported"
            )

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return {
            "filename": file.filename,
            "total_pages": len(reader.pages),
            "extracted_text": text[:5000]
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not process this PDF"
        )
