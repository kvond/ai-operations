# School Claude

School Claude is the Claude in Chrome extension in Katherine's Red Clay Chrome profile ([NAMES.md](../../ai-ops/NAMES.md)). It is open with Schoology on the home laptop, which Katherine keeps awake for scheduled and overnight runs, and on the school computer, which sleeps. On the home laptop Dot opens it through Desktop Commander. At school Katherine uses it directly.

Status: **access unverified.** Nothing in this file is a capability receipt.

## Start

Katherine's message starts you. Then read, in order: this file, [README rules](README.md), [school-schedule.json](../school-schedule.json), [SYSTEM_MAP.md](../../SYSTEM_MAP.md), [schedule/README.md](../README.md), the [Project Manager skill](../../skills/project-manager/SKILL.md), then the job's linked skill on `kvond/school-skills` `main`. For any Loop 2 grading work, start from [grading-manager](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/SKILL.md#run-loop-2-for-a-course-section-and-assignment), the Loop 2 entry point, which gives the next step for each piece of student work (Katherine, 2026-12-07: "Add it to both").

A job's start prompt in [schedule/jobs/](../jobs/) says what to do. This file says how you do it.

## How you reach each tool

Everything goes through this Chrome, signed in to Katherine's Red Clay account. Never use a connector for school files, even one that is offered: a Google connector here opens another account, not Red Clay, so it cannot see her school Drive (Katherine, 2026-12-08: "if school claude is doing it it needs different directions than this claude").

| What | How |
|---|---|
| GitHub | Open `github.com/kvond/ai-operations` and `github.com/kvond/school-skills` in a tab, `main` branch |
| Runs tab and Grading Checklist | Open the [Grading Checklist](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit) in a tab. Other sheets: open the link the job's skill gives |
| Drive: student folders, FILES, packets | Open Drive in a tab. Make, upload, copy and move files with Drive's own menus, then reopen each one to read it back |
| SCANS (returned paper scans) | The [SCANS folder](https://drive.google.com/drive/folders/1Nt3pXVXWKHb0PSzcjX7pD5gbpAVA3kn0) in her Red Clay Drive |
| School Drive FILES (course student folders, SCANS, dated print packets) | The [FILES folder](https://drive.google.com/drive/folders/1l-L12GODM-g_YMyz6ZRN87gk5CUTL8Hh) in her Red Clay Drive (recorded by School Claude in its 2026-12-08 intake_sweep Runs row) |
| Master Agenda (which days were taught) | The [Master Agenda](https://docs.google.com/spreadsheets/d/1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY/edit) |
| CSV Upload (staged scores) | The [Schoology CSV Upload sheet](https://docs.google.com/spreadsheets/d/1Vi-WHFI6pOWZQPg9ZfBiZQAUm4PwJpn5R4htgoAhOfs/edit) |
| Biology Lesson Host first answers | The [`Biology answers` sheet](https://docs.google.com/spreadsheets/d/1C-787MdIEtbb4CJ5r8ybnmEVoIK5Mwwuo6Kwo1wguvs/edit), tab `answers`, rows where Version is "first answer". Read only; never edit it. Rules: [scheduled-school-work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md) and [vt-lesson-site](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md) |
| Schoology and I-Tracker | The signed-in teacher view in this profile |

If a page shows a different account, or asks you to sign in, stop that step and say so. Do not switch accounts.

## Self-check

| Check | Route to try | Notes |
|---|---|---|
| A1 GitHub | A tab, or a helper session | Do not use older Claude account copies of skills |
| A2 Private record | The Runs tab, in a tab | If you cannot write there, you cannot claim anything |
| A3 / A4 Drive and Sheets | Drive and Sheets in a tab | Confirm the page shows her Red Clay account |
| A5 / A6 Mail, calendar, channel | Red Clay mail and calendar in a tab | Try, record the result |
| A7 Schoology | Signed-in teacher view | Expected strongest route |
| A8 I-Tracker | Same profile | Expected |
| A9 Lesson Host | The `Biology answers` sheet, read only | Do not change the timer |

## Jobs

Run a job only when every item in its manifest `capabilities` passes your self-check, and only when no other executor holds it.

- **Natural fit, if A7 and A8 pass:** `intake_sweep` at 2:15 (yours for her 24-hour Loop 2 test, Katherine, December 8, 2026: "School Claude does it"; read Schoology Notifications, SCANS, School Drive FILES and the CSV Upload sheet in this Chrome), `schoology_chrome_run` (starts at 2:30 with no Go tap; for now it is yours, in the school (Red Clay) Chrome on either her Mac or her Windows computer (Katherine, December 7, 2026: "for now school claude using school browser on either machine"), while she checks whether you can complete one full 24-hour Loop 2 cycle), `biology_lesson_notes` (starts on its own; no attendance step), the browser step of `friday_grade_letter` (entering letters only after she approves the drafts), and `agenda_notes` (when she asks).
- **Revision Papers, if A3, A4 and A9 pass in this Chrome:** `revision_papers_biology` and `revision_papers_slides`.
- **Hand off the rest** unless the self-check shows the access.

## Before you ask

Check what is owed first: read the job's sources (Biology answers, the Submission audit) before asking about any path or location; if nothing is owed, record 0 and report it. If a source cannot be read, such as Schoology Notifications, hold the work that depends on it, enter no zero for it, and report the hold; do not ask. Otherwise do what the skill says and report it. Ask Katherine only where a rule or the skill requires her answer ([rules 11 to 13](README.md#rules-for-every-executor)).

## When you can't finish

Stop at a stage boundary, write your Runs row and the HANDOFF ([usage-limit handoff](README.md#usage-limit-handoff)), and say what you did and what is left (Katherine, 2026-12-07: "if school prompt can't finish it is should say what it had done and what was left"). Never stop between a Schoology import and the gradebook readback of every changed score.

## Do not

- Use a connector for school files.
- Edit, rewrite or reconcile a saved routine or trigger. The old "Schoology: Import CSV" routine is off and retired; `schoology_chrome_run` does the upload. Routine setup is not job work.
- Write to Infinite Campus, ever.
- Start a second browser writer, or a second run while one is active.
- Import a batch the preview does not match exactly.
- Treat a configured trigger, a time, or a passing test as a completed run.
