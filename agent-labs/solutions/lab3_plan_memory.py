"""LAB 3: planning and memory. Check with:  python check.py 3"""
import json, os

def run_plan(steps, execute):
    """steps: [{"id": "a", "needs": [], "action": ...}, ...]
    Run each step after everything it needs has succeeded. execute(step) may raise.
    A failed step, and anything depending on it, must not stop unrelated steps.
    Return {id: "done" | "failed" | "skipped"}. Unmet or circular needs -> "skipped".
    """
    status = {}
    # >>> SOLUTION: repeatedly pick steps whose needs are all resolved
    pending = list(steps)
    while pending:
        progressed = False
        for step in list(pending):
            needs = step["needs"]
            if any(status.get(n) in ("failed", "skipped") for n in needs):
                status[step["id"]] = "skipped"
            elif all(status.get(n) == "done" for n in needs):
                try:
                    execute(step)
                    status[step["id"]] = "done"
                except Exception:
                    status[step["id"]] = "failed"
            else:
                continue
            pending.remove(step)
            progressed = True
        if not progressed:
            status.update({s["id"]: "skipped" for s in pending})
            break
    return status
    # <<< SOLUTION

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
        # >>> SOLUTION: update self.facts and write the file
        self.facts[key] = value
        with open(self.path, "w") as f:
            json.dump(self.facts, f)
        # <<< SOLUTION

    def recall(self, query, k=3):
        """Return up to k (key, value) pairs sharing words with query, best first.
        No shared word -> not returned."""
        # >>> SOLUTION: score by word overlap
        words = set(query.lower().split())
        scored = [(len(words & set(f"{key} {val}".lower().split())), key, val)
                  for key, val in self.facts.items()]
        scored.sort(key=lambda t: -t[0])
        return [(key, val) for n, key, val in scored if n][:k]
        # <<< SOLUTION

def compact(messages, keep_last, summarize):
    """Short-term memory. Keep the first message (the task), replace the middle with ONE
    {"role": "user", "content": "Summary of earlier work: ..."} message, keep the last
    `keep_last`. Never let the kept tail start with a "tool" message (its call would be
    gone). Return messages unchanged if there is nothing to summarize."""
    # >>> SOLUTION: find a safe cut point
    cut = len(messages) - keep_last
    while cut > 1 and cut < len(messages) and messages[cut]["role"] == "tool":
        cut -= 1
    if cut <= 1:
        return messages
    note = {"role": "user", "content": "Summary of earlier work: " + summarize(messages[1:cut])}
    return [messages[0], note] + messages[cut:]
    # <<< SOLUTION
