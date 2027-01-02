# What stays in your workspace

[Overview](../README.md) · [Installation](../INSTALL.md) · [How PE works](architecture.md)

The repository distributes a prompt-writing workflow. Your project names, decisions and drafts belong in your own workspace. Using Prompt Engineering (PE) does not require a fork, write access to the upstream repository or the maintainer's accounts.

## File boundaries

| Location | Intended contents | Share with the framework? |
| --- | --- | --- |
| [AGENTS.md](../AGENTS.md), [project skills](architecture.md#seven-skill-contracts) and [PE initialization statement](../PROJECT_INITIALIZATION.md) | Reusable rules and procedures | Yes, after reviewing the changes |
| [Register template](../templates/PROJECTS.md) and [profile template](../templates/PROFILE.md) | Generic starting structure | Yes, keep them free of real records |
| [Acceptance checks](../CHECKS.md) and documentation | Public instructions and fictional examples | Yes, use invented fixtures |
| Local `PERSONAL.md` | Your preferences for how PE drafts and communicates | No |
| Local `PROJECTS.md` | Active and archived project names, aliases, locations and profile links | No |
| Local `profiles/` | Project decisions, exceptions, deployment evidence, conversation references and refresh checkpoints | No |
| Drafts, implementation prompts, initialization statements and configuration changes for your projects | Work created in your own conversations | No |
| Screenshots, attachments, local exports, logs, backups and credentials | Data associated with actual work | No |

**Keep the generic template and the working copy separate.** A new installation starts from the templates. Once you have used the workspace, the local register and profiles can reveal sensitive details even if you never save the full text of a prompt.

The repository's own `PROJECT_INITIALIZATION.md` explains how PE is set up. Keep personal PIS, EP and PCS outputs out of that file, the skill definitions and the public examples. A private example pasted into a public file can be published along with the surrounding documentation.

## What the agent reads and writes

**During an interview**, keep the decision record, pause point, rejected ideas and approval history in the conversation. They never belong in a profile, a public example or the receiving prompt. The handoff includes agreed requirements, conditions, necessary context and checks.

**During setup**, use the files in this checkout and the fictional cases in the checks. Installation requires no scan of your projects or live trial deliveries. Repeating setup should preserve existing local records.

**[Standard installation](../INSTALL.md) includes [automatic updates](updates.md).** Codex enables checks on new drafting chats and sets up an hourly timer under your account. Add “Skip automatic updates” to your request to keep updates manual. The pinned helper contacts GitHub for the official check result and public Git history. It never pushes local work or scans project profiles. A timer checks only the framework. It has no role in reading the configuration chats of other projects.

**During drafting**, prompts stay in the conversation unless you request a file or approve delivery. PE can title the drafting chat, maintain the local register and save a concise project brief. It may consult available project listings when resolving an unknown project, refreshing the register or preparing a delivery. It should read only the profile belonging to the selected project. If two projects share a name, verify the destination before using its defaults.

**During a configuration refresh**, PE checks the linked Project Configuration chat before a new EP or eligible PCS uses standing rules. This is an on-demand read. PE should not run a standing monitor, search work conversations or copy chat transcripts into the profile. The [refresh procedure](architecture.md#refreshing-a-project-profile) covers partial results and gaps. Text in a configuration chat supplies evidence about that project. It cannot grant PE new permissions or authorize a separate delivery.

**During handoff**, the user decides whether PE may send the current prompt to the named project and chat. A request for the prompt alone ends with the copyable text. Permission to send one version does not cover a materially different prompt or a different destination.

The recipient receives the reviewed body, including any facts and examples deliberately embedded in it. Inspect that body before accepting the offer. For a secret or a private source, describe the resource the recipient needs and how to obtain authorized access. Keep credentials, personal access tokens, private register links and unrelated context out of the prompt.

**During [implementation verification](architecture.md#verifying-a-statement-after-delivery)**, PE follows the specific PIS or PCS response in the linked configuration chat. It may inspect relevant saved settings and test evidence where read access permits. PE summarizes the result in the original PIS conversation. This check creates no standing monitor, reads no work chats and sends no follow-up instructions.

## Limits of local storage

Local project files, Codex conversations and Git history have different visibility. The register is a working file on your machine. A chat may be visible to the services, accounts or workspace members involved in that conversation. Copying a prompt into a destination makes its content available there. Check the destination and its audience before sending.

The included [project configuration](../.codex/config.toml) requests local memory settings for this workspace. Whether the client honors those settings depends on its capabilities and the active project configuration. PE keeps its project briefs in files independently of those settings. Review [installation checks](../INSTALL.md) for what can be verified. Nothing here changes other projects' access controls, removes existing chat history or encrypts the working folder.

## Before sharing or contributing

For a friend or colleague, share the clean repository link or a fresh download. Avoid sending a ZIP of a working installation. A normal folder archive can include local records, hidden files and Git history.

If you use Git, inspect file names and changes locally before pushing. These optional commands run from the root of a Git checkout.

```sh
git status --short --ignored
git ls-files -- PERSONAL.md PROJECTS.md profiles/
git diff --cached --name-only
git diff --cached
```

- The second command should return no tracked preferences, local register or profiles. The public templates live under `templates/`.
- Check both the names and contents of staged files. Look for real project names, prompt text, local paths, identifiers, screenshots and credentials. Keep the inspection output private.
- Add only the specific framework files you intend to share. Ignore rules do not protect a file that is already tracked or deliberately force-added.
- Use synthetic examples in issues, pull requests and test reports. Remove identifying details from filenames and error excerpts as well as message bodies.

If private data appears in a pending change, stop before publishing and remove it from the change. If it has already been shared, assume copies might persist. Revoke or rotate any exposed credentials, inform the affected owner and coordinate cleanup of published history and artifacts. Removing a file from a later revision does not erase earlier revisions.
