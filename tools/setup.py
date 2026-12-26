"""Seed the two private paths used by Prompt Engineering. Requires Python 3.11+."""

import argparse
import os
from pathlib import Path
import stat
import sys


def check_path(path: Path, *, directory: bool = False, optional: bool = False) -> bool:
    """Check one path component without following symlinks or Windows junctions."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        if optional:
            return False
        raise

    if stat.S_ISLNK(info.st_mode) or (
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    ):
        raise ValueError(f"Refusing a link or reparse point at {path}")
    expected = stat.S_ISDIR if directory else stat.S_ISREG
    if not expected(info.st_mode):
        raise ValueError(f"Unexpected file type at {path}")
    return True


def setup() -> None:
    # Keep the original path visible for checks. resolve() would hide links.
    script = Path(__file__).absolute()
    for folder in reversed(script.parents):
        check_path(folder, directory=True)
    check_path(script)
    root = script.parent.parent
    check_path(root / "AGENTS.md")
    check_path(root / "templates", directory=True)
    template = root / "templates" / "PROJECTS.md"
    check_path(template)
    check_path(root / "templates" / "PROFILE.md")

    register = root / "PROJECTS.md"
    profiles = root / "profiles"
    has_register = check_path(register, optional=True)
    has_profiles = check_path(profiles, directory=True, optional=True)
    content = template.read_bytes()
    if not content.strip():
        raise ValueError("The register template is empty")

    if not has_profiles:
        profiles.mkdir(mode=0o700)
    print("Kept profiles/" if has_profiles else "Created profiles/")
    if has_register:
        print("Kept PROJECTS.md")
        return

    # Exclusive creation also protects a file created since the initial check.
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(register, flags, 0o600), "wb") as output:
        output.write(content)
    check_path(register)
    if register.read_bytes() != content:
        raise OSError("Could not verify the newly created PROJECTS.md")
    print("Created and verified PROJECTS.md")


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    try:
        setup()
    except (OSError, ValueError) as error:
        print(f"Setup stopped. {error}", file=sys.stderr)
        sys.exit(1)
