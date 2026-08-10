import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()   # ANTHROPIC_API_KEY .env se khud padh lega


def get_text(resp):
    """Day 1 se reused — text block dhoondo, index guess mat karo."""
    for block in resp.content:
        if block.type == "text":
            return block.text
    return ""


# ============================================================
# PART B — 2-3 REAL tools (banking ke alawa — naya domain)
# ============================================================

# TODO (tum likhoge): 2-3 nayi tool functions.
# Suggestion (koi bhi pick karo ya apna socho):
#   - get_weather(city)
#   - calculate(expression)
#   - search_notes(keyword)

def get_weather(city):
    """Get the current weather for a given city."""
    # Placeholder implementation (replace with actual API call)
    return f"The current weather in {city} is sunny with a temperature of 25°C."

def calculate(expression):
    """Evaluate a mathematical expression and return the result."""
    # __builtins__ hata diya — LLM-controlled string ko sirf arithmetic tak
    # limit karta hai, __import__/open jaise dangerous calls block ho jaate hain.
    return eval(expression, {"__builtins__": {}}, {})

def search_notes(keyword):
    """Search through notes for a given keyword and return matching entries."""
    # Placeholder implementation (replace with actual search logic)
    return f"Notes containing '{keyword}': [Note 1, Note 2]"

# ============================================================
# PART A — Tool registry (naya concept — abhi discuss karenge)
# ============================================================

# TODO (tum likhoge): registry banao jisme sirf function nahi,
# balki har tool ka "description" bhi ho (LLM ko batana hai
# tool kya karta hai, kab use karna hai — sirf naam se nahi chalega).
registry = {
    fun.__name__: {
        "function": fun,
        "description": fun.__doc__
    }
    for fun in [get_weather, calculate, search_notes]
}

# ============================================================
# PART C — register() — DEFINE se REGISTRY ko alag karo
# ============================================================

# TODO (tum likhoge): register(name, fn, description) function
# jo TOOLS registry mein add kare — taaki naya tool add karne ke
# liye kahin aur code chhedna na pade (sirf ek register() call).
def register(name, fn, description):
    """Register a new tool in the registry."""
    registry[name] = {
        "function": fn,
        "description": description
    }   


# ============================================================
# PART D — dispatch() — REGISTER se CALL karne ko alag karo
# ============================================================

# TODO (tum likhoge): dispatch(tool_name, tool_arg) function jo:
#   - registry mein tool_name dhoondhe
#   - mile to call kare aur result de
#   - na mile to crash NA ho — graceful error string de
def dispatch(tool_name, tool_arg):
    """Dispatch a tool call based on the registry."""
    if tool_name in registry:
        tool = registry[tool_name]
        fn = tool["function"]
        if fn is not None:
            return fn(tool_arg)
        else:
            return f"Error: Function for '{tool_name}' is not implemented."
    else:
        return f"Error: Tool '{tool_name}' not found in the registry."


if __name__ == "__main__":
    # register() yahan nahi chahiye — registry PART A ke dict-comprehension
    # se load-time pe hi ban chuki hai. register() sirf TAB use hoga jab
    # koi NAYA tool baad mein add karna ho (registry ko dubara chhede bina).

    # Test dispatching tools
    print(dispatch("get_weather", "New York"))
    print(dispatch("calculate", "2 + 2 * 2"))
    print(dispatch("search_notes", "meeting"))
    print(dispatch("non_existent_tool", "test"))  # Should handle gracefully

