# AI operations

Private. How Katherine's AI workers are organized: who does what, the workflow contracts, the runtime that checks them, the Slack gateway, decisions, runbooks and run reports.

Copied from `kvond/optimized-system` (folder `ai-ops/` and the pieces it uses) on 2026-12-02, without that repository's history. Keep this repository private.

## What is here

- `ai-ops/` – decisions, handoff, names, ownership and schedules, workflow contracts, runtime, Slack gateway, knowledge, runbooks and reports.
- `skills/ai-operations-router/` – the router skill the runtime reads.
- [Project Manager](skills/project-manager/SKILL.md) – one decision conversation, parallel work and verified handoffs. Its [Working Agreements](skills/project-manager/working-agreements.md) are the only maintained copy.
- `tools/github-maintenance/` – account maintenance for the kvond GitHub account.
- `tools/skills_audit.py` – checks how readable a skill is.
- `.github/workflows/` – checks on pull requests, and the maintenance job (manual only for now).
- [Operating map](OPERATING_MAP.md) and [system index](SYSTEM_INDEX.md), the dated backup prompts in `prompts/`, the live deck ID list and baseline in `docs/`, and the Page snapshots in `reference/pages/` (moved from `kvond/optimized-system` on 2026-12-03).

## Where other things live

- School skills and School Claude prompts: `kvond/school-skills`, the only place they are edited.
- Lesson Host backups and the weekly fake-student test: `kvond/lesson-host`.
- Book skills: `kvond/personal-skills`.
- Photo album skill: `kvond/photo-album-skills`.
- The Hub: `kvond/school-workflow-hub`.
- The schedule: the School System Map.

## Left out on purpose

- Student names, emails, scores and work. None were found in the copied files.
- Account emails, replaced with plain words such as "[school account]".
- Book manuscript tools (`ai-ops/retirement-preservation/Answerable-Teaching`) and the old archives, which stay in `optimized-system`.
- Tests of school skills, the skill links page and the photo script, which belong with those skills.

## Rules

Changes go up as pull requests, and no agent merges its own. No student data in this repository.
