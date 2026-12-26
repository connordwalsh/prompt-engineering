"""Opt-in, fast-forward-only updates of an official Prompt Engineering clone."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import time
from urllib.request import urlopen

REPO = "connordwalsh/prompt-engineering"
ORIGIN = f"https://github.com/{REPO}.git"
RUNS = (f"https://api.github.com/repos/{REPO}/actions/workflows/check.yml/runs"
        "?branch=main&event=push&per_page=1")
PREVIOUS = "refs/pe/previous"
# This list lives in the reviewed, locally pinned updater. A new manifest alone
# cannot grant permission to write arbitrary paths, profiles or local settings.
ROOT_FILES = frozenset("""
    AGENTS.md CHECKS.md CONTRIBUTING.md INSTALL.md INSTALL_PROMPT.txt LICENSE
    PROJECT_INITIALIZATION.md README.md WORKFLOW.md framework.json
    .codex/config.toml .gitattributes .gitignore .github/workflows/check.yml
    templates/PROFILE.md templates/PROJECTS.md
""".split())
PUBLIC = re.compile(r"(?:\.agents/skills/[a-z0-9-]+/(?:SKILL\.md|agents/openai\.yaml)"
                    r"|docs/[a-z0-9_-]+\.md|(?:tools|tests)/[a-z0-9_-]+\.py)")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git(root, *args):
    # Keep repository overrides, hooks and interactive credential prompts out
    # of scheduled jobs. A failed command never triggers a different strategy.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="Never", GIT_NO_REPLACE_OBJECTS="1")
    result = subprocess.run(
        ["git", "-c", "core.hooksPath=" + os.devnull, "-c", "credential.helper=",
         "-c", "core.fsmonitor=false", "-c", "submodule.recurse=false",
         "-c", "fetch.negotiationAlgorithm=noop", *args],
        cwd=root, env=env, capture_output=True, timeout=60)
    require(result.returncode == 0, f"Git {args[0]} failed. Check the clone, permissions and connection.")
    return result.stdout.decode("utf-8").rstrip("\n")


def successful_head():
    with urlopen(RUNS, timeout=12) as response:
        runs = json.load(response)["workflow_runs"]
    require(runs, "No published workspace check found.")
    run = runs[0]
    require(run["head_repository"]["full_name"] == REPO and run["head_branch"] == "main"
            and run["path"] == ".github/workflows/check.yml" and run["event"] == "push"
            and run["status"] == "completed" and run["conclusion"] == "success"
            and re.fullmatch("[0-9a-f]{40}", run["head_sha"]),
            "Latest main check is pending, missing or unsuccessful. Try again later.")
    return run["head_sha"]


def fetch(root):
    git(root, "fetch", "--no-tags", "--no-recurse-submodules", "origin",
        "refs/heads/main:refs/remotes/origin/main")
    return git(root, "rev-parse", "refs/remotes/origin/main")


def ordinary(path, *, folder=False):
    """Reject symbolic links, junctions, hard-linked files and special files."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    require(not getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
            and (stat.S_ISDIR(info.st_mode) if folder else
                 stat.S_ISREG(info.st_mode) and info.st_nlink == 1),
            "Unexpected link or file type. Inspect the installation locally.")
    return True


def tree(root, revision):
    files = {}
    for entry in git(root, "ls-tree", "-rz", revision).rstrip("\0").split("\0"):
        metadata, name = entry.split("\t", 1)
        mode, kind, oid = metadata.split()
        require(mode == "100644" and kind == "blob" and
                (name in ROOT_FILES or PUBLIC.fullmatch(name)),
                "This version changes a protected path or file type. Review manually.")
        files[name] = oid
    manifest = json.loads(git(root, "show", revision + ":framework.json"))
    # The earliest public clones predate the standalone installation prompt.
    require(manifest["format_version"] == 1 and ROOT_FILES - {"INSTALL_PROMPT.txt"} <= files.keys()
            and sorted(manifest["distribution"]) == sorted(files),
            "Unexpected distribution layout. Review manually.")
    return files


def clean_tree(root, head):
    files = tree(root, head)
    require(not any((root / ".git" / name).exists() for name in
                    ("MERGE_HEAD", "REBASE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD",
                     "rebase-merge", "rebase-apply", "sequencer", "index.lock")),
            "Another Git operation is in progress.")
    require(all(line.startswith("H ") for line in git(root, "ls-files", "-v").splitlines()),
            "Review hidden, sparse or unmerged index entries first.")
    require(not git(root, "status", "--porcelain", "--untracked-files=no"),
            "Tracked files have local changes. Preserve them before updating.")
    # Also catch changes hidden by Git's stat cache or normalization filters.
    for name, oid in files.items():
        path = root / name
        for folder in reversed(path.relative_to(root).parents):
            require(ordinary(root / folder, folder=True), "Missing framework folder.")
        require(ordinary(path), "Missing framework file.")
        content = path.read_bytes().replace(b"\r\n", b"\n")
        header = f"blob {len(content)}\0".encode()
        require(hashlib.sha1(header + content).hexdigest() == oid,
                f"Local changes in {name}. Keep them and review before updating.")
    return files


def advance(root, *, rollback=False):
    head = git(root, "rev-parse", "HEAD")
    current = clean_tree(root, head)
    if rollback:
        target = git(root, "rev-parse", "--verify", PREVIOUS + "^{commit}")
        git(root, "merge-base", "--is-ancestor", target, head)
    else:
        verified = successful_head()
        target = fetch(root)
        require(target == verified, "GitHub checks do not match the current tip. Try again later.")
        if target == head:
            return f"Already current at {head[:12]}."
        git(root, "merge-base", "--is-ancestor", head, target)

    incoming = tree(root, target)
    for name in incoming.keys() - current.keys():
        path = root
        for part in name.split("/")[:-1]:
            path /= part
            ordinary(path, folder=True)
        require(not ordinary(root / name), f"Existing local file at {name}. Review manually.")
    require(git(root, "rev-parse", "HEAD") == head and
            git(root, "branch", "--show-current") == "main",
            "Checkout changed during verification.")
    if rollback:
        git(root, "checkout", "--detach", "--no-overwrite-ignore", target)
    else:
        git(root, "merge", "--ff-only", "--no-overwrite-ignore", target)
        git(root, "update-ref", PREVIOUS, head)
    require(git(root, "rev-parse", "HEAD") == target, "Check the resulting Git revision manually.")
    clean_tree(root, target)
    change = "Restored (detached, updates off)" if rollback else "Updated"
    return f"{change} from {head[:12]} to {target[:12]}. Reopen Codex to reload skills."


def run(root, action):
    meta = root / ".git"
    require(ordinary(meta, folder=True), "Use a standalone Git clone. See docs/updates.md.")
    enabled = meta / "pe-auto-enabled"
    runner = meta / "pe-updater.py"
    stamp = meta / "pe-last-check"
    lock = meta / "pe-update.lock"
    active = ordinary(enabled) and enabled.read_bytes() == b"enabled\n"
    if action == "status":
        last = (datetime.fromtimestamp(stamp.stat().st_mtime, timezone.utc).isoformat()
                if ordinary(stamp) else "none")
        return (f"Automatic checks {'on' if active else 'off'}. Last successful check {last}. "
                f"Revision {git(root, 'rev-parse', '--short', 'HEAD')}.")
    if action == "check":
        if not active:
            return "Automatic checks off."
        if ordinary(stamp) and 0 <= time.time() - stamp.stat().st_mtime < 900:
            return "Checked recently."
    require(action in ("check", "enable", "disable", "now", "rollback"), "Unknown action.")
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise ValueError("Update lock present. Check for a running update first.") from None
    try:
        if action in ("disable", "rollback"):
            if ordinary(enabled):
                enabled.unlink()
            if action == "disable":
                return "Automatic checks off. Remove any separate scheduler entry."
        if action == "check" and not ordinary(enabled):
            return "Automatic checks off."
        require(Path(git(root, "rev-parse", "--show-toplevel")).resolve() == root.resolve()
                and git(root, "branch", "--show-current") == "main",
                "Use the root of a standalone clone on main.")
        require(git(root, "remote", "get-url", "--all", "origin") in (ORIGIN, ORIGIN[:-4]),
                "Expected the official GitHub HTTPS origin.")
        if action == "enable":
            clean_tree(root, git(root, "rev-parse", "HEAD"))
            code = (root / "tools/update.py").read_bytes()
            if not ordinary(runner):
                with runner.open("xb") as stream:
                    stream.write(code)
            require(runner.read_bytes() == code,
                    "Pinned helper differs. Review both versions before replacing it.")
            if not ordinary(enabled):
                with enabled.open("xb") as stream:
                    stream.write(b"enabled\n")
            require(enabled.read_bytes() == b"enabled\n", "Unexpected opt-in marker.")
            return "Enabled. Use the pinned .git/pe-updater.py for automatic checks."
        if action == "rollback":
            return advance(root, rollback=True)
        ordinary(stamp)
        message = advance(root)
        stamp.touch()
        return message
    finally:
        lock.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("enable", "disable", "status", "check", "now", "rollback"))
    parser.add_argument("--root", type=Path, help="Existing official clone to upgrade once with now")
    args = parser.parse_args()
    if args.root and args.action != "now":
        parser.error("--root is only supported for a one-time update with now")
    try:
        print(run((args.root or Path(__file__).absolute().parents[1]).absolute(), args.action))
    except (KeyError, TypeError, ValueError, OSError, subprocess.TimeoutExpired) as error:
        sys.exit(f"Update stopped. {error} See docs/updates.md.")
