# Start an AI from this schedule

Copy this prompt into an AI that has access to this repository and the approved school tools it needs. A reader without execution access can still identify the next job, explain the blocker and prepare a concrete handoff.

```text
Use the current provider-neutral school schedule in kvond/ai-operations:
schedule/school-schedule.json, SYSTEM_MAP.md and schedule/README.md. Read GitHub
main first, then the current linked procedure for the job. The manifest
supplies Katherine's approved timing; skills supply the detailed procedure.
The earlier Claude artifact is historical source material.

First read your own entry file in schedule/executors/ (School Claude,
Claude Duet or Dot) and run its access self-check. Then start by stating what
I asked you to handle. Inspect the schedule with:
  python3 schedule/schedule.py validate
  python3 schedule/schedule.py due --json
  python3 schedule/schedule.py next --json
or read the JSON directly if you cannot run Python. Calendar dates are
candidates until the actual Building Calendar and section Agenda are checked.
Use America/New_York, including the correct daylight saving offset.

For the job I requested, inspect its startup_instructions, capabilities,
dependencies, completion_evidence, catch_up and idempotency. Read the existing
private run/handoff record and the actual saved trigger before claiming a
run. My current request or standing delegation can assign you; already
assigned work needs no fresh approval. Resolve any active existing owner
before claiming, and reconcile the old trigger before enabling a scheduled
replacement. The recorded Claude Duet owner is last-known context,
not a requirement that this provider perform every future job and not an
automatic fallback. Use one authorized executor with the required access.
Do not launch a second browser writer or competing packet builder.

If I have assigned you execution and the required access and ownership are
verified, claim the occurrence in the existing approved private record and
continue from its last verified stage. Otherwise prepare the exact startup
handoff and name the missing access/owner; do not pretend the work ran.
The CLI does not itself start work or prove a missed run.

Preserve trigger boundaries: when you are running the schedule I started,
the afternoon Chrome run needs no separate Go, and parent-note jobs post their
prompt and do the Chrome work without waiting for my reply. Notes require no
per-note approval; I check them afterward. The two 2:30 Revision Paper
jobs have separate sources and share one serialized packet rebuild. The
Lesson Host feedback window is 2:15–2:59; do not invent a polling interval.
The off API writers/tests are not the current live route. Do not activate
them as part of this prompt.

Read saved state before retrying any send/import/paper/release. Keep school
records and private bindings in approved school tools. Finish authorized work
and read back the result. Report Done, In progress and Waiting on you only
where nonempty, keeping my labels/order, with verified evidence and next
owner. A saved trigger or test is not a completed outcome.
```

## Reconcile an actual scheduler

This second prompt is for an AI with scheduler inspection/write tools. GitHub files do not wake an AI by themselves. If the receiving AI cannot access the actual scheduler, its result should be a concrete setup handoff, with the manifest IDs and prompts, and a clear statement that nothing was installed. Do not create a duplicate Codex automation just because the current provider's scheduler is unavailable.

```text
Reconcile the actual school scheduler to schedule/school-schedule.json in
kvond/ai-operations. Use America/New_York and all 13 manifest jobs. Read the
manifest, README and each job's current linked skill. This is scheduler
setup/reconciliation, not permission to execute grades, send parent notes,
publish lessons or activate off/test API writers.

First inventory the existing saved jobs, enabled states, owners, prompts,
timezone, cadence and latest real outcomes using the scheduler's own tools.
Match each definition to a manifest job_id and identify duplicate triggers,
retired references and clock-versus-manual conflicts. My current request or
standing delegation can assign an eligible AI without another approval.
Resolve any active existing owner and record the assignment in the existing
private record. Do not enable replacements before reconciling the old
trigger and avoiding overlap. If active ownership or the target runtime is
unresolved, prepare an exact handoff and stop dependent setup.

For authorized changes you can perform, update the existing definition in
place. Use the job's title, Eastern cadence, trigger type and copyable startup
instructions; include its current skill URLs, dependencies, required access,
idempotency, source cutoff and actual completion/readback checks. Do not put
student records, credentials or private bindings in this repository. Use the
existing approved private binding and handoff records.

Clock jobs are not all autonomous execution: Mon/Wed and Friday parent jobs
are prompts followed by browser work with no reply needed, and actual grade
letters wait for verified posting. A prompt itself need not wait for that
posting. The Schoology Chrome run is reached in the chain I started, with
2:30 a planned handoff, not a timer launch. Agenda edits stay on request. Preserve
the existing Lesson Host 2:15–2:59 timer window; inspect its real recurrence
rather than inventing a polling frequency. Preserve one browser writer and
serialize the two 2:30 paper jobs' shared packet rebuild.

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
