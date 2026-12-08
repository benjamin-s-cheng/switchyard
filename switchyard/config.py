import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def log_path():
    return os.environ.get("SWITCHYARD_LOG", os.path.join(ROOT, "var", "transcript.jsonl"))


def port(default):
    return int(os.environ.get("PORT", str(default)))
