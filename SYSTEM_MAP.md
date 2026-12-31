# School systems map

> Maintained schedule and workflow entry point. Updated 2026-12-29. Times use America/New_York.

Any authorized AI may execute an eligible job after checking its required access and the current owner. The map names no specific AI; UD Chrome is one of the AIs that can run jobs. For live writes, use one verified exclusive writer per occurrence and destination. An uncertain start or owner holds that write; this update does not install or move saved triggers.

**Start here:** [Schedule, startup prompt and scheduler setup](schedule/README.md) · [Machine-readable schedule](schedule/school-schedule.json) · [Interactive HTML map](schedule/system-map.html) · [Phone map](schedule/phone-map.html)

The schedule JSON is timing and trigger intent. The linked skills own procedures. Saved scheduler bindings and verified private readbacks establish runtime and outcomes; a GitHub file does neither.

```mermaid
flowchart LR
  L1["Loop 1 · Plan and teach"] --> L2["Loop 2 · Turn-ins and grades"]
  L2 --> L1
  L1 --> L3["Loop 3 · Maintain and improve"]
  L2 --> L3
  L3 --> L1
  style L1 fill:#509c47,color:#fff
  style L2 fill:#315bd7,color:#fff
  style L3 fill:#7650ce,color:#fff
```

## Schedule

| Loop | Job | Eastern time or trigger | Who runs it and prompt | Runtime evidence |
|---|---|---|---|---|
| 🟪 3 | [Nightly Loop 2 check](schedule/README.md) (`nightly_maintenance`) | Folded into overnight_review (11:00 p.m.) on December 10, 2026 (was daily, 10:53 p.m. Eastern) | Relay order · [prompts](schedule/jobs/nightly_maintenance.md) | Folded into the School Workflow Review |
| 🟪 3 | [School Workflow Review](schedule/README.md) (`overnight_review`) | Sunday through Thursday nights, 11:00 p.m. Eastern; Sundays add the weekly review; the 1st of each month adds the skill prune (the next run on or after the 1st when the 1st is a Friday or Saturday) | Relay order · [prompts](schedule/jobs/overnight_review.md) | Trigger verified; output not verified |
| 🟩 1 | [Morning School Brief](schedule/README.md) (`morning_brief`) | School days, 4:30 a.m. Eastern, inside Claude Duet's daily Workplan run. The Workplan itself runs every day, breaks and weekends too, and builds her Roam daily page; the full Morning School Brief is written on school days only | Relay order · [prompts](schedule/jobs/morning_brief.md) | Trigger reported; not verified |
| 🟦 2 | [School intake and CSV staging](schedule/README.md) (`intake_sweep`) | Weekdays, school or not, 6:30 a.m. Eastern, first in the Loop 2 cloud run (routine loop 2 grading, Sonnet 5.6); it reads back to the last verified cutoff, so work turned in late at night, over the weekend or on a day with no school is in | Relay order · [prompts](schedule/jobs/intake_sweep.md) | Trigger verified; output not verified |
| 🟦 2 | [Biology lesson notes](schedule/README.md) (`biology_lesson_notes`) | Monday and Wednesday after Biology, about 2:50 p.m. Eastern, in UD Chrome's short notes run (started by the 2:35 closure task as soon as the closure finishes, planned for about 2:50), because the note is about that day's class; no per-note approval; the run finds that day's attendance itself | Relay order · [prompts](schedule/jobs/biology_lesson_notes.md) | Trigger verified; output not verified |
| 🟦 2 | [Biology Lesson Host inline feedback](schedule/README.md) (`lesson_host_dismissal_feedback`) | School days, 2:15–2:59 p.m. Eastern feedback window; the timer wakes every 5 minutes all day, and its code does nothing outside the window (code checked December 28, 2026). Notes UD Chrome copies into the follow-ups sheet post within minutes, 7 a.m. to 9 p.m. on weekdays | Existing timer; AI inspects only · [prompts](schedule/jobs/lesson_host_dismissal_feedback.md) | Trigger verified; output not verified |
| 🟩 1 | [After-school brief](schedule/README.md) (`after_school_brief`) | Off since December 9, 2026 (was school days, 2:20 p.m.) | Relay order · [prompts](schedule/jobs/after_school_brief.md) | Off; Katherine turned it off |
| 🟦 2 | [Biology Lesson Host follow-ups and end-of-cycle papers](schedule/README.md) (`revision_papers_biology`) | Weekdays, school or not, in the Loop 2 cloud run on Sonnet 5.6 after intake (routine loop 2 grading, 6:30 a.m.), so papers are ready to print the next school morning; separate job, shared packet | Relay order · [prompts](schedule/jobs/revision_papers_biology.md) | Reported broken; repair unverified |
| 🟦 2 | [Google Slides comments and new-unit papers](schedule/README.md) (`revision_papers_slides`) | Weekdays, school or not, in the Loop 2 cloud run on Sonnet 5.6 after intake (routine loop 2 grading, 6:30 a.m.), so papers are ready to print the next school morning; separate job, shared packet | Relay order · [prompts](schedule/jobs/revision_papers_slides.md) | Reported broken; repair unverified |
| 🟦 2 | [Scan growth check: returned Revision Papers](schedule/README.md) (`scan_growth_check`) | Weekdays, school or not, last job in the Loop 2 cloud run on Sonnet 5.6 (routine loop 2 grading, 6:30 a.m.), right after the two Revision Paper jobs | Relay order · [prompts](schedule/jobs/scan_growth_check.md) | Trigger verified; output not verified |
| 🟦 2 | [Class growth summary and teaching note](schedule/README.md) (`class_growth_summary`) | Weekdays, school or not, last in the Loop 2 cloud run on Sonnet 5.6 (routine loop 2 grading, 6:30 a.m.), right after the scan growth check, for each lesson that completed since the last cutoff; one verified Biology section per run until the first summary is read back (the skill's pilot) | Relay order · [prompts](schedule/jobs/class_growth_summary.md) | Trigger verified; output not verified |
| 🟦 2 | [Schoology API Ready-batch timer (7 AM)](schedule/README.md) (`schoology_api_post_morning`) | Weekdays, during the existing 7:00–8:00 a.m. Apps Script timer window, after Claude Duet's 6:30 a.m. staging run | Existing timer; AI inspects only · [prompts](schedule/jobs/schoology_api_post_morning.md) | Trigger and output independently verified (reported) |
| 🟦 2 | [Schoology API Ready-batch timer backup (3:00–3:30 PM)](schedule/README.md) (`schoology_api_post_backup`) | Weekdays, in the existing approximately 3:00–3:30 p.m. Apps Script backup window after the 2:35 browser closure (the live timer still runs at about 2:20–2:50 p.m. until its reinstall is read back) | Existing timer; AI inspects only · [prompts](schedule/jobs/schoology_api_post_backup.md) | Trigger reported; not verified |
| 🟦 2 | [Schoology closure (2:35 PM)](schedule/README.md) (`schoology_chrome_run`) | School days, 2:35 p.m. Eastern, while Katherine is still at school: one UD Chrome run on her work Windows computer, started by the scheduled task "loop2 closure (2:35 PM)"; no Go tap | Relay order · [prompts](schedule/jobs/schoology_chrome_run.md) | Trigger verified; output not verified |
| 🟩 1 | [Two Week Lesson Preparation](schedule/README.md) (`two_week_prep`) | Thursday, 3:00 p.m. Eastern | Relay order · [prompts](schedule/jobs/two_week_prep.md) | Trigger reported; not verified |
| 🟦 2 | [Friday Biology grades-letter prompt](schedule/README.md) (`friday_grade_letter`) | Friday, about 2:50 p.m. Eastern, in UD Chrome's short notes run (started by the 2:35 closure task as soon as the closure finishes, planned for about 2:50); drafts once the morning grade posting is verified and stops at drafts for Katherine | Relay order · [prompts](schedule/jobs/friday_grade_letter.md) | Trigger verified; output not verified |
| 🟪 3 | [School Operations Weekly Review](schedule/README.md) (`weekly_review`) | Folded into overnight_review (11:00 p.m., Sunday nights since 2026-12-21) on December 10, 2026 (was Saturday, 8:00 a.m. Eastern) | Relay order · [prompts](schedule/jobs/weekly_review.md) | Folded into the School Workflow Review |
| 🟪 3 | [Weekly system review by GitHub Copilot](schedule/README.md) (`copilot_system_review`) | Sundays, 8:17 a.m. Eastern (9:17 a.m. during daylight saving time, because GitHub's timer runs on UTC); GitHub may start a scheduled workflow some minutes late | GitHub timer; Copilot runs it · [prompts](schedule/jobs/copilot_system_review.md) | New; not run yet |
| 🟩 1 | [Agenda changes on request](schedule/README.md) (`agenda_notes`) | Right after each class, and by 2:30 p.m. on school days, Katherine dictates agenda notes to Claude Duet, the only agenda-notes writer, which changes those dates on the Agenda; it edits only what she asks for; no clock trigger | Claude Duet only · [prompts](schedule/jobs/agenda_notes.md) | When asked; outcome unverified |

## Tracks: which AI does what

Each job by its owner, and what happens when an executor is unavailable. Claude Duet owns Loop 2 grading and feedback staging; the existing Schoology API timer posts eligible staged scores; UD Chrome handles the 2:35 browser closure. **UD Chrome** is Claude in Chrome in her UD Chrome profile, signed in to Red Clay Schoology and Drive. A **cloud routine** is a saved Claude Duet schedule; an **OpenAI scheduled task** runs independently of UD Chrome and cloud routines. Track roles live in each job's `tracks` field in `schedule/school-schedule.json`; routine names come from [duet.md](schedule/executors/duet.md#saved-routines). A phone-sized view of the plan is [schedule/phone-map.html](schedule/phone-map.html); no copy is kept on claude.ai ([schedule README](schedule/README.md#keep-the-map-current)).

| Time | Job | UD Chrome | Cloud routine | If UD Chrome is off | If cloud routines are off |
|---|---|---|---|---|---|
| 4:30 AM · School days | [Morning School Brief](schedule/jobs/morning_brief.md) | — | Does it (Workplan) | The cloud routine does it. | Waits. AIHS ChatGPT or your personal school ChatGPT can pick it up when you open one, from the handoff in the Runs tab. |
| 6:30 AM · Weekdays | [School intake and CSV staging](schedule/jobs/intake_sweep.md) | — | Does it (loop 2 grading) | The cloud routine does it. | Waits. AIHS ChatGPT or your personal school ChatGPT can pick it up when you open one, from the handoff in the Runs tab. |
| 6:30 AM · Weekdays | [Biology Lesson Host follow-ups and end-of-cycle papers](schedule/jobs/revision_papers_biology.md) | — | Does it (loop 2 grading) | The cloud routine does it. | Waits. AIHS ChatGPT or your personal school ChatGPT can pick it up when you open one, from the handoff in the Runs tab. |
| 6:30 AM · Weekdays | [Google Slides comments and new-unit papers](schedule/jobs/revision_papers_slides.md) | — | Does it (loop 2 grading) | The cloud routine does it. | Waits. AIHS ChatGPT or your personal school ChatGPT can pick it up when you open one, from the handoff in the Runs tab. |
| 6:30 AM · Weekdays | [Scan growth check: returned Revision Papers](schedule/jobs/scan_growth_check.md) | — | Does it (loop 2 grading) | The cloud routine does it. | Waits. AIHS ChatGPT or your personal school ChatGPT can pick it up when you open one, from the handoff in the Runs tab. |
| 6:30 AM · Weekdays | [Class growth summary and teaching note](schedule/jobs/class_growth_summary.md) | — | Does it (loop 2 grading) | The cloud routine does it. | Waits. AIHS ChatGPT or your personal school ChatGPT can pick it up when you open one, from the handoff in the Runs tab. |
| 7:00 AM–8:00 AM · Weekdays | [Schoology API Ready-batch timer (7 AM)](schedule/jobs/schoology_api_post_morning.md) | — | — | The existing Schoology API timer posts eligible Ready batches; an AI inspects its receipts. | The existing Schoology API timer posts eligible Ready batches; an AI inspects its receipts. |
| 2:15 PM–2:59 PM · School days | [Biology Lesson Host inline feedback](schedule/jobs/lesson_host_dismissal_feedback.md) | — | — | Runs on its own (the Lesson Host timer); it posts the notes UD Chrome writes. | Runs on its own (the Lesson Host timer); it posts the notes UD Chrome writes. |
| 2:35 PM · School days | [Schoology closure (2:35 PM)](schedule/jobs/schoology_chrome_run.md) | Does it | — | Waits for UD Chrome. Nothing is entered; the morning brief lists it. | UD Chrome does it. |
| 3:00 PM–3:30 PM · Weekdays | [Schoology API Ready-batch timer backup (3:00–3:30 PM)](schedule/jobs/schoology_api_post_backup.md) | — | — | The existing Schoology API timer posts eligible Ready batches; an AI inspects its receipts. | The existing Schoology API timer posts eligible Ready batches; an AI inspects its receipts. |
| 2:50 PM · Monday and Wednesday after Biology | [Biology lesson notes](schedule/jobs/biology_lesson_notes.md) | Does it | — | Waits for UD Chrome. Nothing is entered; the morning brief lists it. | UD Chrome does it. |
| 11:00 PM · Sunday through Thursday nights | [School Workflow Review](schedule/jobs/overnight_review.md) | — | Does it (Overnight review (11 PM)) | The cloud routine does it. | Waits. AIHS ChatGPT or your personal school ChatGPT can pick it up when you open one, from the handoff in the Runs tab. |
| 3:00 PM · Thursday | [Two Week Lesson Preparation](schedule/jobs/two_week_prep.md) | — | — | Her OpenAI scheduled task does it; it needs neither UD Chrome nor a cloud routine. | Her OpenAI scheduled task does it; it needs neither UD Chrome nor a cloud routine. |
| 2:50 PM · Friday | [Friday Biology grades-letter prompt](schedule/jobs/friday_grade_letter.md) | Does it | — | Waits for UD Chrome. Nothing is entered; the morning brief lists it. | UD Chrome does it. |
| 8:17 AM · Sundays | [Weekly system review by GitHub Copilot](schedule/jobs/copilot_system_review.md) | — | — | A GitHub Actions timer opens the issue and GitHub Copilot does it; it needs neither UD Chrome nor a cloud routine. | A GitHub Actions timer opens the issue and GitHub Copilot does it; it needs neither UD Chrome nor a cloud routine. |
| When asked · Right after each class | [Agenda changes on request](schedule/jobs/agenda_notes.md) | — | Does it | When you tell Claude Duet, it does it. No other AI does it. | When you tell Claude Duet, it does it. No other AI does it. |
| Off · Folded into overnight_review (11:00 p.m.) on December 10 | [Nightly Loop 2 check](schedule/jobs/nightly_maintenance.md) | — | — | Folded into `overnight_review`; it runs as part of that job, not on its own. | Folded into `overnight_review`; it runs as part of that job, not on its own. |
| Off · Off since December 9 | [After-school brief](schedule/jobs/after_school_brief.md) | — | — | Off. Katherine turned it off; no AI runs it. | Off. Katherine turned it off; no AI runs it. |
| Off · Folded into overnight_review (11:00 p.m. | [School Operations Weekly Review](schedule/jobs/weekly_review.md) | — | — | Folded into `overnight_review`; it runs as part of that job, not on its own. | Folded into `overnight_review`; it runs as part of that job, not on its own. |

With neither AI executor on, the existing Lesson Host and Schoology API timers and her OpenAI scheduled task (Thursday prep) still run; every other AI-owned job waits for the next authorized executor and resumes from the handoff in the Runs tab.

## Loop workers

Each loop has one main worker and one how-to file in schedule/executors/. A slot marked later is a placeholder: it changes no job's tracks and assigns no work until Katherine turns that loop on by pull request. Source: Katherine, 2026-12-08 (project brief): Loop 1 school ChatGPT later; Loop 2 UD Chrome now; Loop 3 UD Claude cloud routines, mainly at night, later. Katherine, 2026-12-09, for Loop 1: "I have now decided loop 1 preflights can happen via school chatgpt and get a scheduled trigger. Initial or brand new lessons can be done via UD chatgpt codex." Katherine, 2026-12-11: "Although I'm likely to use it on open ai I'm just as likely to use it with UD claude". So Loop 1 runs on either AI she starts. Katherine, 2026-12-15: "Currently Open AI astra GPT 6.3 is the best for preflight and new lesson creating"; "Yes, do that" (name Astra for those two jobs; Claude runs hand them to Astra). Katherine, 2026-12-15: "Loop 1 is now set to run through open ai on its schedule"; then "yes pause the Claude Thursday prep routine".

| Loop | Main worker | How-to file | State |
|---|---|---|---|
| 🟩 1 · Plan and teach | Either AI Katherine starts: UD Claude (Claude Duet, with UD Chrome for deck edits) or OpenAI (school ChatGPT). Preflight (Thursday prep) and brand-new lessons: OpenAI Astra on GPT-6.3, her current pick (2026-12-15) | [loop1.md](schedule/executors/loop1.md) | Now. Job pages say what; loop1.md gives the run order, each AI's route per tool and the end-of-run rules. Since 2026-12-15 her OpenAI scheduled task is the only Loop 1 schedule; the Claude routine School: Thursday prep is paused, so Thursday prep never runs twice. Preflight (two_week_prep) and brand-new lessons are done in OpenAI Astra, her current pick, which she may change; a Claude run that reaches either hands it to Astra and does not do it (loop1.md, Current pick). Her other Loop 1 work stays on either AI. Only two_week_prep's tracks changed: its openai track runs it (2026-12-15). |
| 🟦 2 · Turn-ins and grades | Claude Duet cloud run (weekdays 6:30 a.m.) stages grades and papers; the existing Schoology API timer posts eligible Ready batches in its 7 a.m. and afternoon backup windows; UD Chrome handles the 2:35 p.m. browser closure and the later notes run | [school-claude.md](schedule/executors/school-claude.md) | Now. Claude Duet's cloud run (schedule/executors/duet.md, Loop 2: cloud run) reads, scores, writes papers, judges growth and stages; the existing API timer is the only score poster, with its weekday 7 a.m. run and afternoon backup. UD Chrome runs browser-only Schoology work at 2:35 p.m. and the notes run later. Katherine, 2026-12-10: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"; "the district allows Red Clay student data in my UD Claude account"; "approve". |
| 🟪 3 · Maintain and improve | UD Claude cloud routines (Claude Duet), mainly at night; the 11 PM School Workflow Review runs from her main chat | [duet.md](schedule/executors/duet.md) | Now. Now for one job: overnight_review, the 11 PM nightly run led by the Project Manager skill. It checks Loop 2 every night, runs the project manager run-through, adds the weekly review on Sundays and the skill prune on the 1st, and leaves a LAST NIGHT row for the morning brief (Katherine, 2026-12-10: "dont you think maintenance taks could be turned into one overnight work? maybe given to a project manager?"; "Yes, build it"). nightly_maintenance and weekly_review are folded into it. Other Loop 3 jobs keep their current tracks. |

## Loop 2 run order

UD Chrome runs its Loop 2 jobs as one chain, one job at a time. The Claude Duet cloud run (routine loop 2 grading, weekdays 6:30 a.m., Sonnet 5.6) goes first and does intake, grading, feedback, both Revision Paper jobs and the scan growth check, marking validated score batches Ready last. The existing API timer is the only score poster: it posts eligible Ready batches in the 7 a.m. hour and retries them in its existing 3:00–3:30 p.m. backup window. UD Chrome's 2:35 p.m. closure handles browser-only work; it does not score, stage, import or post grades, except that it stages that day's due-date zeros in its Chrome tab of the CSV Upload for the timer's afternoon pass (Katherine, 2026-12-28: "keep same day zeros"). The notes run must wait for the closure's finished Runs receipt before starting browser work; these runs never overlap. Each job runs only after its dependency is finished; jobs not due are recorded as not due. A stopped job writes its HANDOFF; dependent work holds while independent work may continue.

Claude Duet grades, prepares feedback and stages validated scores first at 6:30 a.m.; the existing API timer alone posts eligible staged batches in the 7 a.m. hour and retries remaining Ready batches in its afternoon backup window. UD Chrome runs the 2:35 p.m. closure for browser-only work: Notifications and turn-in receipts, due dates, copying staged Biology follow-ups, posting staged Slides comments, closing records and pressing Sync Changes. It does not score, stage or post grades, apart from staging that day's due-date zeros for the timer's afternoon pass, so zeros still go in on the due date. A Schoology-only turn-in is recorded and handed off for Duet; if its work is not available through an approved source, it stays held for the owner rather than being scored in Chrome. The Mon/Wed notes and Friday letter follow as soon as the closure finishes.

| Step | Job | Not before | Days |
|---|---|---|---|
| 1 | [Schoology closure (2:35 PM)](schedule/jobs/schoology_chrome_run.md) (`schoology_chrome_run`) | 2:35 PM | School days |
| 2 | [Biology lesson notes](schedule/jobs/biology_lesson_notes.md) (`biology_lesson_notes`) | 2:50 PM | Monday and Wednesday after Biology |
| 3 | [Friday Biology grades-letter prompt](schedule/jobs/friday_grade_letter.md) (`friday_grade_letter`) | 2:50 PM | Friday |

**Shortcuts:** Each run works in her UD Chrome on her work computer (Windows), signed in to her UD Claude account; the home Mac only when she starts a run there herself. One scheduled task in her main chat starts both: "loop2 closure (2:35 PM)" on weekdays wakes the closure task, which drives that Chrome with Claude Duet and runs the notes right after the closure on Mon/Wed/Fri (Katherine, 2026-12-22: "Yes, chain them"); the separate 2:30 task is off (Katherine, 2026-12-21: "I don't want to be the one to trigger this"; "change the time to 2:15 and the notes to 2:30 so Im still at school"). Never overlap the two: check the 2:35 closure's Runs row and wait until it is finished before starting any notes or letter browser work. If closure is still active or has no finished receipt, hold notes; never run both browser tasks concurrently. Unchecked: the first scheduled runs (2026-12-21) are not read back yet; the computer must be on with that Chrome open. The existing Schoology API timer posts eligible Ready batches in its weekday 7 AM run and independent 3:00–3:30 PM backup. The 2:35 browser closure does not post grades; it syncs before the afternoon backup, so any scores posted after that sync remain pending until the next authorized closure. Every run reads back to the last verified cutoff. A second run on the same day redoes nothing: a job whose Runs row today is already finished gets one short Runs row, "nothing new since <cutoff>", when nothing has arrived since that cutoff, and only new work otherwise. Katherine can still start either run by typing "loop2 closure" or "run notes" in her main chat. The existing Schoology API timer posts eligible Ready score batches in its 7 a.m. hour and existing approximate afternoon backup window; it is not an AI shortcut or a new trigger. How to set up the browser shortcuts: [school-claude.md](schedule/executors/school-claude.md#scheduled-shortcuts).

| Shortcut | Starts | Model | Steps |
|---|---|---|---|
| `loop2 closure` | Automatic at 2:35 PM on school days: the scheduled task "loop2 closure (2:35 PM)" in her main chat wakes the closure task, which opens Schoology in her UD browser on her work Windows computer. She can also type "loop2 closure" in her main chat | her main chat's model (Sonnet 5.6) | 1. The short browser closure: handle browser-only Schoology work and update records. The existing timer posts eligible staged scores in its 7 a.m. run and its 3:00–3:30 p.m. backup window; Chrome does not score, stage or post grades, with one exception: right after the Notifications read it stages that day's due-date zeros in its Chrome tab of the CSV Upload for the timer's afternoon pass (Katherine, 2026-12-16: "always give zeros on the same day it is due. zeros can be upgraded if they turn the work in within 2 weeks"; Katherine, 2026-12-28: "keep same day zeros"). The closure handles turn-in receipts, due dates, copies staged Biology follow-ups, posts staged Slides comments, closes records and presses Sync Changes to Infinite Campus in each course (Katherine, 2026-12-21: "Add the sync step"). Schoology-only submissions needing grading are handed to Duet and held until the work is available through an approved source. No papers, no growth. Since 2026-12-21 a scheduled task in her main chat starts it at 2:35 p.m., while she is still at school; she can also type "loop2 closure". Its trigger box stays gray until its first run is read back. |
| `parent notes` | Automatic on Mon/Wed/Fri: the closure task runs it as soon as the 2:35 closure finishes; the separate 2:30 task is off. Typing "run notes" in her main chat still starts it | her main chat's model (Sonnet 5.6) | 2, 3. The short after-school notes run: Mon/Wed Biology lesson notes and the Friday Biology letter, because they describe that day's class (Katherine, 2026-12-09: "1 split"). Since 2026-12-22 the closure task starts it as soon as the 2:35 closure finishes, planned for about 2:50 p.m. on Mon/Wed/Fri (Katherine, 2026-12-22: "Yes, chain them"). Notes go into I-Tracker; nothing else is sent (Katherine, 2026-12-21: "Notes to family are put in itracker and there is no send they are there"). On a day that is not a school day, or a Tuesday or Thursday, it writes one short Runs row and stops. Its trigger box stays gray until its first run is read back. |


## Handoff order and ledger

Under Each AI checks, one eligible AI with verified ownership runs it. The verified-handoff order Katherine kept on December 5, 2026 is: UD Chrome, then AIHS ChatGPT, then personal school ChatGPT, then Claude Duet (UD Claude). Each AI records its claim and stage in the [Runs tab of the Grading Checklist](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit), the run ledger. Rows live in that sheet, never in this repository. [Entry files and rules](schedule/executors/README.md) · [Start prompt per job](schedule/jobs/).

```mermaid
flowchart TD
  K["A wake-up at a job time,<br/>a handoff, or Katherine"] --> A1["First AI with usage<br/>and the job's access"]
  A1 --> SC["Self-check A1 to A9<br/>result goes in the Runs ledger"]
  SC --> NX{"Next runnable task?<br/>handed-off row first,<br/>then earliest open occurrence"}
  NX -->|nothing runnable| END["Stop and report<br/>Done, In progress, Waiting on you"]
  NX -->|found| CAL{"School-day job?<br/>Check Building Calendar<br/>and section Agenda"}
  CAL -->|closed or unreadable| SKIP["Record not run in Runs<br/>move to the next task"]
  SKIP --> NX
  CAL -->|school day or not needed| EX{"Live write has verified<br/>exclusive ownership?"}
  EX -->|unverified| HOLD["Record held write<br/>continue other work"]
  HOLD --> NX
  EX -->|verified or read-only| CL["Record the claim in Runs<br/>state: claimed"]
  CL --> GATE{"Needs Katherine?<br/>Biology page release,<br/>access change, delete,<br/>teaching decision"}
  GATE -->|yes| WAIT["Mark Waiting on Katherine<br/>move to the next task"]
  WAIT --> NX
  GATE -->|no| WORK["Do one stage<br/>Loop 1 plan and teach<br/>Loop 2 turn-ins and grades<br/>Loop 3 maintain"]
  WORK --> VER["Read back the result<br/>checkpoint the stage in Runs"]
  VER --> LIM{"Near usage limit<br/>or cannot continue?"}
  LIM -->|no| FIN{"Job finished?"}
  FIN -->|no| WORK
  FIN -->|yes| MARK["Mark done in Runs"]
  MARK --> NX
  LIM -->|yes| HO["Write handoff row<br/>release the claim"]
  HO --> NA["Start the next AI in order<br/>AIHS ChatGPT, personal school ChatGPT,<br/>Claude Duet"]
  NA -->|accepts| A2["Next AI: self-check, read Runs,<br/>resume at last verified stage"]
  A2 --> NX
  NA -->|confirmed not started or released| SK["Record the skip,<br/>try the one after"]
  NA -->|start uncertain| PAUSE["Hold the occurrence<br/>do not start another worker"]
  SK --> NA
  NA -->|order used up| MORN["Chain ends<br/>open work waits for the morning brief"]
  classDef human fill:#f6d365,stroke:#8a6d00,color:#000
  classDef stop fill:#e8e8e8,stroke:#666,color:#000
  class GATE,WAIT human
  class END,HOLD,MORN,PAUSE,SKIP stop
```

Use the [school receipt rule](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#run-receipts-for-every-scheduled-job) for receipt fields and destinations.

## Part cards

Each job's owner role, inputs, outputs, where its receipt goes and its cost route ([system architecture, sections 5 and 9](docs/system-architecture.md#5-every-part-understood)). "Runs tab" means the [Runs tab of the Grading Checklist](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit). Costs are dated estimates; receipts that report a cost replace them as they come in. Model level is the model an AI should run the job on, from Katherine's December 22, 2026 rule: Sonnet 5.6 by default, Opus only for a complex failure or an architectural change, Haiku only where a skill already gives it a trivial step, and no Fable for scheduled work ([Models rule](schedule/executors/README.md#rules-for-every-executor)). It is a guide for each AI and nothing enforces it: a Claude Duet routine runs on the Model setting in her Claude Duet app, and an OpenAI task on the model chosen in OpenAI, so each of those settings should match this column.

| Job | Owner role | Inputs | Outputs | Receipt | Cost route now | Cheapest that fits | Model level | Estimated cost |
|---|---|---|---|---|---|---|---|---|
| Nightly Loop 2 check | AI | Runs tab, Ready batches, Posted log, Posted tab, GitHub | Break list (no changes), Live School System Map matches main (ended 2026-12-15) | Runs tab: the overnight_review row for the night | Chat plan AI | Chat plan AI | Sonnet 5.6, inside the School Workflow Review; Opus only for a complex failure or an architectural change | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |
| School Workflow Review | AI | Runs tab, Ready batches, Posted log, Posted tab, Waiting on you tab, Claude Duet channels, GitHub, Thursday prep readiness report, Agenda | LAST NIGHT row for the morning brief, Break list, Batch pull request per repo when fixes are needed, Lab / prep cells in the Agenda | Runs tab: one overnight_review row whose "What did" starts with LAST NIGHT (<weekday> <Mon> <day>): | Chat plan AI | Chat plan AI | Sonnet 5.6; Opus only for a complex failure or an architectural change | $0 a month beyond the plans she already pays for (estimated 2026-12-10) |
| Morning School Brief | Claude Duet, in its daily Workplan run (Katherine, 2026-12-29: "Update the map") | Agenda, Calendar, Mail, Checklist counts, overnight_review Runs row (LAST NIGHT) | One brief in her main chat, on school days, The same parts, with the student and parent names she needs, in the School brief section of her Roam daily page | Runs tab row; the brief read back in its destination | Chat plan AI | Chat plan AI | Sonnet 5.6; Opus only for a complex failure or an architectural change | $0 a month beyond the plans she already pays for; about 6 cents a month on the API fallback (estimated 2026-12-05) |
| School intake and CSV staging | AI in the cloud (UD Claude routine) | Drive FILES and Schoology Google Drive Assignments folders, Scans, Answers, CSV Upload, Submission audit (incl. UD Chrome rows) | CSV, Ready batches | Sweep receipts tab and today's Last run date row, each read back | Chat plan AI | Chat plan AI | Sonnet 5.6 in the Loop 2 cloud run; Opus only for a complex failure or an architectural change | $0 to a few cents a month beyond the plans she already pays for (estimated 2026-12-05) |
| Biology lesson notes | AI | Lesson site teacher-view export, Infinite Campus attendance (read only), I-Tracker SIS Contacts | Saved notes | Runs tab row; each note reopened, with entered and held counts | Chat plan AI | Chat plan AI driving her Chrome | Her main chat's model, Sonnet 5.6 (UD Chrome run); Opus only for a complex failure or an architectural change | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |
| Biology Lesson Host inline feedback | Script (existing timer) | Production answers | Feedback rows | The existing Lesson Host timer's own receipt; feedback rows matched and read back | Script | Same | No model: a script (the Lesson Host timer) | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |
| After-school brief | AI | Checklist, Chats | One brief | Runs tab row; the brief read back | Chat plan AI | Chat plan AI | Off; no model | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |
| Biology Lesson Host follow-ups and end-of-cycle papers | AI in the cloud (UD Claude routine) | Source work, Student folders | Follow-up notes on the site, End-of-cycle papers, Cycle revision batch (_S for Cycle 09; revision part from Cycle 10), Packet, Printables link | Runs tab row; the packet reopened and Printables counts read back | Chat plan AI | Script renders papers and the packet; AI only where wording needs judgment (Decision 9, after one verified real run) | Sonnet 5.6 in the Loop 2 cloud run; Opus only for a complex failure or an architectural change; a comparison it is unsure of is held, not guessed | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |
| Google Slides comments and new-unit papers | AI in the cloud (UD Claude routine) | Source work, Student folders | Staged Slides comments, New-unit papers, Packet, Printables link | Runs tab row; the packet reopened and Printables counts read back | Chat plan AI | Script renders papers and the packet; AI only where wording needs judgment (Decision 9, after one verified real run) | Sonnet 5.6 in the Loop 2 cloud run; Opus only for a complex failure or an architectural change; a comparison it is unsure of is held, not guessed | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |
| Scan growth check: returned Revision Papers | AI in the cloud (UD Claude routine) | Revision Paper scans in SCANS, The answers each paper was written from, Student folders | Growth record rows, Filed scans, Revision Paper extra credit scores in Schoology | Runs tab row; the filed scans reopened, the Ready batch and the Schoology gradebook read back | Chat plan AI | Sonnet 5.6 in the Loop 2 cloud run for the growth judgment (Opus only after a failed retry); scripts only for matching file names, after one verified real run | Sonnet 5.6 in the Loop 2 cloud run for the growth judgment; Opus only after a failed retry or for an architectural change | $0 a month beyond the plans she already pays for (estimated 2026-12-09) |
| Class growth summary and teaching note | AI in the cloud (UD Claude routine) | Master Agenda (which lessons completed), Class rosters, Submission audit and CSV Upload (scored turn-ins), Growth record (rated levels) | Aggregate class growth summary and teaching note in the Runs row | Runs tab row, read back; the School Workflow Review carries the teaching note into LAST NIGHT for the Morning Brief | Chat plan AI | Sonnet 5.6 in the Loop 2 cloud run; a script could count after one verified real run | Sonnet 5.6 in the Loop 2 cloud run; Opus only for a complex failure or an architectural change | $0 a month beyond the plans she already pays for (estimated 2026-12-28) |
| Schoology API Ready-batch timer (7 AM) | Existing Red Clay Apps Script Schoology API timer | Ready batches, Schoology CSV Upload | Schoology gradebook, Posted log, Last run date, Runs receipt | Empty pass: today's Last run date timer entry, read back. Posted batch: gradebook readback for every intended cell plus matching Posted log row by Batch ID; timer Runs receipt is also read back. | Script | Existing Apps Script timer | No model: the existing Apps Script timer | $0 a month beyond the plans she already pays for (reported 2026-12-21) |
| Schoology API Ready-batch timer backup (3:00–3:30 PM) | Existing Red Clay Apps Script Schoology API timer | Ready batches, Schoology CSV Upload | Schoology gradebook, Posted log, Last run date, Runs receipt | Empty pass: today's Last run date timer entry, read back. Posted batch: gradebook readback for every intended cell plus matching Posted log row by Batch ID; timer Runs receipt is also read back. | Script | Existing Apps Script timer | No model: the existing Apps Script timer | $0 a month beyond the plans she already pays for (reported 2026-12-21) |
| Schoology closure (2:35 PM) | AI driving her Chrome | Schoology Notifications, Due-date and staged-feedback records, Timer receipts when available, For that day's zeros: CSV Upload, Ready batches, Submission audit, SCANS and Biology answers, read in this Chrome | Verified turn-in handoffs, That day's due-date zeros staged in the CSV Upload, with one Ready batches row per class tab and assignment column, Browser-only Schoology updates and sync receipts | Runs tab row with turn-in handoffs, the day's zeros staged (count, Batch IDs, time each was marked Ready), due-date readbacks, staged-feedback delivery and Sync Changes counts; timer receipts follow the separate timer contract | Chat plan AI | The only route: an AI driving that Chrome | Her main chat's model, Sonnet 5.6 (UD Chrome run); Opus only for a complex failure or an architectural change | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |
| Two Week Lesson Preparation | OpenAI Astra (GPT-6.3; current pick) | Agenda, Calendar, Sources | Draft decks and guides, Prep handoff | Runs tab row; the readiness handoff verified | Chat plan AI | Chat plan, strongest model | OpenAI Astra on GPT-6.3, her current pick (2026-12-15); a Claude run that reaches it hands it to Astra | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |
| Friday Biology grades-letter prompt | AI drafts; Katherine approves | Schoology grades, I-Tracker | Draft letters for her approval | Runs tab row; the drafts read back, and each approved letter reopened after entry | Chat plan AI | Chat plan AI driving her Chrome | Her main chat's model, Sonnet 5.6 (UD Chrome run); Opus only for a complex failure or an architectural change | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |
| School Operations Weekly Review | AI | Runs tab, GitHub | One review with owners | Runs tab: the overnight_review row for the night | Chat plan AI | Chat plan AI | Sonnet 5.6, inside the School Workflow Review; Opus only for a complex failure or an architectural change | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |
| Weekly system review by GitHub Copilot | GitHub Actions timer opens the issue; GitHub Copilot reviews | Facts the workflow gathers: failed and skipped runs, open pull requests, quiet System Hub issues (public repositories only), SYSTEM_MAP.md and schedule/school-schedule.json, Workflow files and skills in the public repositories, Last week's review issue and the Weekly maintenance baseline backlog issue | One System Hub issue a week, One draft pull request with the report and any small fixes | The week's "Weekly system review" System Hub issue: the workflow's ledger line, Copilot's linked draft pull request, and the closing ledger line from the Sunday night weekly review | Copilot plan allowance | A script gathers the facts; Copilot only for the judgment, once a week | A Sonnet-class model under her December 22 rule: set the repository variable COPILOT_REVIEW_MODEL to a Sonnet model that Copilot lists; until she sets it, Copilot chooses automatically and may pick a costlier model. Never Opus or Fable for this routine job | Estimate: AI credits from her Copilot Pro allowance, which GitHub gives as 1,500 credits a month at $0.01 each, charged by model and tokens (GitHub, Usage-based billing for individuals, read 2026-12-28); the first run is not measured yet, so record its use from github.com/settings/billing after the first Sunday. Actions minutes are free in this public repository |
| Agenda changes on request | Claude Duet | Her exact request | Changed cells | Runs tab row; the changed cells reopened | Chat plan AI | Chat plan AI | The model of the Claude Duet chat she dictates in; the December 22 rule covers scheduled work only | $0 a month beyond the plans she already pays for (estimated 2026-12-05) |

## Loop 1 · Plan and teach

Prepare two lessons ahead, build materials, and keep the Agenda and Schoology true.

### Teach, then update the Agenda

Teach Biology from the lesson site and Forensics and A&P from slides. Right after each class, dictate to Claude Duet what was taught or moved, and it changes those dates on the Agenda (December 28 and 30). Claude Duet is the only AI that writes agenda notes into the Agenda.

**Your part:** Teach, and dictate agenda notes to Claude Duet right after each class, by 2:30 PM at the latest.

[Master Agenda](https://docs.google.com/spreadsheets/d/1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY/edit)

### Thursday lesson prep

Get every class two lessons ahead: Agenda, decks, guides, links, supplies and printouts. Check titles and dates independently. Finish with one Buy / Bring / Mix or test / Print list.

**Your part:** Decide changes that affect teaching.

### Lesson materials and Biology page

Build decks and worksheets together; Thursday prep writes any missing teacher guide. Build the Biology page from the finished deck, check it and stage a release with rollback ready. A staged rebuild is not a live release.

**Your part:** Review the deck and guide. Authorize each Biology page release before it goes live.

[VT deck skill](https://github.com/kvond/school-skills/blob/main/skills/vt-skill/SKILL.md) · [Teacher guide](https://github.com/kvond/school-skills/blob/main/skills/teacher-guide/SKILL.md) · [Lesson page](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md) · [Page release](https://github.com/kvond/school-skills/blob/main/skills/lesson-site-release/SKILL.md)

### Morning school brief

School-day schedule, mail needing you, tasks, Loop actions and the A&P lesson/deck. Read the Checklist Posted log and Ready batches; distinguish verified posted grades from waiting batches. Include the Last night part from the School Workflow Review's LAST NIGHT row, and the verified print list.

### After-school brief

Off. Katherine dropped it on December 9, 2026 ("can we drop the 2:20 after school brief? ive added too many parts to the map wothout ensuring they are working"), and its routine is switched off. No AI runs it or posts an after-school brief.

### Agenda and Schoology updates

Katherine dictates agenda notes to Claude Duet right after each class, by 2:30 PM at the latest, and it changes only what she says; no other AI makes those changes. Claude Duet stages Loop 2 grades and feedback; the existing API timer posts eligible score batches at 7 AM and in its afternoon backup. UD Chrome handles the 2:35 browser closure, including due-date reconciliation, that day's due-date zeros and sync. No timer is added; the afternoon pass moves to about 3:00 PM once the live timer is reinstalled (Katherine, 2026-12-28: "keep same day zeros").

**Your part:** Dictate agenda notes to Claude Duet right after each class, by 2:30 PM at the latest.

[Schoology procedure](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md)

## Loop 2 · Turn-ins and grades

Take in work and scans, write Revision Papers, post grades and send notes home.

### Paper: print, collect, scan

Print the verified dated all-class packet, hand out Revision Papers, collect completed work and upload returned scans to school Drive SCANS. The next sweep files each scan once.

**Your part:** Print and hand out the packet; record Handed out in the Checklist. Upload returned scans to school Drive SCANS.

[SCANS folder](https://drive.google.com/drive/folders/1Nt3pXVXWKHb0PSzcjX7pD5gbpAVA3kn0) · [Grading Checklist](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit)

### Intake run

Intake at 6:30 AM, first in the Loop 2 cloud run (routine loop 2 grading, Sonnet 5.6; Katherine, December 10: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"). It reads back to the last verified cutoff, so work students turn in late at night or over the weekend is read before school (Katherine, December 9: "1 split"). It reads School Drive FILES and the Schoology Google Drive Assignments folders, SCANS, the CSV Upload and Biology answers with the connectors, stages scores and marks batches Ready. It never opens Schoology; turn-ins with no Drive copy are scored by UD Chrome in the Schoology run, which starts on its own at 2:35 PM on school days (2:15 until December 28).

### Biology Lesson Host: follow-ups on the site, papers at cycle end

In the Loop 2 cloud run on Sonnet 5.6, after intake, the cloud writes the follow-up for each Biology answer waiting on it and stages it for UD Chrome to copy into the private Lesson Host follow-ups sheet; the site posts it, and students revise there. No per-lesson paper. At the end of each cycle it writes one growth-and-writing paper per student that takes one follow-up further, into the day's all-class packet, scored as extra credit; the same run stages each student's typed revisions for the cycle, all questions, as one completion score in the cycle's existing _S assignment (Cycle 09 only; from Cycle 10, the revision part of the cycle's one 100-point assignment); the returned scans go through the scan growth check.

**Your part:** Print and hand out the end-of-cycle papers in the packet.

### Google Slides: comments and new-unit papers

In the Loop 2 cloud run on Sonnet 5.6, after intake, write one revision question per answered slide of each verified Forensics and A&P Notes turn-in (plus pre-Cycle-09 Biology) and stage it; UD Chrome posts each as a comment on the student's turned-in copy. No per-lesson paper. When a new unit starts, one growth-and-writing paper per student for the unit just finished, extra credit. Copy Reports under their rule. Same all-class packet; serialize packet rebuilding. The Batch API candidate is off; the one-lesson Apps Script writer remains a test.

**Your part:** Print and hand out the verified packet.

### Scan growth check: returned papers

Last in the Loop 2 cloud run on Sonnet 5.6 (6:30 a.m.): each returned Revision Paper scan in SCANS is matched once, judged for growth against the answer the paper was written from (unsure comparisons held), filed in the student's folder, graded for revision completion in the lesson's extra credit Revision Paper column (a Biology end-of-cycle paper: the cycle's Revision Paper column; for a one-per-lesson assignment since December 16, its Revision Paper part), then imported into Schoology (Katherine, December 9). The 2:15 run judges no growth. Trigger off until she turns it on.

**Your part:** Scan returned papers into SCANS.

### Class growth summary and teaching note

Last in the Loop 2 cloud run on Sonnet 5.6 (6:30 a.m.): for each lesson that completed for a section since the last cutoff, an aggregate class growth summary and one teaching note, written in its own Runs row with no student names; the School Workflow Review carries the teaching note to the Morning Brief. It changes no deck, Agenda, score or chart (December 28: "claude duet should automate this").

### Lesson Host feedback · Cycle 09 and Cycle 10

The existing Red Clay Lesson Host timer posts Cycle 09 and Cycle 10 follow-ups and inline revision boxes during the 2:15–2:59 PM school-day window; its second timer posts notes copied into the follow-ups sheet, weekdays 7 AM to 9 PM. Since December 9 it posts the notes the cloud run writes and UD Chrome copies into the follow-ups sheet (School Claude mode), and its fixed line only when that mode is off. It is not an AI clock job and writes no Revision Papers.

### Lesson Host grades into Schoology

Cycle 09: one column per taught lesson day. From Cycle 10 on (Katherine, December 16: all classes), each cycle is one 100-point Formative assignment, Cycle NN · <title>; day notes, labs and revisions are parts in CSV Upload part columns, never imported, and the combined score is staged as work comes in, before the due date too (Katherine, December 19), and its zero is staged for the cycle's due date in the first Loop 2 run after that day's classes end. Cycle 09 rules: A student with no saved answer by the end of a taught day gets 0, replacing the old blank rule; later verified work replaces the zero and higher saved scores are preserved. If the source is unreadable, stage no zeros. Hold scores if the required day columns do not exist; never put them into a single cycle column. Claude Duet stages validated scores; the existing Schoology API timer alone posts eligible Ready batches in its 7 AM run and afternoon backup. Typed revisions are not day scores: before Cycle 10 they score once per cycle in the existing _S assignment; from Cycle 10 on they are part of the combined cycle assignment score. The timer, not Chrome, posts either score route.

[Lesson Host grading route](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/lesson-host-to-schoology.md)

### Schoology browser closure

At 2:35 PM, UD Chrome runs the browser-only closure after the 6:30 AM Claude Duet grading and staging run: read Notifications and record turn-ins for Duet, reconcile approved due dates, deliver Duet-staged feedback, close browser records and press Sync Changes to Infinite Campus. Chrome never scores, imports or posts grades, and it stages one thing only: right after the Notifications read the closure stages that day's due-date zeros in its Chrome tab of the CSV Upload, for the timer's afternoon pass (Katherine, 2026-12-16: "always give zeros on the same day it is due. zeros can be upgraded if they turn the work in within 2 weeks"; Katherine, 2026-12-28: "keep same day zeros"). The existing Schoology API timer alone posts eligible Ready batches in its 7 AM run and independent 3:00–3:30 PM backup. If the backup posts after the closure sync, those scores remain pending sync until the next authorized closure. Empty timer passes are verified by today's Last run date; posted batches require gradebook readback and a matching Posted log row with the same Batch ID.

**Your part:** Keep her work computer on with her UD Chrome open and Red Clay Schoology signed in. Review outcomes afterward.

### Parent and student notes

The 2:35 closure task starts the notes as soon as the closure finishes, at about 2:50 PM; they wait until the closure has a finished Runs receipt; never let the notes run overlap the closure. Mon/Wed notes use only grades posted and read back by the 7 AM API timer, not the independent afternoon backup. The run checks that day's class and attendance; notes go into I-Tracker and are reopened to verify. Friday letters draft only after required grade posting is verified and stop for Katherine's approval.

**Your part:** Check the saved Mon/Wed notes afterward and delete any wrong note. Approve or change the Friday letter drafts; nothing is entered until you approve.

[Parent-note skill](https://github.com/kvond/school-skills/blob/main/skills/parent-notes/SKILL.md)

## Loop 3 · Maintain and improve

Find what broke, fix one thing at a time and verify the next real outcome.

### School Workflow Review

Nightly at 11 PM, one run led by the project manager skill: check the day's Loop 2 records for breaks, and check her corrections landed in the skills. Sundays add the weekly review and its batch of fixes (Katherine, 2026-12-21: "Sun to Thu only"); the 1st of each month adds the skill prune. Findings go in the morning brief's Last night part. Drive tidy is report-only for other AIs. Dot is its one named runner (2026-12-01) and moves files only once its self-check is recorded (2026-12-04), unless Katherine names another runner; this schedule grants no broader Drive authority.

**Your part:** Read Last night in the morning brief and merge any batch pull request it lists. Decide any proposed Drive moves. Only you empty ~delete.

[Weekly review and improvement](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md) · [Drive tidy](https://github.com/kvond/school-skills/blob/main/skills/drive-tidy/SKILL.md)

### One fix at a time

Name the owner, draft a bounded change, test with fictional students where relevant, obtain independent review of the exact commit, merge after checks, and verify the next real run. A merge is not proof of a live outcome.

**Your part:** Decide teaching changes, lesson releases and genuinely new scope.

[Review and merge](https://github.com/kvond/ai-operations/blob/main/ai-ops/review-and-merge.md) · [Decisions](https://github.com/kvond/ai-operations/blob/main/ai-ops/DECISIONS.md)

## The agents

Portable roles, with one authorized executor per job and destination.

### AI that runs a job

Any AI may prepare work. Execution requires approved access, the current skill, and reconciled ownership under the exclusive-writer rule in schedule/executors/README.md. An eligible writer with verified exclusivity can continue; an empty Runs row is not a lock. Hold an uncertain live write and keep other work moving. Do not widen access or start another worker while a start is uncertain.

### Start from GitHub

Read SYSTEM_MAP.md, schedule/README.md and school-schedule.json before work. Read the Project Manager skill and Working Agreements, then each job's live skill. If the main chat cannot read GitHub, a helper reads the exact current sources and hands them back. Recheck before reporting; never claim that a saved trigger proves a completed outcome.

[Start here](https://github.com/kvond/ai-operations/blob/main/schedule/README.md) · [Project Manager](https://github.com/kvond/ai-operations/blob/main/skills/project-manager/SKILL.md) · [Working Agreements](https://github.com/kvond/ai-operations/blob/main/skills/project-manager/working-agreements.md)

## Where things live

The apps, sheets and repositories the system uses.

### Schoology

The one grade destination: assignments, due dates, turned-in work and gradebook. Infinite Campus copies through the Schoology sync, which the last step of `loop2 closure` presses (Sync Changes, since 2026-12-21); no AI writes in Infinite Campus itself.

[Schoology](https://redclayschools.schoology.com/) · [Notifications](https://redclayschools.schoology.com/home/notifications)

### Sheets and Drive

Master Agenda holds lessons and dates. Grading Checklist holds verified batches, Submission audit, Sweep receipts, Last run date and Posted log. CSV Upload holds staged scores. Returned scans go to school Drive SCANS. Do not create a new tracker.

[Master Agenda](https://docs.google.com/spreadsheets/d/1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY/edit) · [Grading Checklist](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit) · [CSV Upload](https://docs.google.com/spreadsheets/d/1Vi-WHFI6pOWZQPg9ZfBiZQAUm4PwJpn5R4htgoAhOfs/edit) · [Workflow Checklist](https://docs.google.com/spreadsheets/d/1HRq0gAr3QU5SMQsbPduUEdeXoD-N1bp46RNimeOD5a4/edit)

### Teaching Hub (display only) and Lesson Host

The Teaching Hub's job is to display Katherine's agenda (Katherine, December 9, 2026: "Its real job is to just make the agenda attractive for me to display"; "I think you should take the hub out of it"). No loop step reads from, writes to or depends on it; its Grading view only displays the Grading Checklist. Workers write to the Grading Checklist, its Runs tab and the CSV Upload sheet. The morning brief writes no Hub row (Katherine, December 9, 2026: "no hub row needed in morning brief"). The student standing rules are now the Student standing rules tab of the Grading Checklist (December 9). Lesson Host is the Red Clay Apps Script web app; a staged or merged rebuild is not automatically live.

[Hub repository](https://github.com/kvond/school-workflow-hub) · [Lesson Host](https://github.com/kvond/lesson-host)

### GitHub and this map

SYSTEM_MAP.md is the entry point. school-schedule.json holds timing and trigger intent; README explains execution; this HTML and the receipt compatibility registry are generated from the same schedule. Change the source, regenerate and review. GitHub describes the schedule; a qualified scheduler must still wake the selected AI. This update does not install or move saved triggers.

[Systems map](https://github.com/kvond/ai-operations/blob/main/SYSTEM_MAP.md) · [Schedule and startup prompt](https://github.com/kvond/ai-operations/blob/main/schedule/README.md) · [Machine-readable schedule](https://github.com/kvond/ai-operations/blob/main/schedule/school-schedule.json) · [School skills](https://github.com/kvond/school-skills) · [Architecture map reference](https://docs.google.com/document/d/1LZ2YKpzZ6a0_EDKUrzm_H87jPgQlhL5cPNFt5onLwq0/edit) · [Skills Map by Loop reference](https://docs.google.com/document/d/182lEE89d-tu3ekuHKHBeyiGch7R8ByU9lnbkzai6J24/edit)

### System Hub

Katherine's own list of her issues, separate from the Teaching Hub: one GitHub issue per item in this public repository (checked 2026-12-10), each with its outcome, related links, one status label and a dated ledger comment for every change. A read-only page issue shows where each one stands. It replaces Claude Duet's Tasks list and channels as the home for her issues. A school run's escalation for today still goes to the Waiting on you tab, and no student data goes in an issue.

**Your part:** Open the System Hub page to see what waits on you; answer or reopen in the issue itself.

[System Hub page](https://github.com/kvond/ai-operations/issues/41) · [How to write an issue](https://github.com/kvond/ai-operations/blob/main/docs/system-hub.md) · [All open issues](https://github.com/kvond/ai-operations/issues)

## Old Dot jobs

| Old job | Current route or gap |
|---|---|
| Biology lesson feedback | Existing Lesson Host inline feedback; Revision Papers remain a separate lane. |
| Check feedback on school days | Morning intake counts verified evidence. |
| 5 AM grades feedback and printing | Two Revision Paper jobs, now in the morning feedback run on Sonnet 5.6 with the scan growth check; outcome still unverified. |
| 7:10 AM school day and print list | 4:30 Workplan from Claude Duet: her Roam page every day, with the school brief in it; on school days the Morning School Brief is in her main chat too. |
| 5:45 AM CSV import prep | Morning intake, then the import in the same morning run. |
| 4 AM, noon, 2 PM, 8 PM FILES sweeps | Retired; one morning intake, including SCANS. |
| 8 PM sweep heads-up | Morning intake alert. |
| 2 PM after-school brief | Off; the after-school brief was dropped December 9, 2026. |
| 2:15 wrap / take home / next | Off; the after-school brief was dropped December 9, 2026. |
| 2:30 at-home brief | Off; the after-school brief was dropped December 9, 2026. |
| Thu 3 PM two-week prep | Thursday 3 PM lesson prep. |
| 3 PM Agenda and Schoology due dates | Katherine dictates agenda notes to Claude Duet, the only agenda-notes writer, right after each class and by 2:30 PM; due-date reconciliation in the 2:35 PM browser-only closure. |
| Mon/Wed/Thu 11 PM maintenance | School Workflow Review at 11 PM, Sunday through Thursday nights; Sundays add the weekly review. |
| School-day texts | Off by Katherine's choice. |
| 6:05 AM whole-class records and teaching notes | Automatic since December 28 as the class growth summary, last in the 6:30 AM Loop 2 cloud run. |
| 9 PM current-work board refresh | Dropped; Open Threads board is not used. |

## When an AI runs out of usage

Under Each AI checks, an eligible AI reads this map and checks the existing private Runs record for the occurrence. Follow the exclusive-writer rule and usage-limit handoff in schedule/executors/README.md. A Runs row or a Sheets claim and reread does not establish exclusive ownership. For a live write, confirm the existing sole assignment with competing triggers reconciled or an already authorized, proven exclusive lock for the scope; if neither is verified, hold the write and continue unaffected work. Respect an existing active or uncertain claim and take over only after verified release. Read back the outcome before any retry, and resume from the last verified stage. The Loop 2 cloud run (Duet, 6:30 a.m.) owns grading, feedback and score staging, then marks batches Ready; the existing Schoology API timer is the only score poster, in the 7 a.m. hour and its 3:00–3:30 p.m. backup window. The 2:35 p.m. browser closure handles browser-only steps and does not score, import or post grades; it stages only that day's due-date zeros for the timer's afternoon pass. Both paper lanes share one serialized packet rebuild inside the cloud run.

## Recent changes

- December 30: Claude Duet is the only AI that writes agenda notes into the Agenda, and Katherine gives agenda notes right after each class (Katherine: "lets mae it be duet - duet is basically running school now. keeping ai for certain categories is less mentally stressful for me"). Claude Duet also writes the Agenda's Lab / prep cells from Thursday prep's list, in that night's School Workflow Review; Thursday prep writes no Agenda cell (Katherine: "Move to Duet").
- December 29, later: student and parent names she needs go on her Roam daily page (Katherine: "I need student names on my roam daily page").
- December 29: one daily run, the Workplan (4:30 AM, Claude Duet), now builds her Roam page and writes the Morning School Brief. It replaces the separate 4:27 brief and the summary page meant for Muse; whether Muse takes over later is not decided.
- December 28: the Schoology closure moves from 2:15 to 2:35 PM, so it follows the agenda notes Katherine dictates by 2:30; the parent notes and Friday letter follow at about 2:50 (Katherine: "feel free to adjust times"). The backup posting pass stays at about 3:00 to 3:30. The 11 PM overnight review is now called the School Workflow Review.
- December 28, afternoon: Thursday prep now checks titles and dates, writes any missing teacher guide and opens the upcoming lesson pages, replacing three separate steps (Katherine: "can't this be done with the thursday preflight?"). Katherine updates the Agenda herself at the end of the day ("me end of day"). The class growth summary runs on its own in the 6:30 AM cloud run ("claude duet should automate this"). The afternoon backup posting pass stays ("Keep the backup").
- December 28: the savings scan is deleted (Katherine: "Savings scan can be deleted"). Muse will put both morning briefs on her Roam page (not live yet); Claude Duet keeps writing the school brief and will write a no-names summary for Muse (Katherine: "Keep Duet summary"). Parent notes and the Friday letter start right after the 2:15 closure; the separate 2:30 task is off.
- December 22: scheduled work runs on Sonnet 5.6, including the 6:30 AM loop 2 grading run that was on Opus; Opus only for a complex failure or an architectural change (Katherine: "Claude thinks Sonnet 5.6 can handle almost all of it with opus researved for complext failures or architectural changes"). Her Claude Duet Model setting decides what a routine actually runs on.
- December 21: Loop 2 starts on its own (Katherine: "I don't want to be the one to trigger this"). Scheduled tasks in her main chat: "loop 2 grading (6:30 AM)" weekdays; "loop2 closure (2:15 PM)" weekdays, which opens Schoology in her UD browser on her work Windows computer with Claude Duet; "parent notes (2:30 PM Mon/Wed/Fri)" (Katherine: "change the time to 2:15 and the notes to 2:30 so Im still at school"). A Schoology timer posts the morning's Ready batches in the 7 AM hour on weekdays (Katherine: "its not needed if it runs at 2:15 and 6:30 or 7 am"), and the closure presses Sync Changes to Infinite Campus. The overnight review runs Sunday through Thursday only, with the weekly review on Sunday night (Katherine: "Sun to Thu only"). The savings scan is scheduled for the first Saturday, 7:47 AM, and shows in the next morning brief (Katherine: "can you schedule the savings scan?").
- December 15: Mon/Wed Biology notes and the Friday letter start when Katherine types "run notes" in her main chat after 2:15 PM, which drives her UD Chrome (December 15: "Yes"). The cloud scheduled task loop2 notes had no Chrome, stalled, and is off.
- December 14 and 15: Mon/Wed Biology lesson notes find that day's attendance again, without asking Katherine, read only in Infinite Campus (December 15: "Read it"). A student who was present and did no work gets a note that says the child was in class but chose not to work, in her words ("that wording is important"). The make-up line on every note is gone; absent students get the 2-week make-up date instead.
- December 12: Forensics and A&P revision questions become comments on each answered slide of the student's turned-in copy, staged by the cloud run and posted by UD Chrome; no per-lesson Slides paper. One growth-and-writing paper per student goes out when a new unit starts (Katherine: "when I start a new unit"). Her Red Clay account's comment was checked on a private test file of her own.
- December 10, evening: Loop 2's work moves to the cloud and UD Chrome keeps the Schoology step (Katherine: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"; "the district allows Red Clay student data in my UD Claude account"; "approve"). One cloud routine, loop 2 grading, weekdays 6:30 AM on Opus: intake, both Revision Paper jobs, the scan growth check, staging and Ready. Then the short UD Chrome run (loop2-daily, about 8:30 AM, started by Katherine): import, readback, Posted, zeros, due dates, copying Biology follow-ups, and turn-ins with no Drive copy. The 2:15 PM notes run is unchanged. loop2-feedback and the loop 2 feedback routine are retired.
- December 10: Loop 2 moves from School Claude in her Red Clay Chrome to UD Chrome, the Claude in Chrome extension in her UD Chrome profile on her work computer, signed in to Red Clay Schoology and Drive (Katherine: "I can access the ud claude and browser from my work computer - so it can automatically start from that computer which I will have open"). Her district-managed Red Clay Chrome made her press Allow about 100 times in 20 minutes, so she paused all School Claude tasks. The three shortcuts keep their times and models and stay gray until she says each one is set in UD Chrome. Unchecked: whether the district allows Red Clay sign-ins in a personal Chrome profile.
- December 10: Biology revision questions move onto the Lesson Host site (Katherine: "what I want is for biology kids to get revision questions on the site - then they only need thebgrowth and writing scans and only at the end of each cycle"). In the 8:30 feedback run School Claude writes the follow-up for each waiting Biology answer, and the only Biology paper is one growth-and-writing paper per student at the end of each cycle. Revisions students make on the site, for all questions, score once per cycle in its _S assignment (Katherine: "whatever revisions they do for all wuestions are a completion score for _S"), and the end-of-cycle growth paper stays extra credit. Slides courses keep their per-lesson paper until a comment route on the turned-in copy is checked.
- December 9, late night: Loop 2 moves to the morning (Katherine, December 9: "1 split"): students often finish work late at night or over the weekend. Three scheduled School Claude shortcuts in her Red Clay Chrome: 7:30 AM intake and Schoology import on Sonnet (loop2-daily), 8:30 AM Revision Papers and the scan growth check on Opus (loop2-feedback), and 2:15 PM Mon/Wed Biology notes and the Friday letter on Sonnet (loop2-notes), which checks the day itself (Katherine: "school claude has to run on a schedule so I set them for 7:30 and 7:45 am but I can choose run now for earlier", then "I still need a scheduled task for bio parent letters and 7:45 seems to soon - 8:30?"). She may press Run now earlier; a second run the same day writes "nothing new since <cutoff>" instead of redoing work. Every run reads back to the last verified cutoff. The 7:30 and 8:30 triggers are on; the 2:15 one stays gray until she says she has set it.
- December 9, night: all of Loop 2 is School Claude's (Katherine: "all of loop 2 is on school claide"). No Loop 2 job has a cloud routine on the map any more, Revision Papers are made at 3:15, and School Claude also drafts the Friday letters. Five older Loop 2 routines are still saved; switching them off is her choice.
- December 9, night: Katherine dropped the 2:20 after-school brief ("can we drop the 2:20 after school brief?"). Its routine is off and the job is marked off; no AI runs it.
- December 9: Loop 2 runs on two triggers. loop2-daily at 2:15 on Sonnet ends at the Schoology import and judges no growth; loop2-feedback at 3:15 on Opus (renamed from loop2-papers) writes the Revision Papers, then runs the new scan growth check: returned paper scans are judged for growth, filed in student folders, graded for revision completion as extra credit, and imported into Schoology (Katherine: "those scans need to be evaluated for growth then stored in individual student folders"). The 3:15 trigger stays off until she says it is on.
- December 9: School Claude owns both Revision Paper jobs; a cloud routine for them only reads (Katherine's Loop 2 project brief: School Claude is the only Loop 2 worker, cloud routines only read and report). School Claude runs Loop 2 as one chain, one job at a time: intake, the Schoology run, Mon/Wed notes, the Friday letter, then the two Revision Paper jobs, started by two daily Claude in Chrome shortcuts: loop2-daily at 2:15 on Sonnet medium for steps 1 to 4, and loop2-papers (now loop2-feedback) at 3:15 on Opus for the Revision Papers (Katherine: "shift to opus at the revisions step"). Each loop has a worker slot and how-to file: Loop 1 school ChatGPT and Loop 3 UD Claude cloud routines are slots for later.
- December 9: the Teaching Hub is not part of any loop; its job is to display Katherine's agenda ("I think you should take the hub out of it"). Loop steps no longer read, write or check it. The morning brief writes no Hub row ("no hub row needed in morning brief"). The student standing rules moved to a Grading Checklist tab.
- December 8: the map shows tracks, which AI does each job (School Claude in her school Chrome, a cloud routine, or the Lesson Host timer) and what runs or waits when one is out. A phone map shows each job's last run from the Runs tab and each routine's live state (Katherine asked for tracks by which AI is available, and: "I need to know how it is actually acting").
- December 8: Mon/Wed Biology lesson notes no longer ask Katherine about attendance. Each note ends with her line: If your child was not in attendance today, please note they have up to 2 weeks to make up this work. Her words: "then no attendance step is needed".
- December 8: each job has one start prompt that says what to do, for any AI. How each AI reaches its tools is in its own executor file: School Claude works only through the signed-in Red Clay Chrome (Drive, Sheets, Schoology, I-Tracker, the Biology answers sheet), never a connector; a cloud AI uses connectors on the school account and hands browser steps on. A run never edits saved routines; the old Schoology: Import CSV routine is retired (Katherine: "if school claude is doing it it needs different directions than this claude"; "Fix the files").
- December 8: for her 24-hour Loop 2 test, School Claude is the intake sweep's writer in her school Chrome and reads Schoology Notifications, SCANS, FILES and the CSV Upload sheet there. Any cloud 2:15 sweep only reads. The rule that a cloud AI cannot open Schoology now lives in the cloud executor files, not in the job prompt.
- December 5: Katherine's issues live in the System Hub: GitHub Issues in this repository, each with its outcome, related links and dated ledger, and a read-only page that shows where each stands. It replaces Claude Duet's Tasks list and channels as their home (Katherine, "continue and dots advice", taking Dot's option 1).
- December 5: every job has a part card (owner role, inputs, outputs, receipt, cost route and dated cost estimate), the run ledger lists all 22 Runs tab columns, and a monthly savings scan runs on the first Saturday with the weekly review (steps 5 and 7 of Katherine's approved order of work).
- December 5: claims and receipts go in the Runs tab of the Grading Checklist (Katherine, Decision 1).
- December 5: when an AI runs out of usage, the next AI in this order takes over: School Claude, AIHS ChatGPT, personal school ChatGPT, Claude Duet (Katherine kept PR 32's order). Each job links to a prompt page with one start prompt per AI.
- School days are checked against the Building Calendar and section Agenda before a school-day job runs; a closed or unreadable day is recorded as not run.
- December 5: The map names no specific AI. Each AI checks the private ledger and follows the exclusive-writer and verified-handoff rules before it can act. Map text does not enable or prove any scheduled job.
- December 5: The 2:30 Schoology Chrome run needs no Go tap; an AI with Chrome signed in to Schoology starts it at 2:30.
- December 5: Mon/Wed parent notes go in without Katherine's approval, and she checks the saved notes afterward. Her reply starts the browser work and gives the attendance.
- December 5, her morning answers: the Friday letter starts on its own and stops at drafts; nothing is entered until she approves them. No letter the week of December 5; the first letter's date is open because December 11 is a closed day.
- December 5, her morning answers: her two ChatGPT accounts may take student-record jobs (confirmed for now); student records still stay out of GitHub. (On 2026-12-19 Katherine changed agreement 19: student records may go in a repository GitHub reports private, never a public one. Both repos are public today, so in practice that December 5 line still holds.) The claim step stays; the nightly check of wake-up times is struck. After the Claude Duet account closes, the morning and after-school briefs post to the Hub.
- December 4: GitHub now holds the maintained, provider-neutral map and schedule intent; no saved triggers were installed or changed by this repository update.
- After-school brief is 2:20 PM; Go and the two separate Revision Paper runs are 2:30 PM. Changed December 5; see above.
- Taught-day no-answer Lesson Host results become 0 under the current rule; later verified work replaces the zero.
- Closure order since December 28, 2026 (Katherine, 2026-12-28: "keep same day zeros"): read Notifications and record turn-ins, stage that day's due-date zeros in the CSV Upload for the timer's 3:00–3:30 PM pass, then due dates, staged feedback, Sync Changes, then close the records. Chrome imports nothing. Zeros go in on the Schoology due date and stay open for 2 weeks (Katherine, December 16, 2026: "always give zeros on the same day it is due. zeros can be upgraded if they turn the work in within 2 weeks"); the Cycle 09 revision hold to December 23, 2026 still stands.
- Mon/Wed parent notes go in during the 2:30 PM notes run, which finds that day's attendance itself (December 14); the Friday letter waits for verified import, then drafts on its own for her approval.
- Hub's Grading view is display only (its connection is unverified); no loop step depends on it (December 9).
- Revision Paper production is unverified; Batch API writer and proposed personalized inline feedback are not enabled.
- Cycle 09 intake expansion and missing later-cycle day columns remain constrained by the current skills; open proposals do not change active scope.
- Dot and School Claude schedules remain retired; no duplicate importer or automatic fallback writer is authorized. Changed December 5; see above.
- The original Claude artifact is a view-only historical snapshot from this session; this GitHub copy is maintained going forward.

## Maintain this map

Change `schedule/school-schedule.json` for timing/trigger intent and `schedule/map-pieces.json` for explanations. Run `python3 schedule/render_map.py`, then `python3 schedule/render_map.py --check`, review the exact diff and follow the existing independent review process. The renderer updates this page, the portable HTML and the legacy receipt projection together.

[Original Claude artifact](https://claude.ai/artifact/Nop4sPaa641N53KidExAfE#g-sc) is a historical view-only snapshot from this session. Do not use it as a separate maintained schedule.
