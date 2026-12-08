"""Short scripted turns for the specialist bots."""

ROWS = (
    ("scripts-01", "debugger", "paste the traceback"),
    ("scripts-02", "planner", "smallest step"),
    ("scripts-03", "scribe", "drop filler"),
    ("scripts-04", "explainer", "name the def"),
    ("scripts-05", "debugger", "paste the traceback"),
    ("scripts-06", "planner", "smallest step"),
    ("scripts-07", "scribe", "drop filler"),
    ("scripts-08", "explainer", "name the def"),
    ("scripts-09", "debugger", "paste the traceback"),
    ("scripts-10", "planner", "smallest step"),
    ("scripts-11", "scribe", "drop filler"),
    ("scripts-12", "explainer", "name the def"),
    ("scripts-13", "debugger", "paste the traceback"),
    ("scripts-14", "planner", "smallest step"),
    ("scripts-15", "scribe", "drop filler"),
    ("scripts-16", "explainer", "name the def"),
    ("scripts-17", "debugger", "paste the traceback"),
    ("scripts-18", "planner", "smallest step"),
    ("scripts-19", "scribe", "drop filler"),
    ("scripts-20", "explainer", "name the def"),
    ("scripts-21", "debugger", "paste the traceback"),
    ("scripts-22", "planner", "smallest step"),
    ("scripts-23", "scribe", "drop filler"),
    ("scripts-24", "explainer", "name the def"),
    ("scripts-25", "debugger", "paste the traceback"),
    ("scripts-26", "planner", "smallest step"),
    ("scripts-27", "scribe", "drop filler"),
    ("scripts-28", "explainer", "name the def"),
    ("scripts-29", "debugger", "paste the traceback"),
    ("scripts-30", "planner", "smallest step"),
    ("scripts-31", "scribe", "drop filler"),
    ("scripts-32", "explainer", "name the def"),
    ("scripts-33", "debugger", "paste the traceback"),
    ("scripts-34", "planner", "smallest step"),
    ("scripts-35", "scribe", "drop filler"),
    ("scripts-36", "explainer", "name the def"),
)

def find(query):
    wanted = (query or "").strip().lower()
    if not wanted:
        return []
    hits = []
    for left, right, note in ROWS:
        blob = "%s %s %s" % (left, right, note)
        if wanted in blob.lower():
            hits.append({"left": left, "right": right, "note": note})
    return hits


def exact(left):
    for row in ROWS:
        if row[0] == left:
            return {"left": row[0], "right": row[1], "note": row[2]}
    return None


def notes_for(right):
    return [row[2] for row in ROWS if row[1] == right]


def unique_rights():
    seen = []
    for _left, right, _note in ROWS:
        if right not in seen:
            seen.append(right)
    return seen


def unique_lefts():
    return [row[0] for row in ROWS]


def describe():
    lines = []
    for left, right, note in ROWS:
        lines.append("%s -> %s (%s)" % (left, right, note))
    return "\n".join(lines)


def count_right(right):
    return sum(1 for row in ROWS if row[1] == right)


def summary():
    return {
        "rows": len(ROWS),
        "rights": len(unique_rights()),
        "lefts": len(unique_lefts()),
    }


def first(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    return list(ROWS[:n])


def missing(names):
    have = set(unique_lefts())
    return [name for name in names if name not in have]


def overlap(other_lefts):
    have = set(unique_lefts())
    wanted = set(other_lefts)
    return sorted(have & wanted)


def module_name():
    return 'scripts'
