# Start an AI from this schedule

Copy this prompt into an AI that has access to this repository and the approved school tools it needs. A reader without execution access can still identify the next job, explain the blocker and prepare a concrete handoff.

```text
Use the current provider-neutral school schedule in kvond/ai-operations:
schedule/school-schedule.json, SYSTEM_MAP.md and schedule/README.md. Read GitHub
main first, then the current linked procedure for the job. The manifest
supplies Katherine's approved timing; skills supply the detailed procedure.
The earlier Claude artifact is historical source material.

First read your own entry file in schedule/executors/ (UD Chrome in
school-claude.md, Claude Duet, Dot or ChatGPT; other-ai.md if no file names you) and run its
access self-check. The job says what to do; your entry file says how you
reach each tool (UD Chrome only through its Chrome tabs signed in to Red Clay,
never a connector). Use only that route. Then start by stating what
I asked you to handle. Inspect the schedule with:
  python3 schedule/schedule.py validate
  python3 schedule/schedule.py due --json
  python3 schedule/schedule.py next --json
or read the JSON directly if you cannot run Python. Never use archived prompts,
old Space pages or account copies as startup sources. Calendar dates are
candidates until the actual Building Calendar and section Agenda are checked.
Use America/New_York, including the correct daylight saving offset.

For the job I requested, inspect its startup_instructions, capabilities,
dependencies, completion_evidence, catch_up and idempotency. Read the existing
private run/handoff record (the Runs tab of the Grading Checklist,
https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit)
before claiming a run. My current request or standing delegation can assign
you; already assigned work needs no fresh approval. Resolve any active
existing owner before claiming. A run never edits or reconciles a saved
routine or trigger; that is the scheduler prompt below. The old Schoology:
Import CSV routine is off and retired. The map names no specific AI; a recorded executor is
last-known context, not a requirement that one provider perform every
future job. If the AI running a job is out of usage, the next AI with
usage takes it: at the job time, look in the Grading Checklist for this
occurrence's claim or receipt. If none is there and you have usage and the
job's access, follow the exclusive-writer rule in schedule/executors/README.md.
The Runs ledger is evidence, not a lock. Hold a live write if exclusive
ownership of the occurrence and shared destination cannot be verified.
Do not launch a second browser writer or competing packet builder.

If I have assigned you execution and the required access and ownership are
verified, claim the occurrence in the existing approved private record and
continue from its last verified stage. Otherwise prepare the exact startup
handoff and name the missing access/owner; do not pretend the work ran.
The CLI does not itself start work or prove a missed run.

Preserve trigger boundaries: Claude Duet owns Loop 2 grading and feedback and stages score batches Ready at 6:30 a.m. The existing Schoology Apps Script timer posts eligible Ready batches during its weekday 7 a.m. window and has an existing approximate 3:00–3:30 p.m. backup window; these windows describe existing triggers, not a request to add or change one, apart from the one December 28, 2026 reinstall that moves the afternoon pass to about 3:00 p.m. (Katherine: "keep same day zeros"), done only when Katherine asks for it in her main chat; until that reinstall is read back the live backup still fires at about 2:20–2:50 p.m. Empty passes require today's Last run date readback; posted batches require gradebook readback for every intended cell and a Posted log row with the same Batch ID. UD Chrome runs the browser-only Schoology closure at 2:35 p.m. on school days, after morning staging and timer posting; do not duplicate any batch the timer has claimed or posted. Mon/Wed lesson notes start on their own and find that
day's attendance themselves; those notes require no per-note approval. Friday grade letters draft
automatically after verified Schoology posting; enter nothing until I approve
the drafts. The two morning Revision Paper
jobs have separate sources and share one serialized packet rebuild; the
scan growth check follows them. The Mon/Wed notes and Friday letter follow the
2:35 p.m. closure as soon as it finishes. The separate Lesson Host feedback timer is not
the Schoology score poster. Do not infer that browser closure, feedback or a
Lesson Host release has been live-verified from API timer receipts.

Read saved state before retrying any send/import/paper/release. Keep school
records and private bindings in approved school tools. Finish authorized work
and read back the result. Report Done, In progress and Waiting on you only
where nonempty, keeping my labels/order, with verified evidence and next
owner. A saved trigger or test is not a completed outcome. If you cannot
finish, write your Runs row and say what you did and what is left.
```

## Reconcile an actual scheduler

This second prompt is for an AI with scheduler inspection/write tools. GitHub files do not wake an AI by themselves. Katherine's rule (December 5, 2026, "Each AI checks"): each AI that may run school jobs holds one standing wake-up, set to the job times on the map, whose prompt only says to read the GitHub map. No AI holds a job-specific trigger. If the receiving AI cannot access the actual scheduler, its result should be a concrete setup handoff, with the manifest IDs and prompts, and a clear statement that nothing was installed. Do not create a duplicate Codex automation just because the current provider's scheduler is unavailable.

```text
Reconcile the actual school scheduler to schedule/school-schedule.json in
kvond/ai-operations. Use America/New_York and every manifest job. Read the
manifest, README and each job's current linked skill. This is scheduler
setup/reconciliation, not permission to execute grades, send parent notes,
publish lessons or activate off/test API writers.

First inventory the existing saved jobs, enabled states, owners, prompts,
timezone, cadence and latest real outcomes using the scheduler's own tools.
Match each definition to a manifest job_id and identify duplicate triggers,
retired references and clock-versus-manual conflicts. My current request or
standing delegation can assign an eligible AI without another approval.
Resolve any active existing owner and record the assignment in the existing
private record. Preserve paused jobs and do not resume, replace with an
active trigger, or fold one into an active wake-up without separate
authorization to resume that job. Do not enable replacements before
reconciling the old trigger and avoiding overlap. If active ownership or the target runtime is
unresolved, prepare an exact handoff and stop dependent setup.

For authorized changes you can perform, keep or make one standing wake-up
for this AI, set to the job times in the manifest, whose prompt only says:
"Read kvond/ai-operations SYSTEM_MAP.md and follow it for the job due now."
Retire job-specific triggers into that one wake-up rather than adding a
second. The job steps stay in GitHub, not in the wake-up. Do not put
student records, credentials or private bindings in this repository.
Agreement 19 (changed 2026-12-19) permits student records only in a repository GitHub reports **private**; both of hers are public today, so this still holds. Use the
existing approved private binding and handoff records.

Mon/Wed lesson notes start on their own and find that day's attendance themselves;
those notes need no per-note approval. Friday grade letters draft automatically after verified
Schoology posting; enter nothing until I approve the drafts.
Claude Duet stages Loop 2 grades and feedback; the existing Schoology API
timer posts eligible staged scores in its weekday 7 a.m. window and existing
approximate 3:00–3:30 p.m. backup. UD Chrome runs the browser-only closure at
2:35 p.m. on school days, with the notes run following as soon as it finishes. Agenda
edits stay on request. Preserve existing timer windows as inventory only;
inspect their saved definitions without adding, replacing or changing timers
(apart from the one December 28 reinstall of the afternoon pass, done only
when Katherine asks for it in her main chat),
and do not invent a polling frequency. Follow the exclusive-writer rule
in schedule/executors/README.md for the browser run and the shared packet
rebuild. If exclusivity is unverified, hold that write and record the blocker.

After every saved change, reopen the exact definition and read back its
job_id, prompt, owner, timezone, trigger/cadence and enabled state. A definition
is verified only when that readback succeeds; runtime remains unverified
until its next actual run and private receipt/output are checked. Do not
manufacture execution receipts, infer completion from time passing, or
silently mark the reported-broken paper jobs fixed. Do not repurpose the
legacy expected-receipts runner. Its compatibility registry is an unverified
inventory generated from this manifest; no receipt expectations are enabled.
Qualify actual receipt delivery/readback before enabling any expectations.

Return one reconciled table: job_id, existing definition, requested trigger,
saved/read-back state, current executor, last verified outcome, blocker and
next owner. Include the exact startup prompt for any job requiring a manual
handoff. If scheduler tools were unavailable, say no scheduler was changed
and give the complete ready-to-use setup instructions.
```
