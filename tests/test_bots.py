import os
import tempfile
import unittest

from switchyard.bots import handle, route
from switchyard.transcript import append_turn, read_turns


class RouteTests(unittest.TestCase):
    def test_plant_is_not_a_plan(self):
        self.assertEqual(route("plant the basil before saturday"), "desk")

    def test_error_beats_plan(self):
        self.assertEqual(route("plan to fix this KeyError"), "debugger")

    def test_rewrite_goes_to_the_scribe(self):
        result = handle("rewrite this: I just really need a shorter note")
        self.assertEqual(result["specialist"], "scribe")
        self.assertNotIn("really", result["reply"].lower())
        self.assertNotIn("just", result["reply"].lower())

    def test_planner_splits_on_and(self):
        result = handle("plan the saturday firing and pack the test tiles")
        self.assertEqual(result["specialist"], "planner")
        self.assertIn("1. ", result["reply"])
        self.assertIn("2. ", result["reply"])

    def test_import_error_mentions_the_venv(self):
        result = handle("ModuleNotFoundError: no module named kiln")
        self.assertEqual(result["specialist"], "debugger")
        self.assertIn("venv", result["reply"])


class LogTests(unittest.TestCase):
    def test_jsonl_round_trip(self):
        path = os.path.join(tempfile.mkdtemp(), "transcript.jsonl")
        append_turn(path, {"text": "hi", "specialist": "desk", "reply": "which"})
        self.assertEqual(read_turns(path)[0]["specialist"], "desk")


if __name__ == "__main__":
    unittest.main()
