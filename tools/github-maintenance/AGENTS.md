# Instructions for agents (ChatGPT, Codex, Claude, Claude Code, and others)

This repository maintains Katherine von Duyke's GitHub account (`kvond`). Read `README.md`
for what the system does. This file says how an agent should behave inside it.

## Rules that do not bend

1. **Never weaken a safety gate.** Do not remove or raise the caps, shorten `grace_days`
   below 7, remove a repository from `safety.protected_repos`, give the schedule any mode
   but `dry-run`, or edit `maintain.py` so that a mode can do more than the table in
   `README.md` allows. If a human asks for one of these, restate the consequence in plain
   words and get an explicit yes before editing.
2. **Repositories are never deleted.** There is no code path for it and there must not be one.
3. **Enforce mode needs the human.** Start an `enforce` run only when the human wrote the
   word `ENFORCE` in the current conversation. Never on your own judgment. Enforce also needs
   the secret `MAINT_TOKEN_ENFORCE`, which only the human creates (`docs/TOKEN_SETUP.md`);
   never suggest giving the standing token Actions write to get around that.
4. **Do not edit `state/` by hand.** The engine owns `state/flags.json`, `state/sizes.json`
   and `state/engine_pushes.json`. Hand edits defeat the flag-first rule.
5. **Prefer a pull request for any change to `retention.yml` or `maintain.py`** unless the
   human asked for a direct commit. CI must pass.

## What to read first

- `reports/latest.md` for the most recent run and its proposals.
- `reports/latest.json` when you need the findings as data.
- `retention.yml` for the rules in force.
- `docs/UNDO.md` before reversing anything.

## How to start a run

Through the API (any agent with a token that has Actions write on this repository):

```
POST /repos/kvond/ai-operations/actions/workflows/maintenance.yml/dispatches
{"ref": "main", "inputs": {"mode": "dry-run"}}
{"ref": "main", "inputs": {"mode": "archive"}}
{"ref": "main", "inputs": {"mode": "enforce", "confirm": "ENFORCE"}}
{"ref": "main", "inputs": {"mode": "archive", "only": "answerableteaching-com,field-notes"}}
```

Locally, with a token in `MAINT_TOKEN` or `GITHUB_TOKEN`:

```
python maintain.py --mode dry-run --no-state
```

Wait for the run to finish, then read `reports/latest.md` (the workflow commits it) or the
new comment on the **Maintenance log** issue. Report the outcome line to the human and
the items that are *proposed* or *waiting*, each with its reason. Do not paraphrase away
the reason; the human decides from it.

## How to change a rule

1. Edit `retention.yml` only. Keep the comments; they are the documentation.
2. Run `python maintain.py --check-policy` and `python -m pytest -q`.
3. Open a pull request titled `policy: <what changed>` with one sentence on why.

## How to exempt something

- One issue or pull request: add the label `keep`.
- One repository from everything: add its name under `safety.protected_repos`.
- One repository from the public-visibility flag: add its name under `visibility.public_allowed`.
- One branch pattern in every repository: add it under `safety.protected_branches`.

## When the run fails

The job summary and `run.log` in the workflow run show the error. The common causes:
`MAINT_TOKEN` missing or expired (the report's scope line says "public listing only";
see `docs/TOKEN_SETUP.md`), a policy validation error (the `Check the policy file` step
fails and names the line), or a GitHub API rate limit (the engine waits and retries;
a very large account may need `--only`). Tell the human which one it was.
