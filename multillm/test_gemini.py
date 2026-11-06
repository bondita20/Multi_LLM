import asyncio

from .gemini_client import GeminiClient


async def main():
    client = GeminiClient()

    question = "What is artificial intelligence? Explain it in two sentences."

    response = await client.generate(question)

    print("\n--- Gemini Response ---")
    print(response)


if __name__ == "__main__":
    asyncio.run(main())