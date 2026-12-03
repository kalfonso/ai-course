"""LAB 12: eval pitfalls. Check with:  python check.py 12"""
import math

def flaky_cases(results):
    """results: {case_id: [bool, ...]}. Sorted ids whose trials do NOT all agree
    (some passed, some failed). Flaky cases need a look before you trust any score."""
    # TODO: mixed outcomes
    raise NotImplementedError('TODO')

def pairwise(judge, question, a, b):
    """Judge which answer is better, defending against position bias.
    judge(question, first, second) -> "first" | "second" | "tie".
    Ask twice, with the answers swapped. Return "a" or "b" only when both runs pick
    the same answer; otherwise "tie"."""
    # TODO: run both orders and compare
    raise NotImplementedError('TODO')

def wilson_interval(passes, n, z=1.96):
    """95% Wilson score interval for a pass rate. n == 0 -> (0.0, 1.0).
    p = passes/n; d = 1 + z*z/n; centre = (p + z*z/(2n)) / d;
    margin = z * sqrt(p(1-p)/n + z*z/(4n*n)) / d; return (max(0, centre-margin), min(1, centre+margin))."""
    # TODO: the formula in the docstring
    raise NotImplementedError('TODO')

def is_real_change(base, cand):
    """base and cand are (passes, n). "better" if cand's interval lies entirely above
    base's, "worse" if entirely below, otherwise "unclear" (more trials needed)."""
    # TODO: compare the two intervals
    raise NotImplementedError('TODO')

def contaminated(golden_tasks, prompt_text):
    """Golden-set tasks that also appear in the prompt (for example as few-shot examples).
    Compare lower-cased text with whitespace collapsed. Return them in the original
    spelling, in the original order. A model tuned on its own test is not tested."""
    # TODO: normalise both sides, substring test
    raise NotImplementedError('TODO')
