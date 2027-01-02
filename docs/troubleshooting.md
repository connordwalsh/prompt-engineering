# Troubleshooting and upgrades

[Quick start](../README.md) · [Installation](../INSTALL.md) · [Privacy](privacy.md)

## The first reply asks what I want to draft

Check that you opened the folder with [AGENTS.md](../AGENTS.md), [INSTALL.md](../INSTALL.md) and `.agents/skills/`. A ZIP may extract into a wrapper folder. A [one-line install request](../INSTALL_PROMPT.txt) should start setup directly. If an interview has already started in a downloaded copy, ask Codex to follow [INSTALL.md](../INSTALL.md) in this folder.

## The interview lost its place or colors

Return to the drafting conversation and ask for the last approved decision and open question. If part of the history is missing, supply only the relevant missing choice. Both the original and revised walkthroughs require your explicit approval. A request to speed up still preserves them.

If interview text is hard to read, request the [five Markdown labels](guide.md#reading-and-resuming-an-interview). The receiving agent gets the clean prompt alone.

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

## Implementation is still pending

Return to the original PIS conversation in PE. If the active wait ended early, PE resumes the check there against the same submission. Keep the statement in place. Sending it again could repeat the change.

If PE cannot read the matching response, share the relevant completion report or check results in that conversation. Leave out credentials and unrelated content. PE distinguishes what the agent reported from what it can verify and identifies any remaining step.

## The next prompt uses an old decision

Verify the target and the last confirmed update in its **Project Configuration** chat. A discussion, an unsent draft or a one-off instruction may intentionally leave the profile unchanged. If the client cannot read the relevant history, provide the confirmed decision and its scope in the original PE conversation. Keep credentials and unrelated messages out of the summary.

## Update an installation

Use the [one-time prompt and migration guide](updates.md) for automatic or manual updates, including older clones and ZIPs. Back up your private files first. Keep customized rules and local records out of the public checkout history.

If you missed a release, check the [last successful check](updates.md#controls-and-recovery), the timer if enabled and the latest [GitHub run](https://github.com/connordwalsh/prompt-engineering/actions/workflows/check.yml). A pending run or a modified tracked file pauses the update. Preserve those edits. An offline check never authorizes a reset.

After updating, reopen the workspace for skill discovery and repeat relevant [behavioral checks](../CHECKS.md). Never reinitialize personal project memory to fix an update.
