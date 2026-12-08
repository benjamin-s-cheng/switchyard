from switchyard.bots import diagnose
from switchyard.config import port
from switchyard.httputil import serve


def main():
    def health(_payload):
        return {"ok": True, "name": "debugger"}

    def run(payload):
        checks = diagnose(payload.get("text", ""))
        reply = "\n".join("- %s" % check for check in checks)
        return {"specialist": "debugger", "reply": reply, "checks": checks}

    serve({("GET", "/health"): health, ("POST", "/run"): run}, port(8704))


if __name__ == "__main__":
    main()
