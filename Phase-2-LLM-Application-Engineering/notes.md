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

## Key takeaways
- Reusable Python classes make AI app code cleaner and easier to maintain.
- Clear prompts produce more predictable results.
- Structured outputs are essential for real applications.
- Pydantic helps validate schema and reduce parsing errors.
- Temperature should be tuned to task type: low for classification, higher for creative tasks.

## Important reminder
This phase is not just about calling an LLM — it is about building reliable, structured, production-friendly application logic around the model.

