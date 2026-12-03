"""LAB 8: hooks. Check with:  python check.py 8

A hook is code that runs around a tool call and can block or change it. Same idea as
Claude Code's PreToolUse / PostToolUse hooks, in 40 lines."""

class HookRunner:
    def __init__(self):
        self.pre, self.post = [], []          # lists of (matcher, fn) in registration order

    def add_pre(self, matcher, fn):
        """fn(name, args) -> None | ("deny", reason) | ("ask", reason) | ("modify", new_args)"""
        self.pre.append((matcher, fn))

    def add_post(self, matcher, fn):
        """fn(name, args, result) -> new result"""
        self.post.append((matcher, fn))

    @staticmethod
    def matches(matcher, name):
        """'*' matches every tool; 'a|b' matches tool a or tool b; otherwise exact name."""
        # >>> SOLUTION: three cases
        return matcher == "*" or name in matcher.split("|")
        # <<< SOLUTION

    def run_pre(self, name, args):
        """Run matching pre hooks in order. Return {"decision": "allow"|"deny"|"ask",
        "reason": str|None, "args": dict}.
        - None from a hook means no opinion.
        - The FIRST deny wins and stops everything (later hooks never run).
        - "ask" is remembered (first reason kept); a later deny still beats it.
        - "modify" replaces args, and later hooks see the new args.
        - A hook that raises FAILS CLOSED: deny with reason starting 'hook error:'."""
        # >>> SOLUTION: loop over self.pre, track ask and args
        ask = None
        for matcher, fn in self.pre:
            if not self.matches(matcher, name):
                continue
            try:
                out = fn(name, args)
            except Exception as e:
                return {"decision": "deny", "reason": f"hook error: {e}", "args": args}
            if out is None:
                continue
            kind, val = out
            if kind == "deny":
                return {"decision": "deny", "reason": val, "args": args}
            if kind == "ask":
                ask = ask or val
            elif kind == "modify":
                args = val
        if ask:
            return {"decision": "ask", "reason": ask, "args": args}
        return {"decision": "allow", "reason": None, "args": args}
        # <<< SOLUTION

    def run_post(self, name, args, result):
        """Pipe result through matching post hooks in order. The tool has already run,
        so a post hook that raises is skipped and the result passes through unchanged."""
        # >>> SOLUTION: try each hook, ignore failures
        for matcher, fn in self.post:
            if self.matches(matcher, name):
                try:
                    result = fn(name, args, result)
                except Exception:
                    pass
        return result
        # <<< SOLUTION
