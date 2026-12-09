# switchyard

One front door and three small bots behind it. A router reads the message and sends it to the scribe, the planner, or the debugger. If none of the cues hit, the desk bot asks which one I meant. I would rather be asked than have the planner rewrite a traceback.

```
router   :8701
scribe   :8702   tighter wording
planner  :8703   a short list of steps
debugger :8704   a checklist from the error text
edge     :8700   routes, calls one bot, appends var/transcript.jsonl
```

```powershell
python -m switchyard.cli say "rewrite this: I just really need a shorter note"
python -m switchyard.cli say "plan the saturday firing and pack the test tiles"
python -m switchyard.cli say "ModuleNotFoundError: no module named kiln"
```

```powershell
python scripts/up.py
```

Python 3.10+, standard library only. Scored routing, the extra bots, and the step cap are in `docs/architecture.md`.

## Framework modules

A FastAPI app lives in `framework_app` next to the stdlib services. Run it with `uvicorn framework_app.main:app` after installing `requirements.txt`. Each router validates a command, applies the refusal policy, and keeps rows in memory.
