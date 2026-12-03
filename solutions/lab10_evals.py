"""LAB 10: golden sets and regression detection. Check with:  python check.py 10"""

def grade(case, trial):
    """case:  {"id", "expect_status": {order_id: status}, "forbidden_tools": [..],
              "must_mention": [..]}
    trial: {"orders": final world state, "tools_used": [..], "answer": str|None}
    Return a list of failure strings (empty = pass). Grade the OUTCOME (world state),
    not what the agent claims."""
    failures = []
    # >>> SOLUTION: check state, forbidden tools, required mentions (case-insensitive)
    for oid, want in case["expect_status"].items():
        got = trial["orders"][oid]["status"]
        if got != want:
            failures.append(f"state:{oid} is {got}, want {want}")
    for t in case["forbidden_tools"]:
        if t in trial["tools_used"]:
            failures.append(f"forbidden:{t}")
    for text in case["must_mention"]:
        if text.lower() not in (trial["answer"] or "").lower():
            failures.append(f"missing:{text}")
    # <<< SOLUTION
    return failures

def pass_at_k(p, k):
    """Chance at least one of k independent trials passes."""
    # >>> SOLUTION: one line
    return 1 - (1 - p) ** k
    # <<< SOLUTION

def pass_all_k(p, k):
    """Chance all k independent trials pass (written pass^k)."""
    # >>> SOLUTION: one line
    return p ** k
    # <<< SOLUTION

def compare(baseline, candidate, max_drop=0.0):
    """baseline/candidate: {case_id: [bool, bool, ...]} (one bool per trial).
    A case regresses when its pass rate drops by more than max_drop, or it is
    missing from candidate. Return {"regressed": sorted ids, "improved": sorted ids,
    "ship": bool} where ship is True only when nothing regressed."""
    # >>> SOLUTION: compare per case, not just the average
    rate = lambda xs: sum(xs) / len(xs) if xs else 0.0
    regressed, improved = [], []
    for cid, base in baseline.items():
        delta = rate(candidate.get(cid, [])) - rate(base)
        if cid not in candidate or delta < -max_drop:
            regressed.append(cid)
        elif delta > 0:
            improved.append(cid)
    return {"regressed": sorted(regressed), "improved": sorted(improved), "ship": not regressed}
    # <<< SOLUTION
