import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("API_KEY")

if not api_key:
    raise ValueError("API_KEY is not set in the environment variables.")
else:
    print("API_KEY is set successfully.")

print("API_KEY:", api_key)

client = genai.Client(api_key=api_key)
print("Client created successfully.")
response = client.models.list()
print("Available models:", response)


print("\nAvailable models:")

for model in response:
    print(model.name)

try:
    response=client.models.generate_content(
        model="models/gemini-3.5-flash",
        contents="Hello, world!"
    )
    print("Generated content response:", response)
except Exception as e:
    client.close()
    print("Error generating content:", e)