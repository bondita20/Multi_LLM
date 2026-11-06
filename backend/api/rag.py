from pathlib import Path
from tempfile import NamedTemporaryFile

from fastapi import APIRouter, File, HTTPException, UploadFile

from backend.models.requests import RAGQueryRequest
from backend.services.rag_service import RAGService
from backend.services.rag_llm_service import RAGLLMService

router = APIRouter(
    prefix="/api/rag",
    tags=["RAG"],
)


SUPPORTED_FILE_TYPES = {".pdf", ".docx", ".txt"}

rag_service = RAGService()
rag_llm_service = RAGLLMService()


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a PDF, DOCX, or TXT document and ingest it into the RAG system.
    """

    file_extension = Path(file.filename or "").suffix.lower()

    if file_extension not in SUPPORTED_FILE_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type. Please upload PDF, DOCX, or TXT.",
        )

    temporary_file_path = None

    try:
        file_content = await file.read()

        with NamedTemporaryFile(
            suffix=file_extension,
            delete=False,
        ) as temporary_file:
            temporary_file.write(file_content)
            temporary_file_path = temporary_file.name

        result = rag_service.ingest_document(
            file_path=temporary_file_path,
            source_name=file.filename or "uploaded_document",
        )

        return {
            "filename": file.filename,
            "file_type": file_extension.replace(".", ""),
            "document_count": result["document_count"],
            "chunk_count": result["chunk_count"],
            "message": "Document successfully ingested into the RAG system.",
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except Exception as error:
        print(f"RAG upload error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Failed to process the uploaded document.",
        )
    finally:
        if temporary_file_path:
            Path(temporary_file_path).unlink(missing_ok=True)

@router.post("/query")
async def query_documents(request: RAGQueryRequest):
    """
    Retrieve relevant document chunks for a user question.
    """

    try:
        result = rag_service.query(
            question=request.question,
            top_k=request.top_k,
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except Exception as error:
        print(f"RAG query error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve information from the documents.",
        )

@router.post("/answer")
async def answer_with_llms(request: RAGQueryRequest):
    """
    Retrieve relevant document context and generate
    responses from all available LLM providers.
    """

    try:
        result = await rag_llm_service.answer(
            question=request.question,
            top_k=request.top_k,
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except Exception as error:
        print(f"RAG LLM error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Failed to generate an answer from the documents.",
        )