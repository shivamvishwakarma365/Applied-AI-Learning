# Day-12 — First LLM API Call with Gemini

## Date
2026-12-12

## Objective

- Understand how Python applications communicate with Large Language Models (LLMs).
- Understand APIs, API keys, SDKs and clients.
- Configure environment variables securely using `.env`.
- Connect Python to Google's Gemini API using the `google-genai` SDK.
- Retrieve available models and understand API responses.
- Make the first text-generation request and retrieve the generated response.

## Topics Covered

- API fundamentals
- API vs SDK
- API keys and authentication
- Environment variables
- `.env` files and `python-dotenv`
- `os.getenv()` and `load_dotenv()`
- Gemini Python SDK (`google-genai`)
- Gemini client initialization
- Listing available Gemini models
- Pager objects and iteration
- Sending API requests using `generate_content()`
- Understanding API responses
- Extracting generated text using `response.text`
- Exception handling and client cleanup

## Summary

Today, I learned how to connect a Python application to Google's Gemini API.

An LLM does not automatically become accessible inside a Python application. We need an API through which our application can send requests to the model and receive generated responses.

I used Google's `google-genai` SDK to establish the connection, authenticated using an API key stored in a `.env` file, retrieved available models and learned how to send prompts using `generate_content()`.

I also learned that API responses can contain objects rather than simple strings or lists. For example, `client.models.list()` returns a Pager object that can be iterated over to access individual models.

## Key Notes

### 1. What is an API?

API stands for Application Programming Interface.

It allows two different software applications to communicate with each other.

**Example:**

Suppose I want to use Gemini from my Python application.

1. Python sends a request containing a prompt.
2. Gemini receives and processes the request.
3. Gemini generates an answer.
4. The answer is returned to Python.

Python does not need to know how Gemini internally generates the response. It only needs to communicate through the API.

### 2. Important API Terminology

| Term | Meaning |
|---|---|
| API | Interface through which applications communicate. |
| API Key | Credential used to authenticate API requests. |
| SDK | Software Development Kit that simplifies API usage. |
| Client | Object used to communicate with an API. |
| Request | Information sent to the API. |
| Response | Information returned by the API. |
| Model | The LLM that processes the request. |
| Endpoint | An API address or operation through which a service can be accessed. |

**API vs SDK**

- API defines how applications communicate.
- SDK provides ready-made libraries and methods to interact with an API.

Example: Instead of manually constructing HTTP requests, Google's SDK provides methods such as `client.models.generate_content()`.

### 3. Environment Variables and .env

Environment variables are values stored outside the actual Python source code.

They are useful for storing sensitive configuration such as:

- API keys
- Database credentials
- Application configuration

We should not directly write API keys inside Python files because they could accidentally be exposed when sharing code or pushing a project to GitHub.

**Example `.env` file:**

```env
GEMINI_API_KEY=your_actual_api_key
```

**Loading environment variables:**

```python
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
```

Understanding the functions:

- `import os`: Imports Python's operating-system interface.
- `load_dotenv()`: Reads the `.env` file and loads its variables into the process environment.
- `os.getenv()`: Retrieves the value of an environment variable.
- `api_key`: Stores the retrieved API key.

**Important distinction:**

`load_dotenv()` loads the variables, whereas `os.getenv()` retrieves a particular variable.

If the variable does not exist or cannot be found, `os.getenv()` returns `None` by default.

We can validate it:

```python
if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")
```

### 4. Project Root and File Paths

The repository root is the main directory of the project.

Example:

```text
Applied-AI-Learning/
│
├── .env
├── .gitignore
├── requirements.txt
│
└── Phase-1-Python-and-LLM-Fundamentals/
    └── Day-12/
        └── code/
            └── first_api_call.py
```

`load_dotenv()` searches for the `.env` file based on its search path, which can depend on the script and execution environment.

For a predictable setup, we can explicitly locate the root `.env` file.

```python
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[3]

load_dotenv(ROOT_DIR / ".env")
```

Important concepts:

- `__file__`: Path of the currently executing Python file.
- `Path()`: Creates a path object.
- `.resolve()`: Resolves the path into an absolute path.
- `.parents[3]`: Moves three directory levels up in this project structure.
- `load_dotenv()`: Loads the environment variables from the specified file.

We can also run the script from the repository root:

```powershell
python .\Phase-1-Python-and-LLM-Fundamentals\Day-12\code\first_api_call.py
```

### 5. Gemini SDK and Client

Google provides a Python SDK called `google-genai`.

Install it using:

```bash
pip install google-genai
```

Import it:

```python
from google import genai
```

Create a client:

```python
client = genai.Client(api_key=api_key)
```

The client is the object through which our Python application communicates with Gemini.

It handles the API communication and authentication using the provided API key.

### 6. Listing Available Models

Before generating content, we can retrieve the models available through our API.

```python
response = client.models.list()

for model in response:
    print(model.name)
```

**Important: Understanding the Pager object**

Initially, I used:

```python
response = client.models.list()
print(response)
```

And received something similar to:

```text
<google.genai.pagers.Pager object at ...>
```

This is not an error.

`client.models.list()` returns a Pager object rather than a normal Python list.

A Pager is an iterable object that allows us to access results, including results returned across multiple pages.

We use a `for` loop to retrieve individual models:

```python
for model in response:
    print(model.name)
```

Here:

- `response`: Contains the Pager object.
- `for model in response`: Iterates through individual model results.
- `model.name`: Retrieves the name of each model.

**Important Python concepts learned:**

- Objects
- Iteration
- `for` loops
- Attributes
- Object representations

### 7. Making the First LLM API Request

The Gemini SDK provides `generate_content()` to send a prompt and generate content.

```python
response = client.models.generate_content(
    model="YOUR_AVAILABLE_MODEL",
    contents="Explain artificial intelligence in simple words."
)

print(response.text)
```

Understanding the parameters:

| Parameter | Meaning |
|---|---|
| `model` | Identifies which Gemini model should process the request. |
| `contents` | Contains the prompt or input sent to the model. |
| `response` | Stores the returned response object. |
| `response.text` | Extracts the generated text. |

The model name must be a valid model available to the API key.

### 8. Understanding API Responses

An API response is not necessarily a simple string.

The SDK returns a response object containing information about the generated result.

For example:

```python
response = client.models.generate_content(
    model="YOUR_AVAILABLE_MODEL",
    contents="Explain machine learning."
)

print(response)
print(response.text)
```

- `response` represents the complete response object.
- `response.text` retrieves the generated textual content.

This is similar to the Pager object we encountered while listing models: we need to understand the returned object's structure to retrieve the information we want.

### 9. Exception Handling and Resource Cleanup

We should handle errors and close the client after completing API operations.

```python
try:
    response = client.models.generate_content(
        model="YOUR_AVAILABLE_MODEL",
        contents="Explain LLMs."
    )

    print(response.text)

except Exception as error:
    print("Something went wrong:", error)

finally:
    client.close()
```

Understanding:

- `try`: Contains code that might produce an error.
- `except`: Handles an error if one occurs.
- `finally`: Executes whether an exception occurs or not.
- `client.close()`: Closes the client's network resources.

This helps prevent resources from remaining open unnecessarily.

### 10. Security Best Practices

- Never hardcode API keys inside Python files.
- Store API keys in `.env`.
- Add `.env` to `.gitignore`.
- Never push API keys to GitHub.
- Keep dependencies in `requirements.txt`.
- Use environment variables for sensitive configuration.

Example `.gitignore`:

```text
.env
.venv/
__pycache__/
```

## Code / Exercises

### 1. First Gemini API Call

File: `first_api_call.py`

```python
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Retrieve API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

# Create Gemini client
client = genai.Client(api_key=api_key)

print("Client created successfully.")

try:
    # List available models
    models = client.models.list()

    print("\nAvailable models:")

    for model in models:
        print(model.name)

    # Generate content
    response = client.models.generate_content(
        model="YOUR_AVAILABLE_MODEL",
        contents="Explain artificial intelligence in simple words."
    )

    print("\nGemini Response:")
    print(response.text)

finally:
    client.close()
```

### 2. Practical Exercise — Text Summarizer

Create `text_summarizer.py`.

Requirements:

1. Accept a paragraph using `input()`.
2. Send the paragraph to Gemini.
3. Ask Gemini to summarize it in five bullet points.
4. Display the generated response.
5. Handle a missing API key.
6. Close the client properly.

Example:

```python
text = input("Enter text to summarize: ")

# Send text to Gemini
# Ask for a five-point summary
# Print the response
```

## Takeaways

- An API allows different applications to communicate.
- An SDK simplifies communication with an API.
- An API key is used for authentication.
- `.env` provides a safer place to store sensitive configuration.
- `load_dotenv()` loads environment variables.
- `os.getenv()` retrieves environment variables.
- A Gemini client establishes communication with the API.
- `client.models.list()` returns a Pager object that can be iterated over.
- `generate_content()` sends prompts to the model.
- `response.text` retrieves generated text.
- `try`, `except` and `finally` help manage errors and resource cleanup.
- API responses are objects, and we need to understand how to extract their required information.

### Next Step — Day 13

Build a reusable `GeminiClient` class instead of repeating the same API connection code in every application.

Topics planned:

- Python classes and reusable clients.
- Constructor and `self`.
- API error handling.
- Input and output token usage.
- Conversation history and chat sessions.

## Progress

- [x] Understood API fundamentals.
- [x] Understood API keys and authentication.
- [x] Configured `.env` and environment variables.
- [x] Connected Python to Gemini.
- [x] Retrieved available models.
- [x] Understood Pager objects and iteration.
- [x] Understood API request and response objects.
- [ ] Completed the text summarizer exercise.
- [x] Wrote Day-12 notes.
- [ ] Practiced independently without referring to examples.