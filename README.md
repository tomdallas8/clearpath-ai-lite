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

   ## Upgrade to CLEARPATH AI Pro ($29)

`clearpath-ai-lite` gives you a free 2-agent local workflow in pure Python with zero external dependencies. If you want automated validation, risk auditing, and ready-to-use niche presets, **CLEARPATH AI Pro** builds on the same local `llama3.2` + Ollama stack.

### Lite vs. Pro

| Feature | CLEARPATH AI Lite (Free / MIT) | CLEARPATH AI Pro ($29) |
| :--- | :--- | :--- |
| **Agent Pipeline** | 2 agents | 5 agents (Analyst, Explainer, Planner Draft, Reviewer, Planner Revision) |
| **Validation & Auto-Retry** | Basic flow | Deterministic `validator.py` with automatic retry/correction |
| **Risk & Scope Audit** | No | Flags unrequested extras and identifies 3 concrete risks + mitigations |
| **B2B Presets** | No | `web_agency_brief.json`, `startup_mvp.json`, `business_ops.json` |
| **Structured Exports** | Console output | Timestamped `.md` and `.json` reports |

### How to Get Pro

- **Purchase / Request:** Reach out via [tomdallas8 on GitHub](https://github.com/tomdallas8) to request **CLEARPATH AI Pro** (`$29`) and get the `.zip` package.
- **Delivery:** Packaged `.zip` archive (`agents.py`, `engine.py`, `main.py`, `ollama_client.py`, `validator.py`, `presets/`, and `README.md`) requiring Python 3.10+ and Ollama (`llama3.2`).
