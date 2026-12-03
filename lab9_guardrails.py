"""LAB 9: guardrails. Check with:  python check.py 9      (uses your lab 8 HookRunner)"""
import re, time

def needs_confirmation(name, args, destructive, amount_limit):
    """True when the tool is in `destructive`, or args["amount"] (default 0) is
    strictly greater than amount_limit."""
    # TODO: one expression
    raise NotImplementedError('TODO')

class RateLimiter:
    """At most max_calls in any window of `window` seconds. clock is injectable for tests."""
    def __init__(self, max_calls, window, clock=time.monotonic):
        self.max_calls, self.window, self.clock, self.calls = max_calls, window, clock, []

    def allow(self):
        """Record and return True if allowed; return False (record nothing) if not.
        A call made exactly `window` seconds ago no longer counts."""
        # TODO: sliding window over self.calls
        raise NotImplementedError('TODO')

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
        # TODO: check before recording
        raise NotImplementedError('TODO')

PATTERNS = {"email": r"[\w.+-]+@[\w-]+\.[\w.]+", "api_key": r"sk-[A-Za-z0-9]{8,}"}

def scan_output(text):
    """Sorted list of the PATTERNS names found in text."""
    # TODO: regex search for each pattern
    raise NotImplementedError('TODO')

def redact_output(text):
    """Replace every match of every pattern with '[redacted]'."""
    # TODO: re.sub each pattern
    raise NotImplementedError('TODO')

def guarded_call(runner, tools, name, args, approve):
    """Run one tool call through the hooks. Never raises. Return
    {"ok": True, "result": ...} or {"ok": False, "error": str}.
    - deny              -> error 'Blocked: <reason>', tool NOT run
    - ask               -> call approve(reason); if falsy, error 'Not approved: <reason>', tool NOT run
    - allow / approved  -> run tools[name] with the (possibly modified) args from run_pre
    - unknown tool name -> error mentioning the name
    - tool raises       -> error with its message
    - on success the result goes through runner.run_post"""
    # TODO: pre hooks, approval, run, post hooks
    raise NotImplementedError('TODO')
