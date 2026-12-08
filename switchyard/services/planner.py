from switchyard.bots import plan
from switchyard.config import port
from switchyard.httputil import serve


def main():
    def health(_payload):
        return {"ok": True, "name": "planner"}

    def run(payload):
        steps = plan(payload.get("text", ""))
        reply = "\n".join("%d. %s" % (i, step) for i, step in enumerate(steps, start=1))
        return {"specialist": "planner", "reply": reply, "steps": steps}

    serve({("GET", "/health"): health, ("POST", "/run"): run}, port(8703))


if __name__ == "__main__":
    main()
