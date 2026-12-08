import unittest

from switchyard.yard import Trace, explain_code, handoff, schedule_from, score_route


class YardTests(unittest.TestCase):
    def test_error_still_outranks_plan(self):
        ranked = score_route("plan to fix this KeyError")
        self.assertEqual(ranked[0]["name"], "debugger")

    def test_explainer_reads_a_def(self):
        notes = explain_code("def answer(question):\n    return question\n")
        self.assertTrue(any(note.startswith("Defines answer") for note in notes))
        self.assertTrue(any("Returns" in note for note in notes))

    def test_scheduler_catches_a_clock(self):
        item = schedule_from("pack tiles at 07:00", today="2026-12-08")
        self.assertIn("07:00", item["when"])
        self.assertIn("2026-12-08", item["when"])

    def test_handoff_picks_the_debugger_for_an_import(self):
        result = handoff("ModuleNotFoundError: no module named kiln")
        self.assertEqual(result["specialists"][0], "debugger")
        self.assertIn("venv", result["reply"])

    def test_scribe_handoff(self):
        result = handoff("rewrite this: I just really need a shorter note")
        self.assertEqual(result["specialists"][0], "scribe")
        self.assertNotIn(" really ", " %s " % result["reply"])

    def test_step_cap(self):
        trace = Trace(limit=2)
        trace.add("route", "debugger")
        trace.add("run", "checklist")
        with self.assertRaises(RuntimeError):
            trace.add("again", "no")
        self.assertEqual(trace.names(), ["route", "run"])


if __name__ == "__main__":
    unittest.main()
