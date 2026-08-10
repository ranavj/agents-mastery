# Day 3 — Tools: define → register → dispatch 🟢

> Day 1-2 mein `TOOLS = {"check_credentials": check_credentials, ...}` ek **ad-hoc** registry thi — naam→function, bas. Day 3 mein usko formalize kiya: teen alag concerns mein tod diya, aur registry mein function ke saath **description** bhi attach ki.

---

## 1. Teen concerns, teen jagah

| Concern | Kaam | Frontend analogy |
|---|---|---|
| **Define** | Tool function likhna | Ek service function |
| **Register** | Naam + fn + description ko central jagah "announce" karna | `app.get(path, handler)` (Express) / Angular `providers` array mein add karna |
| **Dispatch** | Runtime pe naam se sahi fn dhoondke safely call karna | Router ka request→handler resolve, bina if/elif chain ke |

**Kyun alag karna zaroori tha:** Day 1-2 mein tool ka **description** SYSTEM_PROMPT string ke andar hardcoded thi, aur function alag TOOLS dict mein — do jagah maintain karna padta (DRY violation). Naya tool add karo to dono jagah yaad rakhke update karna padta. Ab description function ke `__doc__` (docstring) se hi aati hai — **single source of truth**.

## 2. Registry ka shape — dict of dicts

```python
registry = {
    fun.__name__: {"function": fun, "description": fun.__doc__}
    for fun in [get_weather, calculate, search_notes]
}
```

JS analogy: Express route registry jaisa —
```js
const routes = {
  '/login': { handler: loginHandler, description: '...' },
}
```
Outer key = naam (O(1) lookup, jaisa Day 1-2 ka `TOOLS[tool_name]`), inner object = `{function, description}`.

## 3. `register()` ka asli purpose

```python
def register(name, fn, description):
    registry[name] = {"function": fn, "description": description}
```

Registry already load-time pe dict-comprehension se ban jaati hai (saare starting tools ke liye). `register()` ka use tab hota hai jab **baad mein** ek naya tool add karna ho — us waqt dict-comprehension wapas nahi chhedni padti, sirf ek `register(...)` call.

**Bug jo khud pakda:** pehle `__main__` mein teeno starting tools ke liye `register()` **dubara** call ho raha tha — jo dict-comprehension mein already register ho chuke the. Do source-of-truth same registry ke liye — redundant. Fix: `__main__` se wo calls hataye, `register()` sirf **naye** (4th+) tool ke liye reserved rakha.

## 4. `dispatch()` — graceful failure

```python
def dispatch(tool_name, tool_arg):
    if tool_name in registry:
        return registry[tool_name]["function"](tool_arg)
    return f"Error: Tool '{tool_name}' not found in the registry."
```
Unknown tool naam pe **crash nahi**, error string return — agent loop isse handle kar sakta hai (jaise Day 2 mein `"⚠️ Unknown tool"` case tha, bas ab ek dedicated function ke andar).

## 🐛 Bug — `eval()` ek code-injection hole tha

`calculate(expression)` shuru mein plain `eval(expression)` tha. Day 1-2 ka security sabak yahan bhi apply hota hai: `expression` LLM-generated string hai (agent loop mein `Action Input:` se aata hai) — attacker/prompt-injection isme `__import__('os').system(...)` jaisa kuch bhej sakta tha, aur `eval()` use **chala** deta.

**Fix — eval ko sandbox karo:**
```python
return eval(expression, {"__builtins__": {}}, {})
```
`{"__builtins__": {}}` Python ke saare built-ins (`__import__`, `open`, etc.) eval ke andar se hata deta hai. Normal arithmetic (`+ - * /`) builtins maangta hi nahi (bytecode operators hain, function calls nahi) — isliye `"2 + 2 * 2"` chalta rehta hai, par `"__import__('os').system(...)"` ab `NameError` deta hai — **safe crash**, code-execution nahi.

Verified: `calculate("__import__('os').system('echo PWNED')")` → `NameError: name '__import__' is not defined`.

**Pattern-match Day 1-2 se:** wahan "LLM khud bata deta hai, code blindly trust karta hai" — yahan bhi wahi shape, bas jagah alag (ReAct parsing → tool ka andar). Jahan bhi LLM-generated string **code/query ban rahi ho** (eval, SQL, shell), wahan hard-sandbox zaroori hai — sirf prompt-level trust kaafi nahi.

## 🎨 Frontend bridge
- Registry (`name → {fn, description}`) ≈ route table / DI container — naya "endpoint" add karna ho to kahin if/else nahi chhedte, ek entry add karte ho.
- `register()` ≈ `app.get(path, handler)` — declarative, imperative if/elif ki jagah.
- `dispatch()` ≈ router ka request-resolve step — naam se handler dhoondo, na mile to 404 (crash nahi).
- `eval()` sandboxing ≈ user input ko `dangerouslySetInnerHTML` mein daalne se pehle sanitize karna — LLM/user-controlled string ko trust mat karo, jahan bhi wo "execute" hone wali jagah pahunche.
