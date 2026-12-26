# Install Prompt Engineering in Codex

**Starting with an empty folder?** [Copy the full installation prompt](INSTALL_PROMPT.txt) into Codex. It includes setup, automatic updates when drafting and an hourly check while signed in. No second prompt is needed. Omit section 7 to skip automatic updates.

**Updating an existing installation?** Use the [one-time update prompt](docs/updates.md#enable-it-once). Keep the original workspace and its private files.

## Local setup without automatic updates

1. Clone the repository with `git clone https://github.com/connordwalsh/prompt-engineering.git` or extract the entire [ZIP](https://github.com/connordwalsh/prompt-engineering/archive/refs/heads/main.zip) into a new, private folder. Keep the `.agents` and `.codex` directories. Use the folder containing **this file**, `AGENTS.md` and `templates/` as your local project in Codex.
2. Review the project instructions and local settings. Start one chat in this project and send the message below.

   > Run INSTALL.md for this Prompt Engineering workspace. Keep setup local, verify all seven skills, run only simulated handoffs and show the setup report.

3. Read the report. Open a **new** chat in the same project and try “Set up a Family Cookbook project for family recipes and stories.” Expect a question about your goal. You can stop after that check. The [user guide](docs/guide.md) covers real projects.

Codex can perform local setup using file operations alone. Automatic updates require Git, Python 3.11+ and access to GitHub. If you prefer to prepare the private files yourself first, run the following commands from the repository root with Python 3.11 or later. Use `python3` if that is your local command.

```sh
python tools/setup.py
python tools/check.py
```

The [setup helper](tools/setup.py) creates only a missing private register and profiles directory. The [repository check](tools/check.py) validates the distribution. Use the setup chat for the behavioral checks and skill discovery report. Repeating setup preserves existing local records.

## For the agent running installation

### 1. Establish the boundary

On the user's setup request, handle this as maintenance. Skip the PIS or EP interview. Do the local setup and checks below and return the results. Do not generate a second installation prompt.

Confirm that the current project root contains this file, [AGENTS.md](AGENTS.md), [PROJECT_INITIALIZATION.md](PROJECT_INITIALIZATION.md), `templates/` and the included skills. If the user opened a wrapper directory, identify the correct inner folder and explain how to reopen it. Leave parent folders, other projects, trust settings, global skills, account settings and permissions untouched.

On first setup, use **Project Configuration** for this setup conversation. Set and verify that title if the current-chat control is available. Respect a protected or user-edited title. Keep future configuration changes in this same conversation. Do not create another chat.

Keep steps 1–4 local. Do not enumerate the user's projects, read other conversations, contact external services, publish, initialize Git or submit prompts during these steps. Keep all trial data in memory. If a real customization conflicts with these instructions, preserve it and explain which decision is needed. The full installation prompt separately authorizes fetching the official repository before setup and configuring updates in step 5.

### 2. Prepare private project memory

Use **one** of the following methods. Both create the same local files. Never write personal data into the source templates.

**With Python 3.11 or later** — Inspect [tools/setup.py](tools/setup.py) and run `python tools/setup.py`. It uses only the standard library. If it refuses an unsafe path, inspect the cause and report the obstruction. Do not bypass that refusal with a manual copy.

**With file operations only** — Use local tools to perform the following checks and changes.

1. Verify the root, `templates/` and both templates are ordinary local directories or files of the expected type. Inspect `PROJECTS.md` and `profiles/` without following links. Stop if any involved path is a symbolic link, junction, reparse point, has the wrong type or cannot be verified.
2. Create `profiles/` at the root only if missing. Preserve the contents of an existing directory.
3. If `PROJECTS.md` is missing at the root, copy [templates/PROJECTS.md](templates/PROJECTS.md) there with exclusive creation. Verify the new copy matches its source. Leave any existing register intact.

**Verify either path.** Confirm the local register and profiles directory exist. A new register has only the Prompt Engineering self-entry. [templates/PROFILE.md](templates/PROFILE.md) stays blank. During ordinary use each project brief gets its own private file in `profiles/`. No profile is required for setup. Never scan private records during installation or add fictional projects to them.

### 3. Check instructions, settings and skills

Read the [workspace directives](AGENTS.md) and [initialization statement](PROJECT_INITIALIZATION.md). Apply their setup requirements in this folder using the seven included skills. Use the supplied files in place. Never replace a customized file with the default simply to pass a check.

When Python is available, run `python tools/check.py` from the root. Otherwise inspect the required files and local links directly. Verify the matching `name` and useful `description` in each skill's frontmatter. Check its sibling `agents/openai.yaml` display metadata and compare each procedure to the directives.

| Skill | What to verify |
| --- | --- |
| [Project management](.agents/skills/manage-pe-projects/SKILL.md) | Project identity, titles, private memory, confirmed updates and authorized delivery |
| [Interview](.agents/skills/interview-for-prompt/SKILL.md) | Clear and ambiguous openings, deeper questions, tradeoffs and recap |
| [Scope](.agents/skills/develop-prompt-scope/SKILL.md) | Concrete goals, complications, decisions and completion criteria |
| [Initialization](.agents/skills/write-project-initialization/SKILL.md) | Nine-section PIS, efficient skills, testing and setup report |
| [Implementation](.agents/skills/write-implementation-prompt/SKILL.md) | One complete EP for a fresh work chat |
| [Configuration](.agents/skills/write-project-configuration/SKILL.md) | PCS in the original PE PIS conversation after deployment |
| [Review](.agents/skills/review-implementation-prompt/SKILL.md) | Fidelity, feasibility, verified scope and handoff checks |

Use session evidence to distinguish file availability, direct access and automatic discovery. Check whether the active instructions match this project and whether any overrides apply. If native skill discovery is uncertain, read the files directly, report that limitation and suggest a fresh chat or restarting Codex. Do not install software or duplicate skills globally to pass these checks.

Inspect [the project settings](.codex/config.toml). The defaults request that Codex memory use and generation be disabled for this workspace. File-based profiles provide project recall. Report whether the client confirms the requested settings. If that is unknown, label it unverified. Leave trust decisions to the user. For background, see [project settings](https://learn.chatgpt.com/docs/config-file/config-basic), [workspace instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [skill discovery](https://learn.chatgpt.com/docs/build-skills).

### 4. Run simulated checks

Run [CHECKS.md](CHECKS.md) with its fictional scenarios. Compare each simulated decision with the expected outcome. Include a complication, a revision, a corrected issue and a retest where appropriate. Inspect the available capability descriptions for naming, project creation, new chats, existing-chat messaging, reading and status checks. Check each capability separately without making calls to other projects. The tool examples in the skills are environment-specific.

For normal use, verify that the PIS goes to one **Project Configuration** chat, every PCS continues that exact thread and each EP starts a separate assignment. An offer goes outside the copyable prompt. Only clear approval of sending the final version to the specified destination authorizes a handoff. A missing capability calls for an honest status and the smallest manual step. An uncertain submission needs verification before a retry.

### 5. Configure automatic updates

When the user sends the [full installation prompt](INSTALL_PROMPT.txt) with section 7 intact, follow the [update procedure](docs/updates.md#one-time-setup-for-codex) now. Their message authorizes both checks. Do not request a second prompt or confirmation. Use the pinned helper to check GitHub, enable checks for new drafting chats and register one hourly timer under the current account. Respect host permission controls. Verify each result independently.

Follow the user's actual request if they omitted or changed that section. For local-only setup, leave update settings alone and skip network calls and scheduling. On repeat runs, preserve previously disabled modes unless the user asks to resume them. Never duplicate a timer. If a prerequisite is missing, finish the available work and report what remains. Keep personal preferences in the ignored `PERSONAL.md` and verify that personal files remain untracked.

### 6. Report the outcome

Include separate rows for automatic checks on new drafting chats, the first GitHub check and the hourly timer. Report the installed revision, next scheduled run if known and how to [pause or roll back](docs/updates.md#controls-and-recovery).

Correct issues within the authorized local setup boundary and rerun the affected checks. If a file is missing, identify the exact path for recovery from a clean download. If the folder is read-only, identify what remains unsaved and the minimum step needed. Existing personal records and customizations must survive a repeat run.

Summarize what is ready, outstanding steps and how to start a new chat. Finish with the status window in section 9 of the initialization statement. Include the project name, date if known, icon and accurate overall outcome. Give each action and required check a row with a right-aligned text badge, evidence and any next step. Include all seven skills, settings, memory, discovery, handoff capabilities, simulations, repairs and retests as applicable.

Use a dark rounded panel when supported. Use green for verified success, amber for partial or blocked items, red for failures and neutral for skipped or untested items. A Markdown table with text statuses is a readable fallback. Label simulated outcomes explicitly. Never claim a live handoff was tested during installation.
