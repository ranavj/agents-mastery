# Day 3 — Exercise 📝

> **Rule:** Khud solve karo. Answers `**Mera jawab:**` ke aage likho. Notes dekhna allowed.
> Next session se pehle submit karna (agle din ka pehla kaam = ye check hoga).

---

## 🧮 A. Calculation / Reasoning

**A1.** `registry` dict-comprehension load-time pe chalti hai:
```python
registry = {
    fun.__name__: {"function": fun, "description": fun.__doc__}
    for fun in [get_weather, calculate, search_notes]
}
```
Agar `calculate` function ki koi docstring hi na hoti (bina `"""..."""` ke likha hota), to `registry["calculate"]["description"]` ki value kya hoti? Aur SYSTEM_PROMPT agar isi description se auto-generate ho raha ho, to LLM ke liye iska practical impact kya hoga?
**Mera jawab:**
--- `fun.__doc__` ki value `None` ho jaayegi — Python koi error nahi deta, docstring
    missing ho to `__doc__` chupchaap `None` ban jaata hai. Crash NAHI hota.
    Practical impact: agar SYSTEM_PROMPT isi description se auto-generate ho raha
    ho (jaise `f"- {name}: {description}"`), to us tool ke liye literal
    `"- calculate: None"` jaisi weird/noisy line ban jaayegi.
    Self-explanatory naam (`calculate`) ho to LLM shayad naam se guess kar le,
    par generic/ambiguous naam (`process_request`, `handle_item`) ke liye LLM ko
    pata hi nahi chalega tool **kab** use karna hai aur `tool_arg` mein **kaisa
    format** expect hai. Isse galat tool choose hone, galat format mein arg
    bhejne, ya hallucination/weird output ka risk badh jaata hai.
    **Rule:** har registered tool ki description honi hi chahiye — sirf "nice
    to have" nahi, LLM ke decision-making ka zaroori input hai.


**A2.** `register("get_weather", naya_fn, "kuch naya")` agar us waqt call ho jab `"get_weather"` naam **already** registry mein maujood ho (dict-comprehension se), to kya hoga — crash, silent overwrite, ya kuch aur? Code dekhke socho (`register()` ki body).
**Mera jawab:**
--- Silent overwrite hoga. `registry[name] = {...}` — Python dict assignment
    ka rule hi ye hai: key naya ho ya already exist kare, farak nahi padta,
    bas value replace ho jaati hai. Na crash, na koi warning.
    Ye RISKY hai: agar galti se (typo se ya do jagah same naam use ho jaaye)
    koi tool dobara register ho jaaye, purana tool chupchaap gayab ho jaayega —
    koi error nahi batayega ki kuch overwrite hua. Abhi 2-3 tools ke liye
    invisible hai, par tools badhne par ye ek silent-bug source ban sakta hai
    (seed for future: `register()` mein duplicate-name check add karna chahiye).

---

## 💻 B. Coding / Tracing

**B1.** `dispatch("calculate", None)` call hua (tool_arg `None` hai — jaise agar `parse_react` ko `Action Input:` line na mili ho, Day 2 ke B1 jaisa scenario). `calculate(expression)` ke andar `eval(None, {"__builtins__": {}}, {})` chalega. Ye crash karega ya nahi? Agar karega, to konsa exception?
**Mera jawab:**
--- Crash hoga — `TypeError`. Verified: `eval() arg 1 must be a string, bytes or
    code object`. `eval()` ka pehla argument strictly string/bytes/code-object
    hi expect karta hai — `None` diya to type-check pe hi fail ho jaata hai.
    Note: `dispatch()` ka graceful `"Error: Tool not found"` path yahan kaam
    NAHI karega — wo sirf unknown *tool-name* (registry mein key hi na ho) ke
    liye hai. `tool_arg` galat type/value ho to registered tool ke andar hi
    crash ho sakta hai — dispatch() isse protect nahi karta.


**B2.** `eval(expression, {"__builtins__": {}}, {})` ne `__import__` ko block kar diya. Socho — kya ye SAB kuch block karta hai, ya kuch cheezein abhi bhi possible hain? Specifically: `expression = "[1,2,3][100]"` ya `expression = "(lambda: 1/0)()"` jaise strings `eval` ko doge to kya hoga — ye bhi "safe" hain ya inse bhi problem ho sakti hai (crash na sahi, but kuch aur tarah ki)?
**Mera jawab:**
--- Dono crash karte hain — verified:
      `[1,2,3][100]`     -> IndexError: list index out of range
      `(lambda: 1/0)()`  -> ZeroDivisionError: division by zero
    `__builtins__` hataana sirf built-in FUNCTIONS (`__import__`, `open`, etc.)
    block karta hai. List indexing aur `lambda` Python language syntax hain
    (bytecode operators), builtin function calls nahi — isliye `__builtins__`
    ke bina bhi kaam karte hain, sandbox inhe rok nahi sakta.
    Practical matlab: ye fix sirf ek specific threat (code-injection — OS/file
    access, imports) block karta hai, CRASH-PROOF nahi hai. Koi bhi valid
    Python expression jo runtime error de (÷0, bad index, type mismatch)
    abhi bhi crash karega — aur ye crash dispatch() ke graceful-error path
    (jo sirf unknown tool-name handle karta hai) se BAHAR hai, seedha agent
    loop tak jaayega (seed for future: calculate() ke andar try/except).

---

## ✍️ C. Short answer

**C1.** Notes mein likha tha ki description function ke `__doc__` se aati hai, ab SYSTEM_PROMPT string mein hardcoded nahi. Apne shabdon mein — is se **naya tool add karna** kitna aasan ho gaya (Day 1-2 ke comparison mein)? Concrete example do: naya tool add karne ke liye ab kitni jagah code chhedna padega?
**Mera jawab:**
--- Day 1-2 mein naya tool add karne ke liye 2 jagah touch karni padti thi:
      1. `TOOLS` dict mein entry (`"new_tool": new_tool_fn`)
      2. SYSTEM_PROMPT ke andar hardcoded text description
         (`"- new_tool(arg): ye tool ye karta hai"`)
    (`run_agent` khud chhedna nahi padta tha — `TOOLS[tool_name](tool_arg)`
    already generic lookup tha, ek chhota dispatch jaisa hi.)

    Day 3 mein, agar SYSTEM_PROMPT registry se auto-generate ho raha ho
    (`f"- {name}: {description}"` loop se, jaisa A1 mein discuss kiya), to
    sirf 1 jagah chhedni padti hai: naya function likho (docstring ke saath)
    + `register(name, fn, fn.__doc__)` ek call. Registry entry aur SYSTEM_PROMPT
    ka text — dono automatically ban jaate hain, kyunki description ab function
    ke saath hi baandhi hui hai (single source of truth), do jagah alag se
    maintain nahi karni padti.


**C2.** `dispatch()` galat tool-naam pe crash nahi karta, error **string return** karta hai. Agar ye error string seedha agent loop ko "Observation:" ke roop mein wapas bhej diya jaaye (jaise Day 2 mein real result jaata tha), to LLM iska kya karega — aur ye design (crash na karna) kis lihaaz se agent-loop ke liye zaroori hai (socho agar dispatch crash kar jaata to poore Python process ka kya hota)?
**Mera jawab:**
--- Agar dispatch() crash kar jaata (unhandled exception), to sirf us step ka
    LLM call miss nahi hota — poora Python process hi terminate ho jaata
    (exception dispatch() se upar run_agent tak propagate hoti, script mar
    jaata). Matlab poora agent session khatam — user ko koi response nahi
    milta, ya ugly traceback dikhta hai. Koi recovery ka mauka nahi.

    Iske bajaye agar dispatch() ek readable ERROR STRING return karta hai
    (`"Error: Tool 'xyz' not found..."`), to ye "Observation:" ke roop mein
    LLM ko wapas jaata hai — loop continue rehta hai. LLM agle Thought mein
    ye error PADH sakta hai aur react kar sakta hai: sahi tool-naam try karna,
    kisi aur tool pe switch karna, ya user ko bolna "ye kaam nahi ho paya".

    Yehi is design ka asli fayda hai: graceful error = LLM ko RECOVER karne
    ka mauka milta hai (agent loop jinda rehta hai), crash = wo mauka poora
    khatam ho jaata hai — kuch bhi recover nahi ho sakta.


## ✅ D. True / False (+ kyun)

**D1.** "`eval(expression, {"__builtins__": {}}, {})` ke baad `calculate()` completely safe ho gaya hai, koi bhi expression isme daalo koi risk nahi." — True ya False? Kyun?
**Mera jawab:**
--- False kai type error ka risk abhi bhi hai

**D2.** "Agar humne `register()` function hi na banaya hota aur sirf dict-comprehension use karte, to `dispatch()` phir bhi bilkul waisi hi kaam karta jaisa abhi karta hai." — True ya False? Kyun? (Hint: `dispatch()` registry ke andar se kya padhta hai — `register()` ka istemaal ya sirf `registry` variable?)
**Mera jawab:**
--- True. `dispatch()` ki body mein kahin `register()` ka naam hi nahi aata —
    wo sirf `registry` VARIABLE ko padhta hai (`if tool_name in registry`,
    `registry[tool_name]["function"]`), chahe wo variable dict-comprehension
    se bana ho ya `register()` calls se, `dispatch()` ko koi farak nahi
    padta. Agar `register()` delete kar diya jaaye par `registry` comprehension
    se wahi 3 tools ke saath ban jaaye, `dispatch("calculate", "2+2")` ka
    behavior BILKUL WAISA HI rahega.
    `register()` sirf ek cheez enable karta hai jo comprehension akela nahi
    kar sakta: BAAD MEIN (runtime pe) ek NAYA tool add karna bina comprehension
    ki list ko dubara chhede. dispatch() ke apne kaam se register() ka koi
    lena-dena nahi — dono decoupled hain (registry = shared state, register()
    aur dispatch() dono usi state ko alag-alag tareeke se touch karte hain).