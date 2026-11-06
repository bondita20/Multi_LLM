from pydantic import BaseModel, Field
from typing import Optional

class ChatRequest(BaseModel):
    model: str = Field(
        ...,
        description="LLM provider: gemini or nemotron",
    )

    prompt: str = Field(
        ...,
        min_length=1,
        description="User's question or prompt",
    )
    conversation_id: Optional[str] = Field(
        default=None,
        description="ID of the conversation to continue",
    )


class CompareRequest(BaseModel):
    prompt: str = Field(
        ...,
        min_length=1,
        description="Question to send to all available LLMs",
    )

    conversation_id: Optional[str] = Field(
        default=None,
        description="ID of the conversation to continue",
    )

class RAGQueryRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="Question to ask about the uploaded documents",
    )
    top_k: int = Field(
        default=5,
        ge=1,
        le=20,
        description="Number of relevant document chunks to retrieve",
    )