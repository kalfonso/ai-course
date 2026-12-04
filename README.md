# AI Course

This is an AI course for myself to understand basic agentic AI programming concepts.

# Setup: Zero-cost AI agent engineering labs

Open course.html in a browser for the lessons: 13 labs and one grading excercise at the end.

## Setup (Python 3.10+)
    python -m venv .venv
    source .venv/bin/activate          # Windows: .venv\Scripts\activate
    pip install "mcp>=2,<3"            # only lab 6 and the capstone need this

## Practise
Edit a lab*.py file, then:  python check.py 4
Reference answers are in solutions/ (try first!).  python check.py all --solutions
Lab 9 uses your lab 8. Lab 13 reads the sample runs in traces/.

## Use a real free model (optional)
Local:  install Ollama, then  ollama pull qwen3.5:4b  and  python run_live.py
Hosted: export LLM_PROVIDER=gemini GEMINI_API_KEY=...   (or groq / openrouter)
Windows PowerShell:  $env:LLM_PROVIDER="gemini"
Do not send private data to free tiers; read each provider's data terms.
