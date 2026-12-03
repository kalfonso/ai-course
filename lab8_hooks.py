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
        # TODO: three cases
        raise NotImplementedError('TODO')

    def run_pre(self, name, args):
        """Run matching pre hooks in order. Return {"decision": "allow"|"deny"|"ask",
        "reason": str|None, "args": dict}.
        - None from a hook means no opinion.
        - The FIRST deny wins and stops everything (later hooks never run).
        - "ask" is remembered (first reason kept); a later deny still beats it.
        - "modify" replaces args, and later hooks see the new args.
        - A hook that raises FAILS CLOSED: deny with reason starting 'hook error:'."""
        # TODO: loop over self.pre, track ask and args
        raise NotImplementedError('TODO')

    def run_post(self, name, args, result):
        """Pipe result through matching post hooks in order. The tool has already run,
        so a post hook that raises is skipped and the result passes through unchanged."""
        # TODO: try each hook, ignore failures
        raise NotImplementedError('TODO')
