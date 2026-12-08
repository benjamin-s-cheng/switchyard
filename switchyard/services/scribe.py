from switchyard.bots import rewrite
from switchyard.config import port
from switchyard.httputil import serve


def main():
    def health(_payload):
        return {"ok": True, "name": "scribe"}

    def run(payload):
        return {"specialist": "scribe", "reply": rewrite(payload.get("text", ""))}

    serve({("GET", "/health"): health, ("POST", "/run"): run}, port(8702))


if __name__ == "__main__":
    main()
