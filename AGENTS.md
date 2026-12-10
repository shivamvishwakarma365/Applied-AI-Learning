# AGENTS.md

This file is the repository context document for humans, LLMs, and coding agents working in this project.

It explains the purpose, structure, learning roadmap, content expectations, and useful guardrails so the repository stays organized and useful over time.

## 1. Repository purpose

This repository is a structured learning log and study tracker for Applied AI and LLM-focused education.

The goal is to help a learner:
- build Python foundations
- understand LLMs and generative AI fundamentals
- develop application engineering skills around AI tools
- learn retrieval-augmented generation (RAG) and vector databases
- explore agentic AI workflows
- track progress over a multi-phase learning roadmap

This repo is meant to be:
- readable
- GitHub-friendly
- structured by phase and day
- easy to update with notes, code snippets, and progress
- suitable for learning, tracking, and sharing publicly

## 2. Repository structure

```text
Applied-AI-Learning/
├── README.md
├── AGENTS.md
├── LICENSE
├── .gitignore
├── 00-Roadmap/
│   ├── 3-month-roadmap.md
│   ├── progress-tracker.md
│   └── topics-checklist.md
├── Phase-1-Python-and-LLM-Fundamentals/
│   ├── Day-01/
│   ├── Day-02/
│   ├── Day-03/
│   ├── ...
│   ├── Day-12/
│   ├── notes.md
│   └── README.md (optional root-level summary if needed)
├── Phase-2-LLM-Application-Engineering/
│   ├── Day-13/
│   ├── Day-14/
│   ├── ...
│   ├── notes.md
│   └── README.md (optional root-level summary if needed)
├── Phase-3-RAG-and-Vector-Databases/
│   ├── Day-XX/
│   ├── notes.md
│   └── README.md
├── Phase-4-Agentic-AI/
│   ├── Day-XX/
│   ├── notes.md
│   └── README.md
├── Phase-5-Advanced-AI/
│   ├── Day-XX/
│   ├── notes.md
│   └── README.md
└── Resources/
    ├── Documentation/
    ├── Videos/
    └── Research-Papers/
```

## 3. Core folders and purpose

### README.md
Main landing page for the repository.
It should explain:
- repository purpose
- learning goals
- project structure
- roadmap overview
- how to use the repo

### 00-Roadmap/
This is the tracking and planning area.

Files in this folder:
- 3-month-roadmap.md: the main learning plan
- progress-tracker.md: weekly or phase-based progress checklist
- topics-checklist.md: conceptual topics to cover during learning

### Phase-1-Python-and-LLM-Fundamentals/
This is the foundation phase.
It should include:
- Python basics
- environment setup
- functions, loops, data structures, OOP
- APIs and data handling
- Git/GitHub basics
- intro to LLMs and prompting

### Phase-2-LLM-Application-Engineering/
This phase focuses on AI app experience and engineering workflows.
It should include:
- prompt engineering patterns
- structured outputs
- tool calling
- AI app architecture
- evaluations and testing
- deployment basics

### Phase-3-RAG-and-Vector-Databases/
This phase is about retrieval and representation learning.
Topics include:
- embeddings
- chunking and indexing
- vector databases
- semantic search
- retrieval pipelines and memory

### Phase-4-Agentic-AI/
This focuses on autonomous or semi-autonomous AI workflows.
Topics include:
- agents and tool use
- reasoning loops
- planning
- memory/state
- multi-step decision workflows

### Phase-5-Advanced-AI/
This is the advanced and production-oriented phase.
Topics include:
- production AI systems
- optimization and scaling
- guardrails and responsible AI
- experimentation and architecture improvement

### Resources/
This folder stores non-core course material.
Examples:
- Documentation/
- Videos/
- Research-Papers/

Keep this area organized and easy to browse.

## 4. Roadmap used by this repository

The repository follows a 3-month learning roadmap.

### Phase 1: Python and LLM Fundamentals
Suggested focus:
- Python setup and tooling
- variables, loops, functions, OOP
- working with files and JSON
- API use with requests
- intro to LLM concepts, prompting, and context

### Phase 2: LLM Application Engineering
Suggested focus:
- prompting patterns
- structured outputs
- app design patterns
- evaluation workflows
- practical AI product development

### Phase 3: RAG and Vector Databases
Suggested focus:
- embeddings and semantic retrieval
- document processing and chunking
- vector stores
- search and retrieval pipelines

### Phase 4: Agentic AI
Suggested focus:
- multi-step reasoning
- agents using tools
- state and memory patterns
- orchestration of workflows

### Phase 5: Advanced AI
Suggested focus:
- production-level AI engineering
- reliability and optimization
- responsible AI patterns
- broad advanced research and system design

## 5. Day folder conventions

Each day folder should follow a consistent template.

Typical structure for a day folder:
- README.md
- optional notes or supporting files

The README should generally include:
- Day title
- date
- objective
- topics covered
- summary
- key notes
- code or exercise section
- takeaways
- progress checklist

A standard day README should look like this:

```md
# Day-XX

## Date
YYYY-MM-DD

## Objective
What do you want to learn or accomplish today?

## Topics Covered
- Topic 1
- Topic 2
- Topic 3

## Summary
Write a short summary of what you learned.

## Key Notes
- Important concept 1
- Important concept 2

## Code / Exercises
```python
print("Add your learning exercise here")
```

## Takeaways
- Takeaway 1
- Takeaway 2

## Progress
- [ ] Completed learning goal
- [ ] Wrote notes
- [ ] Practiced with an example
```

## 6. What belongs in the repo

This repository should contain:
- structured learning notes
- progress tracking
- study materials
- small code examples
- learning summaries
- links or references to resources
- checklists for progress and milestones

Good content includes:
- concise explanations
- code snippets tied to learning goals
- personal reflections or takeaways
- links to docs, videos, or papers
- tracking updates for each phase or week

## 7. What not to put in this repo

Avoid adding:
- random unrelated project files
- large generated binaries
- temporary scratch folders
- secrets or credentials
- environment outputs or local cache files
- notebook outputs cluttering the repo
- very large datasets or unnecessary download artifacts
- unrelated app code outside the learning theme

Keep the repo focused on learning, structure, and progress.

## 8. Naming and formatting conventions

Follow these conventions:
- use uppercase folder names for phase names and readable lowercase/uppercase combinations
- use day names like `Day-01`, `Day-02`, `Day-13`, `Day-XX`
- use descriptive markdown file names for notes and summaries
- prefer readable, consistent headings
- keep files concise and organized
- update the progress tracker when you finish a phase or week

## 9. GitHub usage guidance

This repo is intended to be easy to upload and maintain on GitHub.

Recommended workflow:
1. update your roadmap and tracker
2. add notes in the relevant day folder
3. keep file names consistent
4. commit regularly
5. push to GitHub for visibility and continuity

## 10. Agent / LLM usage guidance

When an LLM or AI agent works in this repo, it should:
- preserve the existing folder structure
- avoid unnecessary renaming of phase folders
- maintain README and tracking consistency
- add notes in the relevant day folder, not in random locations
- keep content educational and concise
- respect the phase-based learning flow
- prefer incremental updates over large unrelated changes

An agent should treat this repository as a learning archive and progress tracker, not as a general-purpose application project.

## 11. Maintenance rules

When updating this repo:
- keep the roadmap and structure intact
- update the relevant progress tracker entries
- maintain consistent markdown formatting
- prefer small but meaningful additions
- ensure each folder remains easy to navigate

## 12. Summary

This repository is a structured learning environment for Applied AI and LLM education.

Its purpose is to make study, progress tracking, and GitHub publishing simple and organized.

The most important rule is: keep the repo clean, structured, and focused on learning progression.
