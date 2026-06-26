# Agentic AI: Hands-On Implementations

This repository contains my practical, hands-on coding exercises and projects built while studying concepts from the **Agentic AI** book. It focuses on implementing Large Language Models (LLMs) and building intelligent workflows using Python and LangChain.

## Current Progress

### 1. Prompt Chaining (LangChain Expression Language - LCEL)
Implemented a sequential pipeline where the output of one LLM prompt dynamically feeds into a second LLM prompt. 
* **Capabilities:** Extracts unstructured technical specifications from raw text and formats them into a strictly typed JSON object.
* **Concepts learned:** LCEL (`|` syntax), prompt templates, output parsers, and binding specific model behaviors (like OpenAI's JSON mode).

*(More chapters and agentic workflows will be added as I progress through the book.)*

---

## 🛠️ Tech Stack

* **Language:** Python
* **Package Manager:** [uv](https://github.com/astral-sh/uv) (for lightning-fast dependency management)
* **Framework:** LangChain (`langchain-core`, `langchain-openai`)
* **LLM Provider:** OpenAI
