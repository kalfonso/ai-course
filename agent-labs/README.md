# Zero-cost agent engineering labs

Open course.html in a browser for the lessons.

## Setup (Python 3.10+)
    python -m venv .venv
    source .venv/bin/activate          # Windows: .venv\Scripts\activate
    pip install "mcp>=2,<3"            # only labs 5 and the capstone need this

## Practise
Edit a lab*.py file, then:  python check.py 1
Reference answers are in solutions/ (try first!).  python check.py all --solutions

## Use a real free model (optional)
Local:  install Ollama, then  ollama pull qwen3.5:4b  and  python run_live.py
Hosted: export LLM_PROVIDER=gemini GEMINI_API_KEY=...   (or groq / openrouter)
Windows PowerShell:  $env:LLM_PROVIDER="gemini"
Do not send private data to free tiers; read each provider's data terms.
