"""Exercise the updater with real local Git history and no network requests."""
from io import BytesIO
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools import update


SOURCE = Path(__file__).resolve().parents[1]


class WorkflowTests(unittest.TestCase):
    @patch.object(update, "urlopen")
    def test_only_successful_pushes_qualify(self, request):
        run = {"head_repository": {"full_name": update.REPO}, "head_branch": "main",
               "path": ".github/workflows/check.yml", "event": "push", "head_sha": "3" * 40,
               "status": "completed", "conclusion": "success"}
        for changes in ({}, {"status": "queued", "conclusion": None},
                        {"conclusion": "failure"}, {"event": "pull_request"}):
            with self.subTest(changes=changes):
                request.return_value = BytesIO(json.dumps({"workflow_runs": [run | changes]}).encode())
                if changes:
                    with self.assertRaises(ValueError):
                        update.successful_head()
                else:
                    self.assertEqual(update.successful_head(), run["head_sha"])


@unittest.skipUnless(shutil.which("git"), "Git required for updates")
class UpdateTests(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(
            ["git", "-c", "user.name=fixture", "-c", "user.email=fixture",
             "-c", "commit.gpgSign=false", *args], cwd=self.root, text=True
        ).strip()

    def setUp(self):
        self.root = Path(self.enterContext(TemporaryDirectory())).resolve() / "Test clone"
        self.index = json.loads((SOURCE / "framework.json").read_bytes())
        for name in self.index["distribution"]:
            dest = self.root / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            # Simulate a fresh checkout with the distribution's LF attributes.
            dest.write_bytes((SOURCE / name).read_bytes().replace(b"\r\n", b"\n"))
        self.git("init", "-q", "-b", "main")
        self.git("remote", "add", "origin", "https://github.com/connordwalsh/prompt-engineering.git")
        self.git("add", ".")
        self.git("commit", "-qm", "Initial")
        self.before = self.git("rev-parse", "HEAD")
        self.approved = self.enterContext(patch.object(update, "successful_head"))
        self.fetch = self.enterContext(patch.object(update, "fetch"))
        self.private = {"PERSONAL.md": b"Use brief answers.\n", "PROJECTS.md": b"Index\r\n",
                        "profiles/sample.md": b"Fictional project\n"}
        (self.root / "profiles").mkdir()
        for name, data in self.private.items():
            (self.root / name).write_bytes(data)

    def offer(self, extra=None):
        self.git("checkout", "-qb", "incoming")
        for name in ("AGENTS.md", "tools/update.py"):
            with (self.root / name).open("ab") as stream:
                stream.write(b"\n# Next version\n")
        if extra:
            self.index["distribution"].append(extra)
            (self.root / "framework.json").write_text(json.dumps(self.index), encoding="utf-8")
            (self.root / extra).write_bytes(b"From upstream\n")
            self.git("add", "-f", "--", extra)
        self.git("commit", "-qam", "Candidate")
        self.approved.return_value = self.fetch.return_value = self.git("rev-parse", "HEAD")
        self.git("checkout", "-q", "main")

    def assert_intact(self, revision):
        self.assertEqual(self.git("rev-parse", "HEAD"), revision)
        for name, data in self.private.items():
            self.assertEqual((self.root / name).read_bytes(), data)
        self.assertEqual(self.git("ls-files", "--", "PERSONAL.md", "PROJECTS.md", "profiles"), "")

    def test_opt_in_and_disable_are_local(self):
        for action in ("status", "check", "enable", "disable", "check"):
            update.run(self.root, action)
        self.fetch.assert_not_called()
        self.approved.assert_not_called()
        self.assert_intact(self.before)

    def test_recent_check_skips_network_until_interval_expires(self):
        self.approved.return_value = self.fetch.return_value = self.before
        update.run(self.root, "enable")
        update.run(self.root, "check")
        last = (self.root / ".git/pe-last-check").stat().st_mtime
        for elapsed, count in ((899, 1), (900, 2)):
            with patch.object(update.time, "time", return_value=last + elapsed):
                update.run(self.root, "check")
            self.assertEqual(self.fetch.call_count, count)
            self.assertEqual(self.approved.call_count, count)

    def test_upgrade_clone_predating_prompt_and_updater(self):
        newer = ("INSTALL_PROMPT.txt", "docs/updates.md", "tests/test_update.py", "tools/update.py")
        self.git("rm", "-q", "--", *newer)
        for name in newer:
            self.index["distribution"].remove(name)
        (self.root / "framework.json").write_text(json.dumps(self.index), encoding="utf-8")
        self.git("commit", "-qam", "Simulate earlier release")
        self.git("checkout", "-qb", "incoming")
        self.git("checkout", self.before, "--", "framework.json", *newer)
        self.git("commit", "-qm", "Introduce updater")
        self.approved.return_value = self.fetch.return_value = self.git("rev-parse", "HEAD")
        self.git("checkout", "-q", "main")
        update.run(self.root, "now")
        self.assert_intact(self.approved.return_value)
        self.assertTrue((self.root / "tools/update.py").is_file())

    def test_update_and_rollback_preserve_private_files(self):
        self.offer()
        pinned = (self.root / "tools/update.py").read_bytes()
        update.run(self.root, "enable")
        update.run(self.root, "check")
        self.assert_intact(self.approved.return_value)
        self.assertEqual((self.root / ".git/pe-updater.py").read_bytes(), pinned)
        update.run(self.root, "rollback")
        self.assert_intact(self.before)
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD"), "HEAD")
        self.fetch.reset_mock()
        self.approved.reset_mock()
        update.run(self.root, "check")
        self.fetch.assert_not_called()
        self.approved.assert_not_called()

    def test_manual_update_does_not_opt_in(self):
        self.offer()
        update.run(self.root, "now")
        self.assert_intact(self.approved.return_value)
        self.fetch.reset_mock()
        self.approved.reset_mock()
        update.run(self.root, "check")
        self.fetch.assert_not_called()
        self.approved.assert_not_called()

    def test_manual_update_requires_verified_tip(self):
        self.offer()
        self.approved.return_value = "1" * 40
        with self.assertRaises(ValueError):
            update.run(self.root, "now")
        self.assert_intact(self.before)

    def test_local_edits_including_hidden_edits_stop_update(self):
        self.offer()
        path = ".codex/config.toml"
        custom = b"# local choice\n"
        (self.root / path).write_bytes(custom)
        for flag in (None, "--assume-unchanged", "--skip-worktree"):
            with self.subTest(flag=flag):
                if flag:
                    self.git("update-index", flag, path)
                with self.assertRaises(ValueError):
                    update.run(self.root, "now")
                self.assert_intact(self.before)
                self.assertEqual((self.root / path).read_bytes(), custom)
                if flag:
                    self.git("update-index", "--no-" + flag[2:], path)

    def test_diverged_history_is_preserved(self):
        self.offer()
        self.git("commit", "-q", "--allow-empty", "-m", "Local choice")
        local = self.git("rev-parse", "HEAD")
        with self.assertRaises(ValueError):
            update.run(self.root, "now")
        self.assert_intact(local)

    def test_ignored_collision_is_preserved(self):
        path = "docs/custom.md"
        self.offer(path)
        (self.root / path).write_bytes(b"Private notes")
        self.git("check-ignore", "-q", "--", path)
        with self.assertRaises(ValueError):
            update.run(self.root, "now")
        self.assert_intact(self.before)
        self.assertEqual((self.root / path).read_bytes(), b"Private notes")

    def test_upstream_cannot_claim_private_directory(self):
        self.offer("profiles/new.md")
        with self.assertRaises(ValueError):
            update.run(self.root, "now")
        self.assert_intact(self.before)
        self.assertFalse((self.root / "profiles/new.md").exists())

    def test_wrong_origin_stops_before_network(self):
        self.git("remote", "set-url", "origin", "https://example.org/other.git")
        with self.assertRaises(ValueError):
            update.run(self.root, "now")
        self.fetch.assert_not_called()
        self.approved.assert_not_called()
        self.assert_intact(self.before)


if __name__ == "__main__":
    unittest.main()
