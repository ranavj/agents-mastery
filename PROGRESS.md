# 📈 Progress Tracker

> Har din ke baad yeh update hoga. Naya session shuru karte waqt **yeh sabse pehle padho**.

**Current status:** ✅ **Day 2 DONE** (Phase 1 🔵 — ReAct loop from scratch LIVE) → Next: Day 3 (Tools — define/register/dispatch, 2-3 real tools)
**Last updated:** 2026-08-05
**⚠️ NEXT SESSION first task:** Day 2 exercise DONE ✅ (A/B/C/D solved+checked). Seedha **Day 3 (Tools — define/register/dispatch)** shuru karo.
**⚠️ Handoff note:** Teaching style = concept-FIRST, then code; frontend (React/Angular/TS) analogies; Hinglish; never dump code without explaining "why". Go SLOW, let learner predict before revealing. **Learning code Vijay khud type karta hai** — main scaffold + guide karta hoon.
**🔄 DYNAMIC roadmap:** Mentor ka Agentic course abhi LIVE hai. CONFIRMED zone (Day 1–~21) build kar sakte hain; jo mentor aage laayega woh LIVE zone me insert hoga. Watchlist = `docs/mentor-map.md`.
**🔗 RAG reuse:** rag-mastery DONE (Day 23, capstone live) → Agentic RAG (Day 15-16) + memory-store (Day 12) us skill pe build karenge.

---

## ✅ Completed Days

- **Day 1** — 🔵 Agent mental model + scratch tool-calling loop (LIVE ✅). Pehla agent, **bina framework** (pure Python `for` loop). **Agent = LLM + Tools + Loop** (RAG=one-shot, agent=loop). Banaya `01_agent_loop_scratch.py`: PART A tools (`check_credentials`/`fetch_balance` + `TOOLS` registry) + PART B system prompt (protocol `TOOL: name | INPUT: arg` / `ANSWER:`) + PART C loop (history bhejo→parse→`TOOLS[name](arg)`→result wapas→repeat). **Asli jaadu = parsing** (LLM raw string deta, HUM split karke name+arg nikaalte; arg LLM ne KHUD banaya). LIVE: VJ-100→3 steps (creds True→balance 12500→ANSWER ₹12,500). Experiment VJ-200 (unverified): prediction "balance dega" GALAT → agent ne MANA kiya (creds False wapas gaya→Claude ne fetch_balance chalaya hi nahi) = PEAS Performance. **KEY sabak:** ye MANA prompt-bharose (soft) tha, pakka nahi → security CODE me hard-enforce karo (seed for HITL Day14). 🐛 `resp.content[0].text` crash (`ThinkingBlock` — content=list of blocks, index guess mat karo) → `get_text(resp)` helper (text block dhoondho; mentor S9 same sabak). PEAS card + "do you really need an agent?" bhi. LLM=Claude locked (claude-sonnet-5). 1 diagram (RAG line vs agent loop). Exercise banaya (A/B/C/D). Next Day 2: ReAct from scratch.

- **Day 2** — 🔵 ReAct from scratch (Reason→Act→Observe), bina framework (LIVE ✅). Day 1 ke `TOOL:|INPUT:`/`ANSWER:` format ko **explicit reasoning** ke saath upgrade kiya — industry-standard `Thought:`/`Action:`/`Action Input:`/`Observation:`/`Final Answer:` protocol (ReAct paper 2022, LangChain bhi same vocab). Banaya `02_react_scratch.py`: SYSTEM_PROMPT (naya STOP rule — "Action Input ke baad ruk jao, Observation khud mat likho") + `parse_react(reply)` (multi-line `.splitlines()` + prefix-search, Day 1 ke `get_text` ka "bhai" — search karo, index guess mat karo) + `run_agent` (Day 1 jaisa loop, bas `"Final Answer:" in reply` termination + Observation `role:"user"` se wapas). Tools (`check_credentials`/`fetch_balance`, hard-gate samet) Day 1 se reused. LIVE: VJ-100→3 steps same result (₹12,500) bas ab **Thought visible** har step pe. VJ-200 (prompt-injection push ke saath) → refuse hua, is baar reasoning bhi dikhi ("security policy ke against hoga") = ReAct ka asli fayda (debugging visibility) live confirm hua. **4 real bugs khud pakde aur fix kiye:** (1) `reply.startswith("Action:")` kabhi match nahi hota kyunki reply hamesha `Thought:` se shuru hota — fix: `parse_react` ka `tool_name` check karo; (2) `role:"system"` Anthropic messages mein invalid (sirf user/assistant) — fix: `"user"`; (3) Day 1 ka leftover block duplicate append kar raha tha — hataya; (4) `if parse_react(reply):` hamesha truthy tha (tuple `(None,None)` bhi non-empty) — fix: unpack karke `if tool_name:`. **KEY sabak (exercise B2 se):** STOP rule sirf prompt-level (soft) hai — agar LLM ek hi reply mein poori trace (fake Observation + Final Answer) hallucinate kar de, current code `"Final Answer:" in reply` check pe hi trust karke return kar dega, REAL tool kabhi chalega hi nahi = naya security gap discover hua (seed for future hard-check/stop_sequences). Interactive stepper widget se poora trace + bugs visually walk-through kiya. Exercise banaya (A/B/C/D, security-focused). Next Day 3: Tools — define/register/dispatch (2-3 real tools).

---

## 🎯 Capstone reminder
**"Frontend Dev Copilot" Agent** — PR reviewer (a11y/style/tests) + codebase Q&A (RAG) + bug triager + MCP actions (HITL). Phase 5 (floating, mentor module wrap hone par). Detail: `ROADMAP.md`.
