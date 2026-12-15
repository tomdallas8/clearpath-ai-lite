# CLEARPATH AI (Lite) — Local Multi-Agent Task Planner for Ollama

> **100% Local. Zero API costs. Structured JSON outputs with deterministic validation.**

CLEARPATH AI is a lightweight Python multi-agent pipeline that turns messy project ideas into structured requirements and actionable 4-step plans using local LLMs via **Ollama** (`llama3.2`).

No LangChain bloat. No OpenAI API keys. Pure Python standard library.

---

## Why CLEARPATH AI?

Most local LLM scripts fail in production because models hallucinate extra features, ignore constraints, or break JSON formatting.

CLEARPATH AI solves this with:
- **Role-separated agents** (`Analyst` -> `Planner`) using strict JSON schemas.
- **Zero external dependencies** (runs on pure Python 3.10+ `urllib`).
- **Privacy-first execution** — your project briefs never leave your machine.

---

## Quick Start

1. **Install [Ollama](https://ollama.com)** and pull the model:
   ```bash
   ollama pull llama3.2