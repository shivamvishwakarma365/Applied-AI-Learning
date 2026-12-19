import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

class GeminiClient:
    def __init__(self,model: str = "models/gemini-3.5-flash"):
        self.model = model
        self.api_key=os.getenv("API_KEY")
        if not self.api_key:
            raise ValueError("API_KEY is not set in the environment variables.")
        self.client=genai.Client(api_key=self.api_key)
        print("Gemini client initialized successfully.")

    def prompt(self,message:types.Content | list[types.Content],config:types.GenerateContentConfig | None = None)->str:
        try:
            response=self.client.models.generate_content(
                model=self.model,
                contents=message,
                config=config
            )
            return response
        except Exception as e:
            print("Error generating content:", e)
            return ""
    async def prompt_async(self,message:types.Content | list[types.Content],config:types.GenerateContentConfig | None = None)->str:
        try:
            response=await self.client.aio.models.generate_content(
                model=self.model,
                contents=message,
                config=config
            )
            return response
        except Exception as e:
            print("Error generating content asynchronously:", e)
            return ""
    def prompt_stream(self,message:types.Content | list[types.Content],config:types.GenerateContentConfig | None = None):
        try:
            response=self.client.models._generate_content_stream(
                model=self.model,
                contents=message,
                config=config
            )
            return response
        except Exception as e:
            print("Error generating content in stream:", e)
            return ""
    async def async_prompt_stream(self,message:types.Content | list[types.Content],config:types.GenerateContentConfig | None = None):
        try:
            response=await self.client.aio.models._generate_content_stream(
                model=self.model,
                contents=message,
                config=config
            )
            return response
        except Exception as e:
            print("Error generating content in async stream:", e)
            return ""
    def close(self):
        try:
            self.client.close()
            print("Gemini client closed successfully.")
        except Exception as e:
            print("Error closing Gemini client:", e)