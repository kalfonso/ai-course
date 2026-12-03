"""LAB 4: skills. Check with:  python check.py 4
Also edit skills/refund-lost-order/SKILL.md (the check reads it)."""
import re
from pathlib import Path

def parse_skill(path):
    """Return (meta: dict, body: str) from a SKILL.md with simple 'key: value' frontmatter."""
    text = Path(path).read_text()
    # TODO: split on the --- fences
    raise NotImplementedError('TODO')

def validate_skill(path):
    """Return a list of problems (empty = valid). Rules from the Agent Skills spec:
    name: 1-64 chars, a-z 0-9 and single hyphens, no leading/trailing hyphen,
          equal to the parent folder name
    description: 1-1024 chars
    body: under 500 lines (a recommendation; treat as a problem here)"""
    meta, body = parse_skill(path)
    problems = []
    # TODO: append one message per broken rule
    raise NotImplementedError('TODO')
    return problems

def catalog(skill_paths):
    """Progressive disclosure, level 1: a system-prompt listing with ONLY names and
    descriptions, one '- name: description' line each. No bodies."""
    # TODO: join one line per skill
    raise NotImplementedError('TODO')

def trigger_report(cases, choose):
    """cases: [(user_message, should_trigger: bool)], choose(msg) -> bool.
    Return {"precision": float, "recall": float, "wrong": [messages]}.
    If a denominator is zero, that metric is 0.0."""
    # TODO: count TP, FP, FN
    raise NotImplementedError('TODO')
