"""LAB 9: guardrails. Check with:  python check.py 9      (uses your lab 8 HookRunner)"""
import re, time

def needs_confirmation(name, args, destructive, amount_limit):
    """True when the tool is in `destructive`, or args["amount"] (default 0) is
    strictly greater than amount_limit."""
    # >>> SOLUTION: one expression
    return name in destructive or args.get("amount", 0) > amount_limit
    # <<< SOLUTION

class RateLimiter:
    """At most max_calls in any window of `window` seconds. clock is injectable for tests."""
    def __init__(self, max_calls, window, clock=time.monotonic):
        self.max_calls, self.window, self.clock, self.calls = max_calls, window, clock, []

    def allow(self):
        """Record and return True if allowed; return False (record nothing) if not.
        A call made exactly `window` seconds ago no longer counts."""
        # >>> SOLUTION: sliding window over self.calls
        now = self.clock()
        self.calls = [t for t in self.calls if now - t < self.window]
        if len(self.calls) >= self.max_calls:
            return False
        self.calls.append(now)
        return True
        # <<< SOLUTION

class Budget:
    """A token (or money) budget for one run."""
    def __init__(self, max_tokens):
        self.max, self.used = max_tokens, 0

    @property
    def remaining(self):
        return self.max - self.used

    def spend(self, n):
        """Return True and record n if it fits. If it would exceed the budget return
        False and record nothing."""
        # >>> SOLUTION: check before recording
        if self.used + n > self.max:
            return False
        self.used += n
        return True
        # <<< SOLUTION

PATTERNS = {"email": r"[\w.+-]+@[\w-]+\.[\w.]+", "api_key": r"sk-[A-Za-z0-9]{8,}"}

def scan_output(text):
    """Sorted list of the PATTERNS names found in text."""
    # >>> SOLUTION: regex search for each pattern
    return sorted(k for k, pat in PATTERNS.items() if re.search(pat, text))
    # <<< SOLUTION

def redact_output(text):
    """Replace every match of every pattern with '[redacted]'."""
    # >>> SOLUTION: re.sub each pattern
    for pat in PATTERNS.values():
        text = re.sub(pat, "[redacted]", text)
    return text
    # <<< SOLUTION

def guarded_call(runner, tools, name, args, approve):
    """Run one tool call through the hooks. Never raises. Return
    {"ok": True, "result": ...} or {"ok": False, "error": str}.
    - deny              -> error 'Blocked: <reason>', tool NOT run
    - ask               -> call approve(reason); if falsy, error 'Not approved: <reason>', tool NOT run
    - allow / approved  -> run tools[name] with the (possibly modified) args from run_pre
    - unknown tool name -> error mentioning the name
    - tool raises       -> error with its message
    - on success the result goes through runner.run_post"""
    # >>> SOLUTION: pre hooks, approval, run, post hooks
    d = runner.run_pre(name, args)
    if d["decision"] == "deny":
        return {"ok": False, "error": f"Blocked: {d['reason']}"}
    if d["decision"] == "ask" and not approve(d["reason"]):
        return {"ok": False, "error": f"Not approved: {d['reason']}"}
    if name not in tools:
        return {"ok": False, "error": f"Unknown tool {name!r}"}
    try:
        result = tools[name](**d["args"])
    except Exception as e:
        return {"ok": False, "error": str(e)}
    return {"ok": True, "result": runner.run_post(name, d["args"], result)}
    # <<< SOLUTION
