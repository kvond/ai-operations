# UD Chrome (Loop 2 Chrome worker)

UD Chrome is the Claude in Chrome extension in Katherine's UD (University of Delaware) Chrome profile, signed in there to her Red Clay Schoology and Drive ([NAMES.md](../../ai-ops/NAMES.md)). Its prompts call it UD Claude. It may run on either computer: her work Windows computer or her home Mac (Katherine, December 10, 2026: "it could and should be either computer", as recorded in the "loop 2 grading" routine prompt; [decision](../../ai-ops/DECISIONS.md#december-10-2026-loop-2-may-run-in-ud-chrome-on-either-computer-the-api-is-ud-claudes)). The work computer is open during the school day, so Loop 2's Chrome runs start there (Katherine, December 10, 2026: "I can access the ud claude and browser from my work computer - so it can automatically start from that computer which I will have open").

Until December 10, 2026 this worker was School Claude, the same extension in her district-managed Red Clay Chrome profile. That Chrome made her press Allow about 100 times in 20 minutes, so she paused all School Claude tasks (Katherine, December 10, 2026: "I paised all tasks on school claude"). This file keeps its old name, `school-claude.md`, so the saved shortcuts that point to it still work.

**Browser Claude, not the desktop app.** Loop 2 runs in the Claude in Chrome extension in her Chrome, on either computer, never through the Claude desktop app (Katherine, December 10, 2026: "and its better to use browser claude then desktop app claude to have access on both computers"; her work computer has no desktop app). Since December 21, 2026 the runs start on their own: one scheduled task in her Claude Duet main chat, "loop2 closure (2:35 PM)", wakes the closure task, and that task drives this Chrome on her work Windows computer through Claude Duet (Katherine, December 21, 2026: "I don't want to be the one to trigger this"; "2:15 should say open schoology in UD browser work computer with claude duet - change the time to 2:15 and the notes to 2:30 so Im still at school"). See [Scheduled shortcuts](#scheduled-shortcuts). Katherine can still start a run by typing it in her main chat.

**Unchecked:** nobody has confirmed that the district allows Red Clay sign-ins in a personal Chrome profile. If a page refuses the sign-in or warns about it, stop that step, write it in the Runs row, and follow it with one decision for Katherine: recommended, she asks the district; the next option is to run that step by hand in her Red Clay Chrome ([rule 9](README.md#rules-for-every-executor)).

**Current ownership.** Claude Duet owns Loop 2 grading, feedback decisions and score staging, then marks validated batches Ready. The existing Schoology API timer is the only score poster, in its weekday 7 a.m. run and its independent existing 3:00–3:30 p.m. backup. OpenAI Astra owns two-week lesson preparation and preflight. UD Chrome handles the 2:35 p.m. browser closure: it records turn-ins for Duet, handles due dates and sync, and delivers only feedback already staged by Duet. It never scores, imports, or posts grades, and it stages one thing only: that day's due-date zeros, in its Chrome tab of the CSV Upload right after the Notifications read, so the timer's afternoon pass, about 3:00 to 3:30 p.m., posts them the same day (Katherine, 2026-12-16: "always give zeros on the same day it is due. zeros can be upgraded if they turn the work in within 2 weeks"; Katherine, 2026-12-28: "keep same day zeros"). If that pass has already run, they wait for the 7 a.m. pass and the Runs row says so. A Schoology-only turn-in is handed to Duet and held if Duet cannot access the work through an approved source.

Status: **access unverified.** Nothing in this file is a capability receipt.

## Start

The 2:35 PM scheduled task, or Katherine's message, starts you. Then read, in order: this file, [README rules](README.md), [school-schedule.json](../school-schedule.json), [SYSTEM_MAP.md](../../SYSTEM_MAP.md), [schedule/README.md](../README.md), the [Project Manager skill](../../skills/project-manager/SKILL.md), then the job's linked skill on `kvond/school-skills` `main`. For any Loop 2 grading work, start from [grading-manager](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/SKILL.md#run-loop-2-for-a-course-section-and-assignment), the Loop 2 entry point, which gives the next step for each piece of student work (Katherine, 2026-12-07: "Add it to both").

A job's start prompt in [schedule/jobs/](../jobs/) says what to do. This file says how you do it.

## How you reach each tool

Everything goes through this Chrome, in the tabs signed in to Katherine's Red Clay account. Never use a connector for school files, even one that is offered: the connectors are not this Chrome's Red Clay tabs, and the rule stands whichever account a connector opens ([checked 2026-12-10](duet.md#what-a-cloud-routine-reaches-checked-2026-12-10)) (Katherine, 2026-12-08: "if school claude is doing it it needs different directions than this claude").

| What | How |
|---|---|
| GitHub | Open `github.com/kvond/ai-operations` and `github.com/kvond/school-skills` in a tab, `main` branch |
| Runs tab and Grading Checklist | Open the [Grading Checklist](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit) in a tab. Other sheets: open the link the job's skill gives |
| Drive: Schoology turn-in copies | Open Drive in a tab only to check whether a turn-in has a Drive copy (the `Schoology Google Drive Assignments` folders) and to reopen what you read back; also open SCANS, read only, for the closure's zero check (school-skills schoology-interface §6, step 2). Papers, filing and scanning are the Loop 2 cloud run's since December 10, 2026 |
| Master Agenda (which days were taught) | The [Master Agenda](https://docs.google.com/spreadsheets/d/1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY/edit) |
| CSV Upload (staged scores) | The [Schoology CSV Upload sheet](https://docs.google.com/spreadsheets/d/1Vi-WHFI6pOWZQPg9ZfBiZQAUm4PwJpn5R4htgoAhOfs/edit) |
| Biology Lesson Host first answers | The [`Biology answers` sheet](https://docs.google.com/spreadsheets/d/1C-787MdIEtbb4CJ5r8ybnmEVoIK5Mwwuo6Kwo1wguvs/edit), tab `answers`, rows where Version is "first answer". Read only; never edit it. Rules: [scheduled-school-work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md) and [vt-lesson-site](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md) |
| Schoology and I-Tracker | The signed-in teacher view in this profile |
| Infinite Campus attendance (Mon/Wed notes run only) | ClassLink > Infinite Campus in this profile. Read only; change nothing there (Katherine, 2026-12-15) |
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
| A10 Infinite Campus attendance | ClassLink > Infinite Campus in this profile, read only | Notes run only. A sign-in page or IC not opening fails only this check: never type a password, attendance counts as not confirmed, and the notes job still runs (notes for students who did no work are held) |

## Jobs

Run a job only when every item in its manifest `capabilities` passes your self-check, and only when no other executor holds it.

- **Natural fit, if A7 and A8 pass:** `schoology_chrome_run` (browser-only closure: turn-in receipts, that day's due-date zeros staged in the CSV Upload, due dates, delivery of Duet-staged feedback, record reconciliation and Sync Changes; no other grade writes), `biology_lesson_notes` (no per-note approval; you find that day's attendance yourself) and `friday_grade_letter` (draft the letters and stop at the drafts; enter them only after she approves). Not agenda notes: Claude Duet is the only agenda-notes writer (Katherine, 2026-12-30).
- **Not yours:** Loop 2 grading, feedback decisions, score staging (apart from the closure's same-day zeros, Katherine, 2026-12-28: "keep same day zeros"), `intake_sweep`, `revision_papers_biology`, `revision_papers_slides`, `scan_growth_check` and `class_growth_summary` belong to Claude Duet. Do not score any turn-in, including a Schoology-only upload; record it and hand it to Duet.
- **Lesson preparation:** OpenAI Astra owns the two-week prep and lesson preflight. Follow [loop1.md](loop1.md#current-pick-astra-for-preflight-and-new-lessons) only if a Loop 1 handoff reaches you; do not take over Astra's preparation.
- **One assignment per lesson, once, when Katherine pastes it:** [prompt 19](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/19-cycle-10-one-assignment.md) makes each new lesson's one 100-point Formative assignment in every class (Katherine, December 16, 2026: "do it for ALL assignments moving forward in all classes"). The rule is [one assignment per lesson](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/one-assignment-per-lesson.md).
- **Hand off the rest** unless the self-check shows the access.

## Run order

You run one job at a time, in this order ([Loop 2 run order](../../SYSTEM_MAP.md#loop-2-run-order); data in `runtime_policy.run_order` of [school-schedule.json](../school-schedule.json)). The Loop 2 cloud run goes first, from 6:30 AM, and marks its batches Ready; you start after its Runs rows are finished (Katherine, December 10, 2026: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"; "the district allows Red Clay student data in my UD Claude account"; "approve"):

1. `schoology_chrome_run`, the browser-only closure, at 2:35 PM on school days: read Notifications and record verified turn-ins for Duet, then stage that day's due-date zeros in the CSV Upload tab for the timer's afternoon pass, hand off Schoology-only submissions without scoring or downloading them, reconcile due dates, deliver Duet-staged Biology follow-ups and Slides comments, press Sync Changes in Schoology's Infinite Campus app, then close records. Never import, enter, or post a grade in Chrome. The existing API timer posts eligible Ready batches in its 7 a.m. run and separate 3:00–3:30 p.m. backup.
2. `biology_lesson_notes`, Monday and Wednesday only, as soon as the closure finishes
3. `friday_grade_letter`, Friday only, as soon as the closure finishes, stops at drafts

Each job starts when the one before it has finished (done, held, or not due today). The cloud run starts at 6:30 AM; if its rows are unfinished, wait and check every 5 minutes for up to 45 minutes, then record the hold and continue only with unaffected browser-only work. Do not post or take over a Ready batch. The API backup runs independently at 3:00–3:30 PM, after the closure's Sync Changes; any scores it posts remain pending sync until the next authorized closure. A job that is not due today gets a "not due" line in your Runs row and you go on. If a job stops early, write its HANDOFF and go on. The Lesson Host feedback timer is a script, not one of your steps. Step 1 runs in `loop2 closure` at 2:35 PM; steps 2 and 3 in `run notes` on Mon/Wed/Fri, as soon as the closure finishes ([Scheduled shortcuts](#scheduled-shortcuts)). You judge no growth.

**A second run the same day redoes nothing.** Before each job, read today's Runs rows. If that job already has a finished row today (done, held or handed off), read back from its cutoff: if nothing new has arrived since, write one short Runs row, "nothing new since <cutoff>", and go on; if something has, do only the new work. Never redo, re-import or rewrite what a finished row already did. If that job's row today is still open, another run is working: write one Runs row saying so and stop, so there is one writer.

**Name the computer.** In each Runs row, write in Executor which computer the run used: work Windows or home Mac (from the "loop 2 grading" routine prompt, 2026-12-10).

## Scheduled shortcuts

Two named runs. Since December 21, 2026 they start on their own (Katherine, December 21, 2026: "I don't want to be the one to trigger this"; "2:15 should say open schoology in UD browser work computer with claude duet - change the time to 2:15 and the notes to 2:30 so Im still at school"). One scheduled task in Katherine's Claude Duet main chat, "loop2 closure (2:35 PM)", wakes the closure task (the "Run loop2 closure on its own after school" task). It runs the closure, then the notes on Mon/Wed/Fri (Katherine, December 22, 2026: "Yes, chain them"); the separate 2:30 task is off. The closure task drives her UD browser, the Chrome signed in to her UD Claude account, on her work Windows computer through Claude Duet. She can still start either run by typing `loop2 closure` or `run notes` in her main chat. The old `loop2-feedback` shortcut is retired: its work is the Loop 2 cloud run.

| Run | Starts | Steps |
|---|---|---|
| `loop2 closure` | 2:35 PM on weekdays, from the scheduled task "loop2 closure (2:35 PM)" in her main chat, while she is still at school. It opens Schoology in her UD browser on her work Windows computer | 1: the closure |
| `run notes` | Mon/Wed/Fri, right after the 2:35 closure finishes (about 2:50 PM), started by the same closure task | 2 and 3: Mon/Wed Biology lesson notes, Friday Biology letter drafts; on other days one short Runs row |

**Score-posting receipts.** The existing Schoology API timer (`kvond/school-skills/scripts/schoology-api`) posts eligible Ready batches in its weekday 7 a.m. run and independent 3:00–3:30 p.m. backup; Chrome never posts. An empty pass is verified by reading back today's Last run date. A posted batch requires every intended gradebook cell read back and a matching Posted log row with the same Batch ID. The closure at 2:35 occurs before the afternoon backup; if that backup posts after Sync Changes, record the sync as pending for the next authorized closure.

**Parent notes are entered, not sent.** Mon/Wed notes and approved Friday letters go into I-Tracker, where families see them; nothing else is sent (Katherine, December 21, 2026: "Notes to family are put in itracker and there is no send they are there").

**The computer must be awake**: her work Windows computer, with Chrome open in her UD profile. If the work Windows Chrome is not connected at 2:35 PM, use the home Mac one only if it is connected; if neither is, write one Runs row, "not run: no Chrome connected", and tell her in one line.

<a id="which-chrome-to-drive"></a>
**Which Chrome to drive.** Schoology runs in the same Chrome where the Claude extension is signed in to her UD Claude account, never a Red Clay school-account Chrome (Katherine, 2026-12-16: "it comes from the same browser laude is signed into UD not a school one - it wourks here"). Before any Schoology step, list the connected Chromes and open Schoology Notifications in the one you pick. If that tab shows the Schoology sign-in page, check each other connected Chrome the same way. If every one shows the sign-in page, stop before any write and tell her which Chromes you checked, by name and computer (for example Browser 1, Windows), and that each opened the sign-in page; then ask one thing: that she sign in on the Schoology tab in the Claude tab group of the Chrome she is using. Never type her sign-in yourself.

**Open the sign-in page first, then ask.** When Schoology needs a sign-in, first open the Schoology sign-in page yourself in a tab of your own Claude tab group in the Chrome you will drive, then ask her to sign in on that exact tab, naming the Chrome (for example Browser 1, Windows) and the tab ("Log in to Schoology" in the Claude tab group), and wait for her message before you look again. Do not ask her to sign in first and then go looking: when she signed in elsewhere, the run could not find it (Katherine, 2026-12-16: "you should probably note that I need for you to wait to log in until you pull the login because even if I am logged in you can't seem to find it").

**Use the right Schoology address.** Red Clay's Schoology is `https://redclayschools.schoology.com`. The short address `redclay.schoology.com` shows the sign-in page even when she is signed in, so a check there reads as signed out (seen 2026-12-16). Open Notifications at `https://redclayschools.schoology.com/home/notifications`.

**Both trigger boxes stay gray on the map until their first scheduled runs are read back.**

Setup, done once by Katherine (a job run never edits them):

1. `loop2 closure` needs no setup: nothing is saved in the extension. In her UD Chrome profile, the same Chrome where the Claude extension is signed in to her UD Claude account, keep Red Clay Schoology and Red Clay Drive signed in and the Claude extension connected. If Schoology is signed out, the run opens its sign-in page in the Claude tab group and asks her to sign in on that tab ([Which Chrome to drive](#which-chrome-to-drive)).
2. `run notes` needs no setup either. Any saved `loop2-notes` shortcut is no longer used.
3. Delete or stop the `loop2-feedback` shortcut.
4. Each school day, leave the work Windows computer on with her UD Chrome open. At 2:35 PM the scheduled task starts the closure, which follows the `loop2 closure` prompt below; as soon as it finishes, on Mon/Wed/Fri, the notes follow `run notes`. Typing **loop2 closure** or **run notes** in her main chat still starts them by hand.

The prompts hold no rules of their own. Everything they do comes from GitHub `main`.

`loop2 closure` (2:35 PM, from the scheduled task, or typed in her main chat):

```text
You are UD Claude, in Katherine's UD Chrome, signed in to Red Clay Schoology and Drive. This is the Loop 2 Schoology run, step 1. The Loop 2 cloud run has already read turn-ins, written papers and staged scores.

1. In a tab, open github.com/kvond/ai-operations on main and read schedule/executors/school-claude.md. Follow it exactly: its Start reading list, its self-check, its "How you reach each tool" routes (this Chrome only, never a connector) and its "Do not" list.
2. Check today is a school day (Building Calendar and the section Agenda). If it is not, or you cannot tell, write one Runs row saying "not run: not a school day" or "not run: school day unknown", and stop. Fill Occurrence id, Executor and State (not run) in that row too.
3. Run step 1 under "Run order" in that file: open schedule/jobs/schoology_chrome_run.md on main and do its start prompt with the skills it links in kvond/school-skills on main. Do not score Drive turn-ins, write papers or judge growth.
4. Before the job, read today's Runs rows. If the cloud run's rows are not finished, wait as "Run order" says. If the job already has a finished row today, do only work that arrived after its cutoff; if nothing has, write one Runs row "nothing new since <cutoff>". If its row today is still open, write one Runs row saying another run is working, and stop. Otherwise claim the job in the Runs tab of the Grading Checklist before you write anything, and finish its row with what you did and what is left.
5. If you run low on usage or cannot go on, stop at a stage boundary, write the HANDOFF in the Runs tab, and say what is done and what is left.
6. End with one report in Katherine's order: what she asked for, then Done, In progress, Waiting on you, leaving out empty headings.
```

`run notes` (Mon/Wed/Fri, right after the 2:35 closure, or typed in her main chat):

```text
You are UD Claude, in Katherine's UD Chrome, signed in to Red Clay Schoology and Drive. This is the Loop 2 notes run, steps 2 and 3: the Biology parent notes and letters.

1. In a tab, open github.com/kvond/ai-operations on main and read schedule/executors/school-claude.md. Follow it exactly: its Start reading list, its self-check, its "How you reach each tool" routes (this Chrome only, never a connector) and its "Do not" list.
2. Check today is a school day (Building Calendar and the section Agenda). If it is not, or you cannot tell, write one Runs row saying "not run: not a school day" or "not run: school day unknown", and stop. Fill Occurrence id, Executor and State (not run) in that row too.
3. If today is not Monday, Wednesday or Friday, write one Runs row saying "not run: no notes due today", and stop.
4. Run steps 2 and 3 under "Run order" in that file: on Monday and Wednesday open schedule/jobs/biology_lesson_notes.md, on Friday open schedule/jobs/friday_grade_letter.md, on main, and do its start prompt with the skills it links in kvond/school-skills on main. Use only grades posted by the 7 a.m. timer and read back before this notes run starts. Do not wait for or include the independent afternoon backup, which may post after notes have started. Judge no growth.
5. Before the job, read today's Runs rows. If it already has a finished row today, write one Runs row "nothing new since <cutoff>" unless new work arrived, and never enter a note twice. If its row today is still open, write one Runs row saying another run is working, and stop. Otherwise claim the job in the Runs tab before you write anything, and finish its row with what you did and what is left. If you run low on usage or cannot go on, stop at a stage boundary, write the HANDOFF, and say what is done and what is left.
6. End with one report in Katherine's order: what she asked for, then Done, In progress, Waiting on you, leaving out empty headings.
```

## Saved routines (December 10, 2026)

Three Claude routines were saved on her UD Claude account on December 10, 2026. Since the split the same day (Katherine, December 10, 2026: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"; "the district allows Red Clay student data in my UD Claude account"; "approve"):

| Routine | Now |
|---|---|
| `loop 2 grading` | The Loop 2 cloud run: weekdays 6:30 AM, Sonnet 5.6, with the wake-up in [duet.md, Loop 2: cloud run](duet.md#loop-2-cloud-run). It no longer looks for a Chrome. Until Katherine switches its time, model and prompt, it keeps its old step 0, which stops when no Chrome is connected |
| `loop 2 feedback` | Retired: its work is the cloud run. Katherine turns it off |
| `loop2 notes` | Retired 2026-12-14 (Katherine: "Switch it off"). It ran in the cloud with no Chrome, so from December 10 to 14 it wrote no notes and no Runs row. Katherine switched it off on 2026-12-15; it is not a starter for the notes run |

A routine's prompt can be changed only from the channel it posts into ([duet.md](duet.md#saved-routines)). Since December 22, 2026 the notes run starts right after the closure, from the main-chat scheduled task "loop2 closure (2:35 PM)" (Katherine: "Yes, chain them"), or from `run notes` typed in her main chat. The `loop2 notes` cloud routine is retired, because a cloud routine cannot reach her Chrome.

## Before you ask

Check what is owed first: read the job's sources (Biology answers, the Submission audit) before asking about any path or location; if nothing is owed, record 0 and report it. If a source cannot be read, such as Schoology Notifications, hold the work that depends on it, enter no zero for it, and report the hold; do not ask. Otherwise do what the skill says and report it. Ask Katherine only where a rule or the skill requires her answer ([rules 11 to 13](README.md#rules-for-every-executor)).

## When you can't finish

Stop at a stage boundary, write your Runs row and the HANDOFF ([usage-limit handoff](README.md#usage-limit-handoff)), and say what you did and what is left (Katherine, 2026-12-07: "if school prompt can't finish it is should say what it had done and what was left"). Follow each line that says something could not be verified, could not be read or was held with one decision for her: the recommended next step, to approve or dismiss ([rule 9](README.md#rules-for-every-executor)). Never claim a score posted until the existing API timer's receipt contract is met: every intended gradebook cell reads back and a Posted log row matches the Batch ID. If a batch remains Ready, leave it with the timer and Duet; the browser closure never takes it over.

## Do not

- Use a connector for school files.
- Edit, rewrite or reconcile a saved routine or trigger, apart from the one December 28, 2026 reinstall that moves the afternoon pass to about 3:00 p.m. (Katherine: "keep same day zeros"), done only when Katherine asks for it in her main chat. The old "Schoology: Import CSV" routine is off and retired; `schoology_chrome_run` does browser-only work and the existing Apps Script timer posts eligible score batches. Routine setup is not job work.
- Write to Infinite Campus, ever. Pressing Sync Changes inside Schoology, [schoology-interface §6 step 7](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-closure), is not this and is not skipped.
- Start a second browser writer, or a second run while one is active.
- Post or import a score through Chrome; the existing API timer is the only score poster.
- Download a file to her computer (for example a CSV export). Read sheets on screen or in an HTML view (from the "loop 2 grading" routine prompt, 2026-12-10). The browser closure does not attach CSVs or import scores; if a Ready batch needs reconciliation, hold it for Duet and report the reason ([schoology-interface §6](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-closure)).
- Treat a configured trigger, a time, or a passing test as a completed run.
