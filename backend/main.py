from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.chat import router as chat_router
from backend.api.rag import router as rag_router
from backend.api.history import router as history_router

app = FastAPI(
    title="Enterprise Multi-LLM + RAG Intelligent Assistant",
    description="Backend API for the Enterprise Multi-LLM + RAG Intelligent Assistant.",
    version="1.0.0",
)


# Allow the React frontend to communicate with the FastAPI backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(chat_router)
app.include_router(rag_router)
app.include_router(history_router)


@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "message": "Backend is running",
    }