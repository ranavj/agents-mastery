# 🤖 Agents Mastery — A to Z Learning Journey

> **Learner:** Vijay (Frontend Developer — React, Angular, TypeScript)
> **GitHub:** https://github.com/ranavj
> **Approach:** Build-first (scratch → LangGraph/CrewAI → production). Har concept frontend analogy se connect hoga.
> **Mentor reference:** `coding_ninja_genai/05_Agentic_AI/` (sessions S1–S9+, **course abhi LIVE hai — weekend lectures chal rahe**)
> **Day ↔ mentor session mapping:** [`docs/mentor-map.md`](docs/mentor-map.md) — har din pehle scratch banao, phir mapped mentor session se compare karo
> **🔗 RAG skill reuse:** [`../rag-mastery`](../rag-mastery/ROADMAP.md) — Agentic RAG + memory-store days RAG mastery pe build karte hain (**memory = RAG!**)
> **🏗️ Frontend track:** [`../frontend-system-design`](../frontend-system-design/ROADMAP.md) — capstone ka React UI wahan ke patterns use karega

---

## 📌 How this works (READ THIS FIRST every session)

- Yeh roadmap **permanent record** hai. Conversation memory khatam ho jaaye toh bhi `ROADMAP.md` + `PROGRESS.md` padhke pura context wapas.
- Har din: ek `day-XX/` folder → **(1) scratch/core Python file** + **(2) library file** + `notes.md` (live lecture notes) + `diagrams/*.svg` + `exercise.md` → `PROGRESS.md` update → GitHub push.
- Naya session: pehle `PROGRESS.md` padho (kahan the) → pichhle din ka `exercise.md` solve/check → phir agla pending day.
- Notes = sirf IMPORTANT + 1-2 concrete example. Diagrams SVG save + `notes.md` mein embed. Nayi library → `requirements.txt` (day-wise comment).
- **Learning code learner khud likhega** (main scaffold + concept-FIRST samjhaata hoon, code Vijay type karta hai — "kyun" samjhe bina code nahi).

---

## 🔄 DYNAMIC roadmap rule (IMPORTANT — RAG se alag)

Mentor ka Agentic course **abhi live hai** (S9 tak aaya, aur aayega). Isliye yeh roadmap **frozen nahi**:

- **🟩 CONFIRMED zone** — mentor ne S1–S9 cover kar liya → yeh days aaj se build kar sakte ho (safe, mapped).
- **🟨 LIVE zone** — mentor jo naya topic laayega (S10, S11…) → uske baad yahan **naya `day-XX` insert** hoga. Day count badhta rahega. Watchlist: [`docs/mentor-map.md`](docs/mentor-map.md).
- **🟥 CAPSTONE zone** — hamesha **last** mein. Jab tak mentor foundations padha raha, capstone wait karega; uska day-number LIVE zone ke saath aage khisakta rahega.

> **Rule:** har weekend lecture ke baad `mentor-map.md` ka watchlist fill karo → naya day insert karo. Numbering rigid nahi.

---

## 🧭 Big idea (paradigm)

`Prompt Eng → Context Eng (RAG ✅) → Harness Eng → Loop Eng (Agents)`

**RAG = one-shot** (retrieve → generate). **Agent = LOOP** (soch → tool → observe → soch → … → done).

---

## 🗺️ The Phases

### 🔵 Phase 1 — Agent Foundations from scratch (Day 1–5) — *No frameworks, pure Python* 🟩
| Day | Topic | Frontend Bridge | Deliverable |
|-----|-------|-----------------|-------------|
| 1 | Agent mental model + zero-framework tool-calling loop. PEAS card. "Do you really need an agent?" | Event loop / `while` + state machine | Working mini-agent, no libs |
| 2 | ReAct from scratch (Reason→Act→Observe), manual tool-call parse | Reducer (action→state) | ReAct loop by hand |
| 3 | Tools — define/register/dispatch. 2-3 real tools | API service layer / fn registry | Tool registry + dispatcher |
| 4 | Agent state + short-term memory (history + scratchpad) | `useState` / component state | Stateful agent |
| 5 | Control flow — `should_continue`, max-steps, structured output (pydantic) | XState guards / loop exit | Safe terminating agent |

### 🟢 Phase 2 — LangGraph (Day 6–10) — *The loop framework* 🟩
| Day | Topic | Frontend Bridge | Deliverable |
|-----|-------|-----------------|-------------|
| 6 | LangGraph intro — `StateGraph`, nodes, edges. Rebuild scratch agent | Flowchart / Redux store | LangGraph ReAct agent |
| 7 | Conditional edges + routing. Prebuilt vs custom ReAct | React Router / conditional render | Routed agent |
| 8 | Short-term memory — `MemorySaver` + `thread_id` (= session id). HITL basics | Session storage | Persistent-thread agent |
| 9 | Patterns — prompt-chaining, routing, parallelization | pipe / `Promise.all` | 3 pattern demos |
| 10 | Orchestrator-worker + evaluator-optimizer | Parent-child / feedback loop | Self-improving agent |

### 🟡 Phase 3 — Memory + Tools depth (Day 11–14) — *CoALA* 🟩
| Day | Topic | Frontend Bridge | Deliverable |
|-----|-------|-----------------|-------------|
| 11 | Long-term memory — CoALA 3 types (semantic / episodic / procedural) | localStorage vs session vs cache | 3-memory-type agent |
| 12 | Memory store (Postgres + embeddings) — **memory = RAG!** (🔗 rag-mastery) | IndexedDB + search | Searchable memory |
| 13 | Memory-as-tools + procedural skills (`.md`) | Plugin system | Skill-learning agent |
| 14 | HITL deep — `interrupt()` before sensitive tools, approval gates | Confirm modal / route guard | Human-approved actions |

### 🟣 Phase 4 — Agentic RAG + Multi-Agent (Day 15–19) — *Merge + MAS* 🟩
| Day | Topic | Frontend Bridge | Deliverable |
|-----|-------|-----------------|-------------|
| 15 | **Agentic RAG (🔗 RAG + Agents MERGE)** — agent tool = RAG over codebase/docs | Smart data fetching | Codebase Q&A agent |
| 16 | Self-correcting — grade retrieval, decide-when-to-retrieve, rewrite | Retry + validation | Self-correcting RAG agent |
| 17 | MAS — centralised vs peer-to-peer, decision matrix. **Three C's** (Comm/Coord/Coop) | Micro-frontends / shared store | MAS design + CCC map |
| 18 | Supervisor pattern (LangGraph) — manager → specialists (pydantic plan) → aggregator | Container/presentational | Supervisor MAS |
| 19 | CrewAI — role/goal/backstory + Task + Crew. LangGraph vs CrewAI | React vs Angular philosophy | CrewAI crew |

### 🟠 Phase 5 — MCP + Full Project (Day 20+) — *Portfolio-ready* 🟩→🟥
| Day | Topic | Stack / Bridge | Deliverable |
|-----|-------|-------|-------------|
| 20 | MCP intro — universal tool plug (USB-C). `FastMCP`, `@mcp.tool`, weather_server rebuild. A2A | REST adapter / USB-C | Working MCP server |
| 21 | **Build your own MCP tool server** (mentor `ats-mock` jaisa) — frontend-dev tools MCP pe expose | Standardized API layer | Frontend-tools MCP server |
| 22 | **Capstone design** — architecture + PEAS + CCC + patterns + tool contract | System design doc | Architecture doc |
| 23+ | **Build capstone** (🟥 — floating, mentor module wrap hone par) | React/Angular + FastAPI + LangGraph | Working agent app |
| … | UI + deploy + evaluate + ship | Vercel/Render + eval | Live portfolio app |

### 🟨 LIVE zone — jo mentor aage laayega (append here)
> Watchlist `mentor-map.md` mein. Candidates jo aa sakte hain: advanced MCP (resources/prompts), A2A deep, agent evaluation/observability (LangSmith), guardrails/safety, streaming, cost/token optimization, deployment.

---

## 🎯 Capstone — "Frontend Dev Copilot" Agent
Ek agent jo aapke **roz ke frontend-dev kaam** karta hai (har concept isme cover):
- **PR Reviewer** (specialists: accessibility / style-consistency / test-coverage) — *multi-agent + supervisor*
- **Codebase Q&A** — "hamare repo mein X kaise karte hain?" — *Agentic RAG (rag-mastery skill)*
- **Bug Triager** — error log → categorize + author history — *episodic memory*
- **Actions** (PR comment, ticket banao) via **MCP tools** — *HITL approval before posting*

Ingredients = tools + LangGraph loop + 3-type memory + RAG + MCP + HITL → **portfolio piece: frontend expertise + agents.**

---

## ⚙️ Conventions
- **LLM:** ✅ Anthropic **Claude** (locked Day 1 — rag-mastery jaisa)
- **Framework:** LangGraph (primary), CrewAI (compare), MCP (tools)
- **Language:** Python for agent core, TypeScript+React/Angular for final UI
- **Commit format:** `Day XX: <topic>` · **Each day:** scratch + library + notes + diagrams + exercise
