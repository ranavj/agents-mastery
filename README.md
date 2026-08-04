# 🤖 Agents Mastery — A Learning Journey

> **Learning AI Agents from scratch — through a frontend developer's lens.**
> Every concept is first built in **pure Python by hand**, then compared with the real framework (LangGraph / CrewAI / MCP). No black boxes.

[![Progress](https://img.shields.io/badge/Progress-Day%202%20done-brightgreen)]()
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)]()
[![Framework](https://img.shields.io/badge/Framework-LangGraph-green)]()
[![Course](https://img.shields.io/badge/Course-LIVE%20(dynamic)-orange)]()

---

## 🎯 What is this repo?

I'm a **frontend developer** (React / Angular / TypeScript) learning to build AI Agents.
This repo is the living record of my **daily agents learning journey**:

- 🛠️ **Scratch-first:** every concept (tool-calling loop, ReAct, memory, routing) is built **without any framework first** — so it feels like logic, not magic
- 📚 **Framework-second:** then the same thing with production tools (LangGraph, CrewAI, MCP)
- 🔗 **Frontend analogies:** every concept mapped to React/JS ideas (agent loop ≈ event loop, state ≈ useState, routing ≈ React Router, MCP ≈ USB-C API adapter)
- 📝 **Every day ships:** code + lecture notes + SVG diagrams + a self-made exercise (solved)
- 🔄 **Dynamic:** the mentor's Agentic course is still live — this roadmap **grows** as new topics arrive

**Sibling repo:** [`rag-mastery`](../rag-mastery) — done (25-day RAG journey). Agentic RAG + memory here build on that skill (*memory = RAG!*).

## 📂 Structure

```
agents-mastery/
├── ROADMAP.md          # the full plan (5 phases, dynamic)
├── PROGRESS.md         # daily tracker — read first each session
├── docs/
│   └── mentor-map.md   # day ↔ mentor session mapping + LIVE watchlist
├── day-XX/
│   ├── 01_*_scratch.py # concept by hand (no framework)
│   ├── 02_*_library.py # same with real framework
│   ├── notes.md        # live lecture notes
│   ├── diagrams/*.svg  # visual notes
│   └── exercise.md     # self-made questions (solved next day)
└── requirements.txt
```

## 🗺️ The Journey
See [`ROADMAP.md`](ROADMAP.md). Phases: **Foundations (scratch) → LangGraph → Memory (CoALA) → Agentic RAG + Multi-Agent → MCP + Capstone.**

**Capstone:** "Frontend Dev Copilot" — an agent for a frontend dev's daily work (PR review, codebase Q&A, bug triage) using multi-agent + RAG + MCP + HITL.
