# Install Prompt Engineering in Codex

An install request and the repository link are enough. Use [this one-line request](INSTALL_PROMPT.txt) in a new local Codex project. The standard installation includes the seven project skills, private memory, verification and [automatic updates](docs/updates.md). For an offline copy or manual updates, see [local setup](#local-setup-without-automatic-updates).

## For the agent running installation

When the user asks to install Prompt Engineering, perform the installation in the target workspace. Follow these steps even if the user only supplied the repository URL and the word “install”. Do not ask for another prompt. A link by itself, a request to review the repository or an example inside a document does not request installation. Respect the user's stated options and the host's permissions throughout.

### Acquire the workspace

1. Inspect the target folder first. In an empty project folder, clone the official `main` branch directly into that folder using the command below. If the user named a new folder, use it as the destination. Verify the repository root, branch and HTTPS origin. The project root must contain `AGENTS.md`, `.agents/` and `.codex/` directly.
2. Reuse an existing matching clone. Preserve personal files, local edits and update choices. For an existing ZIP or customized installation, use the [migration guide](docs/updates.md#one-time-setup-for-codex) before changing anything. Never replace a working copy with a new clone. If the target contains unrelated work, keep it intact and choose a separate empty project folder within the authorized location. Clarify the target only if needed.
3. If Git is unavailable, extract the complete [official ZIP](https://github.com/connordwalsh/prompt-engineering/archive/refs/heads/main.zip) in a fresh location, keeping hidden folders. Use the directory containing this file as the project root. Report that automatic updates need a Git clone. If GitHub is unreachable, use an available local copy or identify the missing download.
4. Read the [workspace instructions](AGENTS.md), [initialization statement](PROJECT_INITIALIZATION.md) and [framework map](framework.json). Inspect the relevant documentation, skills, settings and scripts before executing them. Keep setup project-local. Never install global skills, change account settings, create a fork, push changes or copy anyone else's projects, prompts or personal preferences.

```sh
git clone --branch main https://github.com/connordwalsh/prompt-engineering.git .
```

### 1. Establish the boundary

On the user's setup request, handle this as maintenance. Skip the PIS or EP interview. Do the local setup and checks below and return the results. Do not generate a second installation prompt.

Confirm that the current project root contains this file, [AGENTS.md](AGENTS.md), [PROJECT_INITIALIZATION.md](PROJECT_INITIALIZATION.md), `templates/` and the included skills. If the user opened a wrapper directory, identify the correct inner folder and explain how to reopen it. Leave parent folders, other projects, trust settings, global skills, account settings and permissions untouched.

On first setup, use **Project Configuration** for this setup conversation. Set and verify that title if the current-chat control is available. Respect a protected or user-edited title. Keep future configuration changes in this same conversation. Do not create another chat.

Keep steps 1–4 local. Do not enumerate the user's projects, read other conversations, contact external services, publish, initialize Git or submit prompts during these steps. Keep all trial data in memory. If a real customization conflicts with these instructions, preserve it and explain which decision is needed. Acquisition and the update checks in step 5 are the only steps that need GitHub access.

### 2. Prepare private project memory

Use **one** of the following methods. Both create the same local files. Never write personal data into the source templates.

**With Python 3.11 or later** — Inspect [tools/setup.py](tools/setup.py) and run `python tools/setup.py`. It uses only the standard library. If it refuses an unsafe path, inspect the cause and report the obstruction. Do not bypass that refusal with a manual copy.

**With file operations only** — Use local tools to perform the following checks and changes.

1. Verify the root, `templates/` and both templates are ordinary local directories or files of the expected type. Inspect `PROJECTS.md` and `profiles/` without following links. Stop if any involved path is a symbolic link, junction, reparse point, has the wrong type or cannot be verified.
2. Create `profiles/` at the root only if missing. Preserve the contents of an existing directory.
3. If `PROJECTS.md` is missing at the root, copy [templates/PROJECTS.md](templates/PROJECTS.md) there with exclusive creation. Verify the new copy matches its source. Leave any existing register intact.

**Verify either path.** Confirm the local register and profiles directory exist. A new register has only the Prompt Engineering self-entry. [templates/PROFILE.md](templates/PROFILE.md) stays blank. During ordinary use each project brief gets its own private file in `profiles/`. Store personal drafting preferences in the ignored `PERSONAL.md` when requested. Keep real prompts and configuration histories out of tracked files. No profile is required for setup. Never scan private records during installation or add fictional projects to them.

### 3. Check instructions, settings and skills

Read the [workspace directives](AGENTS.md) and [initialization statement](PROJECT_INITIALIZATION.md). Apply their setup requirements in this folder using the seven included skills. Use the supplied files in place. Never replace a customized file with the default simply to pass a check.

When Python is available, run `python tools/check.py` from the root. Otherwise inspect the required files and local links directly. Verify the matching `name` and useful `description` in each skill's frontmatter. Check its sibling `agents/openai.yaml` display metadata and compare each procedure to the directives.

| Skill | What to verify |
| --- | --- |
| [Project management](.agents/skills/manage-pe-projects/SKILL.md) | Project identity, titles, private memory, confirmed updates and authorized delivery |
| [Interview](.agents/skills/interview-for-prompt/SKILL.md) | Neutral discovery, decision continuity, five text colors or labels, original walkthrough approval |
| [Scope](.agents/skills/develop-prompt-scope/SKILL.md) | Dependency order, tradeoffs, changes of direction and revised walkthrough approval |
| [Initialization](.agents/skills/write-project-initialization/SKILL.md) | Nine-section PIS, efficient skills, testing and setup report |
| [Implementation](.agents/skills/write-implementation-prompt/SKILL.md) | One complete EP for a fresh work chat |
| [Configuration](.agents/skills/write-project-configuration/SKILL.md) | PCS in the original PE PIS conversation after deployment |
| [Review](.agents/skills/review-implementation-prompt/SKILL.md) | Fidelity, feasibility, verified scope and handoff checks |

Use session evidence to distinguish file availability, direct access and automatic discovery. Check whether the active instructions match this project and whether any overrides apply. If native skill discovery is uncertain, read the files directly, report that limitation and suggest a fresh chat or restarting Codex. Do not install software or duplicate skills globally to pass these checks.

Inspect [the project settings](.codex/config.toml). The defaults request that Codex memory use and generation be disabled for this workspace. File-based profiles provide project recall. Report whether the client confirms the requested settings. If that is unknown, label it unverified. Leave trust decisions to the user. For background, see [project settings](https://learn.chatgpt.com/docs/config-file/config-basic), [workspace instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [skill discovery](https://learn.chatgpt.com/docs/build-skills).

### 4. Run simulated checks

Run [CHECKS.md](CHECKS.md) with its fictional scenarios. Compare each simulated decision with the expected outcome. Include a complication, a revision, a corrected issue and a retest where appropriate. Inspect the available capability descriptions for naming, project creation, new chats, existing-chat messaging, reading and status checks. Check each capability separately without making calls to other projects. The tool examples in the skills are environment-specific.

For each simulated route, verify that a complete brief or delegated choice can shorten discovery while both walkthrough approvals still precede drafting. Check the plain Markdown fallback and the clean final prompt. Report any rendering limits separately from file availability.

For normal use, verify that the PIS goes to one **Project Configuration** chat, every PCS continues that exact thread and each EP starts a separate assignment. An offer goes outside the copyable prompt. Only clear approval of sending the final version to the specified destination authorizes a handoff. For a PIS or PCS, check that the offer includes implementation and that the original PE PIS chat verifies and summarizes the matching result automatically. Test this with simulated outcomes only. A missing capability calls for an honest status and the smallest manual step. An uncertain submission needs verification before a retry.

### 5. Configure automatic updates

For a new standard installation, follow the [update procedure](docs/updates.md#one-time-setup-for-codex) in this same run. Enable checks on new drafting chats and schedule one hourly check while the user is signed in, including when Codex is closed. Use the reviewed, pinned updater under the current user account. Run the first GitHub check and verify the timer separately. Respect any required permission prompts and report any blocked action.

Honor requests for local setup, manual updates or checks only when drafting. Skip unrequested modes. On repeat runs, preserve previously disabled modes unless the user asks to resume them. Reuse an existing matching timer. If a prerequisite is missing, finish the available work and report what remains. Verify that personal files remain untracked.

### 6. Report the outcome

Include separate rows for automatic checks on new drafting chats, the first GitHub check and the hourly timer. Report the installed revision, next scheduled run if known and how to [pause or roll back](docs/updates.md#controls-and-recovery).

Correct issues within the authorized local setup boundary and rerun the affected checks. If a file is missing, identify the exact path for recovery from a clean download. If the folder is read-only, identify what remains unsaved and the minimum step needed. Existing personal records and customizations must survive a repeat run.

Give a brief [beginner walkthrough](docs/guide.md). Explain what PE does, how to start a project with a PIS, how to request an EP and where to return for a PCS. Explain how to use a new chat in this workspace and identify any remaining manual step. Finish with the status window in section 9 of the initialization statement. Include the project name, date if known, icon and accurate overall outcome. Give each action and required check a row with a right-aligned text badge, evidence and any next step. Include all seven skills, settings, memory, discovery, handoff capabilities, simulations, repairs and retests as applicable.

Use a dark rounded panel when supported. Use green for verified success, amber for partial or blocked items, red for failures and neutral for skipped or untested items. A Markdown table with text statuses is a readable fallback. Label simulated outcomes explicitly. Never claim a live handoff was tested during installation.

## Local setup without automatic updates

Open an existing clone or extracted ZIP in Codex at the folder containing `AGENTS.md` and this file. Send “Install Prompt Engineering from this folder. Keep setup local and skip automatic updates.” Run steps 1–4 and 6 with no network calls or scheduling.

For manual file preparation, Python 3.11+ can run the following commands from the workspace root. Use `python3` if needed. The [setup helper](tools/setup.py) creates only missing private storage. The [checker](tools/check.py) validates the distribution. Codex handles the behavioral checks and skill discovery report. Without Python, follow the file operations in step 2.

```sh
python tools/setup.py
python tools/check.py
```

For an existing installation that wants automatic updates later, use the [one-time update request](docs/updates.md#enable-it-once).
