# 📈 Progress Tracker

> Har din ke baad yeh update hoga. Naya session shuru karte waqt **yeh sabse pehle padho**.

**Current status:** ✅ **Day 1 DONE** (Phase 1 🔵 — pehla scratch agent LIVE) → Next: Day 2 (ReAct from scratch — Reason→Act→Observe)
**Last updated:** 2026-08-03
**⚠️ NEXT SESSION first task:** Day 1 exercise DONE ✅ (A/B/C/D solved+checked). Seedha **Day 2 (ReAct from scratch — Reason→Act→Observe)** shuru karo.
**⚠️ Handoff note:** Teaching style = concept-FIRST, then code; frontend (React/Angular/TS) analogies; Hinglish; never dump code without explaining "why". Go SLOW, let learner predict before revealing. **Learning code Vijay khud type karta hai** — main scaffold + guide karta hoon.
**🔄 DYNAMIC roadmap:** Mentor ka Agentic course abhi LIVE hai. CONFIRMED zone (Day 1–~21) build kar sakte hain; jo mentor aage laayega woh LIVE zone me insert hoga. Watchlist = `docs/mentor-map.md`.
**🔗 RAG reuse:** rag-mastery DONE (Day 23, capstone live) → Agentic RAG (Day 15-16) + memory-store (Day 12) us skill pe build karenge.

---

## ✅ Completed Days

- **Day 1** — 🔵 Agent mental model + scratch tool-calling loop (LIVE ✅). Pehla agent, **bina framework** (pure Python `for` loop). **Agent = LLM + Tools + Loop** (RAG=one-shot, agent=loop). Banaya `01_agent_loop_scratch.py`: PART A tools (`check_credentials`/`fetch_balance` + `TOOLS` registry) + PART B system prompt (protocol `TOOL: name | INPUT: arg` / `ANSWER:`) + PART C loop (history bhejo→parse→`TOOLS[name](arg)`→result wapas→repeat). **Asli jaadu = parsing** (LLM raw string deta, HUM split karke name+arg nikaalte; arg LLM ne KHUD banaya). LIVE: VJ-100→3 steps (creds True→balance 12500→ANSWER ₹12,500). Experiment VJ-200 (unverified): prediction "balance dega" GALAT → agent ne MANA kiya (creds False wapas gaya→Claude ne fetch_balance chalaya hi nahi) = PEAS Performance. **KEY sabak:** ye MANA prompt-bharose (soft) tha, pakka nahi → security CODE me hard-enforce karo (seed for HITL Day14). 🐛 `resp.content[0].text` crash (`ThinkingBlock` — content=list of blocks, index guess mat karo) → `get_text(resp)` helper (text block dhoondho; mentor S9 same sabak). PEAS card + "do you really need an agent?" bhi. LLM=Claude locked (claude-sonnet-5). 1 diagram (RAG line vs agent loop). Exercise banaya (A/B/C/D). Next Day 2: ReAct from scratch.

---

## 🎯 Capstone reminder
**"Frontend Dev Copilot" Agent** — PR reviewer (a11y/style/tests) + codebase Q&A (RAG) + bug triager + MCP actions (HITL). Phase 5 (floating, mentor module wrap hone par). Detail: `ROADMAP.md`.
