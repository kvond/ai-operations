# Operating map

> School skills are maintained in [kvond/school-skills](https://github.com/kvond/school-skills). This page describes handoffs, not whether jobs are enabled. Confirm live state in the saved task. During the Duet pause, Dot writes the Hub Morning School Brief; there is no fallback grade importer.

The whole school system on one page: what happens in what order, who may do each step, and what access it needs. It is written for any AI.

This map gives order and roles only. The procedure for each step is its linked skill. Times come from each account's saved task and Katherine's private School Operations Schedule; where they differ from a time here, they win. Live bindings stay in Katherine's private School Workflow Map and School Operations Schedule Pages. Decisions are in [`ai-ops/DECISIONS.md`](ai-ops/DECISIONS.md), names in [`ai-ops/NAMES.md`](ai-ops/NAMES.md), and the shared rules in the [Working Agreements](skills/project-manager/working-agreements.md).

## How any AI uses this map

1. Find the step you were asked to do in the three loops below. Steps run in the order listed.

2. Read its **Needs** column. If you do not have that access, stop. Say which access is missing and who holds the step. Do not work around it.

3. Read its **Writer** column. If you are not that writer, prepare only: read, check, draft or propose, then hand the result to the writer.

4. Open the linked skill on GitHub `main` and follow it. Do not work from a copy in another account, a Page or Slack.

5. Asked "what's next?": find the first step in the loop whose input is verified and whose result is not, and start there.

6. Finish the batch, then report once: what was verified, the links and the next owner. Send each decision Katherine must make to Executive's decision queue ([agreement 11](skills/project-manager/working-agreements.md)): one at a time, with options and a link to the exact item. A saved schedule, a draft or a passing test is not a finished outcome.

A browser extension is named in **Needs** only where the step cannot be done without one.

Use [the current Schoology procedure](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) for grade import and due dates. The [architecture snapshot](ai-ops/architecture/overview.md) can be older than the current skill; do not use it to start jobs.

## Rules for every step

- Katherine decides teaching changes, releases and anything new. Questions and proposals do not authorize a step.
- One writer per live place per batch. If the writer is blocked, the batch waits; no second writer starts.
- Schoology is the one grade destination. No AI acts in Infinite Campus; it fills from the Schoology sync.
- Student and family records stay in school tools: never in GitHub, Slack or a personal AI account.
- No publishing, sending, deleting or changing a canonical file without a standing rule or Katherine's approval. The standing rules are named in the steps below.
- Tests use fictional students only.
- No new rubric criteria, scales or tallies. Use Katherine's own measures.
- The November 2 book hold stands: no automated chapter or manuscript writes.

## Roles

Any AI may hold a role if it has the access in **Needs**. Where a decision or skill names the holder, only that holder does the writing.

| Role | Writes to | Needs | Holder now, and source |
|---|---|---|---|
| Coordinator | Grading Checklist, Schoology CSV Upload, returned scans, and school Drive filing | Authorized school Drive access | Dot or the assigned cloud worker; stages grades but does not import them |
| Agenda writer | `Agenda 26-27 CLEAN` | Authorized Agenda editor | The agent Katherine directs for a specific edit, or Katherine in Hub Lessons |
| Schoology writer | Schoology assignments, due dates and gradebook | The appropriate authorized school session; grade import runs only in Katherine’s signed-in UD Chrome on Windows | Use [the Chrome run](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) for grade import. Do not switch writers while Duet is unavailable |
| Lesson site releaser | The live Lesson Host | Authorized Apps Script editor and release approval | The assigned releaser, following the [lesson-site-release skill](https://github.com/kvond/school-skills/blob/main/skills/lesson-site-release/SKILL.md) |
| Parent notes poster | I-Tracker Pro notes for Biology families | A signed-in school browser session with I-Tracker Pro and Schoology | Dot ([Sunday Biology Parent Notes](https://github.com/kvond/school-skills/blob/main/skills/sunday-biology-parent-notes/SKILL.md)) |
| Drafter | Draft files, guides, deck copies and GitHub branches only | GitHub; read access to publisher materials and decks | Any AI; the plan gives heavy work to Claude Duet |
| Light deck updater | VT decks in the school Drive | Edit access to the deck | School OpenAI (plan; edit access not yet verified) |
| Image, video and notebook helper | Files handed back only | Gemini and NotebookLM | School Gemini (plan; each pilot unverified) |
| Reviewer | Review comments only | GitHub | Any AI that did not write the change |
| Katherine | Teaching, printing, handing out, scanning, approvals | | Katherine |

## Loop 1: plan, teach, reflect, update

| # | Step | When, or after | Writer | Needs | Skill | Done when |
|---|---|---|---|---|---|---|
| 1.1 | Two-week change list and readiness | Thursday 3 p.m. Eastern | Coordinator | Building Calendar, Agenda, decks, guides | [Two Week Lesson Preparation](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#two-week-lesson-preparation) | A readiness list and one Buy / Bring / Mix or test / Print handoff. Katherine confirms any change that affects teaching |
| 1.2 | Independent title and date check | Right after 1.1 | Any second AI, read-only | Agenda and the skills | Same skill | A discrepancy list, or "no discrepancies" |
| 1.3 | Teacher Guide | When a lesson has no reviewed guide | Drafter | Publisher teacher materials | [teacher-guide](https://github.com/kvond/school-skills/blob/main/skills/teacher-guide/SKILL.md) | The guide meets the skill. Katherine reads it |
| 1.4 | Deck images, video notes, unit notebook (optional) | When 1.3 or 1.5 needs them | Image, video and notebook helper | Gemini, NotebookLM | [prompts 16–18](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/README.md) | Files handed back; nothing live written |
| 1.5 | Deck work | After 1.1 is confirmed | Drafter for heavy work, light deck updater for light work; the coordinator places a finished deck | Edit access to the deck to place it | [vt-skill](https://github.com/kvond/school-skills/blob/main/skills/vt-skill/SKILL.md) | The deck passes the vt-skill checks. Katherine reviews it |
| 1.6 | Worksheets and handouts | With 1.5 | Drafter | Read access to the lesson | [simplify-teaching-materials](https://github.com/kvond/school-skills/blob/main/skills/simplify-teaching-materials/SKILL.md) | Ready to print |
| 1.7 | Biology lesson page: build, check, stage | After the deck is finished | Drafter | GitHub; a headless browser for checks | [vt-lesson-site](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md) | A staged bundle with passing checks. Staged is not live |
| 1.8 | Biology lesson page: go live | Only after Katherine's yes for that release | Lesson site releaser | Red Clay Chrome profile with a browser extension | [lesson-site-release](https://github.com/kvond/school-skills/blob/main/skills/lesson-site-release/SKILL.md) | "Now serving" recorded, pages checked, rollback ready |
| 1.9 | Morning School Brief | Each school morning; time in the saved task | The saved task's owner | Building Calendar, Agenda, Grading Checklist run receipts and Open Threads | [Morning School Brief](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#morning-school-brief) | One short brief, follow-ups first |
| 1.10 | School-day text reminders | 6:30 a.m., 7:15 a.m., 2:15 p.m. wrap | Dot | A verified texting connection | [School-day text reminders](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#school-day-text-reminders) | Only open teacher actions texted; quiet otherwise |
| 1.11 | Lesson site daily check (read-only) | On demand, or according to an enabled verified task | Assigned lesson-site checker | Authorized school session | [lesson-site-release](https://github.com/kvond/school-skills/blob/main/skills/lesson-site-release/SKILL.md) | Short report only if there is a problem |
| 1.12 | Teach and reflect | The school day | Katherine | | | Record what was taught or moved |
| 1.13 | Update the Agenda from Katherine’s changes | On request | Agenda writer | Edit access to the Agenda | [schoology-interface §1](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#1-update-the-agenda-from-katherines-end-of-day-changes) | Reopen the exact cells and verify the requested changes |
| 1.14 | Carry approved Agenda changes into Schoology | At the end of the authorized afternoon Chrome run, even if no grades were eligible | Schoology writer | Signed-in UD Chrome on Windows | [schoology-interface §6](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) | Reopen the exact assignment and confirm its due date |
| 1.15 | Create a lesson's Schoology assignment | Only with existing authorization | Schoology writer | Red Clay Chrome profile with a browser extension | [schoology-interface §3](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#3-create-a-lessons-assignment) | Saved and read back |

## Loop 2: take in work, give feedback, revise, grade

| # | Step | When, or after | Writer | Needs | Skill | Done when |
|---|---|---|---|---|---|---|
| 2.1 | Intake sweep | One configured weekday cloud sweep, only when enabled, or an on-demand request | Coordinator | Grading Checklist’s Submission audit for Chrome intake, authorized FILES and SCANS, and Lesson Host answers from Cycle 09 | [Intake and CSV staging](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) | Write the sweep receipt to the Grading Checklist, not the Hub. Name any unchecked source |
| 2.2 | Stage verified scores and mark the batch Ready | Same run | Coordinator | Edit access to Schoology CSV Upload and the Grading Checklist | Same skill, steps 3–4 | The CSV checked against the verified rows, then marked Ready |
| 2.3 | Feedback and Revision Papers | Morning run; time in the saved task | Coordinator | Grading Checklist; approved private student folders | [student-feedback](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md) | A new-only packet, logged |
| 2.4 | Print, hand out, collect, scan | In class | Katherine | | | Scans uploaded to the school Drive SCANS folder |
| 2.5 | File returned scans | Dot's next intake sweep after Katherine uploads them to the school Drive SCANS folder | Coordinator | School Drive edit access to the SCANS folder (Katherine, December 3) | [student-feedback](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md) | Receipt logged, no duplicates |
| 2.6 | Import the Ready batch into Schoology | The teacher’s Go or equivalent direct instruction starts the authorized afternoon Chrome run | Claude Duet | Signed-in UD Chrome on Katherine’s Windows computer | [schoology-interface §6](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) | Reload the correct gradebook, read back each saved score, then log the result in the Grading Checklist. No substitute grade writer |
| 2.7 | Infinite Campus | Whenever Schoology syncs | No AI | | | IC matches Schoology |
| 2.8 | Sunday Biology Parent Notes | Sundays: 9 a.m. draft, then automatic post (it rechecks the 2:30 a.m. sweep first) | Parent notes poster | A signed-in school browser session with I-Tracker Pro and Schoology | [Sunday Biology Parent Notes](https://github.com/kvond/school-skills/blob/main/skills/sunday-biology-parent-notes/SKILL.md) | Each note posted only after its guardian matches the current roster; any note that cannot be checked is held |
| 2.9 | Class growth summary and teaching note (preview) | After a completed lesson | Any AI, read-only | Verified school records | [whole-class-records-and-teaching-notes](https://github.com/kvond/school-skills/blob/main/skills/whole-class-records-and-teaching-notes/SKILL.md) | An aggregate table only |
| 2.10 | Parent email | Only when Katherine asks | The AI she asks | Gmail drafts | | A draft. Katherine sends it |

## Loop 3: maintain and improve

| # | Step | When, or after | Writer | Needs | Skill | Done when |
|---|---|---|---|---|---|---|
| 3.1 | Find the owner, if unclear | Before any work whose owner is unknown | Any AI | This repo | [ai-operations-router](skills/ai-operations-router/SKILL.md) | One owner and executor named |
| 3.2 | Find problems | Mon., Wed. and Thu. 11 p.m. Eastern; Saturday morning weekly review; on demand | The saved task's owner; any AI on demand | Run receipts and this repo | [improve-system](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md) | Expected and observed outcomes compared |
| 3.3 | Draft one bounded fix | After 3.2 | Drafter | GitHub; a `claude/` or `codex/` branch | [review and merge](ai-ops/review-and-merge.md) | A draft PR with passing checks and fictional-data tests |
| 3.4 | Independent review | After 3.3 | Reviewer | GitHub | Same | The exact latest commit reviewed |
| 3.5 | Merge | After 3.4 and passing checks | The reviewing agent from 3.4, never the author ([agreement 22](skills/project-manager/working-agreements.md)) | GitHub | Same | Merged. Executive tells Katherine afterward, and she may ask for a revert |
| 3.6 | Turn a schedule on or change it | Only after its pilot passes | That account's owner | That account's own scheduler | | The saved schedule read back in that account. GitHub only describes schedules |
| 3.7 | Check the next real run | After 3.5 or 3.6 | The saved task's owner | Run receipts | [improve-system](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md) | Keep, revise or reverse the fix |
| 3.8 | Drive tidy | When needed | Dot only; others propose a move list | School Drive | [drive-tidy](https://github.com/kvond/school-skills/blob/main/skills/drive-tidy/SKILL.md) | Every move logged; live files refused. Only Katherine empties `~delete` |
| 3.9 | GitHub maintenance | Monthly | The scheduled GitHub Action; an archive or enforce run only when Katherine approves it | GitHub | [github-maintenance](https://github.com/kvond/school-skills/blob/main/skills/github-maintenance/SKILL.md) | Report read; proposals decided |
| 3.10 | Record a decision | When Katherine decides | Any AI | GitHub | [`ai-ops/DECISIONS.md`](ai-ops/DECISIONS.md) | Merged through a PR |

## What passes between the loops

| Route | What carries over |
|---|---|
| 1 → 2 | The reviewed assignment, verified student links and due date for the exact lesson and section |
| 2 → 1 | Verified completion, revision and writing-growth evidence for reflection and the next lesson |
| 1 and 2 → 3 | Missing links, filing or scoring gaps, and recurring problems, with expected and observed outcomes |
| 3 → 1 and 2 | The approved skill revision and any separately verified schedule change, for the next run |

## A week at a glance

See [the weekly school schedule](https://github.com/kvond/optimized-system/blob/main/schedule/weekly-schedule.md) for current timing and verification status. The saved task controls runtime.

| When (Eastern) | What |
|---|---|
| Sunday 2:30 a.m. | Intake sweep and Schoology CSV Upload prep (2.1, 2.2) |
| Sunday 9 a.m. | Parent notes: draft and automatic post (2.8) |
| School mornings | Morning School Brief (1.9). Other work only if assigned or an enabled task actually ran |
| School day | Katherine teaches (1.12) |
| School-day afternoon | One cloud sweep if enabled (2.1); the authorized Chrome run is a separate teacher-triggered step (2.6 and 1.14) |
| Weekdays 3 p.m. | Existing Dot due-date check (1.14); independent of Ready grade batches |
| Evening | Apply an Agenda change only when requested (1.13) |
| Thursday 3 p.m. | Two Week Lesson Preparation (1.1) |
| Mon., Wed., Thu. 11 p.m. | Maintenance (3.2) |
| Saturday morning | School Operations Weekly Review (3.2) |

The proposed morning Agenda check is a separate pass: it must run with no Ready grade batch or when import is blocked. Keep the existing weekday 3 p.m. task enabled until the replacement has a no-batch run receipt and signed-in Schoology readback. Then switch the date writer once, without adding a second one.

## Not verified in this repository

Treat these as unknown, not as done or failed.

- **Retired route:** home Mac → School Claude is historical evidence, not an active handoff. Do not use it to post grades.
- **Schoology posting evidence:** look for the exact batch in the Grading Checklist’s Posted log; a Ready CSV or a sweep receipt does not establish a saved grade.
- **The weekday 2:15 p.m. School Claude task.** Katherine clarified on December 1 that 2:15 p.m. is intended for grade import, not Cycle 09 feedback. Its saved prompt, enabled state and end-to-end result have not been read back in Red Clay Chrome; see [the weekly school schedule](https://github.com/kvond/optimized-system/blob/main/schedule/weekly-schedule.md). Do not run a second writer or retire the existing procedure on the strength of this record.
- **The School AI Workflow Plan 2026-27.** It is a plan. Nothing in it is installed or scheduled unless that account's saved task shows it.
- **Which Lesson Host version is live.** Check the editor and the release record before a release.

## Open questions

None. Katherine settled the last one on December 1: School Claude writes the Agenda.
