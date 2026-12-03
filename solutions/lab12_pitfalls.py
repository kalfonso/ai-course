"""LAB 12: eval pitfalls. Check with:  python check.py 12"""
import math

def flaky_cases(results):
    """results: {case_id: [bool, ...]}. Sorted ids whose trials do NOT all agree
    (some passed, some failed). Flaky cases need a look before you trust any score."""
    # >>> SOLUTION: mixed outcomes
    return sorted(c for c, v in results.items() if len(set(v)) > 1)
    # <<< SOLUTION

def pairwise(judge, question, a, b):
    """Judge which answer is better, defending against position bias.
    judge(question, first, second) -> "first" | "second" | "tie".
    Ask twice, with the answers swapped. Return "a" or "b" only when both runs pick
    the same answer; otherwise "tie"."""
    # >>> SOLUTION: run both orders and compare
    w1 = {"first": "a", "second": "b", "tie": "tie"}[judge(question, a, b)]
    w2 = {"first": "b", "second": "a", "tie": "tie"}[judge(question, b, a)]
    return w1 if w1 == w2 else "tie"
    # <<< SOLUTION

def wilson_interval(passes, n, z=1.96):
    """95% Wilson score interval for a pass rate. n == 0 -> (0.0, 1.0).
    p = passes/n; d = 1 + z*z/n; centre = (p + z*z/(2n)) / d;
    margin = z * sqrt(p(1-p)/n + z*z/(4n*n)) / d; return (max(0, centre-margin), min(1, centre+margin))."""
    # >>> SOLUTION: the formula in the docstring
    if n == 0:
        return (0.0, 1.0)
    p = passes / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, centre - margin), min(1.0, centre + margin))
    # <<< SOLUTION

def is_real_change(base, cand):
    """base and cand are (passes, n). "better" if cand's interval lies entirely above
    base's, "worse" if entirely below, otherwise "unclear" (more trials needed)."""
    # >>> SOLUTION: compare the two intervals
    lo_b, hi_b = wilson_interval(*base)
    lo_c, hi_c = wilson_interval(*cand)
    if lo_c > hi_b:
        return "better"
    if hi_c < lo_b:
        return "worse"
    return "unclear"
    # <<< SOLUTION

def contaminated(golden_tasks, prompt_text):
    """Golden-set tasks that also appear in the prompt (for example as few-shot examples).
    Compare lower-cased text with whitespace collapsed. Return them in the original
    spelling, in the original order. A model tuned on its own test is not tested."""
    # >>> SOLUTION: normalise both sides, substring test
    norm = lambda t: " ".join(t.lower().split())
    hay = norm(prompt_text)
    return [t for t in golden_tasks if norm(t) in hay]
    # <<< SOLUTION
