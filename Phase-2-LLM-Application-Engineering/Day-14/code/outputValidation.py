from gemini_client import GeminiClient
client = GeminiClient()
from google.genai import types

from pydantic import BaseModel

class FeedbackAnalysis(BaseModel):
    sentiment: str
    category: str
    summary: str

# this is an example that we have
# - sentiment: Positive, negative or mixed.
# - category: Delivery, product quality, customer support, etc.
# - summary: Short explanation of the feedback.


try:
    response=client.prompt(
        "Analyze this customer feedback: "
        "'My order arrived three days late "
        "and customer support did not help.'",
        config=types.GenerateContentConfig(
            temperature=0.5,
            system_instruction=[
                "be a witty person like a ancient mage who has lived 1000 years"
            ],
            response_mime_type="application/json",
            response_schema=FeedbackAnalysis
        )
    )
    print(response)
    print(response.parsed)

    if response.parsed is None:
        raise ValueError("Structured response was not parsed")
    result = response.parsed
    print(f"Sentiment: {result.sentiment}")
    print(f"Category: {result.category}")
    print(f"Summary: {result.summary}")

except Exception as e:
    print(f"An error occurred: {e}")



# Important limitations to understand
# There are four things I want you to remember:
# 1. Good prompts don't eliminate hallucinations. A model can still generate incorrect information.
# 2. Structured JSON doesn't guarantee correct information. It only makes the format predictable.
# 3. Pydantic doesn't verify real-world truth. It validates data structure and types.
# 4. Temperature doesn't control factual accuracy. Lower randomness doesn't make the model automatically correct.

# Remember, these limitations are important to keep in mind when working with AI-generated content and structured outputs.


#assignment: Analyze customer feedback and validate structured output using Pydantic.
# Requirements
# - [ ] Accept feedback from the user using input().
# - [ ] Create a clear prompt using role, task and context.
# - [ ] Use a system instruction.
# - [ ] Configure temperature appropriately.
# - [ ] Use Gemini to analyze the feedback.
# - [ ] Define a Pydantic response model.
# - [ ] Request JSON structured output.
# - [ ] Retrieve parsed results.
# - [ ] Display each field separately.
# - [ ] Handle missing API keys and API errors.
# - [ ] Close the client properly.