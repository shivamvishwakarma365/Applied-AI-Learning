from gemini_client import GeminiClient
import asyncio

# async defines a function that can pause (a coroutine), 
# while await is the keyword inside it that actually triggers the pause while waiting for a slow task to finish.
try:
    client = GeminiClient("gemini-3.1-flash-lite")
except Exception as e:
    print(f"Error initializing GeminiClient: {e}")


async def ask(prompt:str):
    try:
        response = await client.prompt_async(prompt)
        await asyncio.sleep(10)
        return response
    except Exception as e:
        print(f"Error asking GeminiClient: {e}")
        return None


async def main():
    prompt = "Hello, Gemini!"
    response = await ask(prompt)
    if response:
        print(f"Response: {response}")

if __name__ == "__main__":
    asyncio.run(main())
