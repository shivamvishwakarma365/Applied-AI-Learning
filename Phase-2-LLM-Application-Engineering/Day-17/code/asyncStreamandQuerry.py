import asyncio
from gemini_client import GeminiClient
try:
    client = GeminiClient("gemini-3.1-flash-lite")
except Exception as e:
    print(f"Error initializing GeminiClient: {e}")


async def prompt(query):
    response = await client.async_prompt_stream(query)
    async for chunk in response:
        print(chunk.text, end="", flush=True)
    client.close()

async def main():
    await asyncio.gather(
        prompt("Tell me about the story of kaguya in japanese folklore"),
        prompt("Tell me about the legend of Momotaro in japanese folklore"),
        prompt("Tell me about the tale of Urashima Taro in japanese folklore"),
        prompt("Tell me about the story of Momotaro and the Oni in japanese folklore"),
    )


asyncio.run(main())