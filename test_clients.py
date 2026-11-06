
import asyncio

from multillm.gemini_client import GeminiClient
from multillm.nemotron_client import NemotronClient


async def main():
    clients = [
        ("Gemini", GeminiClient()),
        ("Nemotron", NemotronClient()),
    ]

    for name, client in clients:
        print(f"\nTesting {name}...")

        try:
            response = await client.generate(
                "Reply with exactly: Hello, connection successful!"
            )
            print(f"{name} response: {response}")

        except Exception as error:
            print(f"{name} failed: {error}")


if __name__ == "__main__":
    asyncio.run(main())
