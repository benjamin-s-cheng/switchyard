"""Replay a saved transcript through the router that exists today."""

from switchyard.transcript import read_turns
from switchyard.yard import score_route


def decided(text):
    ranked = score_route(text)
    top = ranked[0]
    if top["score"] < 0.5:
        return "desk"
    return top["name"]


def replay(turns):
    rows = []
    changed = 0
    for turn in turns:
        now = decided(turn.get("text") or "")
        was = turn.get("specialist")
        same = now == was
        if not same:
            changed += 1
        rows.append({"text": turn.get("text"), "was": was, "now": now, "same": same})
    return {"turns": len(rows), "changed": changed, "rows": rows}


def replay_file(path):
    return replay(read_turns(path))


class Cooldown:
    def __init__(self, gap=2.0):
        self.gap = gap
        self.last = {}

    def allow(self, name, now):
        previous = self.last.get(name)
        if previous is not None and (now - previous) < self.gap:
            return False
        self.last[name] = now
        return True
