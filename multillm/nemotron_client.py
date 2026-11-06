
from openai import AsyncOpenAI

from backend.config import OPENROUTER_API_KEY
from .base import BaseLLM


class NemotronClient(BaseLLM):
    """Client for NVIDIA Nemotron through OpenRouter."""

    def __init__(
        self,
        model: str = "nvidia/nemotron-3-ultra-550b-a55b",
    ):
        if not OPENROUTER_API_KEY:
            raise ValueError(
                "OPENROUTER_API_KEY is not configured."
            )

        self.model = model

        self.client = AsyncOpenAI(
            api_key=OPENROUTER_API_KEY,
            base_url="https://openrouter.ai/api/v1",
        )

    async def generate(
        self,
        prompt: str,
        history: list[dict[str, str]] | None = None,
    ) -> str:
        """Generate a response using the prompt and previous messages."""

        messages = []

        # Add previous conversation messages
        if history:
            for message in history:
                messages.append({
                    "role": message["role"],
                    "content": message["content"],
                })

        # Add the current user prompt
        messages.append({
            "role": "user",
            "content": prompt,
        })

        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            max_tokens=1024,
        )

        return response.choices[0].message.content