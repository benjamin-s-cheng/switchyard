"""Run a pile of messages through the scorer and count where they land."""

from switchyard.replay import decided
from switchyard.yard import handoff


def route_many(texts):
    counts = {}
    rows = []
    for text in texts:
        name = decided(text)
        counts[name] = counts.get(name, 0) + 1
        rows.append({"text": text, "specialist": name})
    ordered = [{"specialist": name, "count": counts[name]} for name in sorted(counts)]
    return {"counts": ordered, "rows": rows}


def render(text):
    result = handoff(text)
    lines = ["[%s]" % ",".join(result["specialists"]), result["reply"]]
    return "\n".join(lines)


def clip_reply(reply, limit=180):
    body = reply or ""
    if len(body) <= limit:
        return body
    trimmed = body[:limit]
    if " " in trimmed:
        trimmed = trimmed.rsplit(" ", 1)[0]
    return trimmed + "..."
