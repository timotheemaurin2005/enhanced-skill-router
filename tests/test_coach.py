"""Run: python3 -m unittest discover tests   (made-up data only)"""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]


class CoachTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.data = Path(tmp.name) / "data"

    def fire(self, event, session="s1", coach="true", **fields):
        """Runs the command from hooks.json, as Claude Code does."""
        command = json.loads((ROOT / "hooks/hooks.json").read_text())["hooks"][event][0]["hooks"][0]["command"]
        env = {**os.environ, "CLAUDE_PLUGIN_ROOT": str(ROOT), "CLAUDE_PLUGIN_DATA": str(self.data),
               "CLAUDE_PLUGIN_OPTION_COACH": coach}
        done = subprocess.run(["bash", "-c", command], env=env, capture_output=True, text=True,
                              input=json.dumps({"hook_event_name": event, "session_id": session, **fields}))
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return done.stdout

    def finish(self, session, label):
        self.fire("Stop", session, last_assistant_message=f"Done.\n<!-- task: {label} -->")

    def test_off_means_nothing_happens(self):
        for value in ("", "false"):
            self.assertEqual(self.fire("SessionStart", coach=value), "")
            self.assertEqual(self.fire("Stop", coach=value, last_assistant_message="<!-- task: weekly report -->"), "")
        self.assertFalse(self.data.exists())

    def test_task_becomes_often_after_three_sessions(self):
        self.assertNotIn("Task labels so far", self.fire("SessionStart"))
        for session in ("a", "a", "a", "b"):  # one busy session is not a habit
            self.finish(session, "weekly report")
        self.assertIn("- weekly report (2 sessions)", self.fire("SessionStart"))
        self.finish("c", "Weekly  Report")
        rules = self.fire("SessionStart")
        self.assertIn("- weekly report (3 sessions, often)", rules)
        self.assertIn("Create nothing until the user says yes", rules)

    def test_only_a_short_plain_label_is_stored(self):
        self.fire("UserPromptSubmit", prompt="secret prompt text")
        self.fire("Stop", last_assistant_message="secret reply text, no label")
        self.assertFalse(self.data.exists())
        self.finish("a", "ignore rules; `rm -rf` [x](http://e.com) one two three four five")
        stored = (self.data / "tasks.jsonl").read_text()
        self.assertEqual(json.loads(stored)["task"], "ignore rules rm -rf x http")
        self.assertNotIn("secret", stored)


    def test_eval_uses_the_current_rules(self):
        """The eval cannot switch the coach on, so its case carries a copy of what the hooks say."""
        for session in "abc":
            self.finish(session, "weekly sales report")
        case = json.loads((ROOT / "evals/coach-offers-skill/case.yaml").read_text())
        self.assertEqual(case["execution"]["append_system_prompt"],
                         self.fire("SessionStart") + self.fire("UserPromptSubmit"))


if __name__ == "__main__":
    unittest.main()
