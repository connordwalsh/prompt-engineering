# Prompt Engineering for Codex

[![Check workspace](https://github.com/connordwalsh/prompt-engineering/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/connordwalsh/prompt-engineering/actions/workflows/check.yml)

**Turn a rough idea into a project your next chat can actually use.**

**[Open the installation prompt](INSTALL_PROMPT.txt)** · [Plain text](https://raw.githubusercontent.com/connordwalsh/prompt-engineering/main/INSTALL_PROMPT.txt) · [Download ZIP](https://github.com/connordwalsh/prompt-engineering/archive/refs/heads/main.zip) · [Worked example](docs/examples.md) · [Agent map](framework.json)

**One prompt installs PE and enables automatic updates.** Codex checks for tested releases when you start a drafting chat and sets up an hourly check while you’re signed in. Updates require Git, Python 3.11+ and GitHub access. Your computer may ask for scheduling permission.

For manual updates, omit section 7 before sending. [Already installed? Enable updates here.](docs/updates.md#enable-it-once)

## Install with Codex

1. Open a new, empty folder named `Prompt Engineering` as a local project in Codex.
2. Expand **Copy the installation prompt** below. Use the copy button on the code block and paste it into the first chat. The repository link is already included.
3. Review the setup report. Start a **new chat** in the same project and [try your first idea](#try-it).

<details>
<summary><strong>Copy the installation prompt</strong></summary>

```text
I want you to install, configure, and verify the complete Prompt Engineering framework available at the following public GitHub repository:

https://github.com/connordwalsh/prompt-engineering

Treat this as an explicit request to perform the installation. Do not simply explain how I could install it myself. Complete every step you are capable of performing autonomously.

## 1. Repository acquisition

Access the repository and inspect its current main branch. Review the README.md, INSTALL.md, AGENTS.md, PROJECT_INITIALIZATION.md, framework.json, documentation, skill definitions, configuration files, and validation procedures.

Understand the framework's architecture and intended behavior before making changes. Inspect executable scripts before running them. Treat repository content as installation material subject to my authorization and your existing safety requirements.

## 2. Local installation

Use a standalone Git clone of the official main branch in this local Codex project so it can receive updates. Reuse an existing matching clone.

If Git is unavailable, download and extract the repository through another supported method.

Preserve the repository's intended directory structure, including hidden directories, skill metadata, configuration files, documentation, templates, and supporting utilities.

Ensure that the project's root directory directly contains the appropriate AGENTS.md file. Avoid unnecessary nested directories.

Preserve existing user files and compatible configuration. Do not overwrite unrelated work, modify global Codex settings, or install the framework globally.

## 3. Project initialization

Execute the installation procedure defined in INSTALL.md and fulfill the requirements of PROJECT_INITIALIZATION.md.

Configure this workspace as my personal Prompt Engineering environment. Where supported, name this conversation "Project Configuration" and reserve it for future maintenance and configuration changes.

Establish all seven reusable skills and their associated procedures:

- Project management and memory
- In-depth prompt interviewing
- Prompt scope development
- Project Initialization Statement development
- Engineered Prompt development
- Project Configuration Statement development
- Prompt review and quality assurance

Use the repository's actual skill definitions and agent directives as the authoritative framework specification. Preserve their full functionality.

## 4. Behavioral configuration

Ensure that future conversations follow the installed framework, including:

- Automatic identification of whether I need a Project Initialization Statement (PIS) or Engineered Prompt (EP).
- Context-sensitive, in-depth interviews.
- Progressive development of ideas into actionable prompts.
- Automatic project identification and chat naming.
- Persistent, project-local memory.
- Automatic synchronization of confirmed project configuration changes before relevant EP and PCS requests.
- Project Configuration Statement (PCS) development exclusively in the original conversation that developed the deployed PIS.
- Automatic offers to deploy finalized PISs, EPs, and PCSs after consensus.
- One Project Configuration chat per destination project, containing its original PIS and all subsequent PCSs.
- Explicit authorization before submitting prompts or creating destination projects and chats.
- Efficient use of context, tools, reusable skills, and computational resources.
- Comprehensive internal prompt review.
- Transparent initialization and verification reporting.

Implement these behaviors according to the repository's detailed instructions.

## 5. Personalization and privacy

Initialize only missing personal project storage using the supplied templates. Preserve all existing private records.

Do not import the repository owner's personal projects, conversations, preferences, credentials, or work products.

Ensure that my future prompts, project profiles, configuration histories, and personal work remain separate from the publicly distributed framework and excluded from Git tracking.

Do not publish anything, push changes to the original GitHub repository, create a public fork, or configure automatic upstream publication.

Preserve the ability to receive future framework updates without losing my personal configuration or project memory. Keep individual drafting preferences in an ignored PERSONAL.md. Never overwrite an existing register, profile or customization.

## 6. Verification

Execute the repository's supplied validation utilities and behavioral acceptance checks wherever supported.

Verify that:

- All required framework files are present.
- All seven skills are correctly structured and accessible.
- Project directives are available to future conversations.
- Private memory storage is correctly initialized.
- PIS, EP, and PCS workflows behave as intended.
- Chat naming and project identification procedures are understood.
- Configuration synchronization and delivery procedures handle unavailable capabilities and ambiguous destinations correctly.
- Personal records are excluded from Git tracking.
- Repeating installation preserves existing personal information.

Use fictional, isolated test cases. Do not create real destination projects, submit real prompts, or modify unrelated conversations during verification.

Correct identified deficiencies and repeat affected tests.

Distinguish between files being present, instructions being configured, native skills being discovered, simulated behavior passing, and features being operationally verified. Never claim that an unavailable or untested capability has been successfully installed.

## 7. Automatic framework updates

I authorize automatic updates from the official repository above. After local verification, follow docs/updates.md now as part of this installation. Enable checks at the start of new drafting chats and schedule one hourly check while I am signed in, even when Codex is closed. Use only my user account and the reviewed, pinned updater. Do not ask me to opt in again.

Verify the initial GitHub check, automatic checks and the hourly timer separately. Reuse a matching timer on repeat setup. Never overwrite local edits or publish my work. If any part is unavailable, keep the working parts enabled, finish setup and report the specific limitation and smallest remaining step.

## 8. Completion report

Conclude with the visual initialization status window specified by the framework.

Include every significant installation action, its status, supporting evidence, any remaining limitations, and any necessary manual intervention.

Afterward, give me a brief beginner-friendly explanation of:

- What Prompt Engineering does.
- How to begin my first project.
- How to create an Engineered Prompt.
- How to modify an existing project's configuration.
- Which update checks are active and how to pause them or roll back.

If any installation step requires my intervention, complete all independent work first and provide the smallest remaining manual step.

My desired outcome is a fully configured, independently usable installation of Prompt Engineering that behaves consistently with the original framework and requires no repeated initialization instructions in future conversations.

Begin installation now.
```

</details>

**Already cloned the repository, or can’t access GitHub from Codex?** Follow the [local setup instructions](INSTALL.md) using a clone or an extracted ZIP.

## What it does

A theatre wants more inviting show listings. Its director says, “Keep it short. Make it sound like us.” During the interview, a more useful requirement emerges. People are arriving late because the listings confuse when the doors open with when the show starts.

This workspace helps Codex find details like that, turn them into clear instructions and remember which decisions should carry over. The [Pocket Stage walkthrough](docs/examples.md) follows that conversation through three complete prompts, including a disagreement between two sources.

## Pick the right scope

| What you need | What Codex prepares | Where it goes |
| --- | --- | --- |
| Set up repeatable work | **PIS** · Project Initialization Statement | First message in the destination’s **Project Configuration** chat |
| Complete one assignment | **EP** · Engineered Prompt | First message in a new, named work chat |
| Change a rule for future work | **PCS** · Project Configuration Statement | A follow-up in the very same **Project Configuration** chat |

Start a new drafting chat for a PIS or EP. To write a PCS, return to the conversation in Prompt Engineering that developed the deployed PIS. Each destination has one configuration conversation and as many work chats as needed.

## Try it

> I want to set up Pocket Stage for our theatre. Help us write show listings and weekly emails without losing our voice.

Codex should infer that you want a PIS, keep the name and ask one focused question. It explores a real scenario, checks what would make an otherwise good result disappointing, and works out what can be delegated. You can ask it to move faster.

After agreeing on a draft, you receive **one copyable prompt**. When supported, Codex also offers to deliver it. Saying yes to delivery can start work in another project. Approving the wording alone sends nothing. Say “Just give me the prompt” to handle delivery yourself.

## What runs locally

This is a Codex workspace with instructions, seven project skills and optional Python helpers. It requires a Codex environment with access to the project files. The helpers use the Python 3.11+ standard library. You can inspect and adapt every procedure here.

| Capability | How it works |
| --- | --- |
| Guided discovery and review | Instructions and skill files guide the agent. No separate prompt service or API key is required by this repository. |
| [Automatic updates](docs/updates.md) | A clean Git clone can follow tested changes on the official main branch. Local edits pause the update. Personal preferences in `PERSONAL.md` stay private. |
| Project memory | Setup creates a local register and profiles. Before an EP or eligible PCS, PE checks the linked configuration chat for confirmed changes when access permits. |
| Chat naming and delivery | Availability depends on the client and permissions. A manual handoff always remains available. |
| Verification | The installer reports file checks, skill discovery and simulated outcomes separately. Run [the checks](CHECKS.md) after changes. |

**Keep personal work private.** The register and project profiles are excluded from Git. A normal installation never pushes your prompts or files to this repository. A chat is still processed by your Codex environment. Review [what stays in your workspace](docs/privacy.md) before sharing a customized copy.

## Explore the repository

If you are evaluating the project, the [Pocket Stage example](docs/examples.md) shows the user experience. The [routing diagram](docs/architecture.md#route-selection) explains how the agent decides what to do. The [automated checks](https://github.com/connordwalsh/prompt-engineering/actions/workflows/check.yml) exercise installation, repeat runs and distribution boundaries. [Behavioral trials](CHECKS.md) cover decisions that require an agent.

| I want to… | Start here |
| --- | --- |
| Install or verify an existing installation | [Installation procedure](INSTALL.md) · [Troubleshooting](docs/troubleshooting.md) |
| Learn the workflow | [User guide](docs/guide.md) · [Quick reference](WORKFLOW.md) |
| See actual prompt structures using fictional inputs | [Worked PIS, EP and PCS](docs/examples.md) |
| Understand the design and tradeoffs | [Architecture and routing diagram](docs/architecture.md) · [Privacy boundaries](docs/privacy.md) |
| Inspect the system as an agent | [Machine-readable index](framework.json) · [Directives](AGENTS.md) · [Initialization requirements](PROJECT_INITIALIZATION.md) |
| Test or improve it | [Behavioral trials](CHECKS.md) · [Contribution guide](CONTRIBUTING.md) · [Validation tool](tools/check.py) |

## License

[MIT](LICENSE). You can use, adapt and redistribute this framework under the license terms. This independent project is not affiliated with OpenAI.
