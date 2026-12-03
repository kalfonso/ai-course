"""LAB 4: prompts. Check with:  python check.py 4"""
import hashlib, re

def wrap_untrusted(text, tag="data"):
    """Wrap text in <tag>...</tag> so the model can tell data from instructions.
    Text inside must not be able to close the tag early: replace any closing tag
    (any letter case, optional spaces after '</') with '&lt;/' + tag."""
    # TODO: neutralise closing tags with a regex, then wrap
    raise NotImplementedError('TODO')

def build_prompt(role, rules, skills_catalog="", examples=()):
    """Assemble a system prompt. Sections, each a header line then content, joined by
    one blank line, in this order:
      '# Role'      then role (stripped)
      '# Rules'     then '1. rule' lines (numbered from 1)
      '# Skills'    then skills_catalog (stripped), ONLY if it is not empty
      '# Examples'  then 'User: u' newline 'Agent: a' per example, blank line between
                    examples, ONLY if there are any"""
    # TODO: build the parts list, skip empty optional sections
    raise NotImplementedError('TODO')

def prompt_version(prompt):
    """Short id for a prompt so you can tag every trace with it: first 8 hex chars of
    the sha256 of the prompt after collapsing all whitespace runs to single spaces."""
    # TODO: normalise whitespace, hash, truncate
    raise NotImplementedError('TODO')

def lint_tool_description(desc):
    """Return problems, in this order, for a tool description:
      'too short'       under 30 characters
      'vague opener'    starts with helps with / handles / does stuff / various / misc (any case)
      'no when-to-use'  does not contain 'use when' (any case)
      'no example'      contains none of: for example, e.g., such as (any case)"""
    problems = []
    # TODO: append one string per broken rule
    raise NotImplementedError('TODO')
    return problems
