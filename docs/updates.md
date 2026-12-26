# Automatic framework updates

[Home](../README.md) · [Privacy](privacy.md) · [Updater source](../tools/update.py)

**New installation?** The [one-line install request](../INSTALL_PROMPT.txt) starts the [standard setup](../INSTALL.md). It includes checks on new drafting chats and an hourly check while signed in. Both use the same private copy of the updater. Neither sends prompts or creates chats. For manual updates, add “Skip automatic updates” to the request.

## Enable it once

**For existing installations only**, paste this into **Project Configuration** in your local Prompt Engineering workspace. For checks only when you use Codex, remove the words “and an hourly check while I am signed in” before sending.

```text
Enable automatic updates for my existing Prompt Engineering installation from
https://github.com/connordwalsh/prompt-engineering

Follow the current docs/updates.md in that repository. Inspect the updater first.
Keep a private backup. Preserve my preferences, project register, profiles,
custom skills, configuration and original conversation links. Never push,
publish, reset, discard edits or replace my workspace. If migration needs a
choice, explain it and ask me before switching.

I authorize checks when I start drafting and an hourly check while I am
signed in, using only my account and the pinned updater. Verify both separately,
report what actually works, and show me how to pause and roll back.
```

This authorizes trusting future framework changes from the official repository, including instructions, skills and tools. Review the [helper](../tools/update.py) first. Choose manual updates if you prefer to review each change individually. A successful GitHub check verifies automated tests. It cannot guarantee that every change will suit you.

## How it works

- You need Git, Python 3.11 or later, a writable standalone clone on `main` and HTTPS access to GitHub and its public API. Use `python3` in place of `python` where needed. ZIP installs can still run PE offline.
- The [workspace instructions](../AGENTS.md) ask Codex to check once at the start of each new drafting chat when enabled. This depends on local file and network permissions. An optional hourly timer works independently of Codex. Both skip another automatic check within 15 minutes of success. There is no instant push to your machine.
- The helper requires a successful **Check workspace** push run for the exact tip of the official `main` branch. It checks the manifest, allowed paths and local files, then fast-forwards a clean clone. A pending or failed build, a network error, an unexpected file, a diverged branch or a local edit pauses the update. The next normal check can try again.
- The updater never pushes, runs setup, sends a prompt or opens a project chat. It does not read your project records. Your machine contacts GitHub to check and download the public framework. Ordinary network metadata may be visible to GitHub.
- Existing chats may still use older instructions. Reopen the workspace for refreshed skill discovery. Continue a PCS in its original PIS conversation. Updating PE does not reconfigure other projects.

## One-time setup for Codex

Use this procedure during [standard installation](../INSTALL.md#5-configure-automatic-updates) or when the user asks to enable updates later. Configure both checks in the same run for a new standard install. Follow the user's options and host permissions. Preserve an existing decision to pause updates unless the user asks to resume. Never enable a publishing checkout, a fork, a parent Git repository or a shared system installation.

**Fresh official clone** — Verify the project root, `main` branch, official HTTPS origin and prerequisites. Go directly to steps 4 and 5. Skip backup and migration for a new installation with no prior data. If Git, Python 3.11+ or a standalone clone is unavailable, finish local setup and explain which prerequisite is missing. Do not create a timer without a verified pinned helper.

1. Identify the actual workspace, Git root, branch, current revision and `origin`. Back up the existing workspace privately outside the clone, preserving hidden files. Verify the backup before migration. Never send it elsewhere. Check for links and stop before copying through any link or junction. Keep unrelated local files intact.
2. **An existing official clone without this tool** can upgrade in place. Clone the official HTTPS URL into a separate temporary folder, read its current guide and inspect its updater. From that clean folder run `python -I -B tools/update.py now --root "<existing clone>"`. Supply the real absolute path. This checks the original checkout and performs one guarded update. If it stops, resolve the reason before enabling automatic checks. Do not substitute a blind pull.
3. **A ZIP, old starter kit or customized copy** needs migration. Keep the original intact. Prepare a separate private official clone. Compare the original rules, settings, custom skills and templates with their known baseline. Preserve unknown differences as local work. Transfer only verified private files into unused paths. Preserve `PROJECTS.md`, `profiles/`, `PERSONAL.md` and other personal files byte for byte. Never seed empty memory over existing records. Verify the copies, their relative links and Git exclusions. Reconcile local rules as described below. Check that the original conversations will remain accessible. A profile cannot recreate a chat. Get approval before switching folders or making a choice that affects a customization.
4. **In the target clone**, check that `git status --short` has no tracked edits and `git ls-files -- PERSONAL.md PROJECTS.md profiles/` prints nothing. Inspect the helper, verify the official origin and run the commands below. Confirm the installed revision. For a migration, compare the private files with the backup locally. Do not print their contents.
5. For the standard installation, [set up the hourly check](#hourly-check). Reuse a verified matching job if present. Report the installed revision, automatic check status, result of the first check, timer status and any limits separately. Leave a working installation in place if a timer is unavailable.

```sh
python -I -B tools/check.py --tracked
python -I -B tools/update.py enable
python -I -B .git/pe-updater.py now
python -I -B .git/pe-updater.py status
```

Enabling saves a reviewed copy of the updater and an opt-in marker inside this clone's private `.git` directory. Future checks use that copy. Incoming updates can replace the distributed helper but cannot silently replace the scheduled copy. If a future release needs a new helper, disable the old one, review the changes, preserve the old copy outside the clone, move it aside and enable the reviewed version. Verify the timer still points to the correct file.

## Keep your preferences

Ask Codex to save personal drafting preferences in the ignored file `PERSONAL.md` at the workspace root. For example, “Keep recaps under five lines and use British spelling.” Codex reads these choices before applying shared defaults. Keep project-specific decisions in the matching private profile. Do not put credentials in either file.

If you previously edited a shared skill or `AGENTS.md`, compare your edits with the original version. Back them up and move compatible personal rules to `PERSONAL.md` with your approval. Verify the behavior before restoring any public file. A Markdown preference cannot replace machine settings in `.codex/config.toml` or executable customizations. Keep those edits intact and use a reviewed manual merge if necessary. Updates pause while tracked changes remain.

## Hourly check

For a user who requested background updates, create **one** user-level timer for this installation. Use absolute paths to the reviewed Python interpreter and pinned script, even when the workspace path contains spaces. The entire job should be equivalent to this command.

```sh
python -I -B .git/pe-updater.py check
```

- On Windows use Task Scheduler with the current user's interactive logon, ordinary privileges, a hidden console and an hourly trigger. On macOS use a per-user launch agent with a 3600-second interval. On Linux use a user systemd timer with an hourly interval.
- Give the job a unique name tied to the clone. Inspect existing jobs of that name and avoid duplicates. Never replace an unrelated job. Use the pinned file as an argument to Python. Do not start Codex, install a service, request administrator rights, store credentials or run a shell command from a downloaded file.
- Run the job once and verify its action, owner, last result and next trigger. A recent successful check can skip the download. Verify network access with `now` separately. Record the job name and removal steps for the user. If scheduling is unavailable, report that limitation. Do not claim that a timer was installed just because `enable` succeeded.

## Controls and recovery

Run these from the clone root. You can also ask Codex in **Project Configuration**.

| Goal | Command or action |
| --- | --- |
| Check state, revision and last successful check | `python -I -B .git/pe-updater.py status` |
| Check immediately, including while paused | `python -I -B .git/pe-updater.py now` |
| Update manually without opting in | Inspect and run `python -I -B tools/update.py now` |
| Stop automatic updates | `python -I -B .git/pe-updater.py disable` and remove only this installation's timer |
| Return to the previous framework | `python -I -B .git/pe-updater.py rollback` |
| Resume after rollback | Review the issue first. With a clean tree, run `git checkout --no-overwrite-ignore main`, then repeat enablement. |

Rollback turns off automatic checks and checks out the revision saved before the last successful upgrade in detached mode. It leaves the newer `main` branch intact. Remove any timer separately. If no earlier revision is recorded, consult your private backup. This is a framework rollback. It leaves your private data as it is now.

If a check stops, inspect the message and local Git state. A stale `.git/pe-update.lock` can remain after a crash. Only clear it after verifying that no updater or Git operation is still running. Never force a checkout, reset, clean, stash or overwrite files to get past a warning. For a damaged installation, compare a separate clean clone against the private backup before deciding how to recover.
