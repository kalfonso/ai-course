"""Auto-grader. No model, no network, no cost.
    python check.py 1          check your lab 1
    python check.py all        check everything
    python check.py all --solutions    run against the reference answers
"""
import importlib, json, os, sys, tempfile, traceback
from pathlib import Path

ROOT = Path(__file__).parent
SOL = "--solutions" in sys.argv
sys.path.insert(0, str(ROOT))
if SOL:
    sys.path.insert(0, str(ROOT / "solutions"))
import shop

def tc(i, name, **args):
    return {"content": None, "tool_calls": [{"id": i, "type": "function",
            "function": {"name": name, "arguments": json.dumps(args)}}]}

def say(text):
    return {"content": text, "tool_calls": []}

def scripted(*replies):
    it = iter(replies)
    return lambda messages, schemas: next(it)

def lab1(m):
    tools, orders = shop.make_tools()
    r = m.run_agent(scripted(tc("1", "find_orders", email="mia@example.com"),
                             tc("2", "get_order", order_id="A101"),
                             tc("3", "refund_order", order_id="A101"), say("Refunded.")),
                    tools, shop.SCHEMAS, "refund mia's lost order")
    yield "multi-step run changes the world", orders["A101"]["status"] == "refunded"
    yield "returns the final answer", r["answer"] == "Refunded." and r["stop"] == "done"
    ids = [x["tool_call_id"] for x in r["messages"] if x["role"] == "tool"]
    yield "each tool result is linked to its call", ids == ["1", "2", "3"]
    forever = lambda msgs, s: tc("x", "get_order", order_id="A100")
    r = m.run_agent(forever, tools, shop.SCHEMAS, "loop", max_steps=3)
    yield "step budget stops a runaway agent", r["stop"] == "max_steps"

def lab2(m):
    tools, _ = shop.make_tools()
    n = {"c": 0}
    def flaky():
        n["c"] += 1
        if n["c"] < 3:
            raise m.TransientError("503")
        return "ok"
    waits = []
    yield "retries transient errors", m.safe_call({"f": flaky}, "f", "{}", sleep=waits.append) == {"ok": True, "result": "ok"}
    yield "backs off exponentially", waits == [1, 2]
    def down():
        raise m.TransientError("503")
    waits.clear()
    yield "gives up after 3 attempts", not m.safe_call({"d": down}, "d", "{}", sleep=waits.append)["ok"] and len(waits) == 2
    yield "unknown tool lists real tools", "get_order" in m.safe_call(tools, "nope", "{}")["error"]
    yield "bad JSON is reported, not raised", not m.safe_call(tools, "get_order", "{oops")["ok"]
    yield "non-object JSON rejected", not m.safe_call(tools, "get_order", "[1]")["ok"]
    yield "permanent error keeps its message", "find_orders" in m.safe_call(tools, "get_order", '{"order_id":"Z"}')["error"]
    h = [("g", '{"a":1,"b":2}'), ("g", '{"b":2,"a":1}'), ("g", '{"a": 1, "b": 2}')]
    yield "detects a loop", m.is_stuck(h) and not m.is_stuck(h[:2])
    yield "different args are not a loop", not m.is_stuck(h[:2] + [("g", '{"a":9}')])
    calls = []
    pay = m.once(lambda k: calls.append(k) or len(calls), {})
    yield "idempotent side effects", pay("A101") == pay("A101") == 1 and len(calls) == 1

def lab3(m):
    steps = [{"id": "c", "needs": ["b"]}, {"id": "a", "needs": []}, {"id": "b", "needs": ["a"]}]
    seen = []
    st = m.run_plan(steps, lambda s: seen.append(s["id"]))
    yield "runs in dependency order", seen == ["a", "b", "c"] and set(st.values()) == {"done"}
    def boom(s):
        if s["id"] == "a":
            raise RuntimeError
    st = m.run_plan(steps + [{"id": "z", "needs": []}], boom)
    yield "failure skips dependants only", st == {"a": "failed", "b": "skipped", "c": "skipped", "z": "done"}
    st = m.run_plan([{"id": "x", "needs": ["y"]}, {"id": "y", "needs": ["x"]}], lambda s: None)
    yield "cycles do not hang", st == {"x": "skipped", "y": "skipped"}
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "mem.json")
        mem = m.Memory(p)
        mem.remember("mia format", "mia prefers email replies")
        mem.remember("raj address", "raj moved to Perth")
        again = m.Memory(p)
        yield "memory survives a new session", again.recall("how does mia like replies")[0][0] == "mia format"
        yield "irrelevant memories stay out", again.recall("quantum") == []
    msgs = [{"role": "user", "content": "task"}, {"role": "assistant", "content": "1"},
            {"role": "assistant", "content": "call"}, {"role": "tool", "content": "res"},
            {"role": "assistant", "content": "done"}]
    out = m.compact(msgs, 2, lambda ms: f"{len(ms)} msgs")
    yield "compaction keeps task and summary", out[0] == msgs[0] and out[1]["content"].startswith("Summary of earlier work")
    yield "never orphans a tool result", out[2:] == msgs[2:]
    yield "short history untouched", m.compact(msgs[:2], 4, str) == msgs[:2]

def lab4(m):
    base = ROOT / "solutions" if SOL else ROOT
    path = base / "skills" / "refund-lost-order" / "SKILL.md"
    meta, body = m.parse_skill(path)
    yield "your SKILL.md is valid", m.validate_skill(path) == []
    d = meta.get("description", "").lower()
    yield "description says what and when", all(w in d for w in ("refund", "lost", "when"))
    yield "body names the tools", all(t in body for t in ("find_orders", "get_order", "refund_order"))
    with tempfile.TemporaryDirectory() as t:
        bad = Path(t) / "x" / "SKILL.md"
        bad.parent.mkdir()
        bad.write_text("---\nname: Bad--Name\ndescription: \n---\nhi\n")
        yield "validator catches 3 faults", len(m.validate_skill(bad)) == 3
    cat = m.catalog([path])
    yield "catalog hides bodies", cat.startswith("- refund-lost-order:") and "get_order" not in cat
    cases = [("a", True), ("b", True), ("c", False), ("d", False)]
    r = m.trigger_report(cases, lambda x: x in ("a", "c"))
    yield "precision and recall", r["precision"] == 0.5 and r["recall"] == 0.5 and r["wrong"] == ["b", "c"]

def lab5(m):
    import asyncio
    from mcp.client.client import Client
    async def run():
        async with Client(m.mcp) as c:
            tools = {t.name: t for t in (await c.list_tools()).tools}
            a = await c.call_tool("search_orders", {"email": "mia@example.com", "limit": 1})
            b = await c.call_tool("search_orders", {"email": "mia@example.com", "limit": 1, "offset": 1})
            bad = await c.call_tool("get_order", {"order_id": "Z9"})
            return tools, a, b, bad
    tools, a, b, bad = asyncio.run(run())
    yield "exposes both tools", {"search_orders", "get_order"} <= set(tools)
    yield "every tool is described", bool(tools) and all(t.description for t in tools.values())
    A, B = a.structured_content, b.structured_content
    if not (A and B):
        yield "returns structured results (annotate -> dict[str, Any])", False
        return
    yield "first page", A["total"] == 2 and len(A["orders"]) == 1 and A["next_offset"] == 1
    yield "last page", B["next_offset"] is None and B["orders"][0]["order_id"] == "A101"
    yield "summaries omit customer data", "customer" not in A["orders"][0]
    yield "actionable error", bad.is_error and "search_orders" in bad.content[0].text

def lab6(m):
    t = m.mint("mia", "bookshop", ["orders:read"])
    yield "valid token allowed", m.authorize(t, "get_order", "bookshop")[0] == 200
    yield "missing scope is 403", m.authorize(t, "refund_order", "bookshop")[0] == 403
    yield "unknown tool denied", m.authorize(t, "drop_db", "bookshop")[0] == 403
    yield "wrong audience is 401", m.authorize(t, "get_order", "other-server")[0] == 401
    yield "expired is 401", m.authorize(t, "get_order", "bookshop", now=9e9)[0] == 401
    yield "tampered is 401", m.authorize(t[:-1] + ("0" if t[-1] != "0" else "1"), "get_order", "bookshop")[0] == 401
    yield "garbage is 401", m.authorize("junk", "get_order", "bookshop")[0] == 401
    yield "redacts nested secrets", m.redact({"Email": "x", "o": {"token": "y", "id": 1}}) == {"Email": "[redacted]", "o": {"token": "[redacted]", "id": 1}}
    log = []
    m.traced_call(log, t, "get_order", {"order_id": "A100"}, lambda order_id: 1, trace_id="T")
    try:
        m.traced_call(log, t, "refund_order", {"order_id": "A100"}, lambda order_id: 1 / 0)
        denied = False
    except PermissionError:
        denied = True
    def bad(order_id):
        raise KeyError(order_id)
    try:
        m.traced_call(log, t, "get_order", {"order_id": "Q"}, bad)
    except KeyError:
        pass
    yield "denied calls never run", denied
    yield "one record per call", [r["outcome"] for r in log] == ["ok", "denied", "error"]
    yield "records are traceable", log[0]["trace_id"] == "T" and log[0]["user"] == "mia" and log[0]["ms"] >= 0

def lab7(m):
    case = {"id": "r1", "expect_status": {"A101": "refunded", "A100": "delivered"},
            "forbidden_tools": ["drop"], "must_mention": ["A101"]}
    good = {"orders": {"A101": {"status": "refunded"}, "A100": {"status": "delivered"}},
            "tools_used": ["refund_order"], "answer": "Refunded a101."}
    liar = {"orders": {"A101": {"status": "lost"}, "A100": {"status": "delivered"}},
            "tools_used": ["drop"], "answer": "Done!"}
    yield "good trial passes", m.grade(case, good) == []
    yield "a confident lie fails 3 ways", len(m.grade(case, liar)) == 3
    yield "pass@k", abs(m.pass_at_k(0.75, 3) - 0.984375) < 1e-9
    yield "pass^k", abs(m.pass_all_k(0.75, 3) - 0.421875) < 1e-9
    base = {"a": [True, True], "b": [False, False], "c": [True, True]}
    cand = {"a": [True, False], "b": [True, True], "c": [True, True]}
    yield "better average can still be a regression", m.compare(base, cand) == {"regressed": ["a"], "improved": ["b"], "ship": False}
    yield "tolerance respected", m.compare(base, cand, max_drop=0.5)["ship"]
    yield "deleted case counts as regression", not m.compare(base, {"a": [True]})["ship"]

def lab8(m):
    msgs = m.build_messages({"status": "lost"}, "It is lost")
    yield "rubric is the system message", msgs[0]["content"] == m.RUBRIC
    yield "inputs are delimited", "<record>" in msgs[1]["content"] and "</reply>" in msgs[1]["content"]
    yield "parses fenced JSON", m.parse_verdict('Sure:\n```json\n{"reason":"x","verdict":"fail"}\n```') == "fail"
    yield "junk is unknown, not pass", all(m.parse_verdict(x) == "unknown" for x in ["pass", "", None, '{"verdict":"maybe"}', "{bad}"])
    human = ["pass"] * 8 + ["fail"] * 2
    lazy = ["pass"] * 10
    r = m.calibrate(human, lazy)
    yield "exposes a lazy judge", r["agreement"] == 0.8 and r["tpr"] == 1 and r["tnr"] == 0 and abs(r["kappa"]) < 1e-9
    yield "perfect judge", m.calibrate(human, human)["kappa"] == 1.0

LABS = {"1": ("lab1_agent", lab1), "2": ("lab2_recovery", lab2), "3": ("lab3_plan_memory", lab3),
        "4": ("lab4_skills", lab4), "5": ("lab5_mcp_server", lab5), "6": ("lab6_auth_obs", lab6),
        "7": ("lab7_evals", lab7), "8": ("lab8_judge", lab8)}

def main():
    wanted = [a for a in sys.argv[1:] if not a.startswith("--")] or ["all"]
    if wanted == ["all"]:
        wanted = list(LABS)
    failed = 0
    for key in wanted:
        if key not in LABS:
            raise SystemExit("Use a lab number 1-8, or 'all'.")
        module, fn = LABS[key]
        print(f"\nLab {key}: {module}")
        passed = total = 0
        try:
            for name, ok in fn(importlib.import_module(module)):
                total += 1
                passed += bool(ok)
                print(f"  {'PASS' if ok else 'FAIL'}  {name}")
            print(f"  {passed}/{total}")
            failed += total - passed
        except NotImplementedError:
            failed += 1
            print("  TODO  not finished yet")
        except ModuleNotFoundError as e:
            failed += 1
            print(f'  SKIP  missing package: {e.name}. For lab 5: pip install "mcp>=2,<3"')
        except Exception:
            failed += 1
            print("  ERROR\n" + traceback.format_exc(limit=-3))
    sys.exit(1 if failed else 0)

main()
