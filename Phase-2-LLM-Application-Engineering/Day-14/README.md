# Day-14

## Date
2026-12-12

## Objective
Learn how to write effective prompts and get structured, predictable responses from an LLM using JSON and Pydantic.

## Topics Covered
- Prompt engineering
- Role, Task, Context, Constraints and Output Format
- System instruction vs user prompt
- Temperature
- JSON and structured outputs
- Pydantic and BaseModel
- Gemini structured output using `response_schema`
- Reading parsed responses using `response.parsed`
- Limitations of structured outputs

## Summary
Learned how to design better prompts to guide an LLM and how to receive structured responses instead of ordinary text. Used JSON and Pydantic to define, validate and access predictable output fields.

## Key Notes

### 1. Prompt Engineering
Prompt engineering means designing clear instructions to get useful and relevant responses from an LLM.

A good prompt includes five elements:

- **Role:** Who should the AI act as?
- **Task:** What should it do?
- **Context:** What information does it need?
- **Constraints:** What rules or limitations should it follow?
- **Output Format:** How should the response be presented?

### 2. System Instruction vs User Prompt

- **System instruction:** Defines the AI's general behaviour and role.
- **User prompt:** Gives the specific task or question.

Example: System instruction makes the AI behave like a beginner-friendly tutor, while the user prompt asks it to explain RAG.

### 3. Temperature
Temperature controls the randomness and variation in generated responses.

- Low temperature (e.g. 0.1): More predictable responses.
- Higher temperature (e.g. 1.0): More varied responses.

Use lower temperature for tasks such as classification and extraction. Higher temperature can be useful for creative tasks.

Temperature does not guarantee accuracy.

### 4. Structured Output and JSON

Normal text can be difficult for an application to process.

Structured output provides information in a predictable format.

**JSON (JavaScript Object Notation)** stores data as key-value pairs.

Example:

```json
{
    "sentiment": "Positive",
    "category": "Product Quality",
    "summary": "The customer liked the product."
}
```

### 5. Pydantic

Pydantic is a Python library used to define and validate data structures.

- `BaseModel`: Defines the structure of the data.
- Fields: Define the expected properties.
- Type hints: Specify expected data types.
- `ValidationError`: Raised when data does not match the expected structure.

Example:

```python
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    course: str

student = Student(
    name="Rahul",
    age=25,
    course="Python"
)

print(student.name)
```

Pydantic validates structure and types, not whether the information is factually true.

### 6. Gemini Structured Output

Gemini can generate responses using a defined Pydantic schema.

Important configuration:

- `response_mime_type="application/json"` requests JSON output.
- `response_schema` defines the expected response structure.
- `response.parsed` provides the parsed response.

## Code / Exercises

### Feedback Analyzer

```python
from pydantic import BaseModel
from google.genai import types

class FeedbackAnalysis(BaseModel):
    sentiment: str
    category: str
    summary: str


response = client.models.generate_content(
    model="YOUR_AVAILABLE_MODEL",
    contents="The product is good, but delivery was slow.",
    config=types.GenerateContentConfig(
        system_instruction="You are a customer feedback analyzer.",
        temperature=0.2,
        response_mime_type="application/json",
        response_schema=FeedbackAnalysis
    )
)

result = response.parsed

print(result.sentiment)
print(result.category)
print(result.summary)
```

### Expected Output (example)

```text
Mixed
Delivery
The product was good, but delivery was slow.
```

### Important Limitations
- A good prompt does not eliminate hallucinations.
- JSON format does not guarantee factual correctness.
- Pydantic validates the structure and types, not the truth.
- Low temperature does not guarantee correct answers.

## Takeaways
- Clear prompts improve the quality of LLM responses.
- System instructions define general behaviour; user prompts define specific tasks.
- Temperature controls response variation.
- JSON makes AI responses easier for applications to process.
- Pydantic defines and validates expected data structures.
- Gemini supports structured output through `response_schema`.
- `response.parsed` lets us access the structured result.
- Practical application: AI Feedback Analyzer.

## Progress
- [x] Completed learning goal
- [x] Wrote notes
- [x] Practiced with an example