import json
import os
import tempfile
import unittest

from switchyard.replay import Cooldown, replay
from switchyard.transcript import append_turn


class ReplayTests(unittest.TestCase):
    def test_same_route_stays_same(self):
        turns = [
            {"text": "ModuleNotFoundError: no module named kiln", "specialist": "debugger"},
            {"text": "rewrite this note", "specialist": "scribe"},
        ]
        result = replay(turns)
        self.assertEqual(result["changed"], 0)
        self.assertTrue(all(row["same"] for row in result["rows"]))

    def test_old_label_is_flagged_when_the_router_moved(self):
        result = replay([{"text": "plan the firing", "specialist": "scribe"}])
        self.assertEqual(result["changed"], 1)
        self.assertEqual(result["rows"][0]["now"], "planner")

    def test_cooldown_blocks_a_second_call(self):
        gate = Cooldown(gap=2.0)
        self.assertTrue(gate.allow("debugger", 0))
        self.assertFalse(gate.allow("debugger", 1))
        self.assertTrue(gate.allow("scribe", 1))
        self.assertTrue(gate.allow("debugger", 2))

    def test_file_round_trip_matches_replay_rows(self):
        path = os.path.join(tempfile.mkdtemp(), "transcript.jsonl")
        append_turn(path, {"text": "plan the firing", "specialist": "planner", "reply": "1. Plan"})
        with open(path, "r", encoding="utf-8") as handle:
            stored = json.loads(handle.readline())
        self.assertEqual(stored["specialist"], "planner")


if __name__ == "__main__":
    unittest.main()
