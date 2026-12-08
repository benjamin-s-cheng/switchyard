from switchyard.bots import route
from switchyard.config import port
from switchyard.httputil import serve


def main():
    def health(_payload):
        return {"ok": True}

    def pick(payload):
        return {"specialist": route(payload.get("text", ""))}

    serve({("GET", "/health"): health, ("POST", "/route"): pick}, port(8701))


if __name__ == "__main__":
    main()
