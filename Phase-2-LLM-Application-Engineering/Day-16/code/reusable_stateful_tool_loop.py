from google.genai import types
from gemini_client import GeminiClient

def get_name_with_greeting(name:str)->str:
    "Returns a greeting message for the given name"
    return f"Hey, how are you {name}?"

def get_temperature(city:str)->str:
    "Returns the current temperature for the given city"
    return f"The current temperature in {city} is 25°C"

get_name_with_greeting_declaration = types.FunctionDeclaration(
    name="get_name_with_greeting",
    description="Returns a greeting message for the given name",
    parameters={
        "type": "OBJECT",
        "properties": {
            "name": {
                "type": "STRING",
                "description": "The name to greet"
            }
        },
        "required": ["name"]
    }
)

get_name_with_greeting_tool = types.Tool(
    function_declarations=[get_name_with_greeting_declaration]
)
get_temperature_declaration = types.FunctionDeclaration(
    name="get_temperature",
    description="Returns the current temperature for the given city",
    parameters={
        "type": "OBJECT",
        "properties": {
            "city": {
                "type": "STRING",
                "description": "The city to get the temperature for"
            }
        },
        "required": ["city"]
    }
)
get_temperature_tool = types.Tool(
    function_declarations=[get_temperature_declaration]
)

available_tools = {
    "get_name_with_greeting": get_name_with_greeting,
    "get_temperature": get_temperature
}

def execute_tool(call,tool_list):
    "Executes the specified tool from the available tool list"
    function=tool_list.get(call.name)
    if function is None:
        raise ValueError(f"Tool '{call.name}' not found in the available tool list")
    return function(**call.args)


def run_tool_cycle(client, tools,available_tools,user_message):
     config = types.GenerateContentConfig(
        tools=tools,
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
            disable=True
        )
    )
     history=[user_message]

     response=client.prompt(
         history,
         config=config
     )

     while response.function_calls:
         history.append(response.candidates[0].content)
         function_responses = []
         for call in response.function_calls:
             result = execute_tool(call, available_tools)
             function_responses.append(
                types.Part.from_function_response(
                    name=call.name,
                    response={"result": result},
                    id=call.id
                )
            )
         history.append(
            types.Content(
                role="user",
                parts=function_responses
            )
        )

         response = client.prompt(
            history,
            config
        )

         print(response)

try:
    client=GeminiClient("gemini-3.1-flash-lite")
    userInput=input("Enter your message: ")
    tools = [
            get_name_with_greeting_tool,
            get_temperature_tool
        ]
    run_tool_cycle(client, tools, available_tools, userInput)
except Exception as e:
    print(f"An error occurred: {e}")


    
         
