import unittest

from switchyard.batch import clip_reply, render, route_many


class BatchTests(unittest.TestCase):
    def test_counts_specialists(self):
        result = route_many(
            [
                "ModuleNotFoundError: no module named kiln",
                "plan the saturday firing",
                "rewrite this note",
                "hello there",
            ]
        )
        counts = {row["specialist"]: row["count"] for row in result["counts"]}
        self.assertEqual(counts["debugger"], 1)
        self.assertEqual(counts["planner"], 1)
        self.assertEqual(counts["scribe"], 1)
        self.assertEqual(counts["desk"], 1)

    def test_render_names_the_bot(self):
        text = render("plan the saturday firing and pack the tiles")
        self.assertTrue(text.startswith("[planner]"))
        self.assertTrue(clip_reply("word " * 80, limit=30).endswith("..."))


if __name__ == "__main__":
    unittest.main()
