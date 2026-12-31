# Executor entry files

Under Each AI checks (Katherine, 2026-12-04, 8:49 p.m.), every AI that may run school jobs holds one standing wake-up that reads the GitHub map at job times, and Katherine can also start an AI herself. The AI that runs a job reads its own entry file here, then [school-schedule.json](../school-schedule.json), [SYSTEM_MAP.md](../../SYSTEM_MAP.md) and [schedule/README.md](../README.md), then the [Project Manager skill](../../skills/project-manager/SKILL.md). The map at a job time, a handoff, or her message is the assignment. Nothing in this folder starts an AI, installs a trigger or picks a fallback.

| Executor | Entry file | Status |
|---|---|---|
| UD Chrome (was School Claude until 2026-12-10) | [school-claude.md](school-claude.md) | Access unverified until its self-check is recorded |
| Claude Duet (Executive) | [duet.md](duet.md) | Access unverified until its self-check is recorded |
| Dot | [dot.md](dot.md) | Active again once its self-check is recorded (Katherine, 2026-12-04); the SYSTEM_MAP "retired" line changes only after that |
| ChatGPT, two free accounts | [chatgpt.md](chatgpt.md) | Full executors by Katherine's 2026-12-04 decision, confirmed in her own message on 2026-12-05 ("for now"); may take student-record jobs; access and any start route unverified |
| Any other AI, such as a Claude Code, Codex or Gemini session | [other-ai.md](other-ai.md) | Other AI, access unverified. Grants nothing new; prepares only unless Katherine's request makes it a step's Writer |

## Loop workers

Each loop has one main worker and one how-to file (Katherine, December 8, 2026: "Set up the job files, how-to files and map tracks so the other two loops can slot in later with their own how-to files"). The list lives in `runtime_policy.loop_workers` of [school-schedule.json](../school-schedule.json) and prints on the [System Map](../../SYSTEM_MAP.md#loop-workers).

| Loop | Main worker | How-to file | State |
|---|---|---|---|
| 1 · Plan and teach | Either AI Katherine starts: UD Claude ([duet.md](duet.md#loop-1-plan-and-teach); UD Chrome for deck edits) or OpenAI (school ChatGPT, [chatgpt.md](chatgpt.md#loop-1)). Preflight (Thursday prep) and brand-new lessons: OpenAI Astra on GPT-6.3, her current pick; Claude runs hand them to Astra ([loop1.md](loop1.md#current-pick-astra-for-preflight-and-new-lessons); Katherine, December 15, 2026). Her OpenAI scheduled task is its one schedule; the Claude routine "School: Thursday prep" is paused (Katherine, December 15, 2026) | [loop1.md](loop1.md) | Now |
| 2 · Turn-ins and grades | The Loop 2 cloud run (routine `loop 2 grading`, weekdays 6:30 AM on Sonnet 5.6: intake, Revision Papers, scan growth check, staging, class growth summary; [duet.md](duet.md#loop-2-cloud-run)), then UD Chrome (Claude in Chrome in her UD Chrome profile, signed in to Red Clay Schoology and Drive) for the Schoology step, in its [run order](school-claude.md#run-order): the closure at 2:35 PM and family notes right after it on Mon/Wed/Fri, both started by the scheduled task "loop2 closure (2:35 PM)" in her main chat (Katherine, December 22, 2026: "Yes, chain them") | [school-claude.md](school-claude.md) and [duet.md](duet.md#loop-2-cloud-run) | Now |
| 3 · Maintain and improve | UD Claude cloud routines (Claude Duet), mainly at night | [duet.md](duet.md) | Now for one job: `overnight_review`, the 11 PM run led by the Project Manager skill. It checks Loop 2 every night, runs the project manager run-through, adds the weekly review on Sundays (Katherine, 2026-12-21: "Sun to Thu only") and the skill prune on the 1st, and leaves a LAST NIGHT row for the morning brief (Katherine, 2026-12-10: "Yes, build it") |

A slot marked later changes no job's tracks and assigns nothing. To turn a loop on: give its how-to file a Run order and a start prompt like UD Chrome's, move that loop's jobs' `tracks` to the worker, add `run_order` for it, and open the PR. Loop 2's work is the Loop 2 cloud run's since December 10, 2026; any other cloud routine only reads and reports on Loop 2 work.

Each job's start prompt in [schedule/jobs/](../jobs/) says what to do, the same for every AI. Each entry file says how that AI reaches each tool: UD Chrome only through her UD Chrome, in tabs signed in to Red Clay, never a connector; a cloud AI through connectors it has confirmed open the Red Clay account, handing browser steps (Schoology, I-Tracker, the private Lesson Host sheet) to UD Chrome. Any AI resumes from the HANDOFF in the Runs tab (Katherine, 2026-12-08: "if school claude is doing it it needs different directions than this claude").

If no file names you, use [other-ai.md](other-ai.md). Other AIs (Gemini, Copilot) can be added the same way, one file each. A new file is added by pull request and stays unverified until that AI records its own self-check.

## Rules for every executor

1. **One executor per job and source lane, one browser writer, one packet builder.** For a live write, verify exclusive ownership of the occurrence and any shared destination before acting. A Runs row, a blank claim or a Sheets write-and-reread is evidence, not an atomic lock. Use the already assigned exclusive writer with competing triggers reconciled, or a proven and already authorized exclusive lock for that scope. For the two paper lanes, verify exclusivity over the shared packet before its rebuild. If another owner is active, state is uncertain, or neither exclusive path is verified, record the held write and keep unaffected or read-only work moving. A later time is not permission to take over.
2. **No automatic fallback for an active or uncertain owner.** An eligible AI may take an unclaimed occurrence under Each AI checks, or resume a known released occurrence in the named order, only within the exclusive-writer rule above. Being next in a list is not an assignment.
3. **Self-check first, recorded privately.** Before claiming anything, run your entry file's self-check against the access checks below. Record each result (passed, failed, not tried) in the existing private run/handoff record, with date and time. Do not record results in this repository. Run only the jobs whose manifest `capabilities` you can all meet. Assume nothing from another AI's results.
4. **Models.** Every scheduled job, routine and shortcut runs on **Sonnet 5.6**, and moves to **Opus** only for a complex failure or an architectural change (Katherine, 2026-12-22: "Claude thinks Sonnet 5.6 can handle almost all of it with opus researved for complext failures or architectural changes - can you fix each workflow to follow this?"). A **complex failure** is a run that still fails after one retry, or a break whose cause Sonnet cannot find. An **architectural change** is a new workflow, a new repository structure or a new integration. Haiku stays where a skill already gives it a trivial step, such as writing cells and reading them back. Fable is not used for scheduled work. A Claude Duet routine takes its real model from the Model setting in her Claude Duet app, so this rule is the guidance and that setting should match it. This replaces, for scheduled work, her December 2 order (Fable, then Opus, then Sonnet, then Haiku) and the December 8 split that started the Revision Paper jobs on Opus (Katherine, 2026-12-08: "shift to opus at the revisions step. why wait for the system to hang?"). Those jobs now start on Sonnet 5.6 and still hold any comparison they are unsure of rather than guessing ([student-feedback](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md)). A real break is still fixed in the skill, not patched in the run (Katherine, 2026-12-08: "it should be build in fable trst in sonnet"). The [execution ladder](../../ai-ops/worker-registry/ladder.md) still puts deterministic scripts first, then a cheap API, then a background worker. Say which model fits which part when you build or change a skill.
5. **Report in her order.** Open with what she asked, then Done, In progress, Waiting on you, leaving out empty headings.
6. **Three failed reads in a row stop the job.** If a job's source, skill or map can't be read on three of its runs in a row, say so and stop running that job until Katherine says so. A Claude routine pauses itself; any other runner skips the job at its later times. Record the stop once as a Waiting on you row ([Working Agreement 11](../../skills/project-manager/working-agreements.md)); while that row is open, no AI runs the job. This is the stop rule in her Claude Duet routines (checked 2026-12-07), kept here once for every runner.
7. **Read the skill on GitHub `main`, never a copy.** A run follows the linked skill as it is on `main`, not rules written into its prompt, saved in memory or remembered from an earlier run. If the run cannot read `kvond/school-skills` itself, it reads the skill through a helper session that has repo access, or works from the exact files from `main` that Katherine or a helper pastes in ([chatgpt.md](chatgpt.md#start)); if it can't do either, it does not run the step from its prompt's rules. It records the step as not run, says which access would let it run, and counts the miss under rule 6 (Katherine, December 7, 2026: "Open the PRs", after a Loop 2 audit found the 2:15 p.m. sweep running on its prompt's old rules when the skill could not be read).
8. **Every run hands in its own receipt.** Every run, the cloud run's intake, both Revision Paper jobs and the scan growth check included, hands in its own receipt as the [receipt rule in scheduled-school-work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#run-receipts-for-every-scheduled-job) says (Katherine, December 7, 2026: "Open the PRs").
9. **A run that can't finish says what it did and what is left,** in its Runs row and its report (Katherine, December 7, 2026: "if school prompt can't finish it is should say what it had done and what was left"). Every line that says something could not be verified, could not be read, was held or hit another dead end is followed right away by one decision for her: the recommended next step, to approve or dismiss (Katherine, December 9, 2026: "also be careful everthing that ends like - could not be verified or some other dead end is followed by decision questions so I dont panic"). The next report says whether that step fixed it: a pull request waiting for her merge, a live change, or what is still left (Katherine, December 9, 2026: "and also let me know if you then fixed the issue - I guess that would be a pull request").
10. **A run never edits a saved routine or trigger.** Routine setup is scheduler work ([START_HERE.md](../START_HERE.md)), not job work. The old "Schoology: Import CSV" routine is off and retired; the morning `schoology_chrome_run` replaced it.
11. **Check what is owed before you ask.** Read the job's sources (for example the Biology answers sheet or the Submission audit) before asking about any write path, folder or location. If nothing is owed, record 0 and report it.
12. **An unreadable source is a hold, not a question.** If a source cannot be read (for example Schoology Notifications), hold the work that depends on it, never enter a zero for it, and report the hold with what is done and what is left.
13. **Do what the skill says and report it.** Ask Katherine only where a rule or the skill requires her answer. A promise an AI makes in one session does not carry to the next run, so these rules live here (added December 8, 2026, after a School Claude run stopped to ask questions the skills already answered).
14. **A run that resumes after a gap catches up, then reports the gap** (added December 9, 2026, after a School Claude Loop 2 run stalled about 24 hours and the missed day's zeros and due-date moves never ran). When you pick work back up after your session stopped or a school day ended, work in this order. First, before any write, reread every source as it is now (Schoology Notifications and gradebook, the Runs tab, the CSV Upload), because scores may have been entered by hand and new work turned in since; redo any check older than the gap, never confirm an import from a Preview or gradebook read made before it, and record your claim in the Runs tab. Then run the steps each missed school day still owes, oldest first, such as that day's zeros and due-date moves, only where that job's `catch_up` rule allows (several forbid replaying stale briefs, notes and letters), and never replay a write that was already read back. Last, write a Runs row that says when the run stopped, when it resumed, which days' steps never ran, what you caught up and what is still left. A missed step you can't catch up now, because a source it needs can't be read, is a hold under rule 12.

## Access checks

An entry file names the route it expects for each check. A check passes only when you actually do the read or write named here and read the result back.

| Check | What to do | Typical jobs |
|---|---|---|
| A1 GitHub | Read `main` of `kvond/ai-operations` and the linked skills in `kvond/school-skills`. A run passes only if it actually reads the linked skill on `main`, through repo access, a helper session that has it, or the exact files from `main` pasted in; a run that reports the skill unreadable fails (rule 7) | all |
| A2 Private record | Read, then write one line to, the existing private run/handoff record | all |
| A3 School Drive and Sheets read | Open the Grading Checklist, CSV Upload and Master Agenda in the school account and name the tab you read | briefs, intake, papers, agenda |
| A4 Checklist and CSV write | Write to the existing cell or tab the job owns, and read it back | intake, papers, agenda |
| A5 School mail and calendar read | Read the Building Calendar and school mail (the school account, not a personal one) | morning brief, school-day check |
| A6 Brief channel write | Post to the authorized brief destination | briefs |
| A7 Schoology signed in to Red Clay in the worker's Chrome | Open the gradebook in the signed-in teacher view and read one page | Schoology run, note and letter jobs |
| A8 I-Tracker in the same Chrome | Open I-Tracker and read one student record header | note and letter jobs |
| A9 Lesson Host runtime | Read the existing timer and the production answers sheet, without changing either | Lesson Host feedback |

## Usage-limit handoff

Every executor can run out of usage partway through a job. Do not stop silently and do not retry the same step.

1. **Checkpoint after each verified stage.** Add one line to the private run record: `job_id`, `occurrence_id`, executor, stage finished, source cutoff, time.
2. **Stop at a stage boundary when you are near your limit.** Never stop between a send, import or save and its readback. If you cannot tell whether a write saved, record it as **uncertain** and make no retry.
3. **Write the handoff** in the private record, then release your claim in the same record. Use this text:

   ```text
   HANDOFF
   job_id / occurrence_id:
   executor releasing:
   next AI (from Katherine's standing order, or none):
   last verified stage (with readback evidence):
   not yet done:
   uncertain writes (read first, do not retry blindly):
   source cutoff:
   access the next executor needs (A-checks):
   do not redo: sent notes, imported batches, existing papers, released lessons
   ```
4. **Start the next eligible AI in order.** Try one available approved start route for that candidate. Continue to the next candidate only when there is no route, the start definitively failed, or the candidate explicitly released without writing. Record the reason for each skip. A delivered message is not acceptance; confirm the next worker's claim in the existing private record. If it is uncertain whether a route started a worker, hold that occurrence, keep the record intact and do not try another route or start another worker for it.
5. **The next AI runs its self-check, reads the handoff and saved state, and resumes** from the last verified stage. If it fails a needed check (for example no Chrome signed in to Red Clay Schoology for a Schoology stage), it writes that into the record, releases the job and does not retry.
6. **If no eligible candidate accepts, or a start is uncertain, stop the relay for that occurrence.** Record the failed or uncertain step and its next owner. The morning brief reports it under In progress. Do not retry an uncertain start or clear an uncertain claim. A scheduler or time passing never claims a job.
7. **Tell Katherine** in your report that the job was paused, at which stage, who was started and whether they accepted.

Starting the next AI is not permission to skip the rules above. One executor per job, no second browser writer, and no resend of anything that may have saved.

### Overnight limits

- A Schoology or I-Tracker stage can only be finished by an AI with a Chrome signed in to Red Clay Schoology (checks A7 and A8) on a computer that is awake. Since December 10, 2026 that is UD Chrome on her work computer, which she keeps open during the school day (Katherine, 2026-12-10: "so it can automatically start from that computer which I will have open"). Unchecked: nobody has confirmed that the district allows Red Clay sign-ins in a personal Chrome profile.
- A Drive-only stage needs Red Clay Drive: UD Chrome reaches it in its Chrome; another AI only through a connector it has confirmed opens the Red Clay account.
- A file in this repository never wakes an AI. Only a route that reaches the next AI does, and each route is unverified until it has worked once and been read back.

## Run ledger

The ledger is the **Runs** tab of the Grading Checklist ([sheet](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit)), Katherine's one record (Decision 1, December 5, 2026). It is a tab in the existing record, not a new file. Rows live there and never in this repository. No student names go in it. Its 22 columns are listed once, in `runtime_policy.ledger.columns` of [school-schedule.json](../school-schedule.json). A new row goes after the last filled row of the tab, never into a blank row mid-tab: find the last filled row from column A first, because the Sheets append call stops at the first blank row (Katherine, 2026-12-22: "grading checklist doesn't show a 12-222 run"). Never insert a row above existing rows either: other records name Runs rows by number. Name a Runs row by its Occurrence id, with the row number only as a help. Every Loop 2 run (the 6:30 cloud run, the Schoology API timer, the 2:35 closure and any run by hand) also writes or extends that day's **Last run date** row at the top of that tab (row 2, newest day first), because Last run date is the tab Katherine checks, not Runs (Katherine, 2026-12-22: "its not the runs tab I check its the last run date tab and latest runs go at the TOP"; [cloud runbook, section 4](loop2-cloud-runbook.md#4-before-you-stop-every-run)).

Use the [school receipt rule](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#run-receipts-for-every-scheduled-job) for output fields and which tab receives each receipt. A handoff also records the last verified stage, source cutoff, uncertain writes, and next executor in the existing Runs record; those are claim/recovery details, not another receipt schema.

**Next task.** Read the ledger, then run `python3 schedule/schedule.py due --json` and `python3 schedule/schedule.py next --json`. Both use the current Eastern time. For another time, add `--at` with the Eastern offset, for example `--at 2026-12-08T15:00:00-05:00` (`-04:00` in daylight time). A school-day job's `calendar_status` stays `needs_school_calendar_check` until you do step 0 below: read the Building Calendar and section Agenda.
0. For a school-day job, read the Building Calendar and the section Agenda for the date first, and record it in the ledger. A closed or unreadable day is recorded as not run, and the job does not run.
1. A handed-off row comes first.
2. Then the earliest scheduled occurrence with no done row.
3. Skip a row another AI has claimed, unless it released the row.
4. Skip a job that needs Katherine (a Biology page release, a PR that deletes files or changes access, or a teaching decision). Mark it Waiting on Katherine and move on. There is no Go tap: the morning Chrome run starts at its time (Katherine, 2026-12-04). The Monday and Wednesday parent notes start on their own and find that day's attendance themselves, without asking Katherine (Katherine, December 14, 2026); those notes go in without her approval and she checks them afterward (DECISIONS, December 4 evening). The Friday letter starts on its own and stops at drafts; nothing is entered until she approves them (DECISIONS, December 5 morning).
5. A Dry run row never counts as a real run.
6. When nothing runnable is left, stop and report. That is the point where a human is needed.

## Relay map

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

## How the next AI is started

Writing a handoff row does not wake anyone. Each hop needs a route that can reach the next AI. None is verified yet.

| Hop | Route to try | Verified |
|---|---|---|
| Claude to Claude Duet | A message to Duet's session, or a saved scheduled task on Duet's account that reads the ledger for handed-off rows | No |
| UD Chrome to a ChatGPT account | UD Chrome opens that account's chat in the signed-in browser and pastes the job's prompt from `schedule/jobs/<job_id>.md`. The chat works while the tab stays open | No |
| A ChatGPT account to the next AI | It cannot start anything. It writes its handoff in the ledger if it can, or says so in the chat. The next AI is started by UD Chrome or by a dispatcher | No |
| Any AI to Katherine | The morning brief lists what is left | n/a |

**Dispatcher.** Katherine chose an API-driven dispatcher on 2026-12-04. It was written then as using School Claude's reported $20/month credits, but the API access is UD Claude's (Katherine, 2026-12-10: "also school claude idn't have an api but ud claude does"); the $20 is now unconfirmed for which account, and she gave no amount for UD Claude's API. Design only, off, not funded or verified: see [dispatcher.md](dispatcher.md). Credits pay for model calls; they cannot drive Chrome or wake a free ChatGPT chat.

**Alternative.** The most reliable way to keep the chain going overnight is one saved scheduled task on a Claude account. Each time it fires, it reads the ledger, finds a handed-off or unclaimed row, and starts the next AI by the routes above. It is not created. Creating it needs Katherine's approval. The old "Schoology: Import CSV" routine is off and retired (December 7, 2026) and needs nothing.

## Open conflicts

- **Agenda writer (settled 2026-12-30).** Claude Duet is the only AI that writes agenda notes into the Agenda: what was taught or moved, and its dates (Katherine, 2026-12-30: "lets mae it be duet - duet is basically running school now. keeping ai for certain categories is less mentally stressful for me"). This replaces the 2026-12-01 School Claude line and the 2026-12-04 any-executor line for agenda notes. Claude Duet also writes the Lab / prep cells from Thursday prep's list, in the School Workflow Review (Part E; Katherine, 2026-12-30: "Move to Duet"). See `DECISIONS.md`.
- **School Claude's role (paused 2026-12-10; the Loop 2 worker is UD Chrome, see [school-claude.md](school-claude.md)).** The 2026-12-02 decision says it owns Schoology and school-Chrome jobs, and the 2026-12-03 note says school skills no longer give it a job. The manifest's `schoology_chrome_run` starts on school days with no Go tap (Katherine, 2026-12-04), after the Loop 2 cloud run, about 8:30 a.m., started by Katherine (Katherine, 2026-12-10). For now it is UD Chrome, signed in to Red Clay Schoology, on her work Windows computer or her home Mac (Katherine, December 10, 2026: "it could and should be either computer", as recorded in the "loop 2 grading" routine prompt), while she checks whether it can complete one full 24-hour Loop 2 cycle. Until December 10 it was School Claude in her school (Red Clay) Chrome, on either machine (Katherine, December 7, 2026: "for now school claude using school browser on either machine"). Before writing, that AI must verify exclusive ownership under [Rule 1 above](#rules-for-every-executor).
- **Saved task (settled December 7, 2026).** The old "Schoology: Import CSV" routine is off and retired, and nothing needs it; the morning `schoology_chrome_run` does the upload. No AI edits, rewrites or reconciles it during a run.

## Nightly relay and the next day

Katherine's ask (2026-12-04) is one start that picks up AIs in turn until the day's work is done, then begins again the next day. There is no separate relay program. The relay is the handoff above, run in a chain:

1. A wake-up claim or Katherine's direct start identifies the candidate, not an exclusive writer. Before a live write, verify exclusive ownership under [Rule 1 above](#rules-for-every-executor); otherwise hold the write. Her standing order below is the default. A per-job change goes in the private record and takes precedence for that job.
2. That AI checkpoints, releases and follows the usage-limit handoff above. Skip only a known non-start or an explicit release; an uncertain start holds the occurrence rather than starting another worker.
3. The chain ends when every job for that day has verified completion, or when no AI in the order accepts. The last AI reports once under her labels. Jobs left over wait in the morning brief.
4. **The next day starts over.** Occurrence ids carry the date, so tomorrow's jobs are new occurrences. Yesterday's unfinished work follows each job's `catch_up` rule and the saved handoff. Do not replay a finished occurrence.

### Default order (Katherine, 2026-12-04; kept 2026-12-05)

1. UD Chrome
2. AIHS ChatGPT
3. personal school ChatGPT
4. Claude Duet (UD Claude)

Until Katherine paused it on 2026-12-10, the first step was School Claude, the same extension in her Red Clay Chrome. These are her labels for the accounts. Account identifiers stay in the private record. Dot is not a step. On the home laptop it opened School Claude; School Claude is paused (2026-12-10), and who does this now is not decided. Dot joins the order only if she adds it. UD Claude is Claude Duet (Katherine, 2026-12-04) and uses `duet.md`.

After step 4 the chain ends. Jobs still open wait in the morning brief. The next day starts again at step 1.

What breaks the chain: an AI with no way to be started. A Claude session can be started by a message or a saved task. A free ChatGPT chat has no verified start route; until one is verified, the chain skips it overnight and records the skip, so work can reach UD Claude without waiting for her. Its turn comes when Katherine opens it. A GitHub file or Action cannot start a browser AI. Record in the private record which AIs have a verified start route and which wait for Katherine.
