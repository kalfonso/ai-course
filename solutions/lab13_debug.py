"""LAB 13: trace debugging. Check with:  python check.py 13
A trace is a list of spans: {"i","kind": "model"|"tool","name","args","outcome": "ok"|"error",
"error": str|None,"ms","tokens"}. Sample traces are in traces/."""
import json

def load_trace(path):
    """Return the list of spans from a JSON file."""
    # >>> SOLUTION: json.load
    with open(path) as f:
        return json.load(f)
    # <<< SOLUTION

def first_error(spans):
    """The first span whose outcome is 'error', or None. Start debugging here, not at the end."""
    # >>> SOLUTION: scan in order
    return next((s for s in spans if s["outcome"] == "error"), None)
    # <<< SOLUTION

def summarize(spans):
    """{"steps": all spans, "tool_calls": tool spans, "errors": spans with outcome error,
    "ms": total ms, "tokens": total tokens, "slowest": name of the span with the largest ms
    (first one wins a tie)}"""
    # >>> SOLUTION: count and sum
    slow = max(spans, key=lambda s: s["ms"])
    return {"steps": len(spans), "tool_calls": sum(s["kind"] == "tool" for s in spans),
            "errors": sum(s["outcome"] == "error" for s in spans),
            "ms": sum(s["ms"] for s in spans), "tokens": sum(s["tokens"] for s in spans),
            "slowest": slow["name"]}
    # <<< SOLUTION

def cost_by_tool(spans):
    """{tool_name: total ms} over tool spans only."""
    # >>> SOLUTION: accumulate
    out = {}
    for s in spans:
        if s["kind"] == "tool":
            out[s["name"]] = out.get(s["name"], 0) + s["ms"]
    return out
    # <<< SOLUTION

def diagnose(spans):
    """Name the failure mode. Check in this order and return the first that fits:
      'loop'           the last 3 tool spans have the same name and the same args
                       (compare parsed JSON, so key order does not matter)
      'unknown_tool'   any error text contains 'Unknown tool'
      'tool_outage'    2 or more errors containing '503' or 'timeout' (any case)
      'bad_arguments'  any error text contains 'No order' or 'must be'
      'ok'             no errors at all
      'unknown'        anything else"""
    # >>> SOLUTION: rules in the order above
    tools = [s for s in spans if s["kind"] == "tool"]
    if len(tools) >= 3:
        keys = {(s["name"], json.dumps(json.loads(s["args"] or "{}"), sort_keys=True)) for s in tools[-3:]}
        if len(keys) == 1:
            return "loop"
    errs = [s["error"] or "" for s in spans if s["outcome"] == "error"]
    if any("Unknown tool" in e for e in errs):
        return "unknown_tool"
    if sum(("503" in e or "timeout" in e.lower()) for e in errs) >= 2:
        return "tool_outage"
    if any("No order" in e or "must be" in e for e in errs):
        return "bad_arguments"
    return "ok" if not errs else "unknown"
    # <<< SOLUTION
