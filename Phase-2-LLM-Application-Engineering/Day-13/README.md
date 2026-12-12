# Day-13

## Date
2026-12-12

## Objective
Understand Python classes and objects, and create a reusable Gemini API client instead of writing API setup code repeatedly.

## Topics Covered
- Classes and objects
- Attributes, methods and `__init__()`
- Understanding `self`
- Creating a reusable Gemini client
- Initializing and closing the API client
- Importing and using a class in another file

## Summary
Learned how to organize Python code using classes and objects. Created a reusable `GeminiClient` class that manages API configuration and sends prompts to the Gemini API.

## Key Notes

- **Class:** A blueprint used to create objects.
- **Object:** An instance of a class.
- **Attribute:** A variable that belongs to an object.
- **Method:** A function defined inside a class.
- **`__init__()`:** A special method that runs automatically when an object is created.
- **`self`:** Refers to the current object and is used to access its attributes and methods.

### Reusable Gemini Client

Instead of creating the API connection repeatedly, we put the setup and generation logic inside one class.

- `self.client` stores the Gemini SDK client.
- `self.model` stores the model name.
- `generate()` sends a prompt and returns the generated text.
- `close()` closes the client when finished.

## Code / Exercises

```python
import os
from dotenv import load_dotenv
from google import genai


class GeminiClient:

    def __init__(self, model):
        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("API key not found")

        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )
        return response.text or ""

    def close(self):
        self.client.close()


# Using the class
ai = GeminiClient("YOUR_AVAILABLE_MODEL")

try:
    result = ai.generate("Explain artificial intelligence")
    print(result)
finally:
    ai.close()
```

### Important
- `GeminiClient(...)` creates an object.
- `__init__()` initializes that object.
- `try/finally` ensures `close()` is called even if an error occurs.
- Reusable classes help avoid repeated configuration and keep code organized.

## Takeaways
- Classes help organize reusable code.
- Objects hold their own data and behaviour.
- `self` refers to the current object.
- A reusable API client separates API setup from application logic.
- Next: API error handling, token usage and chat sessions.

## Progress
- [x] Completed learning goal
- [x] Wrote notes
- [x] Practiced with an example