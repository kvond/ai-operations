# School systems map

> Maintained schedule and workflow entry point. Updated 2026-12-04. Times use America/New_York.

Any authorized AI may execute an eligible job after checking its required access and the current owner. Each job names a designated AI: whichever AI Katherine starts, then the relay order (School Claude, then AIHS ChatGPT, then personal school ChatGPT, then Claude Duet (UD Claude)). Each job links to a prompt page with one start prompt per AI. Keep one writer per job and destination; this update does not install or move saved triggers.

**Start here:** [Schedule, startup prompt and scheduler setup](schedule/README.md) · [Machine-readable schedule](schedule/school-schedule.json) · [Interactive HTML map](schedule/system-map.html)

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

| Loop | Job | Eastern time or trigger | Designated AI and prompt | Runtime evidence |
|---|---|---|---|---|
| 🟪 3 | [Nightly school system maintenance](schedule/README.md) (`nightly_maintenance`) | Daily, 10:53 p.m. Eastern | Relay order · [prompts](schedule/jobs/nightly_maintenance.md) | Trigger reported; not verified |
| 🟩 1 | [Morning School Brief](schedule/README.md) (`morning_brief`) | School days, 4:27 a.m. Eastern | Relay order · [prompts](schedule/jobs/morning_brief.md) | Trigger reported; not verified |
| 🟦 2 | [School intake and CSV staging](schedule/README.md) (`intake_sweep`) | School days, 2:15 p.m. Eastern | Relay order · [prompts](schedule/jobs/intake_sweep.md) | Trigger reported; not verified |
| 🟦 2 | [Biology lesson-note prompt](schedule/README.md) (`biology_lesson_notes`) | Monday and Wednesday after Biology, 2:15 p.m. Eastern; Chrome work follows Katherine's reply | Relay order · [prompts](schedule/jobs/biology_lesson_notes.md) | Trigger reported; not verified |
| 🟦 2 | [Biology Lesson Host inline feedback](schedule/README.md) (`lesson_host_dismissal_feedback`) | School days, 2:15–2:59 p.m. Eastern; existing timer window, interval not specified | Existing timer; AI inspects only · [prompts](schedule/jobs/lesson_host_dismissal_feedback.md) | Trigger reported; not verified |
| 🟩 1 | [After-school brief](schedule/README.md) (`after_school_brief`) | School days, 2:20 p.m. Eastern | Relay order · [prompts](schedule/jobs/after_school_brief.md) | Trigger reported; not verified |
| 🟦 2 | [Biology Lesson Host Revision Papers](schedule/README.md) (`revision_papers_biology`) | School days, 2:30 p.m. Eastern; separate run, shared packet | Relay order · [prompts](schedule/jobs/revision_papers_biology.md) | Reported broken; repair unverified |
| 🟦 2 | [Google Slides Revision Papers](schedule/README.md) (`revision_papers_slides`) | School days, 2:30 p.m. Eastern; separate run, shared packet | Relay order · [prompts](schedule/jobs/revision_papers_slides.md) | Reported broken; repair unverified |
| 🟦 2 | [Schoology afternoon Chrome run (Go)](schedule/README.md) (`schoology_chrome_run`) | School days around 2:30 p.m. Eastern, only after Go or equivalent instruction; not a clock launch | Relay order · [prompts](schedule/jobs/schoology_chrome_run.md) | Trigger reported; not verified |
| 🟩 1 | [Two Week Lesson Preparation](schedule/README.md) (`two_week_prep`) | Thursday, 3:00 p.m. Eastern | Relay order · [prompts](schedule/jobs/two_week_prep.md) | Trigger reported; not verified |
| 🟦 2 | [Friday Biology grades-letter prompt](schedule/README.md) (`friday_grade_letter`) | Friday, 2:30 p.m. Eastern; Chrome work after reply and verified posting | Relay order · [prompts](schedule/jobs/friday_grade_letter.md) | Trigger reported; not verified |
| 🟪 3 | [School Operations Weekly Review](schedule/README.md) (`weekly_review`) | Saturday, 8:00 a.m. Eastern | Relay order · [prompts](schedule/jobs/weekly_review.md) | Trigger reported; not verified |
| 🟩 1 | [Agenda changes on request](schedule/README.md) (`agenda_notes`) | On Katherine's request; no clock trigger | Relay order · [prompts](schedule/jobs/agenda_notes.md) | When asked; outcome unverified |

## Handoff chain and ledger

Katherine starts one AI. It works down this schedule until a human is needed. If it runs out of usage it hands off, in this order: School Claude, then AIHS ChatGPT, then personal school ChatGPT, then Claude Duet (UD Claude). Each AI records its claim and stage in the [Runs tab of the School Workflow Checklist](https://docs.google.com/spreadsheets/d/1HRq0gAr3QU5SMQsbPduUEdeXoD-N1bp46RNimeOD5a4/edit?gid=3#gid=3), the run ledger. Rows live in that sheet, never in this repository. [Entry files and rules](schedule/executors/README.md) · [Start prompt per job](schedule/jobs/).

```mermaid
flowchart TD
  K["Katherine: start the next task"] --> A1["Designated AI starts<br/>School Claude by default"]
  A1 --> SC["Self-check A1 to A9<br/>result goes in the Runs ledger"]
  SC --> NX{"Next runnable task?<br/>handed-off row first,<br/>then earliest open occurrence"}
  NX -->|nothing runnable| END["Stop and report<br/>Done, In progress, Waiting on you"]
  NX -->|found| CAL{"School-day job?<br/>Check Building Calendar<br/>and section Agenda"}
  CAL -->|closed or unreadable| SKIP["Record not run in Runs<br/>move to the next task"]
  SKIP --> NX
  CAL -->|school day or not needed| CL["Claim the row in Runs<br/>state: claimed"]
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
  NA -->|cannot start| SK["Record the skip,<br/>try the one after"]
  SK --> NA
  NA -->|order used up| MORN["Chain ends<br/>open work waits for the morning brief"]
  classDef human fill:#f6d365,stroke:#8a6d00,color:#000
  classDef stop fill:#e8e8e8,stroke:#666,color:#000
  class GATE,WAIT human
  class END,MORN,SKIP stop
```

Ledger columns: Date and time, Job, What it did, What failed, Waiting on, Link, Occurrence id, Executor, State, Claimed at, Source cutoff, Last verified stage, Uncertain writes, Next AI, Dry run.


## Loop 1 · Plan and teach

Prepare two lessons ahead, build materials, and keep the Agenda and Schoology true.

### Teach, then say what moved

Teach Biology from the lesson site and Forensics and A&P from slides. After class, say what was taught or moved so the Agenda stays true.

**Your part:** Teach and report lesson changes.

[Master Agenda](https://docs.google.com/spreadsheets/d/1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY/edit)

### Thursday lesson prep

Get every class two lessons ahead: Agenda, decks, guides, links, supplies and printouts. Check titles and dates independently. Finish with one Buy / Bring / Mix or test / Print list.

**Your part:** Decide changes that affect teaching.

### Lesson materials and Biology page

Build decks, teacher guides and worksheets together. Build the Biology page from the finished deck, check it and stage a release with rollback ready. A staged rebuild is not a live release.

**Your part:** Review the deck and guide. Authorize each Biology page release before it goes live.

[VT deck skill](https://github.com/kvond/school-skills/blob/main/skills/vt-skill/SKILL.md) · [Teacher guide](https://github.com/kvond/school-skills/blob/main/skills/teacher-guide/SKILL.md) · [Lesson page](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md) · [Page release](https://github.com/kvond/school-skills/blob/main/skills/lesson-site-release/SKILL.md)

### Morning school brief

School-day schedule, mail needing you, tasks, Loop actions and the A&P lesson/deck. Read the Checklist Posted log and Ready batches; distinguish verified posted grades from waiting batches. Include overnight maintenance findings and the verified print list.

### After-school brief

At 2:20 PM, five minutes after intake, report what to finish before leaving, what to take home, what is next and any applicable at-home action. If the sweep has not finished, say so. One post, no school-day texts.

### Agenda and Schoology updates

Update Agenda notes when Katherine asks, then reopen the exact cells. Carry approved Agenda changes into Schoology at the end of the Chrome run, even when no grades are eligible. No separate 3 PM due-date writer.

**Your part:** Say what moved after class.

[Schoology procedure](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md)

## Loop 2 · Turn-ins and grades

Take in work and scans, write Revision Papers, post grades and send notes home.

### Paper: print, collect, scan

Print the verified dated all-class packet, hand out Revision Papers, collect completed work and upload returned scans to school Drive SCANS. The next sweep files each scan once.

**Your part:** Print and hand out the packet; record Handed out in the Checklist. Upload returned scans to school Drive SCANS.

[SCANS folder](https://drive.google.com/drive/folders/1Nt3pXVXWKHb0PSzcjX7pD5gbpAVA3kn0) · [Grading Checklist](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit)

### Intake run

One 2:15 PM cloud sweep reads the Submission audit from the last Chrome run, authorized Lesson Host answers, FILES and SCANS. It cannot open Schoology. Stage verified scores in CSV Upload and Ready batches, update Sweep receipts and Last run date, and name any unread source. Write no Revision Papers. Lesson Host intake launches at Cycle 09 only; later scope follows the current skill, never all live cycles by assumption.

### Revision Papers: Biology Lesson Host

At 2:30 PM, use the student-feedback skill to write each eligible student's Revision Paper from taught Lesson Host day answers. Reuse an existing matching paper, save and reopen individual private copies, then add them to the day's one all-class packet. Inline Lesson Host feedback remains separate.

**Your part:** Print and hand out the verified packet.

### Revision Papers: Google Slides

At 2:30 PM, write papers from verified Notes turn-ins in Forensics and A&P, plus pre-Cycle-09 Biology when in scope. Add Copy Reports when required by the skill. Use the same all-class packet and serialize packet rebuilding; do not create duplicate papers. The Batch API candidate is off; the one-lesson Apps Script writer remains a test.

**Your part:** Print and hand out the verified packet.

### Lesson Host feedback · Cycle 09

The existing Red Clay Apps Script posts fixed follow-ups and inline revision boxes for Cycle 09 during the 2:15–2:59 PM school-day window. It is not an AI clock job and does not generate Revision Papers. The proposed personalized follow-up timer is off and must not be treated as deployed.

### Lesson Host grades into Schoology

Cycle 09 onward: one column per taught lesson day. A student with no saved answer by the end of a taught day gets 0, replacing the old blank rule; later verified work replaces the zero and higher saved scores are preserved. If the source is unreadable, stage no zeros. Hold scores if the required day columns do not exist; never put them into a single cycle column. Stage at 2:15; import in the Go run.

[Lesson Host grading route](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/lesson-host-to-schoology.md)

### Schoology run: import, read, zeros, dates

One authorized AI in Katherine's signed-in UD Chrome on Windows, reached by an AI running the schedule, with no separate Go: 1. import existing Ready batches and read scores back; 2. read turned-in work into Submission audit for the next sweep; 3. stage and import eligible native undone-work zeros, removing Missing marks as required; 4. reconcile approved due dates. Record Posted log, Ready batch status and Last run date. Infinite Campus fills from Schoology sync.

**Your part:** Keep the Windows computer on with UD Chrome open and Schoology signed in. Review outcomes afterward.

### Parent and student notes

Mon/Wed 2:15 PM: Biology lesson-note prompt. Fri 2:30 PM: grade-letter prompt, with posting held until the required grade import is verified. A scheduled clock job cannot use Chrome by itself; an AI running the schedule does the browser work without waiting for a reply. Enter notes for students and approved guardians in I-Tracker, reopen to verify, then Katherine reviews afterward. No per-note preapproval.

**Your part:** Check saved notes afterward.

[Parent-note skill](https://github.com/kvond/school-skills/blob/main/skills/parent-notes/SKILL.md)

## Loop 3 · Maintain and improve

Find what broke, fix one thing at a time and verify the next real outcome.

### Maintenance and weekly review

Nightly at 10:53 PM, check the canonical manifest against saved tasks, skill links, receipts and waiting pull requests. Put findings in the morning brief. Saturday at 8 AM, close the week. Drive tidy remains report-only for other AIs because its current skill authorizes only retired Dot to move files; this schedule grants no broader Drive authority.

**Your part:** Decide any proposed Drive moves. Only you empty ~delete.

[Weekly review and improvement](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md) · [Drive tidy](https://github.com/kvond/school-skills/blob/main/skills/drive-tidy/SKILL.md)

### One fix at a time

Name the owner, draft a bounded change, test with fictional students where relevant, obtain independent review of the exact commit, merge after checks, and verify the next real run. A merge is not proof of a live outcome.

**Your part:** Decide teaching changes, lesson releases and genuinely new scope.

[Review and merge](https://github.com/kvond/ai-operations/blob/main/ai-ops/review-and-merge.md) · [Decisions](https://github.com/kvond/ai-operations/blob/main/ai-ops/DECISIONS.md)

## The agents

Portable roles, with one authorized executor per job and destination.

### Authorized AI executor

Any AI may read this schedule and prepare work. To execute a job it must have that job's approved access, follow the current skill and reconcile the current owner before taking over. Each job names a designated AI, which is whichever AI Katherine starts and then the relay order, with a start prompt for each AI on the job's prompt page. Do not start a second scheduled writer or widen access. Account-specific school privacy boundaries still apply.

### Start from GitHub

Read SYSTEM_MAP.md, schedule/README.md and school-schedule.json before work. Read the Project Manager skill and Working Agreements, then each job's live skill. If the main chat cannot read GitHub, a helper reads the exact current sources and hands them back. Recheck before reporting; never claim that a saved trigger proves a completed outcome.

[Start here](https://github.com/kvond/ai-operations/blob/main/schedule/README.md) · [Project Manager](https://github.com/kvond/ai-operations/blob/main/skills/project-manager/SKILL.md) · [Working Agreements](https://github.com/kvond/ai-operations/blob/main/skills/project-manager/working-agreements.md)

## Where things live

The apps, sheets and repositories the system uses.

### Schoology

The one grade destination: assignments, due dates, turned-in work and gradebook. Infinite Campus copies through the existing sync; no AI writes to Infinite Campus.

[Schoology](https://redclayschools.schoology.com/) · [Notifications](https://redclayschools.schoology.com/home/notifications)

### Sheets and Drive

Master Agenda holds lessons and dates. Grading Checklist holds verified batches, Submission audit, Sweep receipts, Last run date and Posted log. CSV Upload holds staged scores. Returned scans go to school Drive SCANS. Do not create a new tracker.

[Master Agenda](https://docs.google.com/spreadsheets/d/1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY/edit) · [Grading Checklist](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit) · [CSV Upload](https://docs.google.com/spreadsheets/d/1Vi-WHFI6pOWZQPg9ZfBiZQAUm4PwJpn5R4htgoAhOfs/edit) · [Workflow Checklist](https://docs.google.com/spreadsheets/d/1HRq0gAr3QU5SMQsbPduUEdeXoD-N1bp46RNimeOD5a4/edit)

### Teaching Hub and Lesson Host

Hub includes lessons, morning brief and a collapsed Grading view that reads the Checklist's Sweep receipts, Last run date, Ready batches and Posted log. Workers write to the Checklist, not to Hub receipts. The new Grading connection's URL and reader access still need live verification. Lesson Host is the Red Clay Apps Script web app; a staged or merged rebuild is not automatically live.

[Hub repository](https://github.com/kvond/school-workflow-hub) · [Grading view change](https://github.com/kvond/school-workflow-hub/pull/477) · [Lesson Host](https://github.com/kvond/lesson-host)

### GitHub and this map

SYSTEM_MAP.md is the entry point. school-schedule.json holds timing and trigger intent; README explains execution; this HTML and the receipt compatibility registry are generated from the same schedule. Change the source, regenerate and review. GitHub describes the schedule; a qualified scheduler must still wake the selected AI. This update does not install or move saved triggers.

[Systems map](https://github.com/kvond/ai-operations/blob/main/SYSTEM_MAP.md) · [Schedule and startup prompt](https://github.com/kvond/ai-operations/blob/main/schedule/README.md) · [Machine-readable schedule](https://github.com/kvond/ai-operations/blob/main/schedule/school-schedule.json) · [School skills](https://github.com/kvond/school-skills) · [Architecture map reference](https://docs.google.com/document/d/1LZ2YKpzZ6a0_EDKUrzm_H87jPgQlhL5cPNFt5onLwq0/edit) · [Skills Map by Loop reference](https://docs.google.com/document/d/182lEE89d-tu3ekuHKHBeyiGch7R8ByU9lnbkzai6J24/edit)

## Old Dot jobs

| Old job | Current route or gap |
|---|---|
| Biology lesson feedback | Existing Lesson Host inline feedback; Revision Papers remain a separate lane. |
| Check feedback on school days | 2:15 intake counts verified evidence. |
| 5 AM grades feedback and printing | Two 2:30 Revision Paper runs; outcome still unverified. |
| 7:10 AM school day and print list | 4:27 morning brief. |
| 5:45 AM CSV import prep | 2:15 intake; import in the Chrome run. |
| 4 AM, noon, 2 PM, 8 PM FILES sweeps | Retired; one 2:15 intake, including SCANS. |
| 8 PM sweep heads-up | 2:15 intake alert. |
| 2 PM after-school brief | 2:20 after-school brief. |
| 2:15 wrap / take home / next | 2:20 after-school brief. |
| 2:30 at-home brief | 2:20 after-school brief. |
| Thu 3 PM two-week prep | Thursday 3 PM lesson prep. |
| 3 PM Agenda and Schoology due dates | Agenda on request; due dates at the end of the Chrome run. |
| Mon/Wed/Thu 11 PM maintenance | Daily 10:53 PM maintenance, with Saturday 8 AM review. |
| School-day texts | Off by Katherine's choice. |
| 6:05 AM whole-class records and teaching notes | Not configured; clarify scope before creating a replacement. |
| 9 PM current-work board refresh | Dropped; Open Threads board is not used. |

## Changed December 4

- December 4: GitHub now holds the maintained, provider-neutral map and schedule intent; no saved triggers were installed or changed by this repository update.
- After-school brief is 2:20 PM; Go and the two separate Revision Paper runs are 2:30 PM.
- Taught-day no-answer Lesson Host results become 0 under the current rule; later verified work replaces the zero.
- Chrome order is import, read turn-ins, eligible native zeros, then due dates.
- Parent-note jobs prompt at their scheduled times; browser work no longer waits for a reply, and Friday posting waits for verified import.
- Hub's Grading view is merged; its live data connection remains unverified.
- Revision Paper production is unverified; Batch API writer and proposed personalized inline feedback are not enabled.
- Cycle 09 intake expansion and missing later-cycle day columns remain constrained by the current skills; open proposals do not change active scope.
- Dot and School Claude schedules remain retired; no duplicate importer or automatic fallback writer is authorized.
- The original Claude artifact is a view-only historical snapshot from this session; this GitHub copy is maintained going forward.
- Jobs now list a designated AI (the relay order) and link to a prompt page with one start prompt per AI, replacing Claude Duet as the named runner.
- No separate Go: when School Claude (or any AI) is running the schedule chain Katherine started, the Chrome run needs no Go. Parent-note work needs no reply; she checks afterward.
- School days are checked against the Building Calendar and section Agenda before a school-day job runs; a closed or unreadable day is recorded as not run.

## Maintain this map

Change `schedule/school-schedule.json` for timing/trigger intent and `schedule/map-pieces.json` for explanations. Run `python3 schedule/render_map.py`, then `python3 schedule/render_map.py --check`, review the exact diff and follow the existing independent review process. The renderer updates this page, the portable HTML and the legacy receipt projection together.

[Original Claude artifact](https://claude.ai/artifact/Nop4sPaa641N53KidExAfE#g-sc) is a historical view-only snapshot from this session. Do not use it as a separate maintained schedule.
