
import shutil
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_loader import load_pdf
from app.services.text_splitter import split_documents
from app.rag.vector_store import (
    create_vector_store,
    CHROMA_DIR
)


router = APIRouter()

BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BASE_DIR / "uploads"

UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    file_path = UPLOAD_DIR / f"{uuid4().hex}.pdf"

    try:

        # Save uploaded PDF
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Load PDF
        documents = load_pdf(str(file_path))

        if not documents:
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF."
            )

        # Create chunks
        chunks = split_documents(documents)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No useful text chunks found."
            )

        # Replace previous test database
        if CHROMA_DIR.exists():
            shutil.rmtree(CHROMA_DIR)

        # Create vector database
        vector_store = create_vector_store(chunks)

        return {
            "message": "Document uploaded successfully!",
            "filename": file.filename,
            "total_pages": len(documents),
            "total_chunks": len(chunks),
            "status": "ready"
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(e)}"
        )

    finally:
        await file.close()

        if file_path.exists():
            file_path.unlink()
