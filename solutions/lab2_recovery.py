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
    # >>> SOLUTION: handle the four cases in the docstring
    if name not in tools:
        return {"ok": False, "error": f"Unknown tool {name!r}. Available: {', '.join(sorted(tools))}"}
    try:
        args = json.loads(arguments_json)
        assert isinstance(args, dict)
    except (ValueError, AssertionError):
        return {"ok": False, "error": "Arguments must be a JSON object."}
    for attempt in range(retries):
        try:
            return {"ok": True, "result": tools[name](**args)}
        except TransientError as e:
            if attempt == retries - 1:
                return {"ok": False, "error": f"Still failing after {retries} attempts: {e}"}
            sleep(2 ** attempt)
        except Exception as e:
            return {"ok": False, "error": str(e)}
    # <<< SOLUTION

def is_stuck(history, limit=3):
    """history is a list of (tool_name, arguments_json). True when the last
    `limit` calls are identical (compare parsed JSON, not raw text)."""
    # >>> SOLUTION: compare the last `limit` entries
    if len(history) < limit:
        return False
    keys = {(n, json.dumps(json.loads(a), sort_keys=True)) for n, a in history[-limit:]}
    return len(keys) == 1
    # <<< SOLUTION

def once(fn, store):
    """Idempotency: wrap fn(key) so a repeated key returns the stored result
    instead of repeating the side effect (for example a double refund)."""
    # >>> SOLUTION: return a wrapper that consults `store`
    def wrapper(key):
        if key not in store:
            store[key] = fn(key)
        return store[key]
    return wrapper
    # <<< SOLUTION
