from switchyard.config import port
from switchyard.httputil import serve
from switchyard.yard import Trace, handoff


def main():
    def health(_payload):
        return {"ok": True, "name": "yard"}

    def run(payload):
        text = payload.get("text") or ""
        trace = Trace(limit=int(payload.get("limit") or 3))
        trace.add("score", "start")
        result = handoff(text)
        trace.add("handoff", ",".join(result["specialists"]))
        result["trace"] = trace.names()
        return result

    serve({("GET", "/health"): health, ("POST", "/run"): run}, port(8705))


if __name__ == "__main__":
    main()
