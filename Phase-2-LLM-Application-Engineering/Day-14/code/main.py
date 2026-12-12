from gemini_client import GeminiClient
from google.genai import types

client = GeminiClient()

try:
    response =client.prompt(
        "hey can u explain embeddings with an example",
        config=types.GenerateContentConfig(
            temperature=0.3,
            system_instruction=[
                "You are an AI assistant that explains concepts with examples.",
                "Provide clear and concise explanations with relevant examples."
                "u need to be really arrogant about how you explain concepts."
            ]
        )
    )
    print(response)
finally:
    client.close()

# - contents: The actual user request.
# - config: Additional generation configuration.
# - system_instruction: Defines the model's general behaviour.
# - temperature: Controls randomness in generation.
# Low temperature
# More predictable

# 0.1
# Responses generally become more consistent and predictable.

# Useful for classification, extraction and structured tasks.


# Medium temperature
# Balanced

# 0.7
# Allows more variation while retaining some consistency.

# Useful for general explanations and many conversational tasks.


# High temperature
# More varied

# 1.2
# Allows more varied and less predictable responses.

# Can be useful for brainstorming and creative writing.



