"""Exercise the public setup helper only in disposable workspace copies."""

from pathlib import Path
import runpy
import shutil
import stat
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock


SOURCE = Path(__file__).resolve().parents[1]


class TestSetup(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve() / "Practice workspace"
        self.script = self.root / "tools" / "setup.py"
        self.script.parent.mkdir(parents=True)
        shutil.copyfile(SOURCE / "tools" / "setup.py", self.script)
        (self.root / "AGENTS.md").write_text("# Test fixture\n", encoding="utf-8")
        for name in ("PROJECTS.md", "PROFILE.md"):
            template = self.root / "templates" / name
            template.parent.mkdir(exist_ok=True)
            shutil.copyfile(SOURCE / "templates" / name, template)
        self.register = self.root / "PROJECTS.md"
        self.profiles = self.root / "profiles"

    def invoke(self, *, success=True):
        result = subprocess.run(
            [sys.executable, "-B", str(self.script)],
            cwd=self.root.parent,
            capture_output=True,
            text=True,
            timeout=20,
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        if not success:
            self.assertIn("Setup stopped", result.stderr)

    def test_fresh_setup_uses_script_location(self):
        self.invoke()
        original = (self.root / "templates" / "PROJECTS.md").read_bytes()
        self.assertEqual(self.register.read_bytes(), original)
        self.assertEqual(list(self.profiles.iterdir()), [])
        self.assertFalse((self.root.parent / "PROJECTS.md").exists())
        self.assertFalse((self.root.parent / "profiles").exists())

    def test_rerun_preserves_custom_register_and_profiles(self):
        self.invoke()
        self.register.write_bytes(b"local changes\n")
        brief = self.profiles / "example.md"
        brief.write_bytes(b"fictional brief\n")
        self.invoke()
        self.assertEqual(self.register.read_bytes(), b"local changes\n")
        self.assertEqual(brief.read_bytes(), b"fictional brief\n")

    def test_create_only_missing_directory(self):
        self.register.write_bytes(b"existing register")
        self.invoke()
        self.assertEqual(self.register.read_bytes(), b"existing register")
        self.assertTrue(self.profiles.is_dir())

    def test_wrong_register_type_stops_before_creation(self):
        self.register.mkdir()
        self.invoke(success=False)
        self.assertFalse(self.profiles.exists())

    def test_wrong_profiles_type_stops_before_creation(self):
        self.profiles.write_bytes(b"keep this")
        self.invoke(success=False)
        self.assertFalse(self.register.exists())
        self.assertEqual(self.profiles.read_bytes(), b"keep this")

    def test_empty_template_stops_before_creation(self):
        (self.root / "templates" / "PROJECTS.md").write_bytes(b"  \n")
        self.invoke(success=False)
        self.assertFalse(self.register.exists())
        self.assertFalse(self.profiles.exists())

    def test_reject_symlink_and_windows_reparse_point(self):
        # Cover both file types even on hosts that cannot create such links.
        check_path = runpy.run_path(str(self.script))["check_path"]
        cases = [(stat.S_IFLNK, 0), (stat.S_IFDIR, stat.FILE_ATTRIBUTE_REPARSE_POINT)]
        for mode, attributes in cases:
            with self.subTest(mode=mode, attributes=attributes):
                path = Mock()
                path.lstat.return_value = Mock(
                    st_mode=mode, st_file_attributes=attributes
                )
                with self.assertRaisesRegex(ValueError, "link or reparse point"):
                    check_path(path, directory=True, optional=True)

    @unittest.skipIf(sys.platform == "win32", "Windows may restrict symlink creation")
    def test_linked_directory_never_used(self):
        target = self.root.parent / "outside"
        target.mkdir()
        self.profiles.symlink_to(target, target_is_directory=True)
        self.invoke(success=False)
        self.assertFalse(self.register.exists())
        self.assertEqual(list(target.iterdir()), [])
