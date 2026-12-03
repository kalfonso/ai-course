"""LAB 2: error recovery. Check with:  python check.py 2"""
import json, time

class TransientError(Exception):
    """A timeout or 503: the same call may work if repeated."""

def safe_call(tools, name, arguments_json, retries=3, sleep=time.sleep):
    """Never raise. Return {"ok": True, "result": ...} or {"ok": False, "error": str}.

    - unknown tool: error that lists the available tool names
    - arguments that are not a JSON object: error
    - TransientError: retry with exponential backoff, `retries` attempts in total
    - any other exception: do NOT retry; return its message so the model can fix the call
    """
    # TODO: handle the four cases in the docstring
    raise NotImplementedError('TODO')

def is_stuck(history, limit=3):
    """history is a list of (tool_name, arguments_json). True when the last
    `limit` calls are identical (compare parsed JSON, not raw text)."""
    # TODO: compare the last `limit` entries
    raise NotImplementedError('TODO')

def once(fn, store):
    """Idempotency: wrap fn(key) so a repeated key returns the stored result
    instead of repeating the side effect (for example a double refund)."""
    # TODO: return a wrapper that consults `store`
    raise NotImplementedError('TODO')
