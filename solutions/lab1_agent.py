"""LAB 1: the agent loop. Check with:  python check.py 1"""
import json

def run_agent(llm, tools, schemas, task, max_steps=8):
    """Run until the model answers without tool calls.

    llm(messages, schemas) -> {"content": str|None, "tool_calls": [...]}
    Each tool call: {"id": ..., "function": {"name": ..., "arguments": "<json string>"}}
    Return {"answer": str|None, "stop": "done"|"max_steps", "messages": list}
    """
    messages = [{"role": "user", "content": task}]
    # >>> SOLUTION: loop at most max_steps; call llm; append its message; run each tool call; append a "tool" message with tool_call_id
    for _ in range(max_steps):
        reply = llm(messages, schemas)
        messages.append({"role": "assistant", **reply})
        calls = reply.get("tool_calls") or []
        if not calls:
            return {"answer": reply.get("content"), "stop": "done", "messages": messages}
        for call in calls:
            fn = call["function"]
            result = tools[fn["name"]](**json.loads(fn["arguments"]))
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": json.dumps(result)})
    return {"answer": None, "stop": "max_steps", "messages": messages}
    # <<< SOLUTION
