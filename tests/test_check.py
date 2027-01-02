"""Test release checks in isolated, fictional copies."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re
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

    def test_interview_traces(self):
        # Play fictional decisions against the public map, without a model or a live destination.
        flow = self.index["common"]["interview_flow"]
        traces = {
            "EP": [
                ("ready expedite delegate continue", "original"),
                ("approve_original finish", "revised"),
                ("continue", "revised"),
            ],
            "PIS": [
                ("unsure pause resume", "options"),
                ("decide ready correct ready approve_original", "recommendations"),
                ("offer modify accept_with_questions pause resume", "focused"),
                ("ready correct ready", "focused_review"),
                ("approve_detail offer accept pivot ready", "changed_review"),
                ("correct ready approve_change offer reject", "recommendations"),
                ("offer finish", "revised"),
            ],
            "PCS": [
                ("ready", "original"),
                ("approve_original offer reject finish correct", "correction"),
                ("ready", "revised"),
            ],
        }
        self.assertEqual(set(traces), set(flow["routes"]))
        for route, steps in traces.items():
            with self.subTest(route=route):
                state = "discovery"
                for events, expected in steps:
                    for event in events.split():
                        choices = flow["transitions"][state]
                        if event in {"pause", "resume", "continue", "expedite", "delegate"}:
                            self.assertNotIn(event, choices)
                        else:
                            state = choices[event]
                    self.assertEqual(state, expected)
                self.assertEqual(flow["transitions"][state]["approve_revised"], "write")
                self.assertFalse(flow["transitions"]["write"])

    def test_interview_cannot_skip_a_review_or_send(self):
        phases = self.index["common"]["interview_flow"]["transitions"]
        for source, target in (("discovery", "recommendations"), ("original", "decision"),
                               ("focused", "recommendations"), ("changed_review", "recommendations"),
                               ("decision", "write"), ("revised", "write"), ("write", "send")):
            with self.subTest(source=source):
                phases[source]["continue"] = target
                self.save()
                with self.assertRaisesRegex(ValueError, "bypass|authorize delivery"):
                    verify(self.root)
                del phases[source]["continue"]

    def test_interview_presentation(self):
        flow = self.index["common"]["interview_flow"]
        self.assertEqual(flow["presentation"], {
            "Your requirement": "#b3ffbe", "Assumption awaiting approval": "#ffb3b3",
            "Approved assumption": "#dc9dfc", "Proposed recommendation": "#ffffb3",
            "Accepted recommendation": "#b3edff",
        })
        flow["presentation"]["Accepted recommendation"] = "#ffffff"
        self.save()
        with self.assertRaisesRegex(ValueError, "fallback label"):
            verify(self.root)

    def test_decision_record_stays_in_conversation(self):
        self.index["common"]["interview_flow"]["record"] = "profile"
        self.save()
        with self.assertRaisesRegex(ValueError, "privacy"):
            verify(self.root)

    def test_example_handoffs_are_clean(self):
        example = (self.root / "docs/examples.md").read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", example, re.M | re.S)
        self.assertEqual(len(blocks), len(self.index["routes"]))
        palette = self.index["common"]["interview_flow"]["presentation"]
        for body in blocks:
            self.assertTrue(body.strip())
            for marker in (*palette, *palette.values(), "<span", "<style", "decision record"):
                self.assertNotIn(marker.lower(), body.lower())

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
