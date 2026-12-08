# switchyard layout

```
router        first-match cues, kept so the old tests stay honest
yard.score_route   every specialist gets a score
scribe, planner, debugger    the original three
explainer, scheduler         added when one-word routing got embarrassing
handoff       if two scores are within 0.1, run both and say so
Trace         step cap, default 3, so a handoff cannot loop
edge          still the HTTP front door and the jsonl transcript
```

`route()` remains the strict function. `score_route` can disagree in the middle of the list, but a debugger cue is pinned to at least 0.9 so "plan to fix this KeyError" does not become a planner. That bug was already in the lab notes.

The scheduler does not own a calendar. It labels "tomorrow", "morning", "evening", or a clock time onto the message and stops.
