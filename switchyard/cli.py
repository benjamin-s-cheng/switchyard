import sys

from switchyard.bots import handle
from switchyard.config import log_path
from switchyard.transcript import append_turn, read_turns


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print("usage: python -m switchyard.cli say <text> | log")
        return 0
    if argv[0] == "say":
        text = " ".join(argv[1:]).strip()
        if not text:
            print("say needs text", file=sys.stderr)
            return 2
        result = handle(text)
        append_turn(log_path(), {"text": text, "specialist": result["specialist"], "reply": result["reply"]})
        print("[%s]" % result["specialist"])
        print(result["reply"])
        return 0
    if argv[0] == "log":
        for turn in read_turns(log_path()):
            print("%s  %s" % (turn["specialist"], turn["text"]))
        return 0
    print("unknown command", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
