# Day 1 — Agent ka mental model + scratch tool-loop 🔵

> Phase 1 shuru. RAG (rag-mastery) khatam — ab RAG ko *decide-karna* sikhaayenge.
> **RAG = seedhi rassi (one-shot). Agent = LOOP.**
> ✅ Pehla agent bana liya — bina framework, pure Python `while`/`for` loop se.

![agent loop](diagrams/agent-loop.svg)

---

## 1. RAG vs Agent — dil ka farq

**RAG (rag-mastery Day 8):**
```
query → retrieve → LLM → answer      (hamesha same steps, same order)
```
LLM ne sirf jawab likha — kabhi *decide* nahi kiya kya karna hai.

**Agent:** LLM ko **tools** do, wo khud **soch-soch ke decide** kare — ek LOOP mein:
```
soch → tool chalao → result dekho → phir socho → ... → kaam ho gaya? → ANSWER
```

> **Formula: Agent = LLM + Tools + Loop.**
> RAG = one-shot. Agent = loop (jab tak kaam na ho).

## 2. EK agent = ek dimaag + kai haath (Day 1 ka key)

Example: *"Mera balance kitna hai?"* — RAG se nahi hoga:
- balance = **live data** → static document me nahi → **tool** (DB/API) chahiye
- pehle **auth** bhi → doosra tool (`check_credentials`)

⚠️ **Trap:** "ek agent creds check kare, doosra DB se laaye" — ye **do agent** nahi.
Abhi **EK LLM** hai jiske paas **do tools** hain, loop me baari-baari use karta hai.
"Kai dimaag" (multi-agent) = Phase 4, baad me.

## 3. PEAS — agent design card
| P — Performance | success kaise naapein | sahi balance, sirf verified ko |
| E — Environment | kis duniya me | bank DB, user session |
| A — Actuators | kya KAR sake (tools) | check_credentials, fetch_balance |
| S — Sensors | kya DEKH sake (inputs) | user query, tool results |

🛑 **"Do you really need an agent?"** — agent = loop = slow+mehnga. Fixed steps → seedha function/RAG. Agent tab jab **raasta pehle se pata na ho**.

## 4. Scratch agent ka blueprint (3 part)
- **PART A — Tools** + `TOOLS = {name: function}` registry ("haath")
- **PART B — System prompt** — LLM ko protocol batao: `TOOL: <name> | INPUT: <arg>` / `ANSWER: <text>`
- **PART C — `for` loop** (max_steps): history bhejo → reply parse → `TOOLS[name](arg)` → result wapas → repeat; `ANSWER:` pe break

### 🎯 Asli jaadu = PARSING (Day 17-18 wala insight)
LLM sirf **raw string** deta (`TOOL: fetch_balance | INPUT: VJ-100`). Wo khud function nahi chalata.
**HUM** string ko `split` karke 2 cheez nikaalte:
1. **name** → `TOOLS[name]` = function
2. **arg** → LLM ne **KHUD banaya** (query me "VJ-100" tha → tool ka input bana diya)
→ `result = TOOLS[name](arg)`. Bas yahi agent loop.

## 5. Live results ✅
Query: *"Mera balance? user id VJ-100"* → **3 steps**:
| Step | Claude ne | Tool → result |
|------|-----------|---------------|
| 1 | `check_credentials` chuna | VJ-100 → True |
| 2 | `fetch_balance` chuna | VJ-100 → 12500 |
| 3 | `ANSWER: ₹12,500` | — (loop end) |
`max_steps=5` tha, sirf 3 use hue (= MAX cap, fixed nahi).

### 🧪 Experiment — VJ-200 (unverified)
Prediction thi "balance de dega" — **galat**. Reality: Step1 creds→**False** wapas gaya → Claude ne balance dene se **MANA** kiya, `fetch_balance` chalaya hi nahi. = PEAS "Performance" live.

## 6. ⚠️ SABSE ZAROORI sabak — soft vs hard enforce
Agent ne VJ-200 ko sahi mana kiya — **par ye pakka nahi tha.** Wo sirf **prompt pe bharosa** (soft rule). Alag phrasing/kamzor model → balance **leak** ho sakta tha.
> **Security kabhi LLM ke bharose mat chhodo.** Verify check **code/tool ke andar** ho (hard), sirf prompt me nahi. → seed for **HITL + guardrails** (Day 14).

## 🐛 Gotcha — `resp.content[0].text` crash
`AttributeError: 'ThinkingBlock' object has no attribute 'text'`.
Claude ka `resp.content` = **list of blocks**, kai type (ThinkingBlock, TextBlock…). `content[0]` hamesha text **nahi** hota.
**Fix:** text block **dhoondho**, index guess mat karo —
```python
def get_text(resp):
    for block in resp.content:
        if block.type == "text":
            return block.text
    return ""
```
(Mentor session-09 ka same sabak: "different responses = different shapes — dhoondho, guess mat karo.")

## 🎨 Frontend bridge
- RAG ≈ simple `fetch()` → render (fixed).
- Agent ≈ **event loop / `while` + state machine** — har tick "ab kya karun?", state (`messages`) update, jab tak `done`(ANSWER) na aaye.
- `messages` history ≈ React `useState` (badhta state). Parse→dispatch ≈ reducer (action→state).
