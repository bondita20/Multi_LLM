
from abc import ABC, abstractmethod
from typing import Optional


class BaseLLM(ABC):
    """Base interface for all LLM providers."""

    @abstractmethod
    async def generate(
        self,
        prompt: str,
        history: Optional[list[dict[str, str]]] = None,
    ) -> str:
        """Generate a response using the prompt and optional chat history."""
        pass