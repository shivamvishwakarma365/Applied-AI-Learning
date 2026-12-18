# Phase 2 Notes

## Overview
This phase focused on how to turn LLMs into usable application components. The major themes were:
- building a reusable Gemini client
- designing prompts with role, task, context, constraints, and output format
- using structured output for predictable responses
- validating results with Pydantic models

## Day 13 summary
- Built a reusable `GeminiClient` class in Python.
- Learned how to encapsulate API setup, model selection, and client cleanup.
- Practiced object-oriented design with `__init__()`, `self`, and methods.
- Used a `try/finally` pattern to ensure the API client is closed properly.

## Day 14 summary
- Learned how to design better prompts using role, task, constraints, and output format.
- Used system instructions to shape model behaviour.
- Applied JSON structured output and Pydantic validation.
- Parsed `response.parsed` to access structured data reliably.

## Day 16 summary

Day 16 was about turning function calling into a complete application workflow. The main ideas were:

- Defining tools with `types.FunctionDeclaration`
- Executing tools manually in Python
- Building a loop that continues until Gemini gives a final text response
- Maintaining conversation state across multiple user messages
- Using one or more tools inside a stateful chat

### 1. Manual tool execution loop

Gemini can request a function call, but it cannot execute Python code itself. The application must:

1. Send the user's message and available tools.
2. Read the requested function name and arguments from `response.function_calls`.
3. Find the matching Python function in an available-tools dictionary.
4. Execute the function with `**call.args`.
5. Package the result as a `types.Part.from_function_response(...)`.
6. Send the original message, Gemini's function-call content, and the tool response back to Gemini.
7. Repeat until Gemini no longer requests a function.

The result sent back to Gemini is usually wrapped in a dictionary:

```python
function_responses.append(
    types.Part.from_function_response(
        name=call.name,
        response={"result": result},
        id=call.id
    )
)
```

The `id` links the tool response to a specific function-call request. The function name identifies the executed tool.

### 2. Complete function-calling conversation

Gemini uses a structured conversation sequence:

1. User message
2. Gemini function call
3. Application tool response
4. Gemini final answer

After a function call, we append Gemini's call content:

```python
history.append(response.candidates[0].content)
```

Then we append a user-role content item containing every function-response part:

```python
history.append(
    types.Content(role="user", parts=function_responses)
)
```

Finally, the updated history is sent back through `client.prompt(...)`.

This is a **tool-calling loop**, not a single prompt-response exchange. The loop is necessary because Gemini may request multiple tools or request another tool after receiving a result.

### 3. Multiple tools

Each tool needs:

- A clear Python function
- A `types.FunctionDeclaration`
- A descriptive name and purpose
- A parameter schema
- A matching entry in `available_tools`

```python
available_tools = {
    "get_name_with_greeting": get_name_with_greeting,
    "get_temperature": get_temperature
}
```

The declaration helps Gemini decide *which* tool to request and *what arguments* to generate. The dictionary lets the Python application execute the requested function safely.

Execution should be centralized so unknown or missing tool names do not silently run the wrong function:

```python
function = tool_list.get(call.name)
if function is None:
    raise ValueError(f"Tool '{call.name}' not found")
return function(**call.args)
```

### 4. Stateful chat

A stateful chat stores each user message and assistant response in a history list:

```python
history = []

history.append(
    types.Content(
        role="user",
        parts=[types.Part.from_text(text=user_message)]
    )
)
```

After each turn, the response content is also appended to history. The next Gemini call then receives the previous context instead of an isolated message.

The chat example also supports:

- `exit` to stop the chat
- `new` to clear history and start a new conversation
- A system instruction to customize model behaviour
- A manual tool-calling loop inside the interactive chat

Clearing history removes earlier conversation context but does not remove the configured tools or system instruction.

### 5. Reusable stateful tool loop

A reusable loop separates these responsibilities:

- `GeminiClient` manages the API client
- `execute_tool(...)` validates and invokes Python tools
- `run_tool_cycle(...)` manages message history and function calls
- Tool declarations describe the tools available to Gemini

This pattern makes the logic reusable across examples and avoids duplicating the function-calling loop.

### 6. Manual versus automatic calling

Manual calling uses `automatic_function_calling.disable=True` and gives the application control over validation and execution.

Automatic calling lets the Gemini SDK inspect Python callables and execute them. Manual calling is more explicit and is useful when you need to:

- Review or validate arguments
- Add authorization checks
- Apply confirmation rules
- Control side effects
- Log tool usage
- Manage failures consistently

### 7. Safety and error handling

A function declaration is only an instruction for the model, not a security boundary.

Before executing tools that can modify data or interact with external systems:

- Validate types and allowed values
- Verify authentication and permissions
- Require explicit confirmation for sensitive actions
- Check that the tool name exists
- Catch and return useful execution errors
- Prevent prompt text from becoming a substitute for authorization

Sensitive operations such as refunds, payments, booking changes, and notifications should always be enforced by backend rules.

## Key takeaways
- Reusable Python classes make AI app code cleaner and easier to maintain.
- Clear prompts produce more predictable results.
- Structured outputs are essential for real applications.
- Pydantic helps validate schema and reduce parsing errors.
- Temperature should be tuned to task type: low for classification, higher for creative tasks.
- Gemini requests tool calls; the Python application executes tools and returns results.
- Tool calling is iterative: a loop continues until Gemini produces a final answer.
- Conversation history is required for stateful, multi-turn tool workflows.
- Tool declarations describe capabilities, but backend validation and authorization provide security.

## Quick 2-minute revision

- **Tool declaration:** Tells Gemini the function name, purpose, parameters, and required fields.
- **Function call:** Gemini returns the requested tool name and arguments.
- **Tool execution:** Python looks up and calls the real function.
- **Function response:** Send the result back with `name`, `response`, and `id`.
- **Tool loop:** Repeat until `response.function_calls` is empty.
- **State:** Keep `types.Content` messages in a history list.
- **Conversation:** User message -> function call -> tool response -> final answer.
- **Multiple tools:** Store functions in a dictionary and dispatch by requested name.
- **Manual calling:** Gives the application validation and security control.
- **Safety:** A declaration is not permission; enforce checks in backend code.

## Important reminder
This phase is not just about calling an LLM — it is about building reliable, structured, production-friendly application logic around the model.

