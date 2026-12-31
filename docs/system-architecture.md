# School AI system: architecture

Katherine answered the nine decisions in this design on December 5, 2026. Her answers are in the last section and in [`ai-ops/DECISIONS.md`](../ai-ops/DECISIONS.md). The design was written overnight on December 5, 2026 by an AI working from the GitHub map, the decisions record, the schedule and the Hub's code. Each step in its order of work is built as its own reviewed pull request, and no step is in effect until its pull request merges and the next real run it affects is read back.

Two marks are used throughout:

- **[Assumption]** marks something I believe but did not verify.
- **[Challenge]** marks a place where I think part of the plan, or an existing rule, may not hold, with my reason.

Every price is an estimate and carries the date I read it and the page it came from, because prices and free offers change.

## Her ask, in her words

Her message of December 4 at 9:04 p.m., with only the spelling corrected:

> "actually the goal is to build a system where ai says what's come in what do I need to do? let me take this off her plate and my job is to manage the escalations that come back to me. each part of the system is understood. each part is functioning. when something stops ai troubleshoots. Hub says unverified but it is with an ai check and report. you build troubleshooting and iterative architecture into the program. it easily chooses between ais models and agents apis google cloud or github for the lowest cost per part of the system. and you scan for new saving skills tools or plug ins and suggest them and scan for the latest ai deals so we can take advantage of them where needed"

The same ask, split into the eight parts this document answers:

1. AI says what has come in and what she needs to do, and takes the rest off her plate. [Section 3](#3-intake-what-has-come-in-and-what-she-needs-to-do)
2. Her job is to manage the escalations that come back to her. [Section 4](#4-escalation-what-comes-back-to-her)
3. Each part of the system is understood. [Section 5](#5-every-part-understood)
4. Each part is functioning, and the Hub's "unverified" becomes an AI check and report. [Section 6](#6-every-part-functioning)
5. When something stops, AI troubleshoots. [Section 7](#7-troubleshooting-when-a-part-stops)
6. Troubleshooting and iterative architecture are built into the program. [Section 8](#8-iterative-architecture-how-the-system-changes)
7. The system chooses among AIs, models, agents, APIs, Google Cloud and GitHub for the lowest cost per part. [Section 9](#9-cost-routing)
8. The system scans for new saving skills, tools, plugins and AI deals, and suggests them (retired December 28, 2026). [Section 10](#10-scans-for-savings-and-deals)

## 1. Terms used in this document

| Term | Meaning here |
| --- | --- |
| Part | One piece of the system with one purpose, one owner role, named inputs, named outputs and a receipt. Every scheduled job is a part. So are the record, the check, the troubleshooter, the change process and the scans. |
| Job | A part that runs at a set time or on a request. The thirteen school jobs are listed in [`schedule/school-schedule.json`](../schedule/school-schedule.json) and shown in the [System Map](../SYSTEM_MAP.md). |
| Occurrence | One run of a job that was due at one time, for example the intake sweep due Monday, December 7 at 2:15 p.m. (7:30 a.m. since December 9) |
| Claim | A row an AI writes in the record before it starts an occurrence, so that no second AI runs the same occurrence. This is the "Each AI checks" rule in [PR 33](https://github.com/kvond/ai-operations/pull/33). |
| Receipt | A row an AI writes in the record after an occurrence: what it did, what failed, what waits, and a link to the evidence. The required fields are already set in [`ai-ops/runtime/run_receipts.py`](../ai-ops/runtime/run_receipts.py): job, work bucket, attempt, status, start time, evidence link, result and next action. A receipt never holds student data; the code refuses one that does. This draft adds two optional fields, the route the run took and its estimated cost (Section 8). |
| Read back | Opening the thing that was just saved and checking that it says what was meant. A save that was not read back is called uncertain. |
| Ran, and outcome verified | Two different claims. "Ran" means a receipt exists. "Outcome verified" means someone opened the evidence the receipt links to and it shows the promised outcome. Her Working Agreement 16 separates prepared, approved, user confirmed and independently verified. |
| Escalation | An item that needs her decision, signature, sign in or hands, because no AI may do it. |
| Owner role | Who does a part. "AI" means any AI with usage and the access the part needs. "Script" means code with no AI model in it. "Katherine" means only she may. No part names a particular AI account, because accounts change: the Claude Duet account closes about December 5. |
| Executor | The AI that claims and runs one occurrence. |
| Tier | A level of the execution ladder in [`ai-ops/worker-registry/ladder.md`](../ai-ops/worker-registry/ladder.md). Tier 0 is a script. Tier 1 is the cheapest API model that is good enough. Tier 2 is a background AI worker. Tier 3 is a strong interactive AI. Tier 4 is Katherine. |
| Chat plan | A monthly subscription to an AI app such as Claude, ChatGPT or Gemini. The fee is paid whether or not it is used, so one more run costs nothing extra until the plan's usage limit is reached. |
| API | Paying per use for a model through code, billed by the token. A token is roughly three quarters of an English word. |
| Agent | An AI that takes several steps with tools on its own: Claude Code, Codex, Cowork, or an AI driving her Chrome. |
| Cloud Run | Google's service that runs code only when a request arrives. The Hub already runs there and costs nothing while idle. |
| Apps Script | Google's code that runs inside a Google account, attached to a Sheet or a Drive folder, with its own timed triggers. |
| GitHub Actions | GitHub's service that runs code on a schedule or when a pull request changes. |
| Pull request (PR) | A proposed change to the files on GitHub that can be read, tested and reviewed before it is merged into the main copy. |

## 2. The design in one view

The system has seven layers. Work moves down them; a separate change loop beside them changes how they work.

1. **The map** says what should happen. It is the schedule JSON, the [System Map](../SYSTEM_MAP.md) and the skills on GitHub. Her December 4 rule: no AI keeps its own schedule; every AI reads the GitHub map.
2. **The wake ups** decide who acts. Each AI that may run school work holds one standing wake up whose only instruction is to read the map ([PR 33](https://github.com/kvond/ai-operations/pull/33), her pick "Each AI checks").
3. **The work** is the thirteen jobs.
4. **The record** is the Grading Checklist: claims, receipts, and the list of what waits on her. Her December 1 rule: one record, keep the file name, no new tracking files.
5. **The check** is a script that compares what the map says was due with the receipts in the record, and labels every occurrence (Section 6).
6. **The troubleshooter** is an AI that reads the check's report, diagnoses each problem, retries or repairs what it may, and escalates only what it cannot (Section 7).
7. **Katherine** reads one list of what waits on her and decides one item at a time (Section 4).

```mermaid
flowchart TD
  Map["Map on GitHub: schedule, System Map, skills"] --> Wake["Each AI's one wake up reads the map"]
  Wake --> Work["Jobs: first AI with usage and access claims, runs, writes a receipt"]
  Work --> Record["Grading Checklist: Runs tab and Waiting on you tab"]
  Record --> Check["Script check on the Hub: Verified, Partial, Missing, Running, Not watched"]
  Check --> Fix["Troubleshooter AI: diagnose, retry once, repair by PR"]
  Fix --> Record
  Fix --> Esc["Waiting on you: only what no AI may do"]
  Esc --> K["Katherine decides one item at a time"]
  Fix --> PR["Change loop: PR, second AI reviews, merge, next real run verifies"]
  PR --> Map
```

What already exists, and what this draft adds:

| Layer | Exists today | Added by this draft |
| --- | --- | --- |
| Map | Merged December 4 (PR 31). | A part card for each job: owner role, inputs, outputs, receipt and cost route (Section 5). |
| Wake ups | Rule merged in PR 33 on December 5. | Nothing. |
| Work | Thirteen jobs. Every one is marked runtime unverified. | Nothing changes in the jobs themselves. |
| Record | Grading Checklist tabs: Last run date, Posted, Ready batches, Posted log, Sweep receipts. | One Runs tab and one Waiting on you tab (Decisions 1 and 2). |
| Check | [`run_receipts.py`](../ai-ops/runtime/run_receipts.py) is written and tested but runs nowhere. | Run it on the Hub on every read (Decision 4). |
| Troubleshooter | The nightly maintenance job describes a review. | A written playbook with bounded retries (Section 7). |
| Escalation | The decision queue in Executive, the Claude Duet main chat, which is closing. | A Waiting on you tab (Decision 2). |
| Change loop | [`ai-ops/review-and-merge.md`](../ai-ops/review-and-merge.md). | Cost weighed with whether the part works at every change; a required "next real run" check after each merge; a required PR check (Decision 7). |
| Scans | Nothing. | A monthly scan inside the weekly review (Section 10). |

## 3. Intake: what has come in, and what she needs to do

### What counts as "come in"

- **Student submissions.** Her December 1 rule: the Schoology Notifications page "tells you who submitted what today and everyday. When school hub looks for assignments, it only needs to go here."
- **Lesson Host answers and returned paper scans**, which the intake sweep already reads from Drive.
- **Mail and calendar items**, which the morning brief already reads.

[Assumption: "what's come in" means submissions first and mail second. If she meant mail and messages as much as submissions, the morning brief is already the intake for those, and nothing new is needed.]

### How intake runs each school day

1. **Morning intake sweep (AI), 7:30 a.m., or earlier when Katherine presses Run now.** UD Chrome runs it, signed in to Red Clay (Katherine, December 10: "I can access the ud claude and browser from my work computer"); School Claude ran it in her school Chrome until she paused it on December 10 (Katherine, December 8: "School Claude does it"). It runs in the morning so work students finish late at night or over the weekend is in (Katherine, December 9: "1 split"; it was 2:15 p.m.). Cloud routines only read. It reads Schoology Notifications, School Drive FILES, Lesson Host answers, SCANS, the CSV Upload sheet and the Submission audit rows. Stages the Schoology CSV and Ready batches. Writes its row in Sweep receipts.
2. **The 2:20 p.m. after school brief is off** (Katherine dropped it December 9, 2026). It turned the record into one short list in three groups:
   - **Taken off your plate:** what an AI did or will do today, each item linked to its receipt.
   - **Yours to do:** what only she may do, each with where and by when.
   - **Waiting on you:** the open decisions from the Waiting on you tab, oldest first.
3. **4:30 a.m. morning brief (AI), in the daily Workplan run.** The same three groups for the day ahead.

The three groups follow the report order she set on December 4 (her ask first, then Done, In progress, Waiting on you), adapted to a daily list.

### Who does each kind of item

This table is built only from her existing rules. It adds no new rule.

| Kind of item | Who | Her rule |
| --- | --- | --- |
| Score Lesson Host work and stage a Schoology CSV | AI | Grading Manager skill; Working Agreement 17 |
| Import Ready CSVs into Schoology and set due dates | AI driving her signed in Chrome | December 4, 7:15 p.m.: no Go tap |
| Infinite Campus | No one. It fills from the Schoology sync, which `loop2 closure` presses from Schoology at its end. | November 19, November 28 and December 21 |
| Revision Papers and the all class packet | AI | school-skills PRs 32 to 39, merged December 4 |
| Parent notes in I-Tracker | AI enters them; she checks after | December 4, 7:15 p.m. |
| Attendance for Biology notes | The notes run, in her UD Chrome, from that section's attendance for the date in Infinite Campus, read only (Katherine, December 15). A student present who did no work: the note says the child "was in class but chose not to work" | December 14: "back to finding attendance and then letting parents know there child was in class but chose not to work - that wording is important" |
| Crime Scene Processing grading | Katherine | Working Agreement 18 |
| Printing the Roster and packets, handing papers back | Katherine | Working Agreements 8 and 18 |
| Agenda changes | Claude Duet only, on her request (Katherine, 2026-12-30) | `agenda_notes` in the schedule |
| The Agenda's Lab / prep cells | Claude Duet, from Thursday prep's list, in the nightly School Workflow Review (Katherine, 2026-12-30: "Move to Duet") | `overnight_review` Part E in the schedule |
| Signing, attesting, sign ins, payments, sending outside her rules | Katherine | The safety rules every AI follows |

[Challenge: intake depends on her Chrome. The Notifications page is inside Schoology, Schoology gives her no API, so only an AI driving her signed in Chrome can read it. If that computer is asleep or signed out, or its AI is out of usage at the morning run, the sweep marks Schoology "partial" and the brief cannot truthfully say what came in. This is the one point where a single failure stops the whole intake. The design does not remove it; it makes it visible. When Schoology was not read, the brief's first line says so, and the troubleshooter's first check is that Chrome. A second route exists only if she wants one: Decision 6.]

## 4. Escalation: what comes back to her

An escalation is only something no AI may do or decide. Everything else is either done, or retried by the troubleshooter first.

### What escalates

This is a closed list. Nothing outside it reaches her as an escalation.

1. A decision only she can make. Her standing rule of November 28: "ask me each decision with a menu."
2. A step the safety rules leave to her: a sign in, Google's Allow screen, a signature, a payment, a message outside her rules.
3. A part the troubleshooter could not fix within its limits (Section 7).
4. A change that [`review-and-merge.md`](../ai-ops/review-and-merge.md) says needs her yes: deleting files, changing access, changing `.github/`, or student data in a public repository.
5. A suggestion from the monthly scan (Section 10).

### Where escalations live

Proposed: a **Waiting on you** tab in the Grading Checklist, one row per item.

| Column | What goes in it |
| --- | --- |
| Opened | Date and time, Eastern |
| Item | One line, in plain words, no student names |
| Why it is yours | Which of the five reasons above |
| Options and pick | The menu, with the AI's recommended pick and one reason |
| Opened by | "AI" and the job or part that raised it |
| Status | Open, Answered or Withdrawn |
| Her answer | Her words, copied |
| Answered on | Date and the chat where she answered |
| Link | The PR, file or receipt the item is about |

### How she sees and answers them

- The morning brief lists open rows first.
- The Hub's Lessons page shows the count of open rows. The Hub only reads the Checklist (its account has Viewer access), so it shows escalations but never holds them.
- Whichever AI she is talking to reads the tab and asks the oldest open item first, one at a time, with a menu (Decision 3).
- When she answers, that AI writes her words into the row with the source and date, as Working Agreement 15 requires. A lasting decision also goes into [`ai-ops/DECISIONS.md`](../ai-ops/DECISIONS.md) by PR, as her December 1 rule requires.

[Challenge: she asked for no new tracking files. A tab inside the one record is not a new file, but it is a new list. The alternative is keeping escalations only in chat, which is how decisions get lost when an account closes; the Claude Duet decision queue is about to show this. I recommend the tab. Decision 2.]

## 5. Every part understood

Each part gets one card with six facts: purpose, owner role, inputs, outputs, receipt, and what proves the outcome. The cards below are drawn from the schedule JSON; where a job's current fields already say this, the card repeats them in plain words.

### System parts

| Part | Purpose | Owner role | Inputs | Outputs | Receipt and proof |
| --- | --- | --- | --- | --- | --- |
| Map | Says what should happen and how | AI proposes; second AI reviews and merges | Her decisions, skills | Schedule JSON, System Map, skills | Merged PR on `main` |
| Wake ups | Starts each AI at job times | Each AI's own scheduler | The map | A claim, or a stop because another AI claimed | Claim row in the Runs tab |
| Record | Holds claims, receipts and escalations | Katherine owns it; AIs write rows | Rows from every part | The one place to look | The row itself, read back |
| Check | Labels every due occurrence | Script | Map and Runs tab | Runs and Problems list | The list on the Hub and in the briefs |
| Troubleshooter | Diagnoses and fixes stopped parts | AI | Check report, skills, last good run | Retry, repair PR or escalation | Troubleshoot row in the Runs tab |
| Change loop | Changes the system safely | AI writes; a different AI reviews | Problem and evidence | Merged PR | Next real run's receipt shows the fix worked |
| Scans (retired December 28, 2026) | Finds savings and deals | AI | Price table, vendor pages, skill catalogs | At most three suggestions | Scan row and a PR updating prices |

### School jobs

| Job | Purpose | Owner role | Inputs | Outputs | Receipt and proof |
| --- | --- | --- | --- | --- | --- |
| School Workflow Review, 11 p.m. (Loop 3, led by the project manager) | Check the day's Loop 2 runs and her corrections; Saturdays the weekly review and fixes; the 1st the skill prune | AI | Runs tab, Waiting on you, channels, GitHub | LAST NIGHT row for the morning brief, batch PRs | One overnight_review row; each repair verified on its next real run |
| Morning brief, 4:30 a.m. school days | Tell her the day and last night | AI | Agenda, calendar, mail, Checklist counts, LAST NIGHT row | One brief | Brief read back in its destination |
| Intake sweep, 7:30 a.m. (Run now for earlier) | Find new work, stage grades | AI | Drive, answers, scans, Submission audit | CSV, Ready batches | Sweep receipts row and Last run date row read back |
| Biology lesson notes, Mon and Wed | Tell families what was and wasn't done; a student present who did no work: "was in class but chose not to work" | AI, on its own | Lesson site export, I-Tracker, that day's attendance in Infinite Campus (read only) | Saved notes | Each note reopened; entered and held counts |
| Lesson Host dismissal feedback, 2:15 to 2:59 p.m. | Post fixed feedback | Script (existing timer) | Production answers | Feedback rows | Feedback matched and read back |
| After school brief (off since December 9, 2026) | Tell her what came in | AI | Checklist, chats | One brief | Brief read back |
| Revision Papers, two lanes, 8:30 a.m., after the morning grade run (then the scan growth check) | New papers and one packet | AI | Source work, student folders | Papers, packet, Printables link | Packet reopened; Printables counts read back |
| Schoology Chrome run, 7:30 a.m., right after intake | Import Ready CSVs, due dates, read Notifications | AI driving her Chrome | Ready batches, CSV | Saved scores, Posted log | Each saved score reopened; Posted log reconciled |
| Two week prep, Thursday 3 p.m. | Prepare the next two lessons | AI | Agenda, calendar, sources | Draft decks and guides, prep handoff | Readiness handoff verified |
| Friday grade letter | Weekly grade letters | AI drafts; Katherine approves | Schoology grades, I-Tracker | Draft letters, then entered letters after her approval | Drafts read back; each entered letter reopened |
| Weekly review, Saturday 8 a.m. | Expected against observed, for the week | AI | Runs tab, GitHub | One review with owners | Review row |
| Agenda notes, on request | Change the Agenda as she asks | Claude Duet only | Her exact request | Changed cells | Cells reopened |

Implementation, now that PR 33 has merged: add `owner_role`, `inputs`, `outputs`, `receipt_location`, `cost_route` and `cost_estimate` to each job in the schedule JSON, and have [`render_map.py`](../schedule/render_map.py) print the card on the System Map.

## 6. Every part functioning

### Why everything says "unverified" today

Clock jobs remain an unverified schedule inventory, and [`expected-receipts.json`](../ai-ops/architecture/expected-receipts.json) enables no receipt expectations. The existing Schoology API timer windows are listed separately from clock deadlines because an approximate timer window is not an exact missed-run due time. Katherine reports the Dec 22 API posting/readback and Dec 23–25 timer checks were independently verified through the private Grading Checklist; this is user-reported evidence, not a new repository-side verification. Empty timer passes require today's Last run date readback; posted batches require every intended gradebook cell plus the matching Posted log Batch ID. No program reads these receipts back and compares them with the schedule; the comparison exists as tested code in [`run_receipts.py`](../ai-ops/runtime/run_receipts.py), and the Hub work it needs is written up in [`run-receipts-hub-port.md`](../ai-ops/architecture/run-receipts-hub-port.md), but neither runs anywhere.

[Challenge: she asked for "an ai check and report". The comparison does not need an AI. A script can list what was due, look for matching receipts and label each occurrence the same way every time, at no model cost and with no usage limit. An AI is needed only to explain why a run is missing and to fix it. So this design splits the check into a script (Tier 0) and the troubleshooter (an AI). The report she reads is the same either way. Decision 5.]

### The labels

| Label | Meaning |
| --- | --- |
| Verified | A receipt matched the occurrence, its status is Completed, and its evidence link is present. |
| Partial | The receipt says part of the work was not done, for example "Schoology not read". |
| Missing | The due time plus its grace period has passed and there is no receipt. |
| Running | A claim exists and the grace period has not passed. |
| Not watched | The job has no verified receipt path yet, so the script cannot judge it. It is listed, not flagged. |

A second level, **outcome checked**, applies where the outcome is cheap to recheck: the script opens the evidence link (the packet, the CSV, the brief) and confirms it exists. Outcomes that live only in Schoology or I-Tracker cannot be rechecked by a script, because those need her Chrome; for them, the executor's own read back in the receipt is the proof.

### Where the check runs

> **The Teaching Hub is out of the loops (Katherine, 2026-12-09).** Her words: "it sounds like the hub is not really needed for any of these loops. Its real job is to just make the agenda attractive for me to display" and "I think you should take the hub out of it". No loop step reads from, writes to or depends on the Hub. Decision 4's pick below, the Hub, is withdrawn; the check has no home yet and runs nowhere, as before. See [DECISIONS.md](../ai-ops/DECISIONS.md#december-9-2026-the-teaching-hub-is-out-of-the-loops).

Pick: **on the Hub, computed each time the Hub or a brief reads it** (Decision 4). The Hub's account already has Viewer access to the Grading Checklist, the Hub is written in Python like `run_receipts.py`, and computing on read needs no scheduler. It shows the result under Runs and Problems on the Hub, and the briefs read the same list. This is step 2 of the existing Hub port plan, with one change: receipts are read from the Grading Checklist's Runs tab, not posted into the Hub, because the Checklist is her one record.

### How a job stops being "Not watched"

A job becomes watched after its first receipt is written and read back in the Runs tab. The nightly maintenance AI then opens a PR that sets `receipt_channel_verified` to true for that job. The "unverified" labels on the map disappear one at a time, each with evidence, instead of being edited away.

[Assumption: `run_receipts.py` expects a verified, enabled clock trigger before it counts a job. Under "Each AI checks" there is no single trigger; there is one wake up per AI. I read "verified trigger" as "at least one AI's wake up was read back and fired once". This needs a small code change, reviewed like any other.]

## 7. Troubleshooting: when a part stops

### Who troubleshoots

The first AI that wakes and sees a Missing or Partial label, or the 11 p.m. School Workflow Review, whichever comes first. The troubleshooter writes its own claim row first, exactly as for a job, so that two AIs do not fix the same thing.

### The playbook

1. **Read.** The occurrence's claim and receipt, the job's skill, the job's `catch_up` and `idempotency` rules from the schedule, and the last verified run.
2. **Sort the cause** into one of five kinds:

| Cause | Sign | What the troubleshooter does |
| --- | --- | --- |
| No AI woke | No claim at all | If the job's catch up rule allows, the next AI with usage runs the occurrence now. Otherwise it records the miss once. |
| Claimed, never finished | Claim with no receipt after the grace period | Reads the usage limit handoff note ([PR 32](https://github.com/kvond/ai-operations/pull/32) template) and resumes from the last verified stage. Never repeats a write that may already have saved; reads back first. |
| Access failed | Sign in expired, Chrome closed, permission refused | Escalates the one step only she can do. Marks the jobs that depend on it Partial. |
| A source changed | A tab or folder renamed or moved | Bounded repair by PR. |
| The skill or code is wrong | The receipt shows the same failure twice | Repair PR, reviewed by a second AI. The next real run proves it (Working Agreement 21). |

3. **Stay inside the limits.** At most one retry per occurrence and one repair PR per cause. Then escalate.
4. **Write a troubleshoot receipt.** The cause, what was done, what is left and who owns it.
5. **Escalate only what is left,** as one Waiting on you row with options and a pick.

### What troubleshooting never does

Change a grade by hand, act in Infinite Campus, accept terms, enter her password, merge its own PR, change who has access, or resend anything whose earlier save is uncertain.

### When an AI runs out of usage

The executor writes the handoff note and stops. The next AI with usage resumes, as she said on December 4: when one AI is maxed out, "move to the next available ai with usage." The relay order is the order in which AIs wake, not a fixed list of accounts.

## 8. Iterative architecture: how the system changes

Her answer on December 5 about the cost figures: "it has to be an estimate. but as a system refines itself cost will be a factor." So every time the system refines a part, it weighs two things: whether the part works, and what it costs. Whether it works comes first. A cheaper route that has not yet produced a Verified receipt never replaces a route that works.

1. **Measure.** Each receipt carries two optional fields: the route the run took (script, chat plan, or API model) and an estimated cost for that run. For an API run, the estimate comes from the tokens the provider reports, priced from the dated table in Section 9. For a chat plan run, it is the share of the plan's usage the run took where the plan shows it, and otherwise simply "plan". For a script, it is "free tier" until a bill shows otherwise. Every estimate carries the date of the price it used.
2. **Propose.** Any AI, most often the troubleshooter or the weekly review, opens a draft PR in the repository that owns the file: `ai-operations` for the map and runtime, `school-skills` for school skills, `school-workflow-hub` for the Hub. The PR says the problem, the change, what the next real run must show, and the part's estimated cost before and after the change.
3. **Review.** A second AI that did not write the PR reviews the exact head commit, as [`review-and-merge.md`](../ai-ops/review-and-merge.md) requires. It checks both counts: that the part will still work, and that the cost estimate is sound.
4. **Merge.** Within standing authority and with checks passing, the reviewed fix joins the day's batch PR, which Katherine merges once (Katherine, December 8: "Yes, batch them"). A change that needs her yes first is labeled `needs-katherine` and becomes a Waiting on you row.
5. **Verify.** The next real occurrence after the merge must produce a Verified receipt, and its estimated cost is compared with the PR's estimate. The weekly review records keep, revise or reverse for each change on both counts, as Working Agreement 21 requires.
6. **Record.** A lasting decision goes into `DECISIONS.md` by PR.

### When cost alone starts a change

The weekly review compares each part's estimated cost for the week, summed from its receipts, with the part's estimate in the Section 9 table. It opens a proposal to change the part's route when either of two things happens:

- The part's estimated cost runs at more than double its table estimate for two weeks in a row.
- The monthly scan finds a cheaper route that fits the part's limits.

Either way, the proposal goes through the same six steps, and the old route is retired only after the new one has worked. The table's estimates are then corrected from what the receipts showed, so the estimates improve as the system runs. [Assumption: "double for two weeks" is my starting threshold, to be adjusted once real costs come in.]

[Challenge: `ai-operations` has no required check, so a PR that breaks the schedule JSON could merge after a review that missed it. A required check that runs `schedule.py validate` and the receipt tests on every PR would catch this. Adding it changes `.github/`, which needs her yes. Decision 7.]

## 9. Cost routing

### How the choice is made for each part

1. **Name what limits the part.** Four things limit the route:
   - **Her signed in Chrome** (Schoology, I-Tracker). Only an AI agent driving that Chrome can do this. No API, no Google Cloud, no GitHub Actions.
   - **Her Google data** (Drive, Sheets, Gmail). Any route that already holds a credential she approved. A new credential is an access change and needs her yes.
   - **Judgment or writing.** Needs a model.
   - **Her reply.** The part waits on her.
2. **Among the routes that fit, take the cheapest that is good enough,** in this order: a script (Tier 0); a chat plan she already pays for, which costs nothing extra until its usage limit; the cheapest API model that passes the part's checks; a stronger model.
3. **Keep API spend under the proposed budget** in [`ai-ops/cost-routing/budget.md`](../ai-ops/cost-routing/budget.md): $1 a day and $20 a month combined, alerts at 50, 80 and 100 percent, stop when the budget is reached. [Assumption: that budget is still a proposal; no API spending is enabled.]

[Challenge: "lowest cost" usually means a chat plan she already pays for, not an API, because the plan fee is spent whether or not it is used. An API is cheaper only for a part that must run when no chat AI is awake, or when every plan is out of usage. So the real cost lever is which plans she keeps, not which model each part calls. Section 10 and Decision 8 follow from this.]

### The plans she has

Her words, December 5 at 3:17 a.m., after reading the first scan: "I have both of those plans and two in open ai don't forget." I read "both of those plans" as Claude for Teachers and ChatGPT for Teachers, the two free teacher plans in Section 10.

| Plan | Estimated cost to her | What it adds to the system |
| --- | --- | --- |
| Claude for Teachers | Free to verified US K-12 educators through July 30, 2028 | Claude Code and Cowork, so it can hold a wake up and run agent work |
| ChatGPT for Teachers | Free to verified US K-12 teachers into 2027 or 2028; the page gives both dates | Connectors to Google Drive and Canva |
| Two OpenAI accounts | Not known to this draft | Two more AIs that can hold a wake up and take a job when another is out of usage |

[Assumption: the two OpenAI accounts are the "AIHS ChatGPT" and "personal school ChatGPT" in PR 32's relay order, and one of them may be the ChatGPT for Teachers plan. Which account is which plan, and which plans she pays for, is for the monthly scan to read from each account's own billing page, not for her to look up.]

Every plan with usage and the right access can hold a wake up under "Each AI checks", so each one she keeps is one more AI that can take a job when another is out of usage. The cost question is which of them takes the work first. Her answer to Decision 8 keeps the order PR 32 drafts.

Her answer, December 5, to my concern that a cost table goes stale: "it has to be an estimate. but as a system refines itself cost will be a factor." So every figure below is an estimate for choosing routes, not a quote or a bill, and carries the date it was read. The monthly scan rechecks the prices (Section 10), and the run costs reported in receipts correct the estimates over time (Section 8).

### Estimated prices, read December 5, 2026

| Item | Price or free allowance | Source |
| --- | --- | --- |
| Claude Haiku 5.5, API | $0.10 per million input tokens and $0.50 per million output tokens, for prompts up to 100,000 tokens | Anthropic price list as cached in the Claude API reference, November 3, 2026 |
| Claude Sonnet 5.5, API | $2 input, $10 output, per million tokens | Same |
| Claude Opus 5.5, API | $4 input, $20 output, per million tokens | Same |
| Message Batches, any Claude model | Half price; results within 24 hours | Same |
| GitHub Actions, private repository, Free plan | $12 of compute included each month, about 2,000 minutes of a standard Linux runner at $0.006 a minute; public repositories are free | [GitHub billing docs](https://docs.github.com/en/billing/concepts/product-billing/github-actions) |
| GitHub Actions, Pro plan | $18 of compute included each month | Same |
| Apps Script, personal Google account | 90 minutes of trigger run time a day; 6 minutes per run; 20 triggers per script; 20,000 web fetches a day | [Apps Script quotas](https://developers.google.com/apps-script/guides/services/quotas) |
| Apps Script, Google Workspace account | 6 hours of trigger run time a day; 6 minutes per run; 100,000 web fetches a day | Same |
| Cloud Run, services | Each month free: 2 million requests, 180,000 vCPU seconds, 360,000 GiB seconds of memory | [Cloud Run pricing](https://cloud.google.com/run/pricing) |
| Cloud Run, jobs | Each month free: 240,000 vCPU seconds, 450,000 GiB seconds | Same |

For scale: a morning brief with about 20,000 tokens of input and 1,500 tokens of output costs about $0.003 on Haiku 5.5 and about $0.055 on Sonnet 5.5. Over twenty school days that is about 6 cents or about $1.10 a month. [Assumption: the token counts are my estimate, not a measurement.]

### Route for each part

"Now" is the route in the current map. "Cheapest that fits" is my recommendation. Estimated marginal cost means the cost beyond plans she already pays for, as estimated on December 5; the costs reported in receipts replace these estimates as they come in.

| Part | What limits the route | Now | Cheapest that fits | Fallback | Estimated marginal cost a month |
| --- | --- | --- | --- | --- | --- |
| Map and skills | GitHub only | Private GitHub repository | Same | None needed | $0 |
| Wake ups | Each AI's own scheduler | Chat plans | Same | None | $0 |
| Record | Her Google account | Google Sheet | Same | None | $0 |
| Check | Reads the Checklist; no judgment | Not running | Script on the Hub, Cloud Run | Apps Script attached to the Checklist | $0, inside the free tier |
| Troubleshooter | Judgment; GitHub write; sometimes Chrome | Nightly maintenance AI | Chat plan AI, Tier 2 | Sonnet API for diagnosis only, under the budget | $0 |
| Change review | Judgment; GitHub | A second AI | Chat plan agent | None | $0 |
| Scans | Web search; judgment | None | Chat plan AI with web search, monthly | None | $0 |
| Nightly maintenance | GitHub; records | AI | Script check first; AI only when the check shows a problem | AI every night | $0 |
| Morning brief | Mail and calendar read; judgment | AI | Chat plan AI | Haiku API, which needs a new mail credential: an access change | $0; about 6 cents on the API route |
| Intake sweep | Drive and answers; Checklist write; Notifications page through Chrome | AI | Chat plan AI | Haiku batch for scoring short answers, if a plan is out of usage | $0 to a few cents |
| Biology lesson notes | Her Chrome | AI | Chat plan AI driving her Chrome | Katherine by hand | $0 |
| Lesson Host dismissal feedback | Existing Lesson Host timer | Script | Same | None | $0 |
| After school brief (off) | Checklist read; destination still open | AI | Chat plan AI | Haiku API | $0 |
| Revision Papers, two lanes | Drive write; PDF render | AI | Script renders papers and the packet; AI only where wording needs judgment | AI for all of it | $0 |
| Schoology Chrome run | Her signed in UD Chrome on Windows | AI | The only route: an AI driving that Chrome | Katherine by hand | $0 |
| Two week prep | Strong reasoning; deck building | AI | Chat plan, strongest model | None | $0 |
| Friday grade letter | Her Chrome; her approval of the drafts | AI | Chat plan AI driving her Chrome | Katherine by hand | $0 |
| Weekly review | Records; GitHub | AI | Chat plan AI | None | $0 |
| Agenda notes | Agenda write | Claude Duet only | Chat plan AI | None | $0 |

Three parts can never leave her Chrome: the Schoology run, Biology notes and the Friday letter. They cannot go to the cheapest API or to Google Cloud, whatever the price table says.

[Assumption: the Revision Papers are mostly fixed wording filled from the student's own work, so a script can render them. If each paper needs written judgment, the AI keeps that part. Decision 9 waits until the papers' current repair is verified by one real run, so that two things do not change at once.]

## 10. Scans for savings and deals

### The scan job

**Retired December 28, 2026** (Katherine: "Savings scan can be deleted"). The design below is history.

Proposed new job, `savings_scan`, run monthly on the first Saturday as part of the 8 a.m. weekly review. Under "Each AI checks", the first AI with usage claims it.

- **Inputs:** the price table in Section 9; the plans and accounts in use; the skill and plugin catalogs; vendor pages for Anthropic, OpenAI, Google for Education, GitHub and Google Cloud.
- **Steps:**
  1. Recheck each estimated price in the table, update the figures and dates by PR, and compare them with the run costs the receipts reported that month.
  2. Look for new offers for US K-12 teachers and for university instructors.
  3. Look for skills, tools or plugins that would move a part to a cheaper tier, for example a script that replaces an AI step.
  4. Write at most three suggestions as Waiting on you rows. Each says what it saves, what it costs, the risk, and a pick.
- **Never:** buys, signs up, installs, accepts terms or connects an account. It suggests only.
- **Receipt:** a scan row in the Runs tab, and the PR that updates prices.

### What tonight's first scan found

Nothing below was acted on.

1. **Claude for Teachers.** Free for verified US K-12 educators "entirely free through July 30, 2028", per Anthropic's November 13, 2026 update. It includes Claude Code and Cowork. Anthropic says it does not train on these conversations. Identifiable student information requires authorization from the school or district. Source: [Anthropic, Claude for Teachers](https://anthropic.com/news/claude-for-teachers). She already has this plan (her words, December 5).
2. **ChatGPT for Teachers.** Free for verified US K-12 teachers and staff. The page's text says free "through June 2028" and its summary says "through June 2027", so the date must be checked before relying on it. It includes connectors to Google Drive and Canva. Verification is through a third party, SheerID. Source: [OpenAI, ChatGPT for Teachers](https://openai.com/index/chatgpt-for-teachers/). She already has this plan (her words, December 5).
3. **Gemini in Google Workspace for Education.** Select Gemini features at no added cost in the core Education editions, announced January 21, 2026. Whether she has them depends on Red Clay's edition. [Assumption: I do not know Red Clay's edition.] Source: [Google, premium AI for educators](https://blog.google/products-and-platforms/products/education/bett26-premium-ai/).
4. **Half price batch processing.** If any part moves to the Claude API, overnight work such as scoring short answers can use Message Batches at half price.

[Challenge: she already has both free teacher plans, so the saving comes from sending school work to them first and from seeing whether a paid plan goes unused. Both depend on Red Clay allowing student data in them: Claude for Teachers says plainly that identifiable student information needs school or district authorization. Decision 8.] Her answer to Decision 8 was no, so the order PR 32 drafts stands. The monthly scan still reports any plan that went unused.

## 11. Assumptions in this draft

1. "What's come in" means submissions first, mail second (Section 3).
2. The Hub's Viewer access to the Grading Checklist covers reading a new Runs tab (Section 6).
3. "Verified trigger" under "Each AI checks" means at least one AI's wake up fired and was read back (Section 6).
4. The budget in `budget.md` is a proposal; no API spending is enabled (Section 9).
5. Token counts for a brief are estimates (Section 9).
6. Revision Papers are mostly fixed wording (Section 9).
7. Red Clay's Workspace edition and its AI policy are unknown (Section 10).
8. PR 32's Runs ledger columns can move to the Grading Checklist unchanged (Decision 1).
9. The threshold that starts a cost review, double the estimate for two weeks in a row, is a starting point (Section 8).

## 12. Decisions and her answers

One decision per item, so each could be asked on its own. Each has my pick, the one reason that decides it, and her answer.

Her answer, December 5, 2026, 3:22 a.m. Eastern, in this task's thread: "1 y 2 y 3 y 4 5 6 7 all y 8 no 9 y and complete the run and merge PRs." I read this as yes to my pick for Decisions 1 to 7 and 9, and no to Decision 8, so its option B stands.

**Decision 1. Where claims and receipts live.**
- A. One Runs tab in the Grading Checklist.
- B. A Runs tab in the School Workflow Checklist, as PR 32 drafts it.
- Pick A. She named the Grading Checklist the one record on December 1, and PR 33's rule already writes receipts there. Cost: PR 32's executor files need one path changed before it merges.
- **Her answer:** yes, A.

**Decision 2. Where escalations live after Claude Duet closes.**
- A. A Waiting on you tab in the Grading Checklist.
- B. Only in chat, with whichever AI she is talking to.
- C. A list of GitHub issues.
- Pick A. It survives any account closing, the briefs and the Hub can read it, and it stays in the one record.
- **Her answer:** yes, A.

**Decision 3. Which AI asks her the Waiting on you items.**
- A. Whichever AI she is talking to reads the tab and asks the oldest open item first, one at a time.
- B. One named lead account.
- Pick A. No part of the system then depends on one account staying open.
- **Her answer:** yes, A.

**Decision 4. Where the receipt check runs.**
- A. On the Hub, Cloud Run, computed each time it is read.
- B. Apps Script attached to the Grading Checklist, on a timer.
- C. GitHub Actions on a schedule.
- Pick A. It reuses access the Hub already has, needs no new credential, and stays inside the free tier. C would need a Google credential stored in GitHub, which is an access change.
- **Her answer:** yes, A.

**Decision 5. Whether the check is a script or an AI.**
- A. A script compares and labels; an AI explains and fixes only what the script flags.
- B. An AI does the whole check each time.
- Pick A. The script costs nothing, never runs out of usage, and gives the same answer every time; the AI is kept for diagnosis.
- **Her answer:** yes, A.

**Decision 6. A second route for intake when her Chrome is unavailable.**
- A. None. The brief says "Schoology not read today" and the work waits for Chrome.
- B. Turn on Schoology's email notifications to her school mail, and let the sweep read them only on days Chrome could not read the Notifications page.
- Pick A for now, and revisit if Chrome misses more than two school days in a month. B goes against her December 1 rule that the sweep "only needs to go here", and it needs her to change a Schoology setting. [Assumption: Schoology can email submission notices; I did not check her settings.]
- **Her answer:** yes, A.

**Decision 7. A required check on every `ai-operations` PR.**
- A. Yes: run `schedule.py validate` and the receipt tests on every PR before merge.
- B. No.
- Pick A. It stops a broken schedule from merging after a review that missed it. It changes `.github/`, so it needs her yes.
- **Her answer:** yes, A. This is her yes for the `.github/` change.

**Decision 8. Which plan takes school work first.**
- A. Her two free teacher plans first, Claude for Teachers and ChatGPT for Teachers, with her other plans, including her two OpenAI accounts, as overflow when those are out of usage. This waits on Red Clay saying which may hold student data. The monthly scan reports any paid plan that went unused, so she can decide whether to keep it.
- B. Keep the order PR 32 drafts.
- Pick A. She already has both free plans, so work they take costs her nothing, and the overflow keeps jobs running when one runs out.
- **Her answer:** no. B stands: the order PR 32 drafts, School Claude, then AIHS ChatGPT, then personal school ChatGPT, then Claude Duet.

**Decision 9. Moving Revision Paper rendering to a script.**
- A. After one verified real run of the repaired papers, move rendering and the packet to a script and keep the AI only for wording that needs judgment.
- B. Keep the AI for all of it.
- Pick A, but only after the current repair is verified, so that two changes are never tested at once.
- **Her answer:** yes, A, after one verified real run of the repaired papers.

### Order of work, approved December 5

PR 33, the "Each AI checks" map rule, merged on December 5.

1. Apply Decision 1 to PR 32, then merge it.
2. Add the Runs tab and the Waiting on you tab to the Grading Checklist. This changes her canonical file, so it waits on Decisions 1 and 2.
3. Add the optional route and estimated cost fields to receipts in `run_receipts.py`.
4. ~~Port the check to the Hub (`school-workflow-hub`), following Decision 4.~~ *Superseded December 9, 2026: the Teaching Hub only displays Katherine's agenda and is not part of any loop.*
5. Add the part card fields, including the cost estimate, to the schedule JSON and the System Map.
6. Write the troubleshooting playbook and the cost review into the nightly maintenance and weekly review skills in `school-skills`.
7. Add `savings_scan` to the schedule (done, then retired December 28, 2026).

Each step is its own PR, reviewed by a second AI, and each is verified by the next real run it affects.
