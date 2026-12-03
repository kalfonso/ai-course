"""LAB 13: trace debugging. Check with:  python check.py 13
A trace is a list of spans: {"i","kind": "model"|"tool","name","args","outcome": "ok"|"error",
"error": str|None,"ms","tokens"}. Sample traces are in traces/."""
import json

def load_trace(path):
    """Return the list of spans from a JSON file."""
    # TODO: json.load
    raise NotImplementedError('TODO')

def first_error(spans):
    """The first span whose outcome is 'error', or None. Start debugging here, not at the end."""
    # TODO: scan in order
    raise NotImplementedError('TODO')

def summarize(spans):
    """{"steps": all spans, "tool_calls": tool spans, "errors": spans with outcome error,
    "ms": total ms, "tokens": total tokens, "slowest": name of the span with the largest ms
    (first one wins a tie)}"""
    # TODO: count and sum
    raise NotImplementedError('TODO')

def cost_by_tool(spans):
    """{tool_name: total ms} over tool spans only."""
    # TODO: accumulate
    raise NotImplementedError('TODO')

def diagnose(spans):
    """Name the failure mode. Check in this order and return the first that fits:
      'loop'           the last 3 tool spans have the same name and the same args
                       (compare parsed JSON, so key order does not matter)
      'unknown_tool'   any error text contains 'Unknown tool'
      'tool_outage'    2 or more errors containing '503' or 'timeout' (any case)
      'bad_arguments'  any error text contains 'No order' or 'must be'
      'ok'             no errors at all
      'unknown'        anything else"""
    # TODO: rules in the order above
    raise NotImplementedError('TODO')
