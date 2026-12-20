# Day-17

## Objective

Understand Python concurrency for AI applications, including synchronous and asynchronous execution, Python `asyncio`, streaming responses, and running multiple Gemini requests concurrently.

## Topics Covered

- `async` and `await`
- Coroutines and Tasks
- `asyncio.run()` and `asyncio.gather()`
- Event loop, Ready Queue, and OS Waiting List
- Sequential, concurrent, and parallel execution
- Blocking versus non-blocking code
- Synchronous and asynchronous Gemini prompts
- Synchronous and asynchronous streaming
- Real-time terminal output

## Summary

Gemini API calls involve I/O waiting: Python sends a request over the network and waits for the response. Synchronous code waits for one operation to finish before continuing. Asynchronous code pauses a coroutine and lets other coroutines run while network or timer operations are waiting.

Streaming also improves the user experience. Instead of returning the complete answer after generation finishes, Gemini sends text in chunks. The application prints each chunk as soon as it arrives.

---

# 1. Synchronous and Asynchronous Programming

## Synchronous execution

A normal Python function runs from start to finish and the caller waits for it.

```python
def format_result(name, seconds):
    return f"{name} finished in {seconds}s"
```

Example:

```python
response = client.prompt("Hello")
print(response)
```

Python waits until `prompt()` returns before it executes `print(response)`. Synchronous calls are simple, but they do not allow the application to process another task while waiting for the network.

## Asynchronous execution

An `async` function is a coroutine:

```python
async def ask(prompt: str):
    response = await client.prompt_async(prompt)
    return response
```

- `async def` defines a function that may pause.
- Calling it creates a coroutine object.
- `await` pauses the coroutine until the awaited operation is ready.
- Normal synchronous functions called inside a coroutine run normally and do not pause the coroutine.

```python
def format_result(name, seconds):
    return f"{name} finished in {seconds}s"

async def fetch_data():
    print("Task A: Starting request...")
    await asyncio.sleep(2)
    print(format_result("Task A", 2))
```

`format_result()` is a normal function, so it runs immediately on the event-loop thread when called.

---

# 2. The Python Event Loop

The event loop is managed by `asyncio`. It creates concurrency by switching between tasks whenever they are waiting for I/O or timers.

| Structure | Purpose |
|---|---|
| Ready Queue | Tasks that are ready to execute Python code |
| OS Waiting List | Tasks paused while waiting for timers or OS I/O events |

## Event-loop steps

1. `asyncio.run(main())` starts the event loop.
2. The loop puts `main()` into the Ready Queue.
3. The loop executes a task until it finishes or reaches `await`.
4. When it reaches `await`, the task pauses and registers its wait with the OS Waiting List.
5. The loop immediately executes another task in the Ready Queue.
6. When the OS reports that an I/O operation or timer is ready, the loop moves the task back to the Ready Queue.
7. The task resumes from the exact line after `await`.
8. When every task finishes, the event loop closes.

This means asynchronous code is not a new thread for every task. Multiple tasks share the main thread and make progress while their network or timer waits overlap.

---

# 3. Example: Two Async Tasks

```python
import asyncio

def format_result(name, seconds):
    return f"{name} finished in {seconds}s"

async def fetch_data():
    print("Task A: Starting request...")
    await asyncio.sleep(2)
    print(format_result("Task A", 2))

async def send_email():
    print("Task B: Sending email...")
    await asyncio.sleep(1)
    print(format_result("Task B", 1))

async def main():
    await asyncio.gather(fetch_data(), send_email())

print("Script started")
asyncio.run(main())
print("Script ended")
```

## Execution timeline

1. `asyncio.run(main())` starts the loop and queues `main()`.
2. `main()` calls `asyncio.gather(...)`.
3. `fetch_data()` and `send_email()` become tasks and enter the Ready Queue.
4. `main()` pauses while waiting for both tasks.
5. Task A starts and waits for 2 seconds.
6. Task B starts and waits for 1 second.
7. At 1 second, Task B becomes ready, prints its result, and finishes.
8. At 2 seconds, Task A becomes ready, prints its result, and finishes.
9. `asyncio.gather()` completes and resumes `main()`.
10. The loop closes and the script prints `"Script ended"`.

The total waiting time is approximately 2 seconds, not 3 seconds.

---

# 4. `asyncio.gather()`

`asyncio.gather()` schedules multiple coroutines and waits until all of them finish.

```python
await asyncio.gather(
    prompt("Question 1"),
    prompt("Question 2"),
    prompt("Question 3"),
)
```

Use it when several independent Gemini requests should run together and every result is needed before continuing.

Sequential example:

```python
# The second request starts after the first finishes
await prompt("Question 1")
await prompt("Question 2")
```

Concurrent example:

```python
# Both requests can overlap their network waits
await asyncio.gather(
    prompt("Question 1"),
    prompt("Question 2"),
)
```

`gather()` provides I/O concurrency. It does not provide CPU parallelism in a normal single event-loop thread.

---

# 5. Blocking Code in Async Programs

The event loop can switch tasks only when an awaited operation yields control.

Blocking code prevents that switch:

```python
import time

async def bad_task():
    time.sleep(5)  # Blocks the entire event loop
```

Use the async version for compatible I/O operations:

```python
async def good_task():
    await asyncio.sleep(5)
```

Blocking examples include:

- `time.sleep()`
- Heavy synchronous calculations
- Blocking file operations
- Blocking HTTP or database libraries
- Large synchronous loops

For CPU-heavy work, use a process or executor. Do not put blocking CPU work directly inside the event loop.

---

# 6. Gemini Client Design

The `GeminiClient` class provides separate methods for normal and streaming responses:

```python
response = client.prompt(message)
response = await client.prompt_async(message)
stream = client.prompt_stream(message)
stream = await client.async_prompt_stream(message)
```

## `prompt()`

Uses the synchronous Gemini method and waits for the complete response:

```python
response = self.client.models.generate_content(
    model=self.model,
    contents=message,
    config=config,
)
```

## `prompt_async()`

Uses the asynchronous Gemini client:

```python
response = await self.client.aio.models.generate_content(
    model=self.model,
    contents=message,
    config=config,
)
```

## `prompt_stream()`

Starts a synchronous streaming response and returns an iterable of chunks:

```python
response = client.prompt_stream(prompt)

for chunk in response:
    print(chunk.text, end="", flush=True)
```

## `async_prompt_stream()`

Starts an asynchronous streaming response and returns an async iterable:

```python
response = await client.async_prompt_stream(prompt)

async for chunk in response:
    print(chunk.text, end="", flush=True)
```

The complete stream is not received before the loop starts. Each `chunk.text` becomes available as Gemini generates it.

---

# 7. Synchronous Streaming

Synchronous streaming is useful for one request that should display immediately:

```python
from gemini_client import GeminiClient

client = GeminiClient("gemini-3.1-flash-lite")

response = client.prompt_stream(
    "Tell me about the story of Kaguya in Japanese folklore"
)

for chunk in response:
    print(chunk.text, end="", flush=True)

client.close()
```

## Why `end=""`?

`print()` normally adds a newline after every call:

```python
print(chunk.text)  # newline after every chunk
```

`end=""` prevents automatic newlines so chunks join continuously:

```python
print(chunk.text, end="", flush=True)
```

## Why `flush=True`?

Python or the terminal may temporarily buffer output. `flush=True` immediately sends the chunk to the terminal instead of waiting for the buffer to fill or receiving a newline.

Combined behavior:

- `chunk.text`: text from the current response chunk
- `end=""`: joins chunks continuously
- `flush=True`: displays every chunk immediately

---

# 8. Asynchronous Streaming

Use `async for` to consume an asynchronous stream:

```python
async def prompt(query):
    response = await client.async_prompt_stream(query)

    async for chunk in response:
        print(chunk.text, end="", flush=True)

    client.close()
```

The `async for` loop pauses whenever another chunk is not ready and resumes only when data arrives.

## Multiple Async Streams

```python
async def main():
    await asyncio.gather(
        prompt("Tell me about Kaguya"),
        prompt("Tell me about Momotaro"),
        prompt("Tell me about Urashima Taro"),
        prompt("Tell me about Momotaro and the Oni"),
    )

asyncio.run(main())
```

Each `prompt()` task can:

1. Start an async Gemini request
2. Wait for the network
3. Receive a chunk
4. Print that chunk
5. Yield control while waiting for the next chunk

Chunks from different tasks can interleave in the terminal because the tasks share the event loop.

---

# 9. Concurrency, Parallelism, and Sequential Execution

| Term | Meaning | Example |
|---|---|---|
| Sequential | One operation finishes before the next starts | Three sync API calls in a row |
| Concurrent | Tasks overlap waiting periods and share a thread | `asyncio.gather()` |
| Parallel | Tasks execute on multiple threads or processes at the same time | CPU work split across workers |

Asyncio is primarily a concurrency model. It is ideal for network I/O because waiting periods can overlap between tasks.

Asyncio does not make Python CPU code execute in parallel on a single thread.

---

# 10. Async Function Walkthrough

```python
async def ask(prompt: str):
    try:
        response = await client.prompt_async(prompt)
        await asyncio.sleep(10)
        return response
    except Exception as e:
        print(f"Error asking GeminiClient: {e}")
        return None
```

Execution flow:

1. `ask()` begins and sends the async Gemini request.
2. `await client.prompt_async(prompt)` pauses while the response is fetched.
3. The event loop runs other ready tasks.
4. Gemini I/O completes and the task becomes ready again.
5. `ask()` resumes with `response`.
6. `await asyncio.sleep(10)` pauses for 10 seconds.
7. The task resumes and returns the response.

The sleep is only a demonstration. A real application should not add an unnecessary 10-second delay.

---

# 11. Code Structure Used in Day 17

```text
Day-17/
├── README.md
├── AyncNote.md
├── image.png
└── code/
    ├── gemini_client.py
    ├── main.py
    ├── stream.py
    └── asyncStreamandQuerry.py
```

| File | Responsibility |
|---|---|
| `gemini_client.py` | Creates and closes the Gemini client; provides sync and async prompt methods; provides sync and async stream methods |
| `main.py` | Demonstrates one async Gemini query |
| `stream.py` | Demonstrates synchronous streaming |
| `asyncStreamandQuerry.py` | Demonstrates several asynchronous Gemini streams running together |
| `AyncNote.md` | Detailed event-loop walkthrough and examples |

## Setup

Create an environment variable in a `.env` file:

```text
API_KEY=your_gemini_api_key
```

The client loads it with `dotenv`:

```python
load_dotenv()
api_key = os.getenv("API_KEY")
```

If the key is missing, `GeminiClient` raises:

```python
raise ValueError("API_KEY is not set in the environment variables.")
```

---

# 12. Common Errors and Fixes

## Forgot `await`

```python
response = client.prompt_async(prompt)
```

This stores a coroutine object instead of executing the request.

Use:

```python
response = await client.prompt_async(prompt)
```

## Used `async for` on a synchronous stream

Use `async for` only for asynchronous streams:

```python
async for chunk in response:
```

Use a normal `for` loop for synchronous streams:

```python
for chunk in response:
```

## Used `await` outside an async function

Use `await` inside `async def`:

```python
async def main():
    response = await client.prompt_async("Hello")
```

## Used `time.sleep()` inside async code

Replace blocking waits with:

```python
await asyncio.sleep(seconds)
```

## Missing API key

Check `.env`, ensure `API_KEY` is set, and confirm `load_dotenv()` runs before reading the key.

---

# Quick 2-Minute Revision

- **Async function:** `async def` defines a coroutine.
- **Await:** `await operation` pauses until the operation is ready.
- **Event loop:** Runs ready coroutines and switches whenever they wait.
- **Ready Queue:** Contains tasks ready to execute.
- **OS Waiting List:** Contains tasks waiting for I/O or timers.
- **`asyncio.run()`:** Starts the event loop and executes a top-level async function.
- **`asyncio.gather()`:** Runs independent coroutines concurrently and waits for all.
- **Sequential:** One operation waits completely before the next starts.
- **Concurrent:** Tasks overlap wait periods without requiring multiple threads.
- **Parallel:** Multiple workers execute Python work at the same time.
- **Blocking code:** `time.sleep()` or heavy sync work can freeze the event loop.
- **Async streaming:** Use `await` to create the stream and `async for` to read chunks.
- **Sync streaming:** Use `for` to read chunks.
- **Real-time output:** `print(chunk.text, end="", flush=True)`.
- **Gemini sync method:** `prompt()` / `prompt_stream()`.
- **Gemini async method:** `prompt_async()` / `async_prompt_stream()`.
- **Key rule:** Async is ideal for overlapping I/O waits, not for blocking CPU work.
