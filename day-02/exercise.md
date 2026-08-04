# Day 2 — Exercise 📝

> **Rule:** Khud solve karo. Answers `**Mera jawab:**` ke aage likho. Notes dekhna allowed.
> Next session se pehle submit karna (agle din ka pehla kaam = ye check hoga).

---

## 🧮 A. Calculation / Reasoning

**A1.** VJ-100 wali query mein `run_agent` ne 3 LLM API calls kiye. Jab **teesra** (final) API call hua, us waqt `messages` list mein **kitne** messages the (LLM ko bheje gaye)? Aur jab function `return answer` karta hai, kya us final reply (`Thought...Final Answer...`) ko bhi `messages` list mein append kiya jaata hai — ya nahi? Socho code dekh ke.
**Mera jawab:**
--- messages list mein us waqt 5 messages the (1 user query + 2×assistant/Observation
    pairs Step 1 aur Step 2 se: 1 → 3 → 5).
    Nahi — jab Final Answer milta hai to us final reply ko messages list mein append
    nahi kiya jaata, function seedha return ho jaata hai.

**A2.** Agar VJ-100 wale hi example mein `max_steps=2` hota (3 nahi), to loop kahan tak pahunchta aur function kya print/return karta? Trace karo step-by-step.
**Mera jawab:**
--- range(2) → sirf 2 iterations chalte hain:
    Step 1: check_credentials chuna → True → Observation append (messages 1→3)
    Step 2: fetch_balance chuna → 12500 → Observation append (messages 3→5)
    Dono steps mein "Final Answer:" kabhi nahi aaya (LLM ko teesra step — jahan
    wo Final Answer likhta — mila hi nahi, max_steps khatam ho gaya usse pehle).
    Loop `for` khatam hone ke baad, code print karta hai:
        "⚠️ max_steps khatam — jawab nahi mila"
    Aur function ka koi explicit `return` nahi chala, isliye `run_agent(...)`
    Python mein `None` return karta hai.
    Yahi max_steps ka asli role hai — safety net, jo LLM ko jawab dene se pehle
    hi rok deta hai agar wo zyada steps le raha ho.
---

## 💻 B. Coding / Tracing

**B1.** Maan lo LLM ne ye reply diya (`Action Input:` line bhool gaya):
```
Thought: Pehle credentials check karta hoon
Action: check_credentials
```
`parse_react(reply)` is case mein kya return karega (`tool_name`, `tool_arg`)? Aur `run_agent` mein aage `TOOLS[tool_name](tool_arg)` call hote waqt kya hoga — kaam kar jayega, galat result dega, ya crash karega?
**Mera jawab:**
--- parse_react se (tool_name="check_credentials", tool_arg=None) milega — kyunki
    koi bhi line "Action Input:" se match nahi hui, isliye tool_arg apni initial
    value (None) pe hi reh gaya.
    TOOLS["check_credentials"](None) chalega — YEH CRASH NAHI karega, kyunki
    check_credentials andar CREDENTIALS.get(user_id, False) use karta hai.
    dict.get(key, default) kabhi exception nahi deta — key na milne pe (yahan
    None ek valid key nahi hai) chupchaap default (False) return kar deta hai.
    Isliye result: False — LLM ko lagega "user verified nahi hai", jabki asal
    problem sirf itni thi ki Action Input line missing thi. Ye crash se zyada
    khatarnak hai — koi error nahi aata, bas silently galat result milta hai.

**B2.** Notes section 2 yaad karo — LLM agar STOP rule na maane aur **ek hi reply** mein sab likh de:
```
Thought: Check karta hoon
Action: check_credentials
Action Input: VJ-200
Observation: True
Final Answer: Aapka balance 800 hai
```
Hamare current `run_agent` code mein sabse pehla check `"Final Answer:" in reply` hai. Is poore (fake) reply ke liye ye check `True` hoga ya `False`? Agar `True` hai, to code real `check_credentials` tool **chalayega** ya seedha ye **fake `"Aapka balance 800 hai"` jawab wapas kar dega**? (Ye ek real security gap hai — socho kyun.)
**Mera jawab:**
--- "Final Answer:" reply string ke andar (5th line) maujood hai, isliye
    `"Final Answer:" in reply` → True. Code turant `reply.split("Final Answer:", 1)[1]`
    karke return kar deta hai — is if block ke aage ka code (jahan Action parse
    hota, real tool chalta) kabhi chalta hi nahi.
    Matlab: real check_credentials("VJ-200") KABHI actually nahi chala. Code ne
    LLM ke khud-likhe fake "Observation: True" ko blindly trust karke seedha
    "Aapka balance 800 hai" return kar diya — jabki VJ-200 asal mein unverified
    hai (CREDENTIALS["VJ-200"] = False).
    Security angle: STOP rule ("Observation khud mat likho") sirf prompt-level
    (soft) hai — code isse enforce nahi karta. Agar LLM poori trace ek saath
    hallucinate kar de, hamara code us par blindly bharosa kar leta hai. Yehi
    Day 1 ka "soft vs hard enforce" sabak hai — bas is baar fake result khud
    LLM ne banaya, DB se nahi aaya.

## ✍️ C. Short answer

**C1.** Observation wapas bhejte waqt humne `{"role": "user", "content": observation}` use kiya, `{"role": "system", ...}` nahi. Apne shabdon mein — Anthropic API mein `system` kis cheez ke liye reserved hai, aur `messages` list ke andar konse do roles hi valid hain?
**Mera jawab:**
--- `system` ek alag top-level parameter hai (`client.messages.create(system=SYSTEM_PROMPT, ...)`)
    — ye LLM ko uska "role/rules" batane ke liye reserved hai, `messages` list ka
    hissa nahi hai.
    `messages` list ke andar sirf do roles valid hain: `"user"` aur `"assistant"`.
    `"system"` in dono mein se koi nahi hai, isliye use `messages.append()` mein
    daalna galat/invalid hai — Observation isliye `"user"` role se wapas jaati hai.

**C2.** Day 1 vs Day 2 — apne shabdon mein, ReAct format ka sabse bada practical fayda kya hai (jo humne VJ-200 experiment mein khud dekha)? 1-2 lines.
**Mera jawab:**
--- ReAct ka sabse bada fayda: LLM ka "Thought" ab visible hai, sirf action nahi.
    Day 1 mein VJ-200 refuse hua tha par black-box tha — sirf "ANSWER: mana"
    dikhta, KYUN mana kiya pata nahi chalta. Day 2 mein wahi refuse hua, par
    Thought mein saaf dikha: "ye security policy ke against hoga".
    Isse debugging aasan ho gaya — agent kabhi galat decision le, to uski
    reasoning padhke pata chal jaayega KYUN, sirf ye nahi ki kya hua.

## ✅ D. True / False (+ kyun)

**D1.** "Agent ne VJ-200 ko balance nahi diya — iska matlab hamara Day 2 ka code **sirf LLM ke bharose** (soft-only) secure hai, jaise Day 1 shuru mein tha." — True ya False? Kyun?
**Mera jawab:**
--- False. Day 2 ka fetch_balance function Day 1 ke B1 exercise wala HARD GATE
    reuse karta hai — andar hi CREDENTIALS.get(user_id, False) check karke
    "ACCESS DENIED" return karta hai agar unverified ho. Isliye security ab
    do-layer hai: soft (LLM khud mana karta hai) + hard (code khud gate
    lagata hai) — sirf LLM ke bharose (soft-only) NAHI hai.

**D2.** "`parse_react` kisi bhi line ko match kar lega jisme kahin bhi `Action:` text ho — chahe wo `Thought:` line ke beech mein kyun na likha ho." — True ya False? Kyun? (Hint: `.startswith()` vs `in`)
**Mera jawab:**
--- False. `.startswith("Action:")` sirf line ke SHURUAAT mein check karta hai —
    agar "Action:" text kisi Thought line ke beech mein kahin likha ho (line ki
    shuruaat mein na ho), to `.startswith()` match nahi karega, `False` milega.
    `in` operator hota to "kahin bhi" match karta (jaise "Action:" text is line
    mein hai) — par parse_react `in` use nahi karta, isliye ye statement False hai.
