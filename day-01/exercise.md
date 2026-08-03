# Day 1 — Exercise 📝

> **Rule:** Khud solve karo. Answers `**Mera jawab:**` ke aage likho. Notes dekhna allowed.
> Next session se pehle submit karna (agle din ka pehla kaam = ye check hoga).

---

## 🧮 A. Calculation / Reasoning

**A1.** VJ-100 wali query mein loop 3 step chala. Har step mein 1 LLM API call hoti hai.
Poore run mein **kitni LLM API calls** hui? Aur `TOOLS[name](arg)` (tool ka chalna) —
usme LLM call hoti hai kya? (Sochna: tool = plain Python.)
**Mera jawab:**

**A2.** `max_steps=5` tha par sirf 3 step chale. Agar hum aisa system prompt de dete
jismein Claude **kabhi `ANSWER:` na likhe** (hamesha `TOOL:`), toh loop kitni baar
chalta aur aakhir mein kya print hota?
**Mera jawab:**

---

## 💻 B. Coding

**B1.** Abhi `fetch_balance` sirf prompt ke bharose verify karta hai (soft). Isko
**hard enforce** karo — `fetch_balance(user_id)` ko aisa banao ki agar user verified
nahi hai to balance ki jagah `"ACCESS DENIED — not verified"` laut'aye (function ke
andar hi `CREDENTIALS` check karke). (Notes section 6 wala sabak.)
**Mera jawab (code):**

**B2.** Parsing abhi `split("|")` pe tiki hai. Agar Claude galti se likhe
`TOOL: fetch_balance INPUT: VJ-100` (`|` gayab), to `reply.split("|", 1)` ka kya
hoga aur code kis line pe / kaise fail karega? (Sirf bataao kya hoga — fix optional.)
**Mera jawab:**

---

## ✍️ C. Short answer

**C1.** Apne shabdon mein: **RAG** aur **Agent** mein sabse bada farq ek line mein.
**Mera jawab:**

**C2.** "Input KHUD nikaala" ka matlab kya hai? VJ-100 example se samjhao — Claude ne
kahan se `VJ-100` uthaya jabki user ne tool ka naam ya arg nahi bataya tha?
**Mera jawab:**

---

## ✅ D. True / False (+ kyun)

**D1.** "Agent ne VJ-200 ko balance nahi diya, iska matlab hamara code **secure** hai."
— True ya False? Kyun?
**Mera jawab:**

**D2.** "`resp.content[0]` hamesha text block hota hai." — True ya False? Kyun?
**Mera jawab:**
