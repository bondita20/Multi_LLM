
from fastapi import APIRouter, HTTPException

from backend.services.chat_history import (
    create_conversation,
    get_conversation,
    get_history,
    get_connection,
)


router = APIRouter(
    prefix="/api/history",
    tags=["Chat History"],
)


@router.post("")
def create_new_conversation(
    title: str = "New conversation",
    conversation_type: str = "gemini",
):
    """Create a new conversation."""
    allowed_types = {"gemini", "nemotron", "multillm"}

    if conversation_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="conversation_type must be gemini, nemotron, or multillm",
        )

    conversation_id = create_conversation(
        title=title,
        conversation_type=conversation_type,
    )

    return get_conversation(conversation_id)


@router.get("/{conversation_type}")
def list_conversations(conversation_type: str):
    """List conversations for a particular category."""
    allowed_types = {"gemini", "nemotron", "multillm"}

    if conversation_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="conversation_type must be gemini, nemotron, or multillm",
        )

    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT conversation_id, title, created_at, conversation_type
            FROM conversations
            WHERE conversation_type = ?
            ORDER BY created_at DESC
            """,
            (conversation_type,),
        ).fetchall()

    return [dict(row) for row in rows]


@router.get("/conversation/{conversation_id}")
def retrieve_conversation(conversation_id: str):
    """Retrieve conversation details and messages."""
    conversation = get_conversation(conversation_id)

    if conversation is None:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found",
        )

    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT message_id, model, role, content, created_at
            FROM messages
            WHERE conversation_id = ?
            ORDER BY message_id ASC
            """,
            (conversation_id,),
        ).fetchall()

    return {
        **conversation,
        "messages": [dict(row) for row in rows],
    }


@router.get("/{conversation_id}/{model}")
def retrieve_model_history(
    conversation_id: str,
    model: str,
):
    """Retrieve the messages for one model."""
    conversation = get_conversation(conversation_id)

    if conversation is None:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found",
        )

    if model not in {"gemini", "nemotron"}:
        raise HTTPException(
            status_code=400,
            detail="Model must be gemini or nemotron",
        )

    return {
        "conversation_id": conversation_id,
        "model": model,
        "messages": get_history(conversation_id, model),
    }


@router.delete("/{conversation_id}")
def remove_conversation(conversation_id: str):
    """Delete a conversation and its messages."""
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM conversations WHERE conversation_id = ?",
            (conversation_id,),
        )

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found",
        )

    return {
        "message": "Conversation deleted successfully",
        "conversation_id": conversation_id,
    }
