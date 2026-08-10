# 🔗 Mentor Map — agents-mastery ↔ coding_ninja_genai

> Yeh file har agents-mastery day ko mentor repo ke exact sessions se connect karti hai.
> **Local mentor repo:** `/Users/vijayrana/coding_ninja_genai` (GitHub: rahul8879/coding_ninja_genai)
> **Mentor source:** `05_Agentic_AI/session-XX/`
> Rule: pehle scratch version khud banao (agents-mastery), PHIR mentor ka session kholo aur compare karo — "maine kaise banaya vs sir ne kaise banaya".

---

## 📍 Day ↔ Mentor mapping (CONFIRMED zone)

| agents-mastery Day | Topic | Mentor session (`05_Agentic_AI/`) | Connection |
|-----|-------|----------------------------------------|------------|
| 1 | Agent mental model + scratch tool-loop | `session-01/` (foundations, code_notes + notes) | "AI agent kya hai", properties, evolution (rule→learning→LLM), "do you really need an agent?" |
| 2 | ReAct from scratch | `session-02/langgraph_learning/` | ReAct + patterns (StateGraph theory, prompt-chaining/routing) |
| 6–7 | LangGraph (StateGraph, nodes, conditional edges) | `session-02/langgraph_learning/` | Loop banane ka framework; PEAS design card |
| 3 | Real agent + tools | `session-03/agent_demo_pr.ipynb` | CodeSentinel (PR reviewer) — tools = sensors/actuators, agent↔tools loop |
| 4 / 8 | Short-term memory (thread_id) | `session-03/memory_langgraph/` | MemorySaver + thread_id, HITL |
| 11–13 | Long-term memory (CoALA 3 types) | `session-04/code/` + `session-04/notes/` | semantic/procedural/episodic; PostgresStore+embeddings (**memory = RAG!**), memory-as-tools, `interrupt()` |
| 17 | Multi-Agent Systems (MAS) | `session-05/notes/` | centralised vs peer-to-peer, decision matrix, drug-discovery case; Anthropic "Building Effective Agents" reading |
| 19 | CrewAI | `session-06/crew-ai/` | Agent(role/goal/backstory)+Task+Crew, YAML config, `@tool`; planning/reflection/human-input patterns |
| 18 | Supervisor pattern (LangGraph MAS) | `session-06/langgraph/` + `session-07/01_centrlised_agent.ipynb` | CodeSentinel v3 — Manager → pydantic ReviewPlan → security/style/test workers → aggregator. **Three C's** (Comm/Coord/Coop) |
| 20 | MCP intro | `session-08/code/` (`weather_server.py`, `mcp_client.py`) + `restapi_vsjson_rpc.txt` | Universal plug (USB-C). FastMCP, `@mcp.tool`, JSON-RPC, A2A. Claude Code khud MCP pe |
| 21 | Build your own MCP tool server | `session-09/agent/server/server.py` (`ats-mock`) | Real MCP server, multiple domain tools, seed_data.json, stdio |
| 15–16 / 23+ | Agentic RAG + full agent build | `session-09/agent/` (full graph) | Interview-Scheduling Agent — LangGraph multi-node + multi-MCP + polling loop + LLM structured-output routing |

---

## 👀 LIVE zone watchlist (fill after each weekend lecture)

> Mentor course abhi chal raha hai. Har naye session ke baad yahan entry add karo → phir ROADMAP mein naya day insert.

| Mentor session | Date | Topic | agents-mastery mein kahan | Notes |
|----------------|------|-------|---------------------------|-------|
| **S9 (ongoing)** | Aug 1–2 | Interview-Scheduling Agent | Day 20–21 (MCP) + Phase 2 (LangGraph) + Phase 4 (build) | Multi-node graph (fetch→availability→propose→poll-reply→parse→confirm→notify), 3 MCP servers (ATS/Calendar/Gmail), polling loop, LLM structured-output routing. **🐛 Known bug:** `routing.py route_after_parse` returns `"request_panel_availability"` but `graph.py` conditional-map me woh route missing → `all_rejected` case crash karega (mentor ka "will fix bugs" commit isi liye). |
| S10 | Aug 9 | Corrective RAG (CRAG) | Day 16 (self-correcting RAG) | `session-10/notes/` — CRAG flow + steps, Self-RAG vs CRAG comparison, agentic-RAG gif. **No code** — notebook (`simple_model_exploration.ipynb`) empty, concept-only session. |
| S11 | Aug 9 | Agentic RAG — full pattern spectrum | Day 15 (Agentic RAG) | `session-11/code/notebook/00_base_rag.ipynb` — baseline: PyPDFLoader→RecursiveCharacterTextSplitter→Chroma→`AgenticRAGState(MessagesState)`→LangGraph `retrieve`→`generate` nodes (2-node graph, no conditional routing yet). `session-11/notes/` — 7 diagrams mapping the spectrum: naive → conditional → tool-based → prevent(-hallucination) → evaluate → decompose(-query) → agentic RAG. This is the fullest picture yet of what Day 15–16 should cover. |
| S12 | _TBD_ | _(agla lecture)_ | _(insert)_ | |
