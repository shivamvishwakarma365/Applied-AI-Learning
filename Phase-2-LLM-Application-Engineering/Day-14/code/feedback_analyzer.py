from gemini_client import GeminiClient
client = GeminiClient()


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

from google.genai import types

from pydantic import BaseModel 

class FeedbackAnalysis(BaseModel):
    sentiment: str
    category: str
    summary: str

feedback = input("Please enter customer feedback: ")

try:
    user_prompt = f"""
        You are a customer feedback analyst.

        Task:
        Analyze the customer feedback and return:
        - sentiment
        - category
        - summary

        Customer feedback:
        \"{feedback}\"

        Constraints:
        - Choose exactly one sentiment: positive, negative, or neutral.
        - Choose exactly one category from the allowed list.
        - Use only evidence from the feedback.
        - Keep the summary short and factual.
        - Return valid JSON only.
        """
    response = client.prompt(
        user_prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
            system_instruction=[
                "You are a senior customer experience analyst.",
                "Classify feedback accurately and consistently.",
                "Return valid JSON matching the schema exactly.",
                "Do not add extra commentary outside the JSON."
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
finally:
    client.close()
