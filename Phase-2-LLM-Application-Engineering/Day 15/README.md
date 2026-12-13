# Day-15

## Date
2026-12-13

## Objective
Understand Function Calling in LLMs and learn how Gemini can interact with Python functions to perform tasks using external tools.

## Topics Covered
- Function Calling / Tool Calling
- Python functions as tools
- Function declarations and schemas
- Function arguments and parameters
- Manual Function Calling
- Automatic Function Calling
- Python callables
- Real-world applications of Function Calling
- Role of the LLM, SDK and Python application

## Summary
Function Calling allows an LLM to interact with external functions and services instead of only generating text.

Gemini identifies when a tool is required and generates a function call with the required arguments. The actual Python function is executed by our application or automatically by the Gemini SDK.

This allows AI applications to interact with databases, APIs and external services.

## Key Notes

### 1. What is Function Calling?

Function Calling is a mechanism through which an LLM can request the execution of an external function.

Example:

User: "What is 25 multiplied by 40?"

Gemini identifies that multiplication is required and requests:

```python
multiply(a=25, b=40)
```

Python executes the function and returns `1000`.

### 2. Function Declaration

A function declaration tells Gemini:
- Function name
- Function description
- Required parameters
- Parameter data types

Example:

```python
def multiply(a: int, b: int) -> int:
    return a * b
```

In manual function calling, we separately define its declaration using:

- `types.Tool`
- `types.FunctionDeclaration`
- `types.Schema`

The declaration describes the function; it does not execute it.

### 3. Manual Function Calling

In manual function calling:

1. Define the Python function.
2. Declare the function schema for Gemini.
3. Send the request to Gemini.
4. Receive the function call and arguments.
5. Execute the Python function manually.
6. Send the result back to Gemini.

We use:

```python
automatic_function_calling=types.AutomaticFunctionCallingConfig(
    disable=True
)
```

This disables automatic function execution by the SDK, allowing our application to control execution.

### 4. Automatic Function Calling

In automatic function calling, we provide the actual Python callable to Gemini.

The SDK can derive the function declaration from the callable's name, type hints and docstring.

Example:

```python
def multiply(a: int, b: int) -> int:
    """Multiply two numbers together."""
    return a * b


response = client.models.generate_content(
    model="YOUR_AVAILABLE_MODEL",
    contents="What is 25 multiplied by 40?",
    config={
        "tools": [multiply]
    }
)

print(response.text)
```

The SDK handles the function-calling loop and executes the registered Python function when Gemini requests it.

**Important:** Automatic calling does not mean the function declaration disappears. The SDK generates it for us.

### 5. Manual vs Automatic Function Calling

| Manual | Automatic |
|---|---|
| Define function schema manually | SDK derives schema |
| Receive function call | SDK handles function call |
| Execute function yourself | SDK executes callable |
| Send result back yourself | SDK handles result exchange |

### 6. Real-World Applications

Function Calling connects AI models to actual application capabilities.

Examples:

- Order management: Check order status.
- Payments: Check refund eligibility.
- Database: Retrieve customer records.
- Weather: Fetch current weather.
- Email: Send emails through an authorized service.
- Booking: Check availability and create reservations.

### 7. Important Architecture Concept

Three components have different responsibilities:

- **Gemini:** Understands the request and decides which tool to request.
- **Python application / SDK:** Executes the actual function.
- **External service:** Performs the operation, such as retrieving database records or processing a payment.

For sensitive operations such as refunds, the backend must independently verify customer identity, permissions, refund eligibility and confirmation.

## Code / Exercises

### Example: Order Status Checker

```python
orders = {
    "ORD1024": {
        "status": "Shipped",
        "delivery_date": "15 December"
    }
}


def get_order_status(order_id: str) -> dict:
    """Retrieve the status of a customer order."""

    return orders.get(order_id, {
        "error": "Order not found"
    })


result = get_order_status("ORD1024")

print(result)
```

**Expected Output:**

```python
{
    "status": "Shipped",
    "delivery_date": "15 December"
}
```

This is an ordinary Python function that can be exposed to Gemini as a tool.

## Takeaways
- Function Calling allows LLMs to interact with external tools.
- Function declarations describe available functions and their parameters.
- Gemini requests function execution but does not directly execute Python code.
- Manual calling gives our application control over execution.
- Automatic calling allows the Gemini SDK to manage the execution loop.
- Python callables can be supplied directly as tools.
- Function Calling is a fundamental building block of AI agents.
- Next: Multiple tools, function-calling loops, validation and error handling.

## Progress
- [x] Completed learning goal
- [x] Wrote notes
- [x] Understood examples