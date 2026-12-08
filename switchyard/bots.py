import re

WORD = re.compile(r"[a-z0-9']+")
FILLER = re.compile(r"\b(really|just|very|actually|basically)\b", re.I)
ERROR_WORDS = {
    "traceback",
    "exception",
    "error",
    "bug",
    "keyerror",
    "importerror",
    "modulenotfounderror",
}
PLAN_WORDS = {"plan", "steps"}
SCRIBE_WORDS = {"rewrite", "edit", "shorter", "clearer"}


def words(text):
    return set(WORD.findall((text or "").lower()))


def route(text):
    tokens = words(text)
    lowered = (text or "").lower()
    if tokens & ERROR_WORDS or "timed out" in lowered or "no module" in lowered:
        return "debugger"
    if tokens & PLAN_WORDS or "break down" in lowered:
        return "planner"
    if tokens & SCRIBE_WORDS:
        return "scribe"
    return "desk"


def rewrite(text):
    cleaned = FILLER.sub("", text or "")
    cleaned = re.sub(r"\s{2,}", " ", cleaned)
    cleaned = re.sub(r"\s+([,.])", r"\1", cleaned)
    return cleaned.strip()


def plan(text):
    parts = re.split(r"\band\b|(?<=[.!?])\s+", text or "", flags=re.I)
    steps = []
    for part in parts:
        step = part.strip(" .")
        if step:
            steps.append(step[0].upper() + step[1:] if step else step)
    if len(steps) < 2:
        steps = [
            "Write down what done looks like",
            "Do the smallest piece of: %s" % (text or "").strip(),
        ]
    return steps


def diagnose(text):
    lowered = (text or "").lower()
    checks = ["Paste the full traceback, not just the last line."]
    if "no module" in lowered or "importerror" in lowered or "modulenotfounderror" in lowered:
        checks.append("Check the venv you launched, then the import name.")
    if "keyerror" in lowered:
        checks.append("Print the keys you actually have before indexing.")
    if "timeout" in lowered or "timed out" in lowered:
        checks.append("See whether the host in the error is the one you meant.")
    if len(checks) == 1:
        checks.append("Say what you expected to happen in one sentence.")
    return checks


def desk(_text):
    return "I can rewrite, plan, or look at an error. Say which."


def handle(text):
    specialist = route(text)
    if specialist == "scribe":
        body = rewrite(text)
        reply = body
    elif specialist == "planner":
        steps = plan(text)
        reply = "\n".join("%d. %s" % (i, step) for i, step in enumerate(steps, start=1))
    elif specialist == "debugger":
        checks = diagnose(text)
        reply = "\n".join("- %s" % check for check in checks)
    else:
        reply = desk(text)
    return {"specialist": specialist, "reply": reply}
