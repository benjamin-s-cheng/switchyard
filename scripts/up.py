import os
import subprocess
import sys
import time
from urllib.request import urlopen

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SERVICES = [
    ("switchyard.services.router", "8701"),
    ("switchyard.services.scribe", "8702"),
    ("switchyard.services.planner", "8703"),
    ("switchyard.services.debugger", "8704"),
    ("switchyard.services.edge", "8700"),
]


def wait_health(port):
    deadline = time.time() + 15
    url = "http://127.0.0.1:%s/health" % port
    while time.time() < deadline:
        try:
            with urlopen(url, timeout=1) as res:
                if res.status == 200:
                    return
        except Exception:
            time.sleep(0.15)
    raise RuntimeError(url)


def main():
    procs = []
    try:
        for module, port in SERVICES:
            env = dict(os.environ)
            env["PORT"] = port
            procs.append(subprocess.Popen([sys.executable, "-m", module], cwd=ROOT, env=env))
        for _module, port in SERVICES:
            wait_health(port)
        print("edge http://127.0.0.1:8700/message")
        while True:
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    finally:
        for proc in procs:
            if proc.poll() is None:
                proc.terminate()


if __name__ == "__main__":
    main()
