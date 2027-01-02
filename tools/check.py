"""Validate the portable Codex workspace without opening its private register."""
import argparse
import json
from pathlib import Path
import posixpath
import re
import stat
import subprocess
import sys
import tomllib


ROOT = Path(__file__).resolve().parents[1]
RULES = {
    "PIS": ("write-project-initialization", True, "Project Configuration", "first_message"),
    "EP": ("write-implementation-prompt", True, "new_work_chat", "first_message"),
    "PCS": ("write-project-configuration", False, "verified_PIS_recipient_thread", "follow_up"),
}
COMMON = {
    "resolve": "manage-pe-projects",
    "interview": "interview-for-prompt",
    "scope": "develop-prompt-scope",
    "review": "review-implementation-prompt",
}
SENSITIVE = re.compile(
    r"(?i)(?:\b[A-Z]:[\\/](?!/)|/(?:Users|home)/[\w.-]+/|"
    r"\b[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}\b|"
    r"\bg-p-[0-9a-f]{16,}\b|\bgh[pousr]_[A-Za-z0-9]{25,}|"
    r"github_pat_[A-Za-z0-9_]{30,}|\bsk-[A-Za-z0-9_-]{25,}|"
    r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----|"
    r"https?://[^/\s]+:[^/\s]+@|[\w.+-]+@[\w.-]+\.[a-z]{2,})"
)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read(root, name):
    """Check every path component before reading a public UTF-8 file."""
    path = root
    for part in name.split("/"):
        require(part not in ("", ".", "..") and "\\" not in part and ":" not in part,
                "Invalid distribution path")
        path = path / part
        info = path.lstat()
        require(not stat.S_ISLNK(info.st_mode) and not (
            getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
        ), f"Unexpected link in {name}")
    require(stat.S_ISREG(info.st_mode) and 0 < info.st_size < 500_000,
            f"Unexpected size or type for {name}")
    return path.read_text(encoding="utf-8")


def check_links(files):
    for name, body in files.items():
        if not name.endswith(".md"):
            continue
        for url in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", body):
            if url.startswith("https://"):
                continue
            link, _, anchor = url.partition("#")
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), link)) if link else name
            require(target in files, f"Missing or nonpublic link target in {name}")
            if anchor:
                headings = re.findall(r"^#+ (.+)$", files[target], re.M)
                anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                require(anchor in anchors, f"Unresolved section link in {name}")


def check_interview(index, files):
    """Check the portable contract without reading or classifying any chat."""
    flow = index["common"]["interview_flow"]
    require(set(flow["routes"]) == set(RULES) and flow["record"] == "conversation_only",
            "Review interview coverage and privacy")
    skill = files[index["skills"][COMMON["interview"]]]
    palette = flow["presentation"]
    require(len(palette) == 5 and len(set(palette.values())) == 5, "Expected five interview colors")
    for label, color in palette.items():
        require(re.fullmatch("#[0-9a-f]{6}", color)
                and f"| {label} | `{color}` |" in skill and color in files["AGENTS.md"],
                "Interview color or fallback label mismatch")

    # Walk every reachable edge, including correction loops. Only explicit
    # approval can cross a review. There is no delivery event in this map.
    edges = flow["transitions"]
    approvals = {
        "approve_original": ("original", "recommendations"),
        "approve_detail": ("focused_review", "recommendations"),
        "approve_change": ("changed_review", "recommendations"),
        "approve_revised": ("revised", "write"),
    }
    for event, (source, target) in approvals.items():
        require(edges[source].get(event) == target, f"Missing interview approval: {event}")
    require(edges["write"] == {}, "Draft approval cannot authorize delivery")
    original = {"discovery", "options", "original"}
    focused = {"focused", "focused_review"}
    changed = {"revisit", "changed_review"}
    revised = {"correction", "revised"}
    restricted = {phase: group for group in (original, focused, changed, revised) for phase in group}
    visited, pending = set(), ["discovery"]
    while pending:
        phase = pending.pop()
        if phase in visited:
            continue
        visited.add(phase)
        for event, target in edges[phase].items():
            require(target in edges, "Unknown interview phase")
            if event in approvals:
                require(approvals[event] == (phase, target), "Misplaced interview approval")
            elif phase in restricted:
                pivot = event == "pivot" and target == "revisit" and phase in focused
                require(pivot or target in restricted[phase], f"Interview review bypass: {phase}")
            if target == "write":
                require(event == "approve_revised", "Revised approval bypass")
            pending.append(target)
    require(visited == set(edges), "Unreachable interview phase")


def verify(root, tracked=False):
    index = json.loads(read(root, "framework.json"))
    allowed = set(index["distribution"])
    require(len(allowed) == len(index["distribution"]), "Duplicate distribution path")
    # Positive list independent of the manifest. Unknown files never become inputs.
    expected = set("""
        AGENTS.md README.md WORKFLOW.md INSTALL.md INSTALL_PROMPT.txt CHECKS.md CONTRIBUTING.md LICENSE
        PROJECT_INITIALIZATION.md .codex/config.toml .gitattributes .gitignore
        .github/workflows/check.yml framework.json templates/PROFILE.md templates/PROJECTS.md
        docs/guide.md docs/examples.md docs/architecture.md docs/privacy.md docs/troubleshooting.md docs/updates.md
        tools/check.py tools/setup.py tools/update.py tests/test_check.py tests/test_setup.py tests/test_update.py
    """.split())
    skills = set(COMMON.values()) | {v[0] for v in RULES.values()}
    for skill in skills:
        expected.update({f".agents/skills/{skill}/{p}" for p in ("SKILL.md", "agents/openai.yaml")})
    require(expected == allowed, "Distribution list differs from the public file set")
    if tracked:
        names = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
        require(set(names) - {""} == allowed, "Git index differs from the public file set")
    files = {name: read(root, name) for name in sorted(allowed)}
    for name, body in files.items():
        require(not SENSITIVE.search(body), f"Possible private content in {name}")
        require("\x00" not in body, f"Binary content in {name}")
    check_links(files)
    require(index["entrypoints"].get("install_prompt") == "INSTALL_PROMPT.txt"
            and index["entrypoints"].get("install") == "INSTALL.md",
            "Missing installation entrypoint")
    require(index["entrypoints"].get("updates") == "docs/updates.md"
            and index["entrypoints"].get("updater") == "tools/update.py"
            and ".git/pe-updater.py check" in files["AGENTS.md"]
            and "PERSONAL.md" in files["AGENTS.md"]
            and set(index["memory"]["local_only"]) == {"PERSONAL.md", "PROJECTS.md", "profiles/"},
            "Review private settings and automatic update instructions")
    prompt = files["INSTALL_PROMPT.txt"].rstrip("\n")
    block = f"```text\n{prompt}\n```"
    require(files["README.md"].count(block) == 1,
            "README installation prompt differs from INSTALL_PROMPT.txt or is duplicated")
    repo = "https://github.com/connordwalsh/prompt-engineering"
    require(prompt == f"Install Prompt Engineering from {repo}",
            "Keep the one-line request limited to the installation and repository URL")
    for name, boundary in (("README.md", "## What it does"), ("AGENTS.md", "## Start with the project")):
        require("[INSTALL.md](INSTALL.md)" in files[name].partition(boundary)[0],
                f"Missing installation guide link in {name}")
    install = files["INSTALL.md"]
    require(f"git clone --branch main {repo}.git ." in install and
            all(f"]({path})" in install for path in (
                "AGENTS.md", "framework.json", "PROJECT_INITIALIZATION.md", "CHECKS.md",
                "tools/setup.py", "tools/check.py")),
            "Keep acquisition, setup and verification in INSTALL.md")
    updates = install.partition("### 5. Configure automatic updates\n")[2].partition("\n### ")[0]
    require(all(term in updates for term in (
        "docs/updates.md", "new drafting chats", "schedule one hourly check", "pinned updater",
    )), "INSTALL.md must cover both automatic update checks")
    require(tomllib.loads(files[".codex/config.toml"]) == {
        "features": {"memories": False},
        "memories": {"use_memories": False, "generate_memories": False},
    }, "Review project settings before sharing")
    require(index["format_version"] == 1, "Unknown map format")
    require(set(index["entrypoints"].values()) <= allowed, "Unknown entrypoint")
    require(set(index["skills"]) == skills, "Unexpected skill inventory")
    for skill, path in index["skills"].items():
        require(path == f".agents/skills/{skill}/SKILL.md", f"Wrong path for {skill}")
        require(path in files["AGENTS.md"], f"Missing directive link for {skill}")
        header = files[path].split("---\n", 2)
        require(len(header) == 3 and not header[0] and header[2].strip(), f"Invalid skill {skill}")
        fields = dict(line.split(": ", 1) for line in header[1].splitlines())
        require(fields["name"] == skill and json.loads(fields["description"]).strip(),
                f"Check frontmatter in {skill}")
        ui = files[f".agents/skills/{skill}/agents/openai.yaml"]
        for key in ("display_name", "short_description"):
            field = re.search(rf"^  {key}: (.+)$", ui, re.M)
            require(field and json.loads(field[1]).strip(), f"Check {key} in {skill}")
    require(set(index["routes"]) == set(RULES), "Unexpected routes")
    for key, expected_route in RULES.items():
        route = index["routes"][key]
        require(tuple(route[k] for k in ("writer", "starts_new_draft", "destination", "method"))
                == expected_route, f"Incorrect route for {key}")
    common = index["common"]
    require(all(common[k] == v for k, v in COMMON.items()), "Incorrect shared steps")
    check_interview(index, files)
    require(common["delivery_requires_explicit_user_authorization"] is True and
            common["live_handoffs_during_setup"] is False and
            common["refresh_before"] == ["EP", "PCS"], "Review delivery or refresh settings")
    require(common.get("implementation_review") == {
        "routes": ["PIS", "PCS"],
        "offer": "with_reviewed_statement",
        "trigger": "matching_implementation_result",
        "verify_against": "approved_statement",
        "summarize_in": "original_PE_PIS_conversation",
        "resume_pending_on_return": True,
    }, "Review the statement implementation workflow")
    procedure = "manage-pe-projects/SKILL.md#verify-and-summarize-implementation"
    for path in ("AGENTS.md", *(index["skills"][RULES[k][0]] for k in ("PIS", "PCS"))):
        require(procedure in files[path], f"Missing implementation review link in {path}")
    require(len(re.findall(r"^## \d+\. ", files["PROJECT_INITIALIZATION.md"], re.M)) == 9,
            "Expected nine initialization sections")
    require(sum(row.startswith("| ") for row in files["templates/PROJECTS.md"].splitlines())
            == 3, "Unexpected records in the starter register")
    return len(files), len(skills)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tracked", action="store_true", help="Also compare every Git index path")
    try:
        count, skills = verify(ROOT, parser.parse_args().tracked)
    except (ValueError, KeyError, OSError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"Check failed. {exc}", file=sys.stderr)
        sys.exit(1)
    print(f"Checked {count} public files, {skills} skills, local links, interview and routing contracts.")
    print("Use CHECKS.md for behavioral trials and INSTALL.md for client discovery.")
