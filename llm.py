"""One tiny client for free models. Standard library only.

    LLM_PROVIDER=ollama  (default, local, free, no key)
    LLM_PROVIDER=gemini  + GEMINI_API_KEY
    LLM_PROVIDER=groq    + GROQ_API_KEY
    LLM_PROVIDER=openrouter + OPENROUTER_API_KEY + LLM_MODEL=<a ':free' model>

LLM_MODEL overrides the default model. Model names change often.
The lab checks (check.py) do NOT call any model.
"""
import json, os, time, urllib.error, urllib.request

PROVIDERS = {
    "ollama": ("http://localhost:11434/v1", None, "qwen3.5:4b"),
    "gemini": ("https://generativelanguage.googleapis.com/v1beta/openai", "GEMINI_API_KEY", "gemini-3.8-flash"),
    "groq": ("https://api.groq.com/openai/v1", "GROQ_API_KEY", "openai/gpt-oss-20b"),
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY", None),
}

def chat(messages, tools=None, retries=4):
    """Return the assistant message dict in OpenAI chat format."""
    name = os.getenv("LLM_PROVIDER", "ollama")
    base, key_var, default = PROVIDERS[name]
    model = os.getenv("LLM_MODEL", default)
    if not model:
        raise SystemExit("Set LLM_MODEL for this provider.")
    body = {"model": model, "messages": messages}
    if tools:
        body["tools"] = tools
    headers = {"Content-Type": "application/json", "User-Agent": "agent-course/1.0"}
    if key_var:
        if not os.getenv(key_var):
            raise SystemExit(f"Set {key_var} first.")
        headers["Authorization"] = f"Bearer {os.environ[key_var]}"
    for attempt in range(retries):
        req = urllib.request.Request(base + "/chat/completions", json.dumps(body).encode(), headers)
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.load(r)["choices"][0]["message"]
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and attempt < retries - 1:
                time.sleep(2 ** attempt * 3)   # free tiers rate-limit; back off
                continue
            raise SystemExit(f"{name} returned {e.code}: {e.read().decode()[:300]}")
        except urllib.error.URLError as e:
            raise SystemExit(f"Cannot reach {name}: {e.reason}. Is it running / are you online?")
