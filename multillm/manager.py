import asyncio

from .base import BaseLLM
from .gemini_client import GeminiClient
from .nemotron_client import NemotronClient


class MultiLLMManager:
    """Manages Gemini and NVIDIA Nemotron."""

    def __init__(self):
        self.providers: dict[str, BaseLLM] = {}

        self._initialize_provider(
            "gemini",
            GeminiClient,
        )

        self._initialize_provider(
            "nemotron",
            NemotronClient,
        )

    def _initialize_provider(
        self,
        name: str,
        client_class,
    ):
        """Initialize a provider if its API credentials are available."""

        try:
            self.providers[name] = client_class()

        except ValueError:
            pass

    
    async def generate(
        self,
        model: str,
        prompt: str,
        history: list[dict[str, str]] | None = None,
    ) -> str:
        """Generate a response using one selected provider."""

        model = model.lower().strip()

        if model not in self.providers:
            raise ValueError(
                f"Model '{model}' is not available."
            )

        return await self.providers[model].generate(
            prompt,
            history=history,
        )

    
    async def compare(
        self,
        prompt: str,
        histories: dict[str, list[dict[str, str]]] | None = None,
    ) -> dict[str, str]:
        """
        Send the same prompt to all available providers concurrently,
        using each provider's own conversation history.
        """

        if histories is None:
            histories = {}

        tasks = {
            model: client.generate(
                prompt,
                history=histories.get(model, []),
            )
            for model, client in self.providers.items()
        }

        results = await asyncio.gather(
            *tasks.values(),
            return_exceptions=True,
        )

        responses = {}

        for model, result in zip(tasks.keys(), results):
            if isinstance(result, Exception):
                responses[model] = (
                    f"Error generating response: {str(result)}"
                )
            else:
                responses[model] = result

        return responses