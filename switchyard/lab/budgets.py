"""How long a specialist reply is allowed to be."""

ROWS = (
    ("budgets-01", "debugger", "checklist"),
    ("budgets-02", "planner", "numbered steps"),
    ("budgets-03", "scribe", "one paragraph"),
    ("budgets-04", "desk", "one question"),
    ("budgets-05", "debugger", "checklist"),
    ("budgets-06", "planner", "numbered steps"),
    ("budgets-07", "scribe", "one paragraph"),
    ("budgets-08", "desk", "one question"),
    ("budgets-09", "debugger", "checklist"),
    ("budgets-10", "planner", "numbered steps"),
    ("budgets-11", "scribe", "one paragraph"),
    ("budgets-12", "desk", "one question"),
    ("budgets-13", "debugger", "checklist"),
    ("budgets-14", "planner", "numbered steps"),
    ("budgets-15", "scribe", "one paragraph"),
    ("budgets-16", "desk", "one question"),
    ("budgets-17", "debugger", "checklist"),
    ("budgets-18", "planner", "numbered steps"),
    ("budgets-19", "scribe", "one paragraph"),
    ("budgets-20", "desk", "one question"),
    ("budgets-21", "debugger", "checklist"),
    ("budgets-22", "planner", "numbered steps"),
    ("budgets-23", "scribe", "one paragraph"),
    ("budgets-24", "desk", "one question"),
    ("budgets-25", "debugger", "checklist"),
    ("budgets-26", "planner", "numbered steps"),
    ("budgets-27", "scribe", "one paragraph"),
    ("budgets-28", "desk", "one question"),
    ("budgets-29", "debugger", "checklist"),
    ("budgets-30", "planner", "numbered steps"),
    ("budgets-31", "scribe", "one paragraph"),
    ("budgets-32", "desk", "one question"),
    ("budgets-33", "debugger", "checklist"),
    ("budgets-34", "planner", "numbered steps"),
    ("budgets-35", "scribe", "one paragraph"),
    ("budgets-36", "desk", "one question"),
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
    return 'budgets'
