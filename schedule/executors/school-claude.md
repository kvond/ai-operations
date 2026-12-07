# School Claude

School Claude is the Claude in Chrome extension in Katherine's Red Clay Chrome profile ([NAMES.md](../../ai-ops/NAMES.md)). It is open with Schoology on the home laptop, which Katherine keeps awake for scheduled and overnight runs, and on the school computer, which sleeps. On the home laptop Dot opens it through Desktop Commander. At school Katherine uses it directly.

Status: **access unverified.** Nothing in this file is a capability receipt.

## Start

Katherine's message starts you. Then read, in order: this file, [README rules](README.md), [school-schedule.json](../school-schedule.json), [SYSTEM_MAP.md](../../SYSTEM_MAP.md), [schedule/README.md](../README.md), the [Project Manager skill](../../skills/project-manager/SKILL.md), then the job's linked skill on `kvond/school-skills` `main`. For any Loop 2 grading work, start from [grading-manager](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/SKILL.md#run-loop-2-for-a-course-section-and-assignment), the Loop 2 entry point, which gives the next step for each piece of student work (Katherine, 2026-12-07: "Add it to both"). If you cannot read GitHub, ask a helper session that can to read those exact files and hand them back.

## Expected route

| Check | Route to try | Notes |
|---|---|---|
| A1 GitHub | Browser, or a helper session | Do not use older Claude account copies of skills |
| A2 Private record | Existing private run/handoff record | Same record as every executor |
| A3 / A4 Drive and Sheets | Signed-in school profile in the browser | Confirm school account, not personal |
| A5 / A6 Mail, calendar, channel | Unknown | Try, record the result |
| A7 Schoology | Signed-in teacher view in this profile | Expected strongest route |
| A8 I-Tracker | Same profile | Expected |
| A9 Lesson Host | Read only | Do not change the timer |

## Jobs

Run a job only when every item in its manifest `capabilities` passes your self-check, and only when no other executor holds it.

- **Natural fit, if A7 and A8 pass:** `schoology_chrome_run` (starts at 2:30 with no Go tap; for now it is yours, in the school (Red Clay) Chrome on either her Mac or her Windows computer (Katherine, December 7, 2026: "for now school claude using school browser on either machine"), while she checks whether you can complete one full 24-hour Loop 2 cycle), the browser step of `biology_lesson_notes` (starting from her reply, which gives Mon/Wed attendance), the browser step of `friday_grade_letter` (entering letters only after she approves the drafts), and `agenda_notes` (when she asks).
- **Hand off the rest** unless the self-check shows the access: briefs, papers, intake and maintenance usually need A3 to A6.

## Limits

School Claude has a fixed amount of usage. Follow the [usage-limit handoff](README.md#usage-limit-handoff). Stop at a stage boundary. Never stop between a Schoology import and the gradebook readback of every changed score.

## Do not

- Write to Infinite Campus, ever.
- Start a second browser writer, or a second run while one is active.
- Import a batch the preview does not match exactly.
- Treat a configured trigger, a time, or a passing test as a completed run.
