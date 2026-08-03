# Day 1 — Exercise 📝

> **Rule:** Khud solve karo. Answers `**Mera jawab:**` ke aage likho. Notes dekhna allowed.
> Next session se pehle submit karna (agle din ka pehla kaam = ye check hoga).

---

## 🧮 A. Calculation / Reasoning

**A1.** VJ-100 wali query mein loop 3 step chala. Har step mein 1 LLM API call hoti hai.
Poore run mein **kitni LLM API calls** hui? Aur `TOOLS[name](arg)` (tool ka chalna) —
usme LLM call hoti hai kya? (Sochna: tool = plain Python.)
**Mera jawab:**
--- Total = 3 LLM API calls (har step = 1 LLM call, aur 3 step chale).
    Step 1 -> LLM sochta -> check_credentials chuna   (call #1)
    Step 2 -> LLM result dekhta -> fetch_balance chuna (call #2)
    Step 3 -> LLM dono result se -> ANSWER             (call #3)
--- LLM call = har baar jab client.messages.create() chalta hai (loop ke har step me 1).
--- TOOLS[name](arg) = tool ka chalna = hamara khud ka Python function -> usme LLM call
    NAHI hoti. Tool 2 baar chala (creds + balance) = 0 LLM calls.
    (Notation: TOOLS[name] = dict se function nikaalo [square], phir (arg) = usse chalao [round].)
**A2.** `max_steps=5` tha par sirf 3 step chale. Agar hum aisa system prompt de dete
jismein Claude **kabhi `ANSWER:` na likhe** (hamesha `TOOL:`), toh loop kitni baar
chalta aur aakhir mein kya print hota?
**Mera jawab:**
--- Loop poore 5 baar (max_steps) chalega — ANSWER: kabhi nahi aata to `return`
    kabhi trigger nahi hota, isliye range(5) poora ghoomta hai (har baar TOOL: parse
    karke tool chalata rahega).
--- 5 step ke BAAD: control loop se bahar → aakhri line chalti hai:
        print("⚠️ max_steps khatam — jawab nahi mila")
    aur run_agent None return karta hai (koi return nahi hua).
--- Yahi max_steps ka asli kaam = SAFETY NET: agent kabhi "done" na ho to loop
    hamesha ke liye nahi chalta — 5 pe ruk ke gracefully ruk jaata (infinite loop +
    infinite API bill se bachaav).

## 💻 B. Coding

**B1.** Abhi `fetch_balance` sirf prompt ke bharose verify karta hai (soft). Isko
**hard enforce** karo — `fetch_balance(user_id)` ko aisa banao ki agar user verified
nahi hai to balance ki jagah `"ACCESS DENIED — not verified"` laut'aye (function ke
andar hi `CREDENTIALS` check karke). (Notes section 6 wala sabak.)
**Mera jawab (code):**
--- def fetch_balance(user_id):
    # 🔒 HARD GATE — verified na ho to yahi ruk jao (LLM ke bharose nahi)
    if not CREDENTIALS.get(user_id, False):
        return "ACCESS DENIED — not verified"
    # yahan tabhi pahunchega jab user PAKKA verified hai
    return BALANCES.get(user_id, "user not found")
**B2.** Parsing abhi `split("|")` pe tiki hai. Agar Claude galti se likhe
`TOOL: fetch_balance INPUT: VJ-100` (`|` gayab), to `reply.split("|", 1)` ka kya
hoga aur code kis line pe / kaise fail karega? (Sirf bataao kya hoga — fix optional.)
**Mera jawab:**
--- `|` gayab hai to split ko separator milta hi nahi -> poori string EK hi tukda ->
    reply.split("|", 1) = ["TOOL: fetch_balance INPUT: VJ-100"]  (list me sirf 1 element).
--- Fail line: `tool_part, input_part = reply.split("|", 1)`  (parse ki pehli line).
    2 variables chahiye the par list me sirf 1 value -> unpacking fail.
--- Error: ValueError: not enough values to unpack (expected 2, got 1).
    name/arg wali lines tak code pahunchta hi nahi — yahin crash.
--- (JS lenient hota: const [a,b]=["ek"] -> b=undefined, koi error nahi. Python STRICT
    -> turant ValueError. Fix optional: parse se pehle `if "|" not in reply:` guard =
    defensive parsing, kyunki LLM output kabhi 100% bharosemand nahi.)

---

## ✍️ C. Short answer

**C1.** Apne shabdon mein: **RAG** aur **Agent** mein sabse bada farq ek line mein.
**Mera jawab:**
--- RAG = one-shot / seedhi rassi: query -> retrieve -> answer, hamesha same fixed raasta.
--- Agent = LOOP jo khud DECIDE karta hai kaunsa TOOL chalao + kab, step-by-step
    action perform karta, jab tak kaam na ho tab tak (phir ANSWER).
**C2.** "Input KHUD nikaala" ka matlab kya hai? VJ-100 example se samjhao — Claude ne
kahan se `VJ-100` uthaya jabki user ne tool ka naam ya arg nahi bataya tha?
**Mera jawab:**
--- "Input khud nikaala" = LLM ne value CHOOSE ki. User ne bas bola "mera user id VJ-100
    hai" — usne "argument VJ-100 do" ya tool ka naam nahi bataya. Claude ne natural
    language padhke KHUD samjha ki fetch_balance ka input VJ-100 hona chahiye, aur string
    banayi: TOOL: fetch_balance | INPUT: VJ-100.
--- 2 alag kaam (mix mat karo):
    (1) VJ-100 ko INPUT chunna  = LLM ki soch = "input khud nikaala"  <-- ye sawaal
    (2) us string se VJ-100 uthana (split/parse) = HUM karte = mechanical, alag kaam.
    Yaani kaunsi value input banegi = LLM; us value ko code me laana = parse (hum).
--- Analogy: LLM = smart form-filler (messy sentence padhke user_id field me khud VJ-100
    bhara); hum sirf wo bhara-hua form padhte hain.

## ✅ D. True / False (+ kyun)

**D1.** "Agent ne VJ-200 ko balance nahi diya, iska matlab hamara code **secure** hai."
— True ya False? Kyun?
**Mera jawab:**
--- FALSE. Refuse LLM ne apni marzi se kiya (soft) — code ne enforce nahi kiya tha.
    Us waqt fetch_balance kisi ko bhi balance de deta; agar LLM galti/prompt-injection
    se seedha fetch_balance(VJ-200) chala deta to ₹800 LEAK ho jaata. Secure tab jab
    CODE khud gate lagaye (hard enforce, B1 wala) — LLM ke "acche behaviour" pe nahi.

**D2.** "`resp.content[0]` hamesha text block hota hai." — True ya False? Kyun?
**Mera jawab:**
--- FALSE. resp.content = list of blocks, alag-alag type (ThinkingBlock, TextBlock,
    tool_use, ...). content[0] ThinkingBlock bhi ho sakta hai (aaj Step 2 pe wahi crash
    aaya). Isliye index guess mat karo — text block DHOONDHO (get_text: block.type=="text").
