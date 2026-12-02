# CLAUDE.md

Follow `AGENTS.md` in this repository; it holds the rules for every agent, including
the ones that do not bend. The interactive procedure for Katherine's sessions lives in
this repository at `skills/github-maintenance/SKILL.md`. Run the commands below from
`tools/github-maintenance/`.

Quick commands:

```
python maintain.py --check-policy
python -m pytest -q
python maintain.py --mode dry-run --no-state          # needs MAINT_TOKEN or GITHUB_TOKEN
```

Do not run `--mode enforce` unless Katherine wrote ENFORCE in the current conversation.
