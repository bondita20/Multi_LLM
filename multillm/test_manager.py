import asyncio

from .manager import MultiLLMManager


async def main():
    manager = MultiLLMManager()

    print("Available providers:")
    print(list(manager.providers.keys()))

    response = await manager.generate(
        model="gemini",
        prompt="What is artificial intelligence? Explain in two sentences."
    )

    print("\n--- Gemini Response ---")
    print(response)


if __name__ == "__main__":
    asyncio.run(main())