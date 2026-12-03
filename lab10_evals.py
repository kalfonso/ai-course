"""LAB 10: golden sets and regression detection. Check with:  python check.py 10"""

def grade(case, trial):
    """case:  {"id", "expect_status": {order_id: status}, "forbidden_tools": [..],
              "must_mention": [..]}
    trial: {"orders": final world state, "tools_used": [..], "answer": str|None}
    Return a list of failure strings (empty = pass). Grade the OUTCOME (world state),
    not what the agent claims."""
    failures = []
    # TODO: check state, forbidden tools, required mentions (case-insensitive)
    raise NotImplementedError('TODO')
    return failures

def pass_at_k(p, k):
    """Chance at least one of k independent trials passes."""
    # TODO: one line
    raise NotImplementedError('TODO')

def pass_all_k(p, k):
    """Chance all k independent trials pass (written pass^k)."""
    # TODO: one line
    raise NotImplementedError('TODO')

def compare(baseline, candidate, max_drop=0.0):
    """baseline/candidate: {case_id: [bool, bool, ...]} (one bool per trial).
    A case regresses when its pass rate drops by more than max_drop, or it is
    missing from candidate. Return {"regressed": sorted ids, "improved": sorted ids,
    "ship": bool} where ship is True only when nothing regressed."""
    # TODO: compare per case, not just the average
    raise NotImplementedError('TODO')
