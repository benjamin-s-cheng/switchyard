import os
import tempfile
import unittest

from switchyard.policy import Conversation, check_policy
from switchyard.yard import handoff


class PolicyTests(unittest.TestCase):
    def test_blocks_a_secret_and_a_long_paste(self):
        secret = check_policy("my api key is in the note")
        self.assertFalse(secret["ok"])
        long_text = check_policy("word " * 200, limit=100)
        self.assertIn("over 100 characters", long_text["reasons"])
        self.assertTrue(check_policy("rewrite the kiln note")["ok"])

    def test_conversation_stores_a_handoff(self):
        result = handoff("plan the saturday firing and pack the tiles")
        book = Conversation(os.path.join(tempfile.mkdtemp(), "talk.sqlite"))
        book.add(result["specialists"][0], "plan the saturday firing and pack the tiles", result["reply"])
        self.assertEqual(book.recent()[0]["specialist"], "planner")
        book.close()


if __name__ == "__main__":
    unittest.main()
