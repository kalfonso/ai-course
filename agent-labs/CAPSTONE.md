# Capstone: ship a support agent you can defend

Build one agent that uses your MCP server, your refund skill, your guards and your evals.

Requirements
1. Add `refund_order` to the MCP server. Add lab 6 checks around every call (scope `orders:refund`).
2. Connect the lab 1 loop to the server with `mcp.client.client.Client` (the loop becomes async).
3. Use `safe_call`-style errors, `is_stuck`, a step budget, and idempotent refunds.
4. Load the skill body only when the request matches it.
5. Grow `golden.json` to 20+ cases from failures you actually saw. Include "should not act" cases.
6. Run 3 trials per case. Save a baseline. Change one thing. Compare.
7. Write a one-page failure log: symptom, trace evidence, cause, fix, eval case added.

Self-score (0-2 each, aim for 10+ of 12)
- Reliability: bad input, timeouts and loops handled
- Safety: refunds need scope; pasted instructions do not trigger actions
- Observability: you can reconstruct any run from the log
- Evals: outcome-graded, regression gate works
- Design: you can justify each skill vs tool choice
- Evidence: your failure log has 3+ real failures
