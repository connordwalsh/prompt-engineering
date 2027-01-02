# Prompt Engineering for Codex

[![Check workspace](https://github.com/connordwalsh/prompt-engineering/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/connordwalsh/prompt-engineering/actions/workflows/check.yml)

**Turn a rough idea into a project your next chat can actually use.**

## Install with Codex

Open an empty folder as a local Codex project and send this one line.

```text
Install Prompt Engineering from https://github.com/connordwalsh/prompt-engineering
```

**For Codex** — When the user asks to install Prompt Engineering, follow [INSTALL.md](INSTALL.md) from acquisition through verification and the setup report. The request and repository link are enough. Skip the drafting interview. Opening or reviewing this repository alone does not start installation.

The standard installation sets up seven skills, private project memory and [automatic updates](docs/updates.md). It checks for tested updates on new drafting chats and hourly while you’re signed in. Updates require Git, Python 3.11+ and GitHub access. Your computer may ask for permission to schedule the hourly check. For manual updates, add “Skip automatic updates” to your request.

After setup, open a new chat in the same project and [try your first idea](#try-it).

[Copy the one-line request](INSTALL_PROMPT.txt) · [Local setup](INSTALL.md#local-setup-without-automatic-updates) · [Download ZIP](https://github.com/connordwalsh/prompt-engineering/archive/refs/heads/main.zip) · [Existing installations](docs/updates.md#enable-it-once) · [Agent map](framework.json)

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

Codex infers a PIS and asks about the audience or a real listing. It checks for competing interpretations, verifies what the destination can access and explores how you will judge success.

**You approve two walkthroughs.** First confirm the original vision. Then consider improvements one at a time, with costs and tradeoffs. Finally review the complete revised plan and approve it before drafting. You can speed up questions or end recommendations early. Both approvals still apply. See [the interview guide](docs/guide.md#how-an-idea-becomes-a-prompt) for the colors, decision record and plain-text fallback.

You receive **one copyable prompt**. For a PIS or PCS, PE asks whether to send the statement to **Project Configuration** for implementation. If you agree, PE follows the result and [checks and summarizes it](docs/guide.md#what-happens-when-you-say-yes) in your original PIS chat. For an EP, the offer starts a new work chat. Approving the wording alone sends nothing. Say “Just give me the prompt” to handle delivery yourself.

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
