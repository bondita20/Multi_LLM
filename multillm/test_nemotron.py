import asyncio

from .nemotron_client import NemotronClient


async def main():
    client = NemotronClient()

    question = (
        "What is artificial intelligence? "
        "Explain it in two sentences."
    )

    response = await client.generate(question)

    print("\n--- Nemotron Response ---")
    print(response)


if __name__ == "__main__":
    asyncio.run(main())