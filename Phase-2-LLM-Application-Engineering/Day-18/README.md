# Day 18 — Reliability, Error Handling & Testing LLM Applications

## Date
20 December 2026

## Objective

Learn how to build reliable LLM applications by handling API failures, validating inputs and outputs, configuring retries and timeouts, and testing application logic without making real API calls.

---

## 1. Common LLM API Failures

An LLM API request can fail for several reasons, including invalid requests, authentication problems, rate limits, server errors and network issues.

| Status Code | Meaning | Typical Action |
|---|---|---|
| 400 | Bad Request | Fix request parameters |
| 401 | Unauthorized | Check API credentials |
| 403 | Forbidden | Check permissions |
| 404 | Not Found | Verify model or resource |
| 429 | Too Many Requests | Respect quota and retry guidance |
| 500 | Internal Server Error | Consider retry |
| 503 | Service Unavailable | Consider retry |
| Timeout | Request took too long | Handle timeout |

**Important:** Not every API failure should be retried.

- 400: Usually a permanent request problem.
- 401: Authentication problem; retrying won't fix it.
- 429: May require waiting for the specified retry interval.
- 503: Potentially temporary; retrying may succeed.

---

## 2. Exception Handling

Exception handling allows an application to handle errors without unexpectedly terminating execution.

```python
try:
    response = client.models.generate_content(
        model=MODEL,
        contents="Explain RAG"
    )
    print(response.text)

except Exception as e:
    print(f"Gemini API error: {e}")
```

### Why use exception handling?

- Prevent unexpected application termination.
- Handle API failures gracefully.
- Provide meaningful error messages.
- Separate different types of failures.

Catching every exception with `except Exception` is broad exception handling. Use specific exception types where possible.

---

## 3. Input Validation

Before sending a request to Gemini, validate the user input.

```python
def validate_prompt(query: str):
    if not isinstance(query, str):
        raise TypeError("Prompt must be a string")

    if not query.strip():
        raise ValueError("Prompt cannot be empty")
```

### Why is validation important?

- Prevent invalid API requests.
- Avoid unnecessary API calls.
- Catch errors before reaching the external service.
- Improve application reliability.

**Key point:** Retrying an empty prompt will not solve the problem because the input itself remains invalid.

---

## 4. Retry Mechanism

A retry mechanism attempts an API request again when a temporary failure occurs.

```python
import time

for attempt in range(3):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents="Explain RAG"
        )
        print(response.text)
        break

    except Exception as e:
        print(f"Attempt {attempt + 1} failed: {e}")

        if attempt == 2:
            print("All attempts failed.")
            break

        time.sleep(2)
```

This example makes a maximum of three attempts, with a fixed two-second delay between attempts.

### Why use retries?

- Handle temporary network failures.
- Handle temporary server unavailability.
- Improve the chance of successful requests.
- Reduce unnecessary user-facing failures.

Retries should be limited and applied only to suitable errors.

---

## 5. Exponential Backoff

Exponential backoff gradually increases the waiting time between retry attempts.

**Formula:**

```text
Delay = Initial Delay × 2^Retry Number
```

Example:

| Retry | Delay |
|---|---:|
| First retry | 1 second |
| Second retry | 2 seconds |
| Third retry | 4 seconds |
| Fourth retry | 8 seconds |

### Why use exponential backoff?

- Avoid repeatedly hitting an overloaded server.
- Give the server time to recover.
- Reduce unnecessary request traffic.

### Jitter

Jitter adds a small random variation to retry delays. It helps prevent many clients from retrying simultaneously.

### Gemini SDK Retry Configuration

The Google Gen AI SDK supports automatic retries.

```python
from google import genai
from google.genai import types

client = genai.Client(
    api_key=API_KEY,
    http_options=types.HttpOptions(
        retry_options=types.HttpRetryOptions(
            attempts=3,
            initial_delay=1.0,
            max_delay=8.0,
            http_status_codes=[
                408, 429, 500, 502, 503, 504
            ]
        )
    )
)
```

`attempts=3` means three total attempts, including the initial request.

Avoid unnecessarily combining SDK retries with another retry loop because this can multiply the number of requests.

---

## 6. API Timeouts

A timeout defines how long an application waits for an API request before stopping the wait and reporting a failure.

```python
client = genai.Client(
    api_key=API_KEY,
    http_options=types.HttpOptions(
        timeout=30_000
    )
)
```

Here, `30_000` milliseconds equals 30 seconds.

### Why use timeouts?

- Prevent applications from waiting indefinitely.
- Avoid unnecessarily long user waiting times.
- Help manage application resources.
- Improve overall request handling.

A client-side timeout does not necessarily mean the server has stopped processing the request.

---

## 7. Response Validation with Pydantic

LLM responses should not be blindly trusted. Even if a model returns valid JSON, the values may not satisfy application requirements.

Example expected response:

```json
{
    "sentiment": "positive",
    "summary": "The customer liked the product."
}
```

Pydantic can validate the response structure and values.

```python
from pydantic import BaseModel, Field
from typing import Literal


class Feedback(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"]
    summary: str = Field(min_length=1)
```

Validation:

```python
feedback = Feedback.model_validate(response_data)
```

If the data is invalid, Pydantic raises a `ValidationError`.

### Why validate model responses?

- Ensure required fields exist.
- Enforce expected data types.
- Restrict values to permitted options.
- Prevent invalid data from entering business logic.

---

## 8. Unit Testing and Mocking

Unit testing checks whether individual parts of an application behave as expected.

When testing LLM applications, calling the actual API repeatedly creates problems:

- API quota consumption.
- Slower tests.
- Dependency on network availability.
- Non-deterministic model responses.

Mocking solves this by replacing an actual dependency with a controlled fake object during testing.

### Using `unittest.mock`

```python
from unittest.mock import MagicMock

mock_client = MagicMock()

mock_response = MagicMock()
mock_response.text = "RAG retrieves relevant documents."

mock_client.models.generate_content.return_value = mock_response
```

Now the mocked API method returns a predefined response without making a real Gemini request.

### `return_value`

Defines what a mocked method returns.

```python
mock.generate_content.return_value = "Hello"
```

### `side_effect`

Defines an exception or more complex behaviour.

```python
mock.generate_content.side_effect = RuntimeError(
    "API unavailable"
)
```

It can also return different values or raise different exceptions across successive calls.

### `assert_not_called()`

Checks whether a mocked method was never called.

```python
client.models.generate_content.assert_not_called()
```

This is useful when testing input validation. An empty prompt should be rejected before making an API request.

---

## 9. Practical Implementation

### Project Structure

```text
Day-18/
│
├── README.md
├── gemini_service.py
└── tests/
    ├── __init__.py
    └── test_gemini_service.py
```

### `gemini_service.py`

The implementation includes:

- Gemini client creation.
- API key and model configuration.
- Timeout and retry configuration.
- Input validation.
- Gemini API integration.
- Response validation.
- Custom empty-response exception.

### `test_gemini_service.py`

The tests cover:

1. Successful Gemini response.
2. Empty prompt.
3. Empty Gemini response.
4. Simulated API failure.

Run tests:

```powershell
pytest Phase-2-LLM-Application-Engineering/Day-18/tests/ -v
```

Expected result after successful execution:

```text
4 passed
```

**Note:** This is the expected test result, not a claim that tests have been executed successfully.

---

## 10. Key Takeaways

- API failures can happen even when application code is correct.
- Input validation should happen before API calls.
- Not all errors should be retried.
- Exponential backoff increases retry delays progressively.
- Timeouts prevent indefinite waiting.
- LLM responses require validation.
- Mocking allows deterministic testing without real API calls.
- Separate API communication from application/business logic.
- Use SDK retry capabilities carefully to avoid duplicate retry layers.

---

# Quick Revision

A compact reference for revisiting Day 18.

| Concept | Quick Revision |
|---|---|
| Exception handling | `try`, `except`, `finally` handle failures and cleanup. |
| `ValueError` | Raised when a value is invalid, such as an empty prompt. |
| `TypeError` | Raised when an argument has an inappropriate type. |
| Input validation | Check user input before making API calls. |
| Retry | Attempt a failed operation again. |
| Exponential backoff | Increase the waiting time after each retry. |
| Jitter | Add random variation to retry delays. |
| Retry limit | Restrict the maximum number of attempts. |
| HTTP 401 | Authentication failure; don't blindly retry. |
| HTTP 429 | Rate limit or quota issue; respect retry guidance. |
| HTTP 503 | Temporary service unavailability; may be retryable. |
| Timeout | Maximum time allowed for a request to complete. |
| Response validation | Check whether model output meets expected requirements. |
| Pydantic | Validate data structures and field constraints. |
| Unit testing | Test individual application components. |
| Mocking | Replace real dependencies with controlled fake objects. |
| `return_value` | Defines the value returned by a mock. |
| `side_effect` | Simulates exceptions or varying behaviour. |
| `assert_not_called()` | Verifies that a mocked method was never called. |

## Important Distinctions

### Retry vs Exponential Backoff

- Retry: Attempt the request again.
- Exponential backoff: Increase the delay between attempts.

### Validation vs Retry

- Validation: Correct or reject invalid input.
- Retry: Attempt an operation again after a potentially temporary failure.

### Timeout vs Retry

- Timeout: Limits how long a request waits.
- Retry: Attempts another request after a suitable failure.

### Mocking vs Actual API Testing

- Mocking: Tests application behaviour without contacting Gemini.
- Integration testing: Tests actual interaction with the external API.

## Day 18 Completion Checklist

- [x] Understand common API failures.
- [x] Learn exception handling.
- [x] Understand input validation.
- [x] Understand retry mechanisms.
- [x] Learn exponential backoff and jitter.
- [x] Understand API timeouts.
- [x] Learn response validation with Pydantic.
- [x] Understand unit testing and mocking.
- [x] Implement a reusable Gemini service example.
- [x] Write mocked unit tests.
