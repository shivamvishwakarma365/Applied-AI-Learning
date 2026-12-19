from gemini_client import GeminiClient
try:
    client = GeminiClient("gemini-3.1-flash-lite")
except Exception as e:
    print(f"Error initializing GeminiClient: {e}")


response=client.prompt_stream("Tell me about the story of kaguya in japanese folklore")

for chunk in response:
    print(chunk.text, end="", flush=True)

client.close()

# print(chunk.text, end="", flush=True) prints each incoming piece of text side-by-side in real time without waiting for a newline, creating a smooth typewriter or live-streaming effect in your terminal.
# Here is what each of the three arguments does when streaming responses from Gemini:

# 1. chunk.text

# • When streaming (generate_content_stream), Gemini sends the reply in small pieces (chunks) rather than one big block at the end.
# • chunk.text extracts the string from that individual piece.

# 2. end=""

# • Default behavior: Normally, Python's print() ends every call with a newline character (end="\n"), which puts every word or phrase on its own separate line.
# • With end="": It replaces that newline with nothing (an empty string), gluing the chunks seamlessly together into normal sentences and paragraphs.

# 3. flush=True

# • Default behavior (Output Buffering): To save performance, terminals usually hold printed text in a temporary memory buffer and wait until they see a newline (\n) before actually drawing it on your screen. Because end="" removes newlines, your terminal would freeze and print the entire paragraph all at once at the end.
# • With flush=True: It forces Python to empty the buffer immediately and display each chunk on screen the exact millisecond it arrives.
