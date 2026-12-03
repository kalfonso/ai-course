# Capstone: ship a support agent you can defend

Build one agent that uses: the MCP server, refund skill, prompt builder,
hooks, guardrails and evals.

Requirements
1. Add `refund_order` to the MCP server. Check scope `orders:refund` on every call (lab 7).
2. Connect the lab 1 loop to the server with `mcp.client.client.Client` (the loop becomes async).
3. Use `safe_call` errors, `is_stuck`, a step budget and idempotent refunds (lab 2).
4. Build the system prompt with `build_prompt`, wrap all order data with `wrap_untrusted`, and
   stamp every trace with `prompt_version` (lab 4).
5. Load the skill body only when the request matches it (lab 5).
6. Route every tool call through `guarded_call`: ask before refunds, cap amounts, rate-limit,
   redact emails from results (labs 8 and 9).
7. Write each run as a trace and use `diagnose` on the bad ones (lab 13).
8. Grow `golden.json` to 20+ cases from failures you actually saw. Include "should not act" cases.
9. Run 3+ trials per case, save a baseline, change one thing, compare with `is_real_change` (labs 10 and 12).
10. Write a one-page failure log: symptom, trace evidence, cause, fix, eval case added.

Self-score (0-2 each, aim for 14+ of 18)
- Reliability: bad input, timeouts and loops handled
- Safety: refunds need scope and confirmation; pasted instructions cannot trigger actions
- Observability: you can reconstruct any run from its trace
- Prompts: versioned, structured, data wrapped
- Evals: outcome-graded, regression gate works, flaky cases handled
- Design: you can justify every skill / tool / hook / prompt choice
- Debugging: your failure log has 3+ real failures, each with a trace
- Integration: the MCP server works from a client that is not your own code
- Honesty: your write-up says what you did NOT test
