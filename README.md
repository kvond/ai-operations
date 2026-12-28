# AI operations

Public (checked 2026-12-10). How Katherine's AI workers are organized: who does what, the workflow contracts, the runtime that checks them, the Slack gateway, decisions, runbooks and run reports.

Copied from `kvond/optimized-system` (folder `ai-ops/` and the pieces it uses) on 2026-12-02, without that repository's history. See Agreement 19 below regarding public visibility.

## What is here

- [System Map](SYSTEM_MAP.md) – start here to ask any eligible AI to run the school schedule.
- [Schedule](schedule/README.md) – intended Eastern times, clock and reply triggers, required access, dependencies and proof of completion; [JSON source](schedule/school-schedule.json).
- [System architecture](docs/system-architecture.md): the design for intake, escalation, checks, troubleshooting, cost routing and savings scans. Katherine answered its nine decisions on December 5, 2026; each step of its order of work takes effect only when its own pull request merges.
- `ai-ops/` – decisions, handoff, names, ownership and schedules, workflow contracts, runtime, Slack gateway, knowledge, runbooks and reports.
- `skills/ai-operations-router/` – the router skill the runtime reads.
- [Project Manager](skills/project-manager/SKILL.md) – one decision conversation, parallel work and verified handoffs. Its [Working Agreements](skills/project-manager/working-agreements.md) are the only maintained copy.
- `tools/github-maintenance/` – retired December 28, 2026 with the private `kvond/github-maintenance` repository. No monthly account check runs ([decision](ai-ops/DECISIONS.md)).
- `tools/skills_audit.py` – checks how readable a skill is.
- `.github/workflows/` – checks on pull requests and System Hub rendering.
- [Operating map](OPERATING_MAP.md) and [system index](SYSTEM_INDEX.md), the dated backup prompts in `prompts/`, the live deck ID list and baseline in `docs/`, and the Page snapshots in `reference/pages/` (moved from `kvond/optimized-system` on 2026-12-03).

## Where other things live

- School skills and Loop 2 Chrome worker prompts: `kvond/school-skills`, the only place they are edited.
- Lesson Host backups and the weekly fake-student test: `kvond/lesson-host`.
- Book skills: `kvond/personal-skills`.
- Photo album skill: `kvond/photo-album-skills`.
- The Hub: `kvond/school-workflow-hub`. It displays Katherine's agenda and is not part of any loop (Katherine, 2026-12-09).
- The maintained schedule: [schedule/school-schedule.json](schedule/school-schedule.json), with the [System Map](SYSTEM_MAP.md) and [startup instructions](schedule/README.md) in this repository. The older Claude artifacts are historical presentations.

## Left out on purpose

- Student names, emails, scores and work. None were found in the copied files.
- Account emails, replaced with plain words such as "[school account]".
- Book manuscript tools (`ai-ops/retirement-preservation/Answerable-Teaching`) and the old archives, which stay in `optimized-system`.
- Tests of school skills, the skill links page and the photo script, which belong with those skills.

## Running the schedule with any AI

Katherine's December 4, 2026 instruction makes execution provider neutral. A capable AI still needs each job's existing approved school access. Claude Duet is the last reported executor for many tasks, not a permanent requirement. Read the schedule, current linked skills and existing run records; establish one executor before a transfer and keep private data in school tools. A scheduler must wake the AI at the intended time. These files do not activate jobs, move live triggers, or establish that a run worked.

## Rules

Changes go up as pull requests, and no agent merges its own. No student data in this repository. Agreement 19 (changed 2026-12-19) permits student records only in a repository GitHub reports **private**; both of hers are public today, so this still holds.

