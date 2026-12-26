"""Test release checks in isolated, fictional copies."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import runpy
import shutil
import subprocess
import unittest


SOURCE = Path(__file__).resolve().parents[1]
verify = runpy.run_path(str(SOURCE / "tools" / "check.py"))["verify"]


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.index = json.loads((SOURCE / "framework.json").read_text(encoding="utf-8"))
        for rel in self.index["distribution"]:
            dest = self.root / rel
            dest.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(SOURCE / rel, dest)

    def save(self):
        (self.root / "framework.json").write_text(json.dumps(self.index), encoding="utf-8")

    def test_required_skill(self):
        (self.root / self.index["skills"]["interview-for-prompt"]).unlink()
        with self.assertRaises(FileNotFoundError):
            verify(self.root)

    def test_install_prompt_drift(self):
        with (self.root / "INSTALL_PROMPT.txt").open("a", encoding="utf-8") as f:
            f.write("\nExtra step only in the standalone copy.\n")
        with self.assertRaisesRegex(ValueError, "README installation prompt"):
            verify(self.root)

    def test_install_request_stays_short_even_if_both_copies_change(self):
        for name in ("README.md", "INSTALL_PROMPT.txt"):
            path = self.root / name
            body = path.read_text(encoding="utf-8")
            lead = "Install Prompt Engineering from"
            path.write_text(body.replace(lead, "More steps.\n" + lead), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "one-line request"):
            verify(self.root)

    def test_installer_includes_both_update_modes(self):
        path = self.root / "INSTALL.md"
        body = path.read_text(encoding="utf-8")
        path.write_text(body.replace("schedule one hourly check", "offer a timer"),
                        encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "both automatic update checks"):
            verify(self.root)

    def test_pcs_must_continue(self):
        self.index["routes"]["PCS"]["starts_new_draft"] = True
        self.save()
        with self.assertRaisesRegex(ValueError, "PCS"):
            verify(self.root)

    def test_statement_review_is_tied_to_the_result_and_original_chat(self):
        review = self.index["common"]["implementation_review"]
        for key, wrong in (("routes", ["EP", "PIS", "PCS"]), ("routes", ["PIS"]),
                           ("trigger", "submission"), ("summarize_in", "destination"),
                           ("resume_pending_on_return", False)):
            with self.subTest(key=key, wrong=wrong):
                previous = review[key]
                review[key] = wrong
                self.save()
                with self.assertRaisesRegex(ValueError, "statement implementation"):
                    verify(self.root)
                review[key] = previous

    def test_private_data_in_manifest(self):
        self.index["distribution"].append("PROJECTS.md")
        self.save()
        with self.assertRaisesRegex(ValueError, "public file set"):
            verify(self.root)

    def test_block_private_reference(self):
        with (self.root / "WORKFLOW.md").open("a", encoding="utf-8") as f:
            f.write("\n[local](profiles/sample.md)\n")
        with self.assertRaisesRegex(ValueError, "nonpublic"):
            verify(self.root)

    def test_private_content(self):
        with (self.root / "README.md").open("a", encoding="utf-8") as f:
            f.write("Thread " + "-".join("a" * n for n in (8, 4, 4, 4, 12)))
        with self.assertRaisesRegex(ValueError, "private content"):
            verify(self.root)

    @unittest.skipUnless(shutil.which("git"), "Git needed for index checks")
    def test_local_work_is_ignored(self):
        def git(*args):
            subprocess.run(["git", *args], cwd=self.root, capture_output=True, check=True)
        git("init", "-q")
        for name in ("PERSONAL.md", "PROJECTS.md", "profiles/example.md", "a-PIS.md", "a-PCS.txt",
                     "a-EP.md", "exports/report.html", "docs/private.md", ".env"):
            file = self.root / name
            file.parent.mkdir(exist_ok=True)
            file.write_bytes(b"private test")
            git("check-ignore", "-q", "--", name)
        git("add", ".")
        verify(self.root, tracked=True)
        git("add", "-f", "PROJECTS.md")
        with self.assertRaisesRegex(ValueError, "Git index"):
            verify(self.root, tracked=True)


if __name__ == "__main__":
    unittest.main()
