
from google.genai import types
from gemini_client import GeminiClient
client=GeminiClient()



def multiply(a: int, b: int) -> int:
    return a * b

multiply_tool = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="multiply",
            description="Multiply two numbers together.",
            parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                    "a": types.Schema(type=types.Type.INTEGER),
                    "b": types.Schema(type=types.Type.INTEGER)
                },
                required=["a", "b"]
            )
        )
    ]
)

try:
    response = client.prompt(
        "What is 25 multiplied by 40?",
        config=types.GenerateContentConfig(
            tools=[multiply_tool],
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                disable=True
            )
        )
    )
    print("Response:", response)

    for part in response.candidates[0].content.parts:
        if part.function_call:
            print("Function:", part.function_call.name)
            print("Arguments:", part.function_call.args)

finally:
    client.close()



# Function calling is not the same as the model executing code. 
# Your application remains responsible for deciding whether to execute the requested action. 
# This matters especially for sensitive operations such as payments, deleting records or sending emails.


# Gemini must never be allowed to issue a refund just because it decides to. It can request a refund operation, but your backend must authenticate the customer, verify the order, check the refund policy,
# and enforce authorization before calling the payment provider.
