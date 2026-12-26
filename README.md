# Prompt Engineering for Codex

[![Check workspace](https://github.com/connordwalsh/prompt-engineering/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/connordwalsh/prompt-engineering/actions/workflows/check.yml)

**Turn a rough idea into a project your next chat can actually use.**

[Download ZIP](https://github.com/connordwalsh/prompt-engineering/archive/refs/heads/main.zip) · [Install](INSTALL.md) · [Worked example](docs/examples.md) · [Agent map](framework.json) · [MIT license](LICENSE)

A theatre wants more inviting show listings. Its director says, “Keep it short. Make it sound like us.” During the interview, a more useful requirement emerges. People are arriving late because the listings confuse when the doors open with when the show starts.

This workspace helps Codex find details like that, turn them into clear instructions and remember which decisions should carry over. The [Pocket Stage walkthrough](docs/examples.md) follows that conversation through three complete prompts, including a disagreement between two sources.

## Pick the right scope

| What you need | What Codex prepares | Where it goes |
| --- | --- | --- |
| Set up repeatable work | **PIS** · Project Initialization Statement | First message in the destination’s **Project Configuration** chat |
| Complete one assignment | **EP** · Engineered Prompt | First message in a new, named work chat |
| Change a rule for future work | **PCS** · Project Configuration Statement | A follow-up in the very same **Project Configuration** chat |

Start a new drafting chat for a PIS or EP. To write a PCS, return to the conversation in Prompt Engineering that developed the deployed PIS. Each destination has one configuration conversation and as many work chats as needed.

## Get started

1. **[Download and extract the ZIP](https://github.com/connordwalsh/prompt-engineering/archive/refs/heads/main.zip)** or clone this repository. Keep the hidden `.agents` and `.codex` folders. Open the folder containing `AGENTS.md` as its own local project in Codex.
2. Review [the instructions](AGENTS.md) and [project settings](.codex/config.toml). Start a chat in that folder and send the message below.
3. Read the setup report, then open a **new chat** in the same folder and describe an idea.

```text
Run INSTALL.md for this Prompt Engineering workspace. Keep setup local, verify all seven skills, run only simulated handoffs and show the setup report.
```

No terminal work is required for the agent-led setup. If you prefer Git, run the following command and open the resulting folder.

```sh
git clone https://github.com/connordwalsh/prompt-engineering.git
```

## Try it

> I want to set up Pocket Stage for our theatre. Help us write show listings and weekly emails without losing our voice.

Codex should infer that you want a PIS, keep the name and ask one focused question. It explores a real scenario, checks what would make an otherwise good result disappointing, and works out what can be delegated. You can ask it to move faster.

After agreeing on a draft, you receive **one copyable prompt**. When supported, Codex also offers to deliver it. Saying yes to delivery can start work in another project. Approving the wording alone sends nothing. Say “Just give me the prompt” to handle delivery yourself.

## What runs locally

This is a Codex workspace with instructions, seven project skills and optional Python helpers. It requires a Codex environment with access to the project files. The helpers use the Python 3.11+ standard library. You can inspect and adapt every procedure here.

| Capability | How it works |
| --- | --- |
| Guided discovery and review | Instructions and skill files guide the agent. No separate prompt service or API key is required by this repository. |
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
