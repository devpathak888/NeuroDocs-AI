from fastapi import APIRouter, UploadFile, File
from services.pdf_loader import extract_pdf_text

import shutil
import os

router = APIRouter()

UPLOAD_DIR = "uploads"

if not os.path.exists(UPLOAD_DIR):
    os.mkdir(UPLOAD_DIR)


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    pages = extract_pdf_text(file_path)

    return {
        "message": "PDF uploaded and processed successfully",
        "total_pages": len(pages),
        "preview": pages[:2]
    }