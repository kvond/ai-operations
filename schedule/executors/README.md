# Executor entry files

Under Each AI checks (Katherine, 2026-12-04, 8:49 p.m.), every AI that may run school jobs holds one standing wake-up that reads the GitHub map at job times, and Katherine can also start an AI herself. The AI that runs a job reads its own entry file here, then [school-schedule.json](../school-schedule.json), [SYSTEM_MAP.md](../../SYSTEM_MAP.md) and [schedule/README.md](../README.md), then the [Project Manager skill](../../skills/project-manager/SKILL.md). The map at a job time, a handoff, or her message is the assignment. Nothing in this folder starts an AI, installs a trigger or picks a fallback.

| Executor | Entry file | Status |
|---|---|---|
| School Claude | [school-claude.md](school-claude.md) | Access unverified until its self-check is recorded |
| Claude Duet (Executive) | [duet.md](duet.md) | Access unverified until its self-check is recorded |
| Dot | [dot.md](dot.md) | Active again once its self-check is recorded (Katherine, 2026-12-04); the SYSTEM_MAP "retired" line changes only after that |
| ChatGPT, two free accounts | [chatgpt.md](chatgpt.md) | Full executors by Katherine's 2026-12-04 decision, confirmed in her own message on 2026-12-05 ("for now"); may take student-record jobs; access and any start route unverified |

Other AIs (Gemini, Copilot) can be added the same way, one file each. A new file is added by pull request and stays unverified until that AI records its own self-check.

## Rules for every executor

1. **One executor per job and source lane, one browser writer, one packet builder.** If the private run record shows an active owner, hold and reconcile. A later time is not permission to take over.
2. **No automatic fallback.** A lower-ranked AI runs a job only when Katherine names it in a message, or in her standing order for that job, and the record shows the owner released the job. Being next in a list is not an assignment.
3. **Self-check first, recorded privately.** Before claiming anything, run your entry file's self-check against the access checks below. Record each result (passed, failed, not tried) in the existing private run/handoff record, with date and time. Do not record results in this repository. Run only the jobs whose manifest `capabilities` you can all meet. Assume nothing from another AI's results.
4. **Models.** Use the lowest-cost model that reliably meets each lane's acceptance check, then escalate only the stalled lane (working agreement 25). Katherine's order for difficulty is Fable, then Opus, then Sonnet, then Haiku. The [execution ladder](../../ai-ops/worker-registry/ladder.md) puts deterministic scripts first, then a cheap API, then a background worker. Say which model fits which part when you build or change a skill.
5. **Report in her order.** Open with what she asked, then Done, In progress, Waiting on you, leaving out empty headings.

## Access checks

An entry file names the route it expects for each check. A check passes only when you actually do the read or write named here and read the result back.

| Check | What to do | Typical jobs |
|---|---|---|
| A1 GitHub | Read `main` of `kvond/ai-operations` and the linked skills in `kvond/school-skills` | all |
| A2 Private record | Read, then write one line to, the existing private run/handoff record | all |
| A3 School Drive and Sheets read | Open the Grading Checklist, CSV Upload and Master Agenda in the school account and name the tab you read | briefs, intake, papers, agenda |
| A4 Checklist and CSV write | Write to the existing cell or tab the job owns, and read it back | intake, papers, agenda |
| A5 School mail and calendar read | Read the Building Calendar and school mail (the school account, not a personal one) | morning brief, school-day check |
| A6 Brief channel write | Post to the authorized brief destination | briefs |
| A7 Schoology in signed-in Red Clay Chrome | Open the gradebook in the signed-in teacher view and read one page | Schoology run, note and letter jobs |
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
4. **Start the next AI directly.** Katherine's standing order (2026-12-04) is that a releasing executor starts the next AI itself, so a half-done job finishes while she sleeps. The next AI is the next one in the default order below, or the one she named for that job in the private record. Do not pick an AI that is not in her order. Send the start with the handoff text and the job's `occurrence_id`. The route is whatever the releasing AI can actually use, such as a message to the next AI's session, a saved task that accepts a start, or a channel the next AI is watching. No route is verified. Try one, then read back that the next AI accepted it (it records a claim in the private record). Do not count a sent message as a start.
5. **The next AI runs its self-check, reads the handoff and saved state, and resumes** from the last verified stage. If it fails a needed check (for example no signed-in Red Clay Chrome for a Schoology stage), it writes that into the record, releases the job and does not retry.
6. **If no AI accepts, the job waits for morning.** Leave the handoff released and unclaimed. The next morning brief reports the paused job under In progress, with the failed or unavailable step and "Katherine names the next AI" as the next owner. Do not keep trying through the night. A scheduler or a time passing never claims a job.
7. **Tell Katherine** in your report that the job was paused, at which stage, who was started and whether they accepted.

Starting the next AI is not permission to skip the rules above. One executor per job, no second browser writer, and no resend of anything that may have saved.

### Overnight limits

- A Schoology or I-Tracker stage can only be finished by an AI with the signed-in Red Clay Chrome (checks A7 and A8) on a computer that is awake. Katherine keeps the home laptop awake. The school computer sleeps.
- Drive-only stages do not need the browser.
- A file in this repository never wakes an AI. Only a route that reaches the next AI does, and each route is unverified until it has worked once and been read back.

## Run ledger

The ledger is the **Runs** tab of the Grading Checklist ([sheet](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit)), Katherine's one record (Decision 1, December 5, 2026). It is a tab in the existing record, not a new file. Rows live there and never in this repository. No student names go in it.

Columns: Date and time, Job, What it did, What failed, Waiting on, Link, then Occurrence id, Executor, State (open, claimed, handed off, done, held), Claimed at, Source cutoff, Last verified stage, Uncertain writes, Next AI, Dry run.

**Next task.** Read the ledger, then run `python3 schedule/schedule.py due --json` and `next --json`.
0. For a school-day job, read the Building Calendar and the section Agenda for the date first, and record it in the ledger. A closed or unreadable day is recorded as not run, and the job does not run.
1. A handed-off row comes first.
2. Then the earliest scheduled occurrence with no done row.
3. Skip a row another AI has claimed, unless it released the row.
4. Skip a job that needs Katherine (a Biology page release, a PR that deletes files or changes access, or a teaching decision). Mark it Waiting on Katherine and move on. There is no Go tap: the 2:30 Chrome run starts at its time (Katherine, 2026-12-04). The Monday and Wednesday parent notes still start from her reply, which gives attendance, until she says otherwise; those notes go in without her approval and she checks them afterward (DECISIONS, December 4 evening). The Friday letter starts on its own and stops at drafts; nothing is entered until she approves them (DECISIONS, December 5 morning).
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

## How the next AI is started

Writing a handoff row does not wake anyone. Each hop needs a route that can reach the next AI. None is verified yet.

| Hop | Route to try | Verified |
|---|---|---|
| Claude to Claude Duet | A message to Duet's session, or a saved scheduled task on Duet's account that reads the ledger for handed-off rows | No |
| School Claude to a ChatGPT account | School Claude opens that account's chat in the signed-in browser and pastes the job's prompt from `schedule/jobs/<job_id>.md`. The chat works while the tab stays open | No |
| A ChatGPT account to the next AI | It cannot start anything. It writes its handoff in the ledger if it can, or says so in the chat. The next AI is started by School Claude or by a dispatcher | No |
| Any AI to Katherine | The morning brief lists what is left | n/a |

**Dispatcher.** Katherine chose an API-driven dispatcher on 2026-12-04, using School Claude's reported $20/month credits. Design only, off, not funded or verified: see [dispatcher.md](dispatcher.md). Credits pay for model calls; they cannot drive Chrome or wake a free ChatGPT chat.

**Alternative.** The most reliable way to keep the chain going overnight is one saved scheduled task on a Claude account. Each time it fires, it reads the ledger, finds a handed-off or unclaimed row, and starts the next AI by the routes above. It is not created. Creating it needs Katherine's approval, and the old "Schoology: Import CSV" task must be reconciled first so two writers never overlap.

## Open conflicts

- **Agenda writer.** `NAMES.md` (2026-12-01) says Dot never writes the Agenda and School Claude is the only writer. Katherine decided on 2026-12-04 that any assigned executor can write it, one at a time. See `DECISIONS.md`.
- **School Claude's role.** The 2026-12-02 decision says it owns Schoology and school-Chrome jobs, and the 2026-12-03 note says school skills no longer give it a job. The manifest's `schoology_chrome_run` starts at 2:30 on school days, run by the first AI with usage that can work in her UD Chrome on Windows, with no Go tap (Katherine, 2026-12-04).
- **Saved task.** The saved "Schoology: Import CSV" task still carries the old daily grade-posting prompt. Reconcile it before any scheduled replacement. This folder does not change it.

## Nightly relay and the next day

Katherine's ask (2026-12-04) is one start that picks up AIs in turn until the day's work is done, then begins again the next day. There is no separate relay program. The relay is the handoff above, run in a chain:

1. The first AI is the one whose wake-up claimed the job, or the one Katherine started. The default order is her standing order below. A per-job change goes in the private record, and it wins over the default for that job.
2. That AI works until a stage boundary or its usage limit, checkpoints, releases the job and starts the next AI in her order. If the next AI cannot be started, or fails a needed check, it tries the one after it and records each skip, so a stuck step does not stop the night. Each AI that accepts does the same.
3. The chain ends when every job for that day has verified completion, or when no AI in the order accepts. The last AI reports once under her labels. Jobs left over wait in the morning brief.
4. **The next day starts over.** Occurrence ids carry the date, so tomorrow's jobs are new occurrences. Yesterday's unfinished work follows each job's `catch_up` rule and the saved handoff. Do not replay a finished occurrence.

### Default order (Katherine, 2026-12-04; kept 2026-12-05)

1. School Claude
2. AIHS ChatGPT
3. personal school ChatGPT
4. Claude Duet (UD Claude)

These are her labels for the accounts. Account identifiers stay in the private record. Dot is not a step. On the home laptop it opens School Claude, and it joins the order only if she adds it. UD Claude is Claude Duet (Katherine, 2026-12-04) and uses `duet.md`.

After step 4 the chain ends. Jobs still open wait in the morning brief. The next day starts again at step 1.

What breaks the chain: an AI with no way to be started. A Claude session can be started by a message or a saved task. A free ChatGPT chat has no verified start route; until one is verified, the chain skips it overnight and records the skip, so work can reach UD Claude without waiting for her. Its turn comes when Katherine opens it. A GitHub file or Action cannot start a browser AI. Record in the private record which AIs have a verified start route and which wait for Katherine.
