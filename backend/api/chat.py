
from fastapi import APIRouter, HTTPException

from backend.models.requests import ChatRequest, CompareRequest
from backend.services.chat_history import (
    create_conversation,
    get_conversation,
    get_history,
    save_message,
)
from multillm.manager import MultiLLMManager


router = APIRouter(prefix="/api", tags=["Chat"])
manager = MultiLLMManager()


def get_or_create_conversation(conversation_id, title, conversation_type):
    """Create a conversation or validate its ID and category."""

    if conversation_id is None:
        return create_conversation(
            title=title[:50],
            conversation_type=conversation_type,
        )

    conversation = get_conversation(conversation_id)

    if conversation is None:
        raise HTTPException(status_code=404, detail="Conversation not found")

    if conversation["conversation_type"] != conversation_type:
        raise HTTPException(
            status_code=400,
            detail=f"This conversation is not a {conversation_type} conversation",
        )

    return conversation_id


@router.post("/chat")
async def chat(request: ChatRequest):
    try:
        model = request.model.lower().strip()

        if model not in ["gemini", "nemotron"]:
            raise HTTPException(
                status_code=400,
                detail="Model must be gemini or nemotron",
            )

        conversation_id = get_or_create_conversation(
            request.conversation_id,
            request.prompt,
            model,
        )

        history = get_history(conversation_id, model)

        response = await manager.generate(
            model=model,
            prompt=request.prompt,
            history=history,
        )

        save_message(conversation_id, model, "user", request.prompt)
        save_message(conversation_id, model, "assistant", response)

        return {
            "conversation_id": conversation_id,
            "conversation_type": model,
            "model": model,
            "prompt": request.prompt,
            "response": response,
        }

    except HTTPException:
        raise
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception as error:
        print(f"Chat error: {error}")
        raise HTTPException(
            status_code=500,
            detail="An error occurred while generating the response.",
        )


@router.post("/compare")
async def compare(request: CompareRequest):
    try:
        conversation_id = get_or_create_conversation(
            request.conversation_id,
            request.prompt,
            "multillm",
        )

        histories = {
            model: get_history(conversation_id, model)
            for model in ["gemini", "nemotron"]
            if model in manager.providers
        }

        responses = await manager.compare(
            prompt=request.prompt,
            histories=histories,
        )

        # Save only successful responses.
        for model, response in responses.items():
            if response.startswith("Error generating response:"):
                continue

            save_message(conversation_id, model, "user", request.prompt)
            save_message(conversation_id, model, "assistant", response)

        return {
            "conversation_id": conversation_id,
            "conversation_type": "multillm",
            "prompt": request.prompt,
            "responses": responses,
        }

    except HTTPException:
        raise
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception as error:
        print(f"Comparison error: {error}")
        raise HTTPException(
            status_code=500,
            detail="An error occurred while comparing the models.",
        )
