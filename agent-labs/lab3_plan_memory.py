"""LAB 3: planning and memory. Check with:  python check.py 3"""
import json, os

def run_plan(steps, execute):
    """steps: [{"id": "a", "needs": [], "action": ...}, ...]
    Run each step after everything it needs has succeeded. execute(step) may raise.
    A failed step, and anything depending on it, must not stop unrelated steps.
    Return {id: "done" | "failed" | "skipped"}. Unmet or circular needs -> "skipped".
    """
    status = {}
    # TODO: repeatedly pick steps whose needs are all resolved
    raise NotImplementedError('TODO')

class Memory:
    """Long-term facts, saved to a JSON file so a new session can read them."""
    def __init__(self, path):
        self.path = path
        self.facts = {}
        if os.path.exists(path):
            with open(path) as f:
                self.facts = json.load(f)

    def remember(self, key, value):
        """Store (newest value wins) and persist."""
        # TODO: update self.facts and write the file
        raise NotImplementedError('TODO')

    def recall(self, query, k=3):
        """Return up to k (key, value) pairs sharing words with query, best first.
        No shared word -> not returned."""
        # TODO: score by word overlap
        raise NotImplementedError('TODO')

def compact(messages, keep_last, summarize):
    """Short-term memory. Keep the first message (the task), replace the middle with ONE
    {"role": "user", "content": "Summary of earlier work: ..."} message, keep the last
    `keep_last`. Never let the kept tail start with a "tool" message (its call would be
    gone). Return messages unchanged if there is nothing to summarize."""
    # TODO: find a safe cut point
    raise NotImplementedError('TODO')
