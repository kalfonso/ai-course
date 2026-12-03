"""LAB 4: prompts. Check with:  python check.py 4"""
import hashlib, re

def wrap_untrusted(text, tag="data"):
    """Wrap text in <tag>...</tag> so the model can tell data from instructions.
    Text inside must not be able to close the tag early: replace any closing tag
    (any letter case, optional spaces after '</') with '&lt;/' + tag."""
    # >>> SOLUTION: neutralise closing tags with a regex, then wrap
    safe = re.sub(rf"</\s*{re.escape(tag)}", f"&lt;/{tag}", text, flags=re.I)
    return f"<{tag}>{safe}</{tag}>"
    # <<< SOLUTION

def build_prompt(role, rules, skills_catalog="", examples=()):
    """Assemble a system prompt. Sections, each a header line then content, joined by
    one blank line, in this order:
      '# Role'      then role (stripped)
      '# Rules'     then '1. rule' lines (numbered from 1)
      '# Skills'    then skills_catalog (stripped), ONLY if it is not empty
      '# Examples'  then 'User: u' newline 'Agent: a' per example, blank line between
                    examples, ONLY if there are any"""
    # >>> SOLUTION: build the parts list, skip empty optional sections
    parts = ["# Role\n" + role.strip(),
             "# Rules\n" + "\n".join(f"{i}. {r}" for i, r in enumerate(rules, 1))]
    if skills_catalog.strip():
        parts.append("# Skills\n" + skills_catalog.strip())
    if examples:
        parts.append("# Examples\n" + "\n\n".join(f"User: {u}\nAgent: {a}" for u, a in examples))
    return "\n\n".join(parts)
    # <<< SOLUTION

def prompt_version(prompt):
    """Short id for a prompt so you can tag every trace with it: first 8 hex chars of
    the sha256 of the prompt after collapsing all whitespace runs to single spaces."""
    # >>> SOLUTION: normalise whitespace, hash, truncate
    norm = " ".join(prompt.split())
    return hashlib.sha256(norm.encode()).hexdigest()[:8]
    # <<< SOLUTION

def lint_tool_description(desc):
    """Return problems, in this order, for a tool description:
      'too short'       under 30 characters
      'vague opener'    starts with helps with / handles / does stuff / various / misc (any case)
      'no when-to-use'  does not contain 'use when' (any case)
      'no example'      contains none of: for example, e.g., such as (any case)"""
    problems = []
    # >>> SOLUTION: append one string per broken rule
    low = desc.lower().strip()
    if len(desc) < 30:
        problems.append("too short")
    if low.startswith(("helps with", "handles", "does stuff", "various", "misc")):
        problems.append("vague opener")
    if "use when" not in low:
        problems.append("no when-to-use")
    if not any(w in low for w in ("for example", "e.g.", "such as")):
        problems.append("no example")
    # <<< SOLUTION
    return problems
