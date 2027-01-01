# Loop 1: plan and teach (how-to for any AI)

Loop 1 runs on whichever AI Katherine starts. Katherine, December 9, 2026: "I have now decided loop 1 preflights can happen via school chatgpt and get a scheduled trigger. Initial or brand new lessons can be done via UD chatgpt codex." Katherine, December 11, 2026: "Although I'm likely to use it on open ai I'm just as likely to use it with UD claude".

Katherine, December 15, 2026: "Currently Open AI astra GPT 6.3 is the best for preflight and new lesson creating", then "Yes, do that" to naming Astra for those two jobs. See [Current pick](#current-pick-astra-for-preflight-and-new-lessons).

So every Loop 1 job page in [schedule/jobs/](../jobs/) says what to do, the same for both. This file gives the order, the routes and the end-of-run rules. Your own executor file still gives your self-check: [duet.md](duet.md) for UD Claude, [chatgpt.md](chatgpt.md) for Astra and school ChatGPT, [other-ai.md](other-ai.md) for UD ChatGPT Codex until it has its own file.

## Current pick: Astra for preflight and new lessons

She chose this "currently", so it can change. When she names another tool, change this section and the Loop 1 line in [school-schedule.json](../school-schedule.json).

- **Preflight** is [`two_week_prep`](../jobs/two_week_prep.md), Thursday prep, with its one past week of revisions. It is done in OpenAI Astra (GPT-6.3). It writes no Agenda cell: it lists the Lab / prep lines in its readiness report, and Claude Duet writes them into the Agenda that night (Katherine, 2026-12-30: "Move to Duet").
- **Every preflight includes the [three instructional reviews](https://github.com/kvond/school-skills/blob/main/skills/vt-skill/reference/21-instructional-quality.md)** (Katherine, December 15, 2026, “without my asking”). Whoever performs it must inspect visuals, test each simulation against the student task and trace conceptual sequencing. Record all three outcomes per lesson in the existing private report, including past lessons and unchanged decks. Include the lesson, slide number or page, what's wrong and a suggested fix for each gap. Read back that report and its coverage before claiming completion. A pending handoff, a prior checkpoint or a passing script cannot certify these checks.
- **Brand-new lessons** are made in OpenAI Astra.
- **A Claude run routes either job to Astra without doing the same work.** This includes a typed Loop 1 request. Before claiming prep, check the existing occurrence, ownership and verified results. Respect active or uncertain ownership and completed work. Use only an already authorized and verified handoff route. Check the receiving attempt for that occurrence before saying Astra started. Do not introduce a second schedule, activate a dispatcher or ask Katherine to paste a routine prompt.
- **If delivery is unavailable**, keep the next owner and next action in the existing private HANDOFF. Record the routing attempt as Blocked if it could not transfer, Partial for a confirmed handoff pending completion, or Uncertain if delivery may have occurred. Reconcile before retry. Follow the [ledger rules](README.md#run-ledger) for any record write. A handoff is never a Completed prep. No automatic wake is assumed. Surface an unresolved route in the existing morning brief.
- **Astra resumes the same occurrence** under [chatgpt.md](chatgpt.md#loop-1) or [other-ai.md](other-ai.md), with its own self-check, exclusive claim, attempt and verified report. Never replay a confirmed stage or advance the past-week pointer twice.
- **The rest of Loop 1 stays on either AI**: deck, guide and worksheet edits she asks for, Lesson Host pages and the morning brief. `agenda_notes` is Claude Duet's only: it is the one agenda-notes writer (Katherine, 2026-12-30).

## How a run starts

- **She types it.** "run loop 1" in her UD Claude main chat, or in a school ChatGPT chat with this file pasted or opened. For OpenAI, the ready-to-paste preflight prompt is [chatgpt-loop1-preflight.md](chatgpt-loop1-preflight.md). It means: run Thursday prep now for the next two weeks ([AGENTS.md](../../AGENTS.md#run-a-loop-when-katherine-asks)). A Claude run hands it to Astra.
- **Thursday (job time 3 PM).** Her OpenAI scheduled task runs [`two_week_prep`](../jobs/two_week_prep.md) (Katherine, December 15, 2026: "Loop 1 is now set to run through open ai on its schedule", then "yes pause the Claude Thursday prep routine"). Its saved time, enabled state and first run are not read back yet. It is the only Loop 1 schedule. The UD Claude routine "School: Thursday prep" is paused, so there are never two Thursday schedules at once. Its first run records the [chatgpt.md](chatgpt.md#loop-1) self-check, L1 and L2 included, in the Runs tab.
- **Brand-new lessons.** OpenAI Astra, when she asks for one (before December 15, 2026: UD ChatGPT Codex).

## Run order

1. [`two_week_prep`](../jobs/two_week_prep.md): the next two lessons per course, one past week of revisions, the buy list.
2. [Repair and verify the issues it finds](#repair-and-verify-before-calling-a-lesson-ready) in the same run, including deck, guide and worksheet work ([operating map 1.1 to 1.4](../../OPERATING_MAP.md#loop-1-plan-teach-reflect-update)).
3. Biology Lesson Host pages ([1.5](../../OPERATING_MAP.md#loop-1-plan-teach-reflect-update)): build and stage. Going live needs her yes for that release.
4. [`agenda_notes`](../jobs/agenda_notes.md) when she dictates to Claude Duet, right after each class; no other AI makes those changes. The 4:30 AM [`morning_brief`](../jobs/morning_brief.md) reads Loop 1's Runs rows.

## Repair and verify before calling a lesson ready

This is the closeout for every Thursday preflight, manual run and catch-up. Finding a problem is not correcting it.

1. **Fix what you can in this run.** Work in teaching-date order. Once you verify an unambiguous, reversible correction within the existing scope, apply it to the exact bound material as the verified exclusive writer. Examples: repair a broken link to the intended activity, make a label readable, or correct a clear mismatch between a caption and its figure. Use the [current skill on main](../jobs/two_week_prep.md#linked-skills); preserve originals, student work, response IDs and approved bindings. Don't wait until all findings are logged. If the activity still cannot work, use an existing approved fallback only if it supports the same student task.
2. **Read back and retest.** Reopen the saved version from the exact teaching route (not a substitute file). Inspect the changed slide or page and the surrounding sequence. For a link or interactive, run the actual student task through the assigned route, including opening, using and returning from it. Record what changed, where it was saved, and what you saw. A saved draft or successful teacher-side read is not student access. Keep each affected lesson open until required repairs and checks are verified.
3. **Make blocked work actionable.** Prioritize the next lesson and time-box each access or ownership blocker: try the allowed route and a safe, in-scope alternative if available, then continue unaffected work. Preserve the last verified stage. For every remaining item, record one named owner, one concrete next action and a needed-by date or class meeting in the existing private report and Runs handoff. Verify acceptance before saying another worker started; if no approved handoff is available, say so and retain the next action. Show the earliest classroom blocker first. Ask Katherine for at most one unavoidable decision at the end, with your recommendation; put any others in the existing Waiting on you tab.
4. **Keep ownership and release separate.** Do not claim an uncertain occurrence, start a duplicate schedule, or bypass the approved school route. Student-facing Schoology checks and writes stay in signed-in UD Chrome with the existing owner. Lesson Host changes remain staged until separately approved for the specific live release. Report what is fixed and verified, staged, or still open; never count a flagged problem, a handoff, or a scheduled retry as a completed correction.

## Routes

| Need | UD Claude (Claude Duet) | OpenAI (Astra, school ChatGPT, UD ChatGPT Codex) |
|---|---|---|
| GitHub read | Repo in the session | Open the repo, or have the files pasted |
| GitHub write (revision pointer, skill fixes) | A helper session from her main chat, in the day's batch PR | Codex: a draft PR on a `codex/` branch. ChatGPT: the HANDOFF |
| Agenda, Grading Checklist, CSV Upload | Sheets connector. Her UD account opens them; an Agenda write was read back on December 11, 2026 | A connector only if it opens them; otherwise the HANDOFF |
| Red Clay decks and folders, read | Google Drive connector (her Red Clay account) | Self-check A3 |
| Red Clay decks, edit | Slides connector, through her connected Drives. UD Chrome, in her Chrome's Red Clay account, only if an edit is refused (Katherine, 2026-12-12: "you have to edit slides here you have a connection to allm my drivews") | Self-check L1 in [chatgpt.md](chatgpt.md#loop-1) |
| `kvond/lesson-host` | Attach the repo; otherwise the HANDOFF | Codex, if the repo is attached |
| Schoology | UD Chrome only ([school-claude.md](school-claude.md)) | Never |

## Every run

1. Run your self-check and record it in the Runs tab of the Grading Checklist ([run ledger](README.md#run-ledger)).
2. Claim the run in the Runs tab before any school write. One writer per job ([rules for every executor](README.md#rules-for-every-executor)).
3. Follow the job page and its skills on GitHub `main`.
4. Keep every original slide and edit in place, so Drive IDs and Schoology links stay the same.
5. End with one Runs row: what it did, what's left and which AI takes it next. A run that stops partway says so too.
6. Report in [her order](../../skills/project-manager/SKILL.md#report-back-in-her-order). Bring at most one decision, with your recommendation, for her Approve or Dismiss. Put any other decision in the Waiting on you tab, one row each ([agreement 11](../../skills/project-manager/working-agreements.md)).
7. After Katherine merges changes under `schedule/`, follow [schedule/README.md](../README.md) for the map. Never publish an unmerged branch.
