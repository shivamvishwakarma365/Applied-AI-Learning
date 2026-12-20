from gemini_client import GeminiClient
import sys
class empty_promptException(Exception):
    """Raised when an empty prompt is provided to the Gemini client."""
    pass

class empty_responseException(Exception):
    """Raised when an empty response is received from the Gemini client."""
    pass

try:
    client = GeminiClient(retry_count=2)
except ValueError as e:
    print("Error initializing Gemini client ,value error:", e)
    sys.exit(1)
except Exception as e:
    print("Error initializing Gemini client, exception:", e)
    sys.exit(1)


def validate_prompt(prompt):
    if not prompt.strip() or prompt is None:
        raise empty_promptException("Prompt cannot be empty.")
def validate_response(response):
    if response is None or not response.strip():
        raise empty_responseException("Received empty response from Gemini client.")

try:
    prompt=input("Enter your prompt: ")
    validate_prompt(prompt)
    response = client.prompt(prompt)
    validate_response(response.text)
    print("Response from Gemini client:", response.text)
except empty_promptException as e:
    print("Empty prompt error:", e)
except empty_responseException as e:
    print("Empty response error:", e)
except Exception as e:
    print("Error during prompt:", e)

