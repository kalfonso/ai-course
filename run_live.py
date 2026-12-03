"""Run YOUR agent against a real free model, then grade it.
    python run_live.py                 5 cases x 1 trial
    python run_live.py --trials 3 --save baseline.json
    python run_live.py --trials 3 --compare baseline.json
    python run_live.py --skill         add your refund skill to the prompt
    python run_live.py --solutions     use the reference code
Needs labs 1, 2 and 10 (and 5 for --skill). See llm.py for providers."""
import argparse, json, sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--trials", type=int, default=1)
ap.add_argument("--save")
ap.add_argument("--compare")
ap.add_argument("--skill", action="store_true")
ap.add_argument("--solutions", action="store_true")
a = ap.parse_args()
root = Path(__file__).parent
base = root / "solutions" if a.solutions else root
sys.path.insert(0, str(base))
import llm, shop
from lab1_agent import run_agent
from lab2_recovery import safe_call
from lab10_evals import grade, compare

system = "You are a bookshop support agent. Use tools to check facts before answering. Name the order id."
if a.skill:
    system += "\n\n" + (base / "skills/refund-lost-order/SKILL.md").read_text()

def model(messages, schemas):
    m = llm.chat([{"role": "system", "content": system}] + messages, schemas)
    out = {"content": m.get("content")}
    if m.get("tool_calls"):
        out["tool_calls"] = m["tool_calls"]   # keep provider-specific fields intact
    return out

results = {}
for case in json.loads((root / "golden.json").read_text()):
    results[case["id"]] = []
    for t in range(a.trials):
        raw, orders = shop.make_tools()
        used = []
        def wrap(name):
            def call(**kw):
                used.append(name)
                r = safe_call(raw, name, json.dumps(kw))
                return r["result"] if r["ok"] else {"error": r["error"]}
            return call
        try:
            run = run_agent(model, {n: wrap(n) for n in raw}, shop.SCHEMAS, case["task"])
            fails = grade(case, {"orders": orders, "tools_used": used, "answer": run["answer"]})
        except (KeyError, TypeError, ValueError) as e:
            fails = [f"crash:{type(e).__name__}: {e}"]   # a failure mode to fix!
        results[case["id"]].append(not fails)
        print(f"{case['id']:<18} trial {t+1}: {'PASS' if not fails else 'FAIL ' + str(fails)}")
total = [x for v in results.values() for x in v]
print(f"\nPass rate: {sum(total)}/{len(total)}")
if a.save:
    Path(a.save).write_text(json.dumps(results))
if a.compare:
    report = compare(json.loads(Path(a.compare).read_text()), results)
    print(report)
    sys.exit(0 if report["ship"] else 1)
