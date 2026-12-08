"""What the router predicted versus what I meant."""

ROWS = (
    ("confusion-01", "debugger", "error text"),
    ("confusion-02", "planner", "steps"),
    ("confusion-03", "scribe", "rewrite"),
    ("confusion-04", "desk", "unclear"),
    ("confusion-05", "scheduler", "a clock time"),
    ("confusion-06", "debugger", "error text"),
    ("confusion-07", "planner", "steps"),
    ("confusion-08", "scribe", "rewrite"),
    ("confusion-09", "desk", "unclear"),
    ("confusion-10", "scheduler", "a clock time"),
    ("confusion-11", "debugger", "error text"),
    ("confusion-12", "planner", "steps"),
    ("confusion-13", "scribe", "rewrite"),
    ("confusion-14", "desk", "unclear"),
    ("confusion-15", "scheduler", "a clock time"),
    ("confusion-16", "debugger", "error text"),
    ("confusion-17", "planner", "steps"),
    ("confusion-18", "scribe", "rewrite"),
    ("confusion-19", "desk", "unclear"),
    ("confusion-20", "scheduler", "a clock time"),
    ("confusion-21", "debugger", "error text"),
    ("confusion-22", "planner", "steps"),
    ("confusion-23", "scribe", "rewrite"),
    ("confusion-24", "desk", "unclear"),
    ("confusion-25", "scheduler", "a clock time"),
    ("confusion-26", "debugger", "error text"),
    ("confusion-27", "planner", "steps"),
    ("confusion-28", "scribe", "rewrite"),
    ("confusion-29", "desk", "unclear"),
    ("confusion-30", "scheduler", "a clock time"),
    ("confusion-31", "debugger", "error text"),
    ("confusion-32", "planner", "steps"),
    ("confusion-33", "scribe", "rewrite"),
    ("confusion-34", "desk", "unclear"),
    ("confusion-35", "scheduler", "a clock time"),
    ("confusion-36", "debugger", "error text"),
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
    return 'confusion'
