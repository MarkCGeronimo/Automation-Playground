import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from relay import Branch, field, git, relay, targets

NOTE = """# Example
- Status: ready-for-claude
- Owner: claude
- Branch: topic
- PR: #5

## Next
Fix the typo.

## Log
"""
TASK = "scratchpad/example.md"


class TestRelay(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(temp.name)
        env = patch.dict(os.environ, GITHUB_RUN_ID="12", GITHUB_RUN_ATTEMPT="1")
        env.start()
        self.addCleanup(env.stop)
        git("init", "-q", "--bare", "remote")
        git("init", "-q", "-b", "topic", "work")
        os.chdir("work")
        git("remote", "add", "origin", Path("../remote").resolve().as_uri())
        Path("scratchpad").mkdir()
        Path(TASK).write_text(NOTE)
        Path("example.md").write_text("typo")
        git("add", ".")
        git("-c", "user.name=Test", "-c", "user.email=test@example.org", "commit", "-qm", "Initial")
        git("push", "-q", "origin", "topic")
        self.start = git("rev-parse", "HEAD").strip()
        self.branch = Branch("topic", self.start)

    def play(self, model, preview=False, note=NOTE):
        relay(self.branch, TASK, note, {"example.md": "typo"}, [], preview, model)

    def test_round_trip(self):
        def model(agent, prompt):
            self.assertEqual(field(self.branch.read(TASK), "Status"), "working")
            if agent == "claude":
                return dict(action="review", summary="Review spelling", files={"example.md": "fixed"})
            self.assertIn("fixed", prompt)
            return dict(action="done", summary="Looks correct", files={})
        self.play(model)
        self.assertEqual(field(self.branch.read(TASK), "Status"), "done")
        self.assertEqual(self.branch.read("example.md"), "fixed")
        self.assertEqual(Path("example.md").read_text(), "typo")

    def test_limit(self):
        self.play(lambda *_: dict(action="review", summary="Please review", files={}))
        self.assertEqual(field(self.branch.read(TASK), "Status"), "needs-owner")
        self.assertEqual(git("rev-list", "--count", self.start + ".." + self.branch.sha).strip(), "8")

    def test_bad_edit(self):
        with self.assertRaises(RuntimeError):
            self.play(lambda *_: dict(action="review", summary="x", files={"other.md": "x"}))
        self.assertEqual(field(self.branch.read(TASK), "Status"), "needs-owner")

    def test_preview_and_lock(self):
        self.play(None, preview=True)
        with self.assertRaises(ValueError):
            self.play(None, note=NOTE.replace("ready-for-claude", "working"))
        self.assertEqual(self.branch.sha, self.start)

    def test_competing_writer(self):
        second = Branch("topic", self.start)
        second.push({TASK: "claimed"}, "Other writer")
        with self.assertRaises(subprocess.CalledProcessError):
            self.play(None)
        self.assertEqual(git("ls-remote", "origin", "refs/heads/topic").split()[0], second.sha)

    def test_targets(self):
        pr = dict(state="open", user=dict(login="me"), base=dict(ref="main"),
                  head=dict(repo=dict(full_name="me/project"), ref="topic", sha=self.start))
        for path in ["../file.md", "tools/relay.py", ".github/workflows/example.yml", "AGENTS.md"]:
            with self.assertRaises(ValueError):
                targets(pr, "example", path, "me/project")
        pr["head"]["repo"]["full_name"] = "fork/project"
        with self.assertRaises(ValueError):
            targets(pr, "example", "example.md", "me/project")


if __name__ == "__main__":
    unittest.main()
