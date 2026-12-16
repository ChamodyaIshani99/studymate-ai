
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.rag.vector_store import load_vector_store
from app.rag.rag_pipeline import run_rag_pipeline


router = APIRouter()


class ChatRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000
    )


@router.post("/chat")
def chat_with_document(request: ChatRequest):

    try:

        question = request.question.strip()

        if not question:
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty."
            )

        # Load existing vector database
        vector_store = load_vector_store()

        # Execute RAG pipeline
        result = run_rag_pipeline(
            vector_store,
            question,
            k=3
        )

        return {
            "question": result["question"],
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except HTTPException:
        raise

    except FileNotFoundError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat processing failed: {str(e)}"
        )
