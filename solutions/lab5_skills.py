"""LAB 5: skills. Check with:  python check.py 5
Also edit skills/refund-lost-order/SKILL.md (the check reads it)."""
import re
from pathlib import Path

def parse_skill(path):
    """Return (meta: dict, body: str) from a SKILL.md with simple 'key: value' frontmatter."""
    text = Path(path).read_text()
    # >>> SOLUTION: split on the --- fences
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        raise ValueError("SKILL.md must start with --- frontmatter ---")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2)
    # <<< SOLUTION

def validate_skill(path):
    """Return a list of problems (empty = valid). Rules from the Agent Skills spec:
    name: 1-64 chars, a-z 0-9 and single hyphens, no leading/trailing hyphen,
          equal to the parent folder name
    description: 1-1024 chars
    body: under 500 lines (a recommendation; treat as a problem here)"""
    meta, body = parse_skill(path)
    problems = []
    # >>> SOLUTION: append one message per broken rule
    name, desc = meta.get("name", ""), meta.get("description", "")
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("invalid name")
    if name != Path(path).parent.name:
        problems.append("name does not match folder")
    if not 1 <= len(desc) <= 1024:
        problems.append("description missing or too long")
    if len(body.splitlines()) >= 500:
        problems.append("body too long")
    # <<< SOLUTION
    return problems

def catalog(skill_paths):
    """Progressive disclosure, level 1: a system-prompt listing with ONLY names and
    descriptions, one '- name: description' line each. No bodies."""
    # >>> SOLUTION: join one line per skill
    metas = [parse_skill(p)[0] for p in skill_paths]
    return "\n".join(f"- {m['name']}: {m['description']}" for m in metas)
    # <<< SOLUTION

def trigger_report(cases, choose):
    """cases: [(user_message, should_trigger: bool)], choose(msg) -> bool.
    Return {"precision": float, "recall": float, "wrong": [messages]}.
    If a denominator is zero, that metric is 0.0."""
    # >>> SOLUTION: count TP, FP, FN
    tp = fp = fn = 0
    wrong = []
    for msg, want in cases:
        got = choose(msg)
        tp += got and want
        fp += got and not want
        fn += want and not got
        if got != want:
            wrong.append(msg)
    return {"precision": tp / (tp + fp) if tp + fp else 0.0,
            "recall": tp / (tp + fn) if tp + fn else 0.0, "wrong": wrong}
    # <<< SOLUTION
