# Classroom system — current handoff

Updated 2026-10-20. This section is the current source; older state is Git history, not an active instruction.

## Current skill source — November 28, 2026

For every skill and saved task, read the applicable skill only from `kvond/school-skills` on GitHub `main` under `skills/` (book skills: `kvond/personal-skills`; moved 2026-12-02). Claude account copies, old Skills Pages and Slack are not current skill sources (Katherine, 2026-11-28). This supersedes all earlier Page-first, account-first, and matching-skill-backup directions below. Since 2026-12-03 the shared Working Agreements live only in [`skills/project-manager/working-agreements.md`](../skills/project-manager/working-agreements.md); the private Page is retired as a source. The actual saved tasks remain the record of what runs and when; this policy does not edit them.

## Grade destination — November 19, 2026

**Supersession recorded November 28, 2026:** Schoology remains the one grade destination. Dot’s November 28 readback matched the original Grades–IC saved task by its unchanged task ID: it is now labeled Schoology CSV import prep and was disabled when checked. November 28 is the observation date, not the exact pause date. The underlying November 19 text is historical; no AI writes grades directly to IC.

Katherine said on November 19, 2026 that Infinite Campus grades "don't factor anymore - they sync with schoology." Schoology is the one grade destination. Infinite Campus fills from the Schoology sync; no AI writes grades to IC directly. Schoology grades go in through
the path Katherine chose on November 17: a prompt in the Claude extension.

Historical: the saved task was found disabled on November 28, 2026 (see the supersession note above). The daily 5:45 a.m. Grades–IC job was proposed for pause pending pilot 2 of the School AI workflow plan. This entry does not pause, disable or delete it; its saved schedule is unchanged until Katherine decides. Text in this repository that
makes Grades–IC, the dated IC handoff or the Grading Checklist IC cell a grade destination is
superseded by this entry, including the IC entry below.

## IC entry — November 19, 2026

**Historical, superseded November 28, 2026:** The former direct IC entry workflow is retired. Do not run this procedure.

Katherine retired the Chrome helper on November 19, 2026. She no longer uses it, and its
code in `kvond/school-workflow-hub` is stale. Grades–IC is the only IC grade writer. It
follows the `/grades-ic` prompt on the School Operations Schedule (repo copy:
`reference/pages/2026-11-13/school-operations-schedule.md`): one browser operator in the
school Chrome profile on the home Mac takes prepared lesson Notes and Revision scores from
the dated IC handoff, matches the exact student, class and assignment, keeps existing or
higher scores and flags, saves, reads each score back, and only then turns the Grading
Checklist IC cell green. Schoology grades go in through a prompt in the Claude extension
(Katherine's November 17 decision); that path does not write IC.

Older text in this repository that names the Chrome helper, IC helper or 07:00 helper as
the IC writer is history. Not yet updated: the scheduled-task prompt backups in `prompts/`
(their saved tasks must be read first), the machine-readable contract
`workflow-contracts/definitions/school-ic-higher-only-entry.json` and its tests, and the
generated [optimized-system audit](architecture/overview.md). This entry changes no saved
schedule and does not show that any grade was entered.

## Due dates — November 23, 2026

Due dates and times go from the Agenda to Schoology. With Grades–IC paused, no AI may access Infinite Campus directly or take any action there. [Schoology Interface §4](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#4-due-dates) states:

> Set the date in Schoology. Infinite Campus copies it through the Schoology sync; do not change Infinite Campus directly.

## Current instruction source — October 27, 16:46 UTC

Katherine's private **School Operations Schedule** Page and its central **Skills**
section are the current visible home, superseding the earlier Slack-first policy.
The five saved/read-back child documents are **Current Working Agreements**,
**Grading and Roster**, **Friday Parent Notes**, **VT Decks**, and **Two Week Lesson
Preparation**. Before execution, read Current Working Agreements, then the
Schedule, then the assigned skill Page. Resolve their existing private bindings
outside this repository; no private Page URL or ID is published here.

Slack is discussion and provenance; GitHub is the matching backup, not a second
rule source. Dated literal Slack mirrors below remain historical source records;
do not silently rewrite them or apply their old source-hierarchy wording over this
decision. Current explicit teacher corrections and required safeguards still
govern. This policy change does not itself demonstrate any student outcome,
classroom release, pinning or production cutover.

## Current completion and reporting clauses — October 27, 2026

Matching backup of the owner-approved updates saved to **Current Working Agreements**. These current clauses supersede conflicting earlier wording for clauses 4, 14 and 17; dated historical source copies below remain unchanged. Private Page bindings stay outside GitHub. These instructions expand no operational authority and do not delay genuinely urgent warnings.

4. *Useful, concise communication.* Report the concrete verified outcome, relevant links, the owned next action and only genuine decisions Katherine needs to make. Do not hand back raw, unowned exceptions or repeatedly surface unchanged information or completed items. State uncertainty honestly and raise time-sensitive blockers promptly; verification must not delay a needed warning.

14. *Keep skills current in GitHub.* Superseded on November 28, 2026: read skills only from GitHub `main` (see "Current skill source" at the top of this file). Historical text follows. When owner-approved learning changes a procedure, make the necessary update to the relevant canonical Skills Page and matching GitHub backup; do not leave Katherine to remember or restate it. Skills are not posted, pinned or threaded in Slack (Katherine, 2026-11-22: "leave out slack from now on - fix skills with that and only in github is fine.") Record each change's dated summary in the GitHub commit and pull request. Read skills from Katherine's Claude account first; if a skill is not found there, check GitHub (`kvond/optimized-system`, `skills/`). (Katherine, 2026-11-22: "Skills should be read from the account and if not found - chek in github.") Reuse the canonical skill rather than competing standards. Verify Page publication and GitHub synchronization separately; saving one does not prove the other is updated.

17. *Act on diagnosed problems.* Before routine reporting, freshly read these agreements, the relevant skill and owner-approved corrections. Before raising an unfinished concern, go as far as existing authorization allows without Katherine’s input: verify and count the available evidence, deduplicate and reconcile it, write the visible record in the existing Feedback Checklist, and advance recoverable work. A missing-IC flag requires checking the actual latest eligible work and saved IC evidence, diagnosing the Hub/Helper/IC or reporting break, and carrying out authorized recoverable fixes—not returning the same obstacle to Katherine. Record coverage and distinguish unknown or inaccessible evidence from a verified zero or unfinished outcome. Preserve accepted manual completions and required safeguards; report the remaining blocker with an owner and next action. This does not authorize new grading judgments, spending, sharing, permission changes or safeguard removal.

## Check fix and verify — October 27, 2026

Matching sanitized backup of the owner-approved canonical Page additions saved October 27. These additions extend the existing instructions; historical source text below is preserved. Private Page bindings and live student evidence remain outside GitHub. This documentation does not grant new authority or establish a successful school run.

Apply this loop to every school batch, including work governed by these agreements. Read the current agreements and applicable skill first; define the promised outputs, coverage and cutoff in the existing run record. Finish priority student outputs before optional maintenance. Compare actual saved outcomes with those promises and the skill’s completion evidence; a trigger, draft, code merge or passing test is not the user outcome. Commit to proactive self-improvement as well as repair: use actual results and Katherine’s experience to identify worthwhile ways to make the work more useful, reliable, simpler or less wasteful even when nothing failed. Implement bounded improvements within existing authorization, preserve approved meaning and avoid unnecessary churn. Verify the change and record whether it helps on the next applicable actual run. Update the canonical skill and matching sanitized GitHub backup under agreement 14; no Slack skill thread (Katherine, 2026-11-22). For broader changes, bring a concrete proposal with benefit, risk and the specific decision needed. Do not force changes, invent metrics, expand permissions, change grading policy, add spending or gates, or run an endless improvement loop.

Diagnose ordinary failures and fix their cause within existing approvals, using the established sole writer. Make one bounded recovery pass, then isolate any remaining genuine blocker with evidence, owner and next action; do not loop indefinitely, duplicate completed work or retry a denied action through another route. Continue unaffected eligible work. Code repairs require independent review and required passing tests before authorized merge, plus a focused regression check. No new grading judgments or policy, student-data sharing, credentials, permissions, spending or safeguard changes; broader changes need Katherine’s decision.

Record changed, tested and live-verified separately in existing run records or Feedback Checklist, with timestamps and private evidence links; no new spreadsheet. Update the relevant canonical skill with proven procedural learning, then its matching sanitized GitHub backup under agreement 14, verifying each separately; no Slack skill thread (Katherine, 2026-11-22). Preserve later user edits. Assign the next applicable actual run to recheck recurrence and record its live result; tests alone do not close that verification. Consolidate each batch into one result with verified outcomes and only real user-needed decisions, while reporting urgent access or required-approval blockers promptly.

## Homes
- Decisions: [`ai-ops/DECISIONS.md`](DECISIONS.md) is the one decisions record (Katherine, 2026-12-01). Slack is not a decisions record. No student names, grades, or feedback text in Slack.
- School skills and School Claude prompts: `kvond/school-skills`. Book skills: `kvond/personal-skills`. AI operations records, runtime and the GitHub maintenance job: `kvond/ai-operations` (private). The Hub: `kvond/school-workflow-hub`. Moved from `kvond/optimized-system` on 2026-12-02. Canonical names: `ai-ops/NAMES.md`. Agent rules: `AGENTS.md` and `CLAUDE.md`.
- Full classroom standards: Claude Doc `Classroom System Standards — Slides, Grades, Rosters`. Do not copy those standards into another file; operational files point to it.
- `ai-ops/decision-log/` is history only.

## Operating rules
- Claude decides operational choices within standing rules. Katherine's decisions are recorded in `ai-ops/DECISIONS.md`.
- Consent boundary: no publishing, sending, grading into IC, deleting, or changing a canonical file without a standing rule or Katherine's approval.
- Claude and Codex use prefixed branches and draft PRs. Routine reversible technical work within Katherine's stated goals is standing-authorized through testing, independent review and merge; do not require per-PR or batch permission. Katherine reviews results after the fact and may reject them. Follow [review and merge](review-and-merge.md), including latest-head checks and targeted tested reversions.
- Use only canonical names from `ai-ops/NAMES.md` and Katherine's terms and measures.

## Shared working agreements — 2026-10-26

The current shared agreements live in [Kathy and Dot](https://answerableteaching.slack.com/archives/C0CC18AGYR0/p1792975896161269); [October 26 additions](https://answerableteaching.slack.com/archives/C0CC18AGYR0/p1793018609938099) extend them. This is their matching GitHub backup, not another standards hierarchy. These explicit current instructions govern over conflicting older general wording above. Project procedures and course-specific rules remain in their existing skills. A repository update does not prove the Slack edit or pin succeeded.

1. **Katherine governs the program.** Consult these agreements and the relevant project skill before starting a job. Retain earlier applicable instructions and respect current corrections.
2. **Overview first.** Review existing outcomes and evidence, then identify only remaining gaps. Reuse verified work instead of rebuilding it or generating duplicates.
3. **No invented gates.** Reuse applicable bounded approvals. Do not add optional approval holds Katherine has not requested. Respect a declined optional gate and do not ask again without material change. Required safety, privacy, source and identity checks remain.
4. **Useful, concise communication.** Give enough context and relevant links, concrete choices for genuine decisions, and the smallest next step. Do not repeatedly surface unchanged information or completed items.
5. **Keep completed work closed.** Reopen only when new material evidence changes it. Computer records do not establish what Katherine has done offline. Unknown is not “not done.”
6. **Diagnose the system proactively.** Look for communication, workflow, tool or skill causes rather than relying on Katherine to diagnose them. Recommend a concrete preventive fix with expected benefit, risk and a verification plan.
7. **Verify product names and capabilities.** Consult current official product documentation before asserting a product name, missing feature or blocker. Verify how it is used and actual access/state. Do not diagnose from workflow labels or assumptions. Say when state cannot be verified. Looking up the Google Slides Gemini workflow is Dot’s responsibility, not Katherine’s job to teach it.
8. **Use one consistent name.** Keep the established name for the same thing across discussion, skills, files and reports. Do not proliferate aliases. Katherine’s rule: “Words are categories, and categories are filing systems.” Changing the words changes the filing system.
9. **Finish actual outcomes.** Distinguish verified user outcomes from code, deployment or infrastructure milestones. Record the exact blocker, owner and next step for open outcomes. Instruction captured means documented, not that its underlying work is done.
10. **One home for each kind of rule.** These shared agreements belong here. Project procedures stay in their current project skills, with matching GitHub backups where applicable. Do not create competing names, skill copies or trackers. Keep private records and student information out of public channels.
11. **When assigned jobs finish, look for the next useful work.** If nothing is on deck, scan Slack for outstanding work, prioritizing useful cloud/background work. Check existing ownership and completed outcomes before acting. Dot does the bulk of the work; conserve Claude’s smaller subscription and delegate only architecture/agent-design problems or capability-specific needs.
12. **Do not duplicate Claude’s routine.** Katherine reported on October 25/26 that Claude would check Slack hourly that night. That report is not independently verified execution and is not a request to create another Claude automation.
13. **Self-audit only after priority work.** After priority student work is complete, carry out the requested read-only system audit, then follow through on bounded repairs within existing authorization. Present broader changes as proposals; obtain any genuinely required additional approval. A first pass is estimated at 30–60 minutes, excluding repairs, not guaranteed.
14. **Keep skills in GitHub.** Superseded on November 28, 2026: read skills only from GitHub `main` (see "Current skill source" at the top of this file). Historical text follows. Whenever a skill changes, update it in GitHub. Read skills from Katherine's Claude account first; if a skill is not found there, check GitHub (`kvond/optimized-system`, `skills/`). (Katherine, 2026-11-22: "Skills should be read from the account and if not found - chek in github.") Skills are not posted or pinned in Slack (Katherine, 2026-11-22: "leave out slack from now on - fix skills with that and only in github is fine.") Reuse the canonical skill rather than competing standards. Verify the GitHub change separately; a message elsewhere does not prove it.
15. **Use Claude Code for stalled reviews.** An unfinished independent review that stalls overnight may use Claude Code as an authorized fallback within the existing task scope and limited usage. Do not repeat completed reviews, duplicate an active reviewer or bypass denied operations or genuine safeguards.
16. **Respect the purpose of the Roster.** The Roster is for Katherine to print, not assistant record keeping. Internal Hub processing and reconciliation records belong at the back of the existing Feedback Checklist, separate from teacher-facing printable views.
17. **Act on diagnosed problems.** Before morning Hub reporting, freshly read these agreements and relevant channel updates. A checklist missing-IC flag requires checking the actual latest eligible work and saved IC evidence, diagnosing the Hub/Helper/IC or reporting break, and carrying out authorized recoverable fixes—not returning the same obstacle to Katherine. Preserve accepted manual completions and required safeguards; report genuine remaining decisions accurately.

Instruction captured is not execution completed. Review these agreements and relevant current channel/thread instructions freshly before the morning report as well as before work.

## Scheduled-task source of truth — October 26

The actual saved scheduled task is canonical for its deployed instructions,
schedule, owner and target. GitHub is its matching backup; do not create or
maintain a Slack copy of a scheduled-task prompt. This exception applies only to
scheduled tasks: project skills and shared agreements keep their existing
channel-first homes and matching GitHub backups.

Read the actual task before replacing its prompt. Preserve cadence, timezone,
owner, target and unrelated rules unless separately authorized. Read back the
saved task and compare exact prompt content or hash before labeling this backup
synchronized. A repository merge is not deployment. New teacher instructions
remain authoritative requirements to reconcile into the runtime task; a stale
saved prompt is not permission to ignore them.

## October 27 working-instructions reference

Before acting or reporting, consult the [current Teaching Hub workflow update](https://answerableteaching.slack.com/archives/C0C9E488BAN/p1793108553190989) and its [matching runbook backup](workflow-contracts/school-operations-runbook.md#current-workflow-update--october-27-2026). It governs conflicting older Hub/Helper-only assumptions while preserving source, privacy, scoring, sole-writer and existing completed-work safeguards. Reuse current evidence and approvals; limit repetitive reads, broad scans and parallel work. Stop unproductive loops, reassess and choose the simplest authorized route. The separate student-work architecture is an approved target in read-only shadow testing, not a verified cutover. This reference changes no runtime schedule, pin or production state.

## Current owners and limits
- System Review: weekly Claude Code scheduled task on Katherine's Pro plan (Sunday night ET), using `prompts/system-review.md`. No GitHub Action, Anthropic API key or Slack webhook.
- Schoology is the one grade destination. No AI takes any action directly in Infinite Campus. See [grade destination](#grade-destination--november-19-2026). I-Tracker remains a separate workflow.
- Katherine authorized the October 20 daily-task split: [Hub operations](https://github.com/kvond/optimized-system/blob/main/prompts/school-hub-operations.md) at 06:30 and [Spreadsheet feedback](https://github.com/kvond/optimized-system/blob/main/prompts/school-spreadsheet-feedback.md) at 07:30 weekdays Eastern, reusing the two existing task IDs/threads. Claude retains its active spreadsheet catch-up until exact scope handback. The working extension and separate follow-up remain unchanged; the 07:00 IC helper was retired November 19, 2026. Saved scheduler readback and first execution remain distinct from these definitions. See `ai-ops/worker-registry/roles-and-schedules.md`.

## Remote connection evidence
- An open app/process does not establish usable remote-channel access. At the start of an active remote task, obtain a fresh device listing and one authorized read-only metadata result before reporting the connection as usable.
- When a device is Offline, record the observation time and device/tool state separately from local Codex or Chrome state. Continue already-authorized local work when available; do not infer that a local open app kept the remote channel connected.
- Report observed failures without a speculative cause. Do not copy credentials or browser profiles, create a watcher, or restart a healthy device to manufacture connection evidence.

## Open gaps
- The morning-tabs userscript points at a missing Sheet (`1XGcv-SCueqJrSIsiMC6Y_9LpAGoeTIhnb7NSNpp3q-A`).
- The Hub owns the Weekly Lesson Preflight implementation and Thursday packet production. The proposed Sunday ChatGPT check is read-only freshness/access validation, not another packet producer. Its activation and the separate repository's retirement still require the acceptance gates in `ai-ops/worker-registry/roles-and-schedules.md`.

## Source pointers
- Names: `ai-ops/NAMES.md`
- Ownership/schedules: `ai-ops/worker-registry/roles-and-schedules.md`
- Technical authorization, independent review and merge: `ai-ops/review-and-merge.md`
- Workflow contracts: `ai-ops/workflow-contracts/INDEX.md`
- Historical evidence: `ai-ops/reports/` and Git history
- Current human clarification: [Katherine's October 17 home-computer and preflight answers](https://answerableteaching.slack.com/archives/C0C8ZJ4FTAT/p1792285329701299).

