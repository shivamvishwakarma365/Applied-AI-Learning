# Tool Execution and the Complete Function-Calling Cycle
from google.genai import types
from gemini_client import GeminiClient
def getName(name:str)->str:
    "Returns the name prefixed with 'humble '"
    return f"humble {name}"

getName_deceleration=types.FunctionDeclaration(
    name="getName",
    description="Returns the name prefixed with 'humble '",
    parameters={
        "type": "OBJECT",
        "properties": {
            "name": {
                "type": "STRING",
                "description": "The name to be prefixed"
            }
        },
        "required": ["name"]
    }
)
getName_tool=types.Tool(
    function_declarations=[getName_deceleration]
)
try:
    client=GeminiClient("gemini-3.1-flash-lite")
    user_content = types.Content(
        role="user",
        parts=[types.Part.from_text(text="Please provide a name to be prefixed with 'humble '")]
    )
    response = client.prompt(
    user_content,
    types.GenerateContentConfig(
        tools=[getName_tool],
        temperature=0.5,
        system_instruction="act like a dr doom",
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
             disable=True
        )
    )
    )
    print(response)
    call = response.function_calls[0]
    print("Function requested:", call.name)
    print("Arguments:", call.args)

    avail_tool={"getName":getName}

    gettool=avail_tool.get(call.name)
    if not gettool:
        raise ValueError(f"Tool {call.name} not found")

    result=gettool(**call.args)

    print("Result:", result)

    function_response_part = types.Part.from_function_response(
        name=call.name,
        response={
            "result": result
        },
        id=call.id
    )

    function_response_content = types.Content(
        role="user",
        parts=[function_response_part]
    )

    function_call_content = response.candidates[0].content

    final_response = client.prompt(
        [
            user_content,                 # Original user message
            function_call_content,        # Gemini's function call
            function_response_content     # Python's execution result
        ],
        config=types.GenerateContentConfig(
            tools=[getName_tool],
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                disable=True
            )
        )
    )

    print("\nFinal answer:")
    print(final_response)

except Exception as e:
    print(f"An error occurred: {e}")


# Gemini expects the conversation sequence to be:
# 1. User message.
# 2. Gemini function call.
# 3. Your application's function response.
# 4. Gemini's final answer.

# This same pattern can be used with:
# - Database queries
# - REST API calls
# - Searching documents
# - Retrieving customer records
# - Creating support tickets
# - Sending notifications
# For real operations, add input validation,
# authorization and explicit user approval where appropriate. A function declaration is not a security boundary.