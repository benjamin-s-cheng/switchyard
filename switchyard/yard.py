"""Scored routing, extra specialists, handoff, and a step cap."""

import re
import time

from switchyard.bots import diagnose, plan, rewrite, route, words

CODE_WORDS = {"function", "def", "import", "class", "traceback", "exception"}


def score_route(text):
    forced = route(text)
    tokens = words(text)
    lowered = (text or "").lower()
    scores = {
        "debugger": 0.0,
        "planner": 0.0,
        "scribe": 0.0,
        "explainer": 0.0,
        "scheduler": 0.0,
        "desk": 0.15,
    }
    if tokens & {"traceback", "exception", "error", "bug", "keyerror", "importerror", "modulenotfounderror"}:
        scores["debugger"] += 0.8
    if "no module" in lowered or "timed out" in lowered:
        scores["debugger"] += 0.7
    if tokens & {"plan", "steps"} or "break down" in lowered:
        scores["planner"] += 0.7
    if tokens & {"rewrite", "edit", "shorter", "clearer"}:
        scores["scribe"] += 0.75
    if tokens & CODE_WORDS or "what does this" in lowered:
        scores["explainer"] += 0.6
    if tokens & {"schedule", "tomorrow", "morning"} or re.search(r"\b\d{1,2}:\d{2}\b", lowered):
        scores["scheduler"] += 0.65
    if forced == "debugger":
        scores["debugger"] = max(scores["debugger"], 0.9)
    ranked = [{"name": name, "score": round(score, 3)} for name, score in scores.items()]
    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked


def explain_code(text):
    lines = [line.rstrip() for line in (text or "").splitlines() if line.strip()]
    notes = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("def "):
            notes.append("Defines %s." % stripped[4:].split("(")[0])
        elif stripped.startswith("class "):
            notes.append("Declares %s." % stripped[6:].split("(")[0].rstrip(":"))
        elif stripped.startswith("import ") or stripped.startswith("from "):
            notes.append("Imports %s." % stripped)
        elif stripped.startswith("return "):
            notes.append("Returns %s." % stripped[7:])
        elif "=" in stripped and not stripped.startswith("#"):
            notes.append("Assigns %s." % stripped.split("=", 1)[0].strip())
    if not notes:
        notes.append("I don't see a def, class, import, or assignment to explain.")
    return notes


def schedule_from(text, today="2026-12-08"):
    lowered = (text or "").lower()
    when = "unscheduled"
    if "tomorrow" in lowered:
        when = "next day"
    elif "morning" in lowered:
        when = "%s morning" % today
    elif "evening" in lowered or "tonight" in lowered:
        when = "%s evening" % today
    clock = re.search(r"\b(\d{1,2}:\d{2})\b", lowered)
    if clock and when == "unscheduled":
        when = "%s at %s" % (today, clock.group(1))
    elif clock:
        when = "%s %s" % (when, clock.group(1))
    task = (text or "").strip()
    return {"when": when, "task": task[:180]}


def run_specialist(name, text):
    if name == "scribe":
        return rewrite(text)
    if name == "planner":
        steps = plan(text)
        return "\n".join("%d. %s" % (i, step) for i, step in enumerate(steps, start=1))
    if name == "debugger":
        return "\n".join("- %s" % check for check in diagnose(text))
    if name == "explainer":
        return "\n".join("- %s" % note for note in explain_code(text))
    if name == "scheduler":
        item = schedule_from(text)
        return "%s — %s" % (item["when"], item["task"])
    return "I can rewrite, plan, look at an error, explain code, or put something on the day. Say which."


def handoff(text):
    """If the top two scores are close, say both instead of pretending the first was obvious."""
    ranked = score_route(text)
    top, second = ranked[0], ranked[1]
    if top["name"] != "desk" and second["score"] >= top["score"] - 0.1 and second["score"] >= 0.5:
        return {
            "specialists": [top["name"], second["name"]],
            "reply": "Close call between %s and %s.\n\n%s\n\n%s"
            % (top["name"], second["name"], run_specialist(top["name"], text), run_specialist(second["name"], text)),
            "ranked": ranked,
        }
    name = top["name"] if top["score"] >= 0.5 else "desk"
    return {"specialists": [name], "reply": run_specialist(name, text), "ranked": ranked}


class Trace:
    def __init__(self, limit=3):
        self.limit = limit
        self.spans = []

    def add(self, name, detail):
        if len(self.spans) >= self.limit:
            raise RuntimeError("step cap %d reached" % self.limit)
        self.spans.append({"name": name, "detail": detail, "at": time.time()})
        return self.spans[-1]

    def names(self):
        return [span["name"] for span in self.spans]
