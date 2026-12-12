from gemini_client import GeminiClient

client= GeminiClient()
try:
    answer = client.prompt(
        "Explain embeddings with an example."
    )
    print(answer)

finally:
    client.close()