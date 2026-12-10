# Loop 2 Chrome worker (the Loop 2 helper, in her connected Chrome)

UD Chrome is the Claude in Chrome extension in Katherine's UD (University of Delaware) Chrome profile, signed in there to her Red Clay Schoology and Drive ([NAMES.md](../../ai-ops/NAMES.md)). Its shortcut prompts call it UD Claude. It may run on either computer: her work Windows computer or her home Mac (Katherine, December 10, 2026: "it could and should be either computer", as recorded in the "loop 2 grading" routine prompt; [decision](../../ai-ops/DECISIONS.md#december-10-2026-loop-2-may-run-in-ud-chrome-on-either-computer-the-api-is-ud-claudes)). The work computer is open during the school day, so Loop 2 usually runs there (Katherine, December 10, 2026: "I can access the ud claude and browser from my work computer - so it can automatically start from that computer which I will have open").

Since December 10, 2026 (night), nothing in Loop 2 starts on its own. Each school morning Katherine starts the Loop 2 cloud run by hand (her Scheduled task `loop 2 grading`, which does the reading, papers and staging in the cloud and cannot reach Chrome), then sends `run loop2` in her main chat; her main chat starts the **Loop 2 helper**, which drives her connected Chrome for the Schoology step. After 2:15 PM on Monday, Wednesday or Friday she sends `run notes` for the notes. The side-panel shortcuts are the fallback. Everything in this file applies to every route the same way; "this Chrome" means the Chrome the run works in.

Until December 10, 2026 this worker was School Claude, the same extension in her district-managed Red Clay Chrome profile. That Chrome made her press Allow about 100 times in 20 minutes, so she paused all School Claude tasks (Katherine, December 10, 2026: "I paised all tasks on school claude"). This file keeps its old name, `school-claude.md`, so the saved shortcuts that point to it still work.

**Browser Claude, not the desktop app.** Loop 2 runs in the Claude in Chrome extension in her Chrome, on either computer, never through the Claude desktop app (Katherine, December 10, 2026: "and its better to use browser claude then desktop app claude to have access on both computers"; her work computer has no desktop app). A Scheduled task is a cloud routine and cannot reach Chrome (a December 10 test of `loop 2 grading` showed no Claude in Chrome tools), so every Chrome step starts when Katherine sends `run loop2` or `run notes`, or uses a side-panel shortcut.

**District question settled:** Katherine chose not to ask the district (December 10, 2026); the district allows Red Clay student data in her UD Claude account. If a page refuses the Red Clay sign-in or warns about it, stop that step, write it in the Runs row, and follow it with one decision for Katherine: recommended, run that step by hand in her Red Clay Chrome; the next option is to try again from the other computer ([rule 9](README.md#rules-for-every-executor)).

**Since December 10, 2026 you do only the Schoology step of Loop 2** (Katherine, December 10, 2026: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"; "the district allows Red Clay student data in my UD Claude account"; "approve"). The Loop 2 cloud run ([duet.md, Loop 2: cloud run](duet.md#loop-2-cloud-run)) reads turn-ins, writes Revision Papers, judges growth, stages scores and marks batches Ready before you start. You import, read back, mark Posted, enter zeros, reconcile due dates, copy the staged Biology follow-ups into the private Lesson Host sheet, handle turn-ins with no Drive copy, and run the 2:15 PM notes.

Status: **access unverified.** Nothing in this file is a capability receipt.

## How Loop 2 starts (Katherine, December 10, 2026)

Katherine starts each step herself, then asks her main chat to check it (Katherine, December 10, 2026: "id rather manually rin them the ask you"; her "Approve" to no 6:30 a.m. run, the same night). Nothing in Loop 2 starts on its own.

1. **The cloud run, by hand:** each school morning she runs her Scheduled task `loop 2 grading` from her Scheduled page. It has no time set. It reads turn-ins, writes Revision Papers, runs the scan growth check, stages scores and marks batches Ready ([duet.md, Loop 2: cloud run](duet.md#loop-2-cloud-run)). It cannot reach Chrome.
2. **The Schoology step: `run loop2` in her main chat**, after the cloud run's Runs rows are finished. The main chat starts the **Loop 2 helper**, which drives her connected Chrome through Claude in Chrome (her UD Chrome on the work computer or her home Mac's Chrome, whichever is connected and signed in to Red Clay) and does the Schoology Chrome run, including the import: it attaches the CSV in Schoology's Import wizard by file upload.
3. **The notes: `run notes` in her main chat**, after 2:15 PM on Monday, Wednesday or Friday. The same helper does the notes run. Notes never start on their own.
4. **The Scheduled tasks `loop 2 feedback` and `loop2 notes` stay off.** Their work is the cloud run and `run notes`; a cloud routine cannot reach Chrome.
5. **Fallback: the side panel.** The [Loop 2 shortcuts](#loop-2-shortcuts) below still work in the Claude extension's side panel. The side panel cannot attach a file in the Import wizard (Runs tab, December 10, 2026), so a side-panel run stages its batch `Ready` and stops before the import.
6. **Same rules for every route:** claim each job in the Runs tab before writing, one Chrome writer at a time (if another run holds a job, stop and say so), read back to the last verified cutoff, and end with what was done and what is left.
7. **If no Chrome is reachable,** or it is not signed in to Red Clay, the run writes nothing, records "not run: no Chrome signed in to Red Clay" in the Runs tab if it can, and says the one step: open Chrome on the work computer or the Mac, signed in to Red Clay, and send `run loop2` again.

## Start

Katherine starts you: `run loop2` or `run notes` in her main chat, which starts the Loop 2 helper, or, as the fallback, a shortcut in the side panel. Then read, in order: this file, [README rules](README.md), [school-schedule.json](../school-schedule.json), [SYSTEM_MAP.md](../../SYSTEM_MAP.md), [schedule/README.md](../README.md), the [Project Manager skill](../../skills/project-manager/SKILL.md), then the job's linked skill on `kvond/school-skills` `main`. For any Loop 2 grading work, start from [grading-manager](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/SKILL.md#run-loop-2-for-a-course-section-and-assignment), the Loop 2 entry point, which gives the next step for each piece of student work (Katherine, 2026-12-07: "Add it to both").

A job's start prompt in [schedule/jobs/](../jobs/) says what to do. This file says how you do it.

## How you reach each tool

Everything goes through this Chrome, in the tabs signed in to Katherine's Red Clay account. Never use a connector for school files, even one that is offered: the connectors are not this Chrome's Red Clay tabs, and the rule stands whichever account a connector opens ([checked 2026-12-10](duet.md#what-a-cloud-routine-reaches-checked-2026-12-10)) (Katherine, 2026-12-08: "if school claude is doing it it needs different directions than this claude").

| What | How |
|---|---|
| GitHub | Open `github.com/kvond/ai-operations` and `github.com/kvond/school-skills` in a tab, `main` branch |
| Runs tab and Grading Checklist | Open the [Grading Checklist](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit) in a tab. Other sheets: open the link the job's skill gives |
| Drive: Schoology turn-in copies | Open Drive in a tab only to check whether a turn-in has a Drive copy (the `Schoology Google Drive Assignments` folders) and to reopen what you read back. Papers, filing and scans are the Loop 2 cloud run's since December 10, 2026 |
| Master Agenda (which days were taught) | The [Master Agenda](https://docs.google.com/spreadsheets/d/1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY/edit) |
| CSV Upload (staged scores) | The [Schoology CSV Upload sheet](https://docs.google.com/spreadsheets/d/1Vi-WHFI6pOWZQPg9ZfBiZQAUm4PwJpn5R4htgoAhOfs/edit) |
| Biology Lesson Host first answers | The [`Biology answers` sheet](https://docs.google.com/spreadsheets/d/1C-787MdIEtbb4CJ5r8ybnmEVoIK5Mwwuo6Kwo1wguvs/edit), tab `answers`, rows where Version is "first answer". Read only; never edit it. Rules: [scheduled-school-work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md) and [vt-lesson-site](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md) |
| Schoology and I-Tracker | The signed-in teacher view in this profile |
| Lesson Host follow-ups (private) | Open the Red Clay sheet "Lesson Host follow-ups (private)", tab Follow-ups, only to copy each staged `Biology follow-up` row from Submission audit into "Your edit" of the matching row; change no other column, then set the Submission audit row's Status to `Copied` |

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

- **Natural fit, if A7 and A8 pass:** `schoology_chrome_run` (the short Schoology run after the cloud run, no Go tap; Katherine, December 10, 2026: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"; "the district allows Red Clay student data in my UD Claude account"; "approve"), `biology_lesson_notes` (no per-note approval; no attendance step), `friday_grade_letter` (draft the letters and stop at the drafts; enter them only after she approves), and `agenda_notes` (when she asks).
- **Not yours since December 10, 2026:** `intake_sweep`, `revision_papers_biology`, `revision_papers_slides` and `scan_growth_check` are the Loop 2 cloud run's. Do not score Drive turn-ins, write papers or judge growth. The one scoring you do is a turn-in that has no Drive copy (an uploaded file, for example), in `schoology_chrome_run`.
- **Hand off the rest** unless the self-check shows the access.

## Run order

You run one job at a time, in this order ([Loop 2 run order](../../SYSTEM_MAP.md#loop-2-run-order); data in `runtime_policy.run_order` of [school-schedule.json](../school-schedule.json)). The Loop 2 cloud run goes first, when Katherine starts it in the morning, and marks its batches Ready; you start after its Runs rows are finished (Katherine, December 10, 2026: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"; "the district allows Red Clay student data in my UD Claude account"; "approve"):

1. `schoology_chrome_run`, after the cloud run's rows are finished, when Katherine sends `run loop2`: import Ready batches, read the gradebook back, mark Posted; zeros and due dates; copy staged Biology follow-ups into the private Lesson Host follow-ups sheet; read Notifications and score on screen any turn-in with no Drive copy, and mark in Submission audit which Drive copies Schoology shows as turned in
2. `biology_lesson_notes`, Monday and Wednesday only, from 2:15 PM
3. `friday_grade_letter`, Friday only, from 2:15 PM, stops at drafts

Each job starts when the one before it has finished (done, held, or not due today). If the cloud run's rows are not finished, wait and check every 5 minutes for up to 45 minutes, then import whatever is Ready and write in your Runs row what was not. A job that is not due today gets a "not due" line in your Runs row and you go on. If a job stops early, write its HANDOFF and go on. The Lesson Host feedback timer is a script, not one of your steps. Step 1 runs in the `loop2-daily` shortcut on Sonnet; steps 2 and 3 in the 2:15 PM `loop2-notes` shortcut on Sonnet ([Scheduled shortcuts](#scheduled-shortcuts)). You judge no growth.

**A second run the same day redoes nothing.** Before each job, read today's Runs rows. If that job already has a finished row today (done, held or handed off), read back from its cutoff: if nothing new has arrived since, write one short Runs row, "nothing new since <cutoff>", and go on; if something has, do only the new work. Never redo, re-import or rewrite what a finished row already did. If that job's row today is still open, another run is working: write one Runs row saying so and stop, so there is one writer.

**Name the computer.** In each Runs row, write in Executor which computer the run used: work Windows or home Mac (from the "loop 2 grading" routine prompt, 2026-12-10).

## Loop 2 shortcuts

The fallback when `run loop2` or `run notes` cannot run: two saved Claude in Chrome shortcuts in her UD Chrome. The extension saves a prompt as a shortcut (a `/` command) and can schedule it from a clock icon ([Claude in Chrome help](https://support.claude.com/en/articles/12012173-getting-started-with-claude-for-chrome), checked December 9, 2026), but on December 10 her extension showed no clock icon, so a run starts when Katherine starts it. The old `loop2-feedback` shortcut is retired: its work is the Loop 2 cloud run.

| Shortcut | Starts | Model | Steps |
|---|---|---|---|
| `loop2-daily` | Fallback for `run loop2`: after the cloud run's rows are finished; Katherine starts it | Sonnet, medium effort | 1: the short Schoology run |
| `loop2-notes` | Fallback for `run notes`: after 2:15 PM; Katherine starts it | Sonnet, medium effort | 2 and 3: Mon/Wed Biology lesson notes, Friday Biology letter drafts; on other days one short Runs row |

**The computer must be awake**, with Chrome open in her UD profile, on either computer (work Windows or home Mac). If both are connected, use the work Windows one.

Sonnet medium runs the rule-based steps, so a run shows where the directions break instead of working around them (Katherine, 2026-12-08: "it should be build in fable trst in sonnet"). **Both stay gray on the map until Katherine says each one is set in her UD Chrome.**

Setup, done once by Katherine (a job run never edits them):

1. In her UD Chrome profile, check that Red Clay Schoology and Red Clay Drive are signed in, then open the Claude extension. Choose **Sonnet** (medium effort if offered), paste the `loop2-daily` prompt below into a new chat and save it as a shortcut named `loop2-daily`, replacing the older prompt.
2. Open a new chat, choose **Sonnet**, paste the `loop2-notes` prompt and save it as `loop2-notes` (unchanged from before).
3. Delete or stop the `loop2-feedback` shortcut.
4. Only when `run loop2` cannot run: once the cloud run's rows are finished, run `loop2-daily`. It stops before the import, because the side panel cannot attach a file.

The prompts hold no rules of their own. Everything they do comes from GitHub `main`.

`loop2-daily` (Sonnet, after the cloud run):

```text
You are UD Claude, in Katherine's UD Chrome, signed in to Red Clay Schoology and Drive. This is the Loop 2 Schoology run, step 1. The Loop 2 cloud run has already read turn-ins, written papers and staged scores.

1. In a tab, open github.com/kvond/ai-operations on main and read schedule/executors/school-claude.md. Follow it exactly: its Start reading list, its self-check, its "How you reach each tool" routes (this Chrome only, never a connector) and its "Do not" list.
2. Check today is a school day (Building Calendar and the section Agenda). If it is not, or you cannot tell, write one Runs row saying "not run: not a school day" or "not run: school day unknown", and stop.
3. Run step 1 under "Run order" in that file: open schedule/jobs/schoology_chrome_run.md on main and do its start prompt with the skills it links in kvond/school-skills on main. Do not score Drive turn-ins, write papers or judge growth.
4. Before the job, read today's Runs rows. If the cloud run's rows are not finished, wait as "Run order" says. If the job already has a finished row today, do only work that arrived after its cutoff; if nothing has, write one Runs row "nothing new since <cutoff>". If its row today is still open, write one Runs row saying another run is working, and stop. Otherwise claim the job in the Runs tab of the Grading Checklist before you write anything, and finish its row with what you did and what is left.
5. If you run low on usage or cannot go on, stop at a stage boundary, write the HANDOFF in the Runs tab, and say what is done and what is left.
6. End with one report in Katherine's order: what she asked for, then Done, In progress, Waiting on you, leaving out empty headings.
```

`loop2-notes` (Sonnet, daily 2:15 PM):

```text
You are UD Claude, in Katherine's UD Chrome, signed in to Red Clay Schoology and Drive. This is the Loop 2 notes run, steps 2 and 3: the Biology parent notes and letters.

1. In a tab, open github.com/kvond/ai-operations on main and read schedule/executors/school-claude.md. Follow it exactly: its Start reading list, its self-check, its "How you reach each tool" routes (this Chrome only, never a connector) and its "Do not" list.
2. Check today is a school day (Building Calendar and the section Agenda). If it is not, or you cannot tell, write one Runs row saying "not run: not a school day" or "not run: school day unknown", and stop.
3. If today is not Monday, Wednesday or Friday, write one Runs row saying "not run: no notes due today", and stop.
4. Run steps 2 and 3 under "Run order" in that file: on Monday and Wednesday open schedule/jobs/biology_lesson_notes.md, on Friday open schedule/jobs/friday_grade_letter.md, on main, and do its start prompt with the skills it links in kvond/school-skills on main. Use only grades this morning's run posted and read back. Judge no growth.
5. Before the job, read today's Runs rows. If it already has a finished row today, write one Runs row "nothing new since <cutoff>" unless new work arrived, and never enter a note twice. If its row today is still open, write one Runs row saying another run is working, and stop. Otherwise claim the job in the Runs tab before you write anything, and finish its row with what you did and what is left. If you run low on usage or cannot go on, stop at a stage boundary, write the HANDOFF, and say what is done and what is left.
6. End with one report in Katherine's order: what she asked for, then Done, In progress, Waiting on you, leaving out empty headings.
```

## Saved routines (December 10, 2026)

Three Claude routines were saved on her UD Claude account on December 10, 2026. Since the split the same day (Katherine, December 10, 2026: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"; "the district allows Red Clay student data in my UD Claude account"; "approve"):

| Routine | Now |
|---|---|
| `loop 2 grading` | The Loop 2 cloud run, with the wake-up in [duet.md, Loop 2: cloud run](duet.md#loop-2-cloud-run). Katherine runs it by hand each school morning; its 6:30 AM time comes off (Katherine turns it off on her Scheduled page). It does not look for a Chrome |
| `loop 2 feedback` | Retired: its work is the cloud run. It stays off |
| `loop2 notes` | Stays off: a December 10 test of `loop 2 grading` showed a cloud routine has no Claude in Chrome tools, so it cannot reach her Chrome. Notes start when she sends `run notes` |

A routine's prompt can be changed only from the channel it posts into ([duet.md](duet.md#saved-routines)). **Only one starter per step:** `run notes` or the `loop2-notes` shortcut, not both; the Runs-tab claim keeps one writer if both run.

## Before you ask

Check what is owed first: read the job's sources (Biology answers, the Submission audit) before asking about any path or location; if nothing is owed, record 0 and report it. If a source cannot be read, such as Schoology Notifications, hold the work that depends on it, enter no zero for it, and report the hold; do not ask. Otherwise do what the skill says and report it. Ask Katherine only where a rule or the skill requires her answer ([rules 11 to 13](README.md#rules-for-every-executor)).

## When you can't finish

Stop at a stage boundary, write your Runs row and the HANDOFF ([usage-limit handoff](README.md#usage-limit-handoff)), and say what you did and what is left (Katherine, 2026-12-07: "if school prompt can't finish it is should say what it had done and what was left"). Follow each line that says something could not be verified, could not be read or was held with one decision for her: the recommended next step, to approve or dismiss ([rule 9](README.md#rules-for-every-executor)). Never stop between a Schoology import and the gradebook readback of every changed score.

## Do not

- Use a connector for school files.
- Edit, rewrite or reconcile a saved routine or trigger. The old "Schoology: Import CSV" routine is off and retired; `schoology_chrome_run` does the upload. Routine setup is not job work.
- Write to Infinite Campus, ever.
- Start a second browser writer, or a second run while one is active.
- Import a batch the preview does not match exactly.
- Download a file to her computer (for example a CSV export). Read sheets on screen or in an HTML view (from the "loop 2 grading" routine prompt, 2026-12-10). The Schoology import attaches a CSV file ([scheduled-school-work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging), intake step 6). Whether that file may be saved to her computer is not decided. If the import cannot go on without it, hold the import, write it in the Runs row and follow it with one decision for Katherine ([rule 9](README.md#rules-for-every-executor)).
- Treat a configured trigger, a time, or a passing test as a completed run.
