# Contributing

A useful change should make it easier for a new user to get a good prompt or easier for a future agent to do the right thing. Explain the behavior you saw, the behavior you want and a small fictional case that distinguishes them.

## Work in a clean checkout

Keep a drafting workspace separate from a contribution checkout. Clone or fork the repository, make a branch and edit the relevant public files. All commands below assume the repository root and Python 3.11 or newer. Use `python3` if needed.

```sh
python -B tools/check.py
python -B -m unittest discover -s tests -v
```

The checker inspects the distribution files, routing map, links and skill metadata without accessing project profiles. The tests run against temporary fixtures. These checks cannot tell whether a particular client has enabled skill discovery or chat delivery. Follow [the behavioral trials](CHECKS.md) in a clean installation for those questions.

## Where changes belong

- Update a shared decision or authorization boundary in [AGENTS.md](AGENTS.md). Keep [the initialization statement](PROJECT_INITIALIZATION.md) consistent.
- Put the detailed procedure in the relevant skill. Preserve existing skill folder names unless you are deliberately migrating references. Update [the map](framework.json) and the [architecture guide](docs/architecture.md) when the available procedures change.
- Use the [blank templates](templates/PROFILE.md) for changes to the shape of private memory. Never commit filled records.
- Document user-visible behavior, an ordinary case and a failure case. Check one unaffected route too. For example, after a change to PCS delivery, confirm that EPs still start in fresh work chats.

## Review the public change

The Git ignore rules deliberately allow only distribution paths. If adding a file, put its precise path in the index and ignore rules first. Stage named files only, inspect the diff and run the tracked-file check. Avoid force-adding anything.

```sh
git status --short
git diff --cached --stat
git diff --cached
python -B tools/check.py --tracked
```

Review [privacy boundaries](docs/privacy.md) before opening a pull request. Include a short description, the fictional test case, checks performed and any outstanding limitation. Do not paste real prompts, credentials, project names, machine paths or chat references into an issue, patch or test report.

## Updates

The maintainer publishes reviewed framework changes from a separate working environment. An installation has no automatic upstream write access. To update your own clean clone, inspect incoming changes and use `git pull --ff-only`. If you customized tracked files, preserve those changes before merging. For ZIP installations, extract a fresh copy, inspect the differences and keep any local records in a private location. See [the update procedure](docs/troubleshooting.md).
