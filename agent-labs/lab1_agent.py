"""LAB 1: the agent loop. Check with:  python check.py 1"""
import json

def run_agent(llm, tools, schemas, task, max_steps=8):
    """Run until the model answers without tool calls.

    llm(messages, schemas) -> {"content": str|None, "tool_calls": [...]}
    Each tool call: {"id": ..., "function": {"name": ..., "arguments": "<json string>"}}
    Return {"answer": str|None, "stop": "done"|"max_steps", "messages": list}
    """
    messages = [{"role": "user", "content": task}]
    # TODO: loop at most max_steps; call llm; append its message; run each tool call; append a "tool" message with tool_call_id
    raise NotImplementedError('TODO')
