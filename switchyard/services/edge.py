import os

from switchyard.bots import desk
from switchyard.config import log_path, port
from switchyard.httputil import get_json, post_json, serve
from switchyard.transcript import append_turn

ROUTER = os.environ.get("ROUTER_URL", "http://127.0.0.1:8701")
SPECIALISTS = {
    "scribe": os.environ.get("SCRIBE_URL", "http://127.0.0.1:8702"),
    "planner": os.environ.get("PLANNER_URL", "http://127.0.0.1:8703"),
    "debugger": os.environ.get("DEBUGGER_URL", "http://127.0.0.1:8704"),
}


def main():
    def health(_payload):
        parts = {}
        targets = [("router", ROUTER)] + list(SPECIALISTS.items())
        for name, base in targets:
            try:
                parts[name] = get_json(base + "/health", timeout=2)
            except Exception as exc:
                parts[name] = {"ok": False, "error": str(exc)}
        return {"ok": all(item.get("ok") for item in parts.values()), "parts": parts}

    def message(payload):
        text = payload.get("text", "")
        picked = post_json(ROUTER + "/route", {"text": text})
        name = picked["specialist"]
        if name == "desk":
            result = {"specialist": "desk", "reply": desk(text)}
        else:
            result = post_json(SPECIALISTS[name] + "/run", {"text": text})
        append_turn(log_path(), {"text": text, "specialist": result["specialist"], "reply": result["reply"]})
        return result

    serve({("GET", "/health"): health, ("POST", "/message"): message}, port(8700))


if __name__ == "__main__":
    main()
