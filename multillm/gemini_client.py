
from google import genai
from google.genai import types

from backend.config import GEMINI_API_KEY
from .base import BaseLLM


class GeminiClient(BaseLLM):
    """Client responsible for communicating with Google Gemini."""

    def __init__(self, model: str = "gemini-3.6-flash"):
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is not configured.")

        self.model = model
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    async def generate(
        self,
        prompt: str,
        history: list[dict[str, str]] | None = None,
    ) -> str:
        """Generate a response using the prompt and previous messages."""

        contents = []

        # Add previous conversation messages
        if history:
            for message in history:
                role = message["role"]

                # Gemini uses "model" instead of "assistant"
                if role == "assistant":
                    role = "model"

                contents.append(
                    types.Content(
                        role=role,
                        parts=[
                            types.Part.from_text(
                                text=message["content"]
                            )
                        ],
                    )
                )

        # Add the current user prompt
        contents.append(
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text=prompt)
                ],
            )
        )

        response = self.client.models.generate_content(
            model=self.model,
            contents=contents,
        )

        return response.text