# Troubleshooting and upgrades

[Quick start](../README.md) · [Installation](../INSTALL.md) · [Privacy](privacy.md)

## The first reply asks what I want to draft

Check that you opened the folder with [AGENTS.md](../AGENTS.md), [INSTALL.md](../INSTALL.md) and `.agents/skills/`. A ZIP may extract into a wrapper folder. Send the complete installation request from the [quick start](../README.md). If a client has already started the interview, tell it that you want to run local setup.

## Skills are on disk but missing from the session

Ask the agent to distinguish files it can read from skills listed in the session. A direct read of a `SKILL.md` can provide the procedure while you investigate discovery. Reopen the folder in a fresh session. Check your client’s [skill discovery](https://learn.chatgpt.com/docs/build-skills) and [project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Review higher-priority instructions or local overrides before editing them. Avoid installing duplicate global copies.

## A local check failed

| Symptom | What to check |
| --- | --- |
| Missing file | Extract the entire ZIP including hidden folders. Restore the named public file from a clean copy of the same version. |
| Unsafe path or unexpected type | Verify you are in a regular folder and inspect the affected path. Never replace an existing register or follow a link to another workspace to get past this check. |
| Python unavailable | Follow the agent-led [manual file procedure](../INSTALL.md). No additional packages are needed. |
| A tracked-file check fails | Run the ordinary check without `--tracked` in a ZIP download. In a Git checkout, compare the staged filenames with [the distribution list](../framework.json). Leave private files out. |
| Unexpected settings | Inspect `.codex/config.toml`. Keep private machine and account settings separate. A customized checkout may differ from this distribution. |
| Setup cannot save | Open a writable private folder and restore the intended public files there. Preserve older records before switching. |

## A chat or project was not created

Read the last verified step in the handoff. If the project already exists, select that project. Check for a matching submission before retrying any timed-out send.

- For a new PIS, create **Project Configuration** in the correct project only if it has no configuration chat. Send the body of the PIS as the first message.
- For a PCS, return to the exact conversation that received the PIS. If you cannot verify it, resolve the link first.
- For an EP, open a fresh work chat with the proposed task name. Include required assets separately if the handoff cannot transfer them.

After manual configuration, tell the originating PIS conversation which changes actually took effect. Keep enough context to distinguish partial installation from success. A title can help locate a conversation, but titles can be changed or reused.

## The next prompt uses an old decision

Verify the target and the last confirmed update in its **Project Configuration** chat. A discussion, an unsent draft or a one-off instruction may intentionally leave the profile unchanged. If the client cannot read the relevant history, provide the confirmed decision and its scope in the original PE conversation. Keep credentials and unrelated messages out of the summary.

## Update an installation

Back up `PROJECTS.md` and `profiles/` privately. Save any customized rules separately. For a Git clone, inspect incoming changes before updating.

```sh
git status --short
git fetch origin
git diff --stat HEAD..origin/main
git diff HEAD..origin/main
git pull --ff-only
```

If the checkout has conflicting edits or diverged history, stop and reconcile those changes first. Never use a destructive reset to update this workspace.

For a ZIP, extract the new version into a fresh folder. Review the changes. Bring over your local register and profiles privately, keeping their relative paths. Keep the original folder until you verify the new installation. Local conversation IDs may depend on the client and account. Copying a file cannot recreate a conversation.

Re-run [installation](../INSTALL.md) and the [behavioral checks](../CHECKS.md) after updating. Check one linked project before relying on automatic delivery.
