# School system: next version (design proposal)

November 14, 2026. Written by Claude Code at Katherine's request, as architect.
**This is a proposal. Nothing here changed a schedule, a grade, a message, a
permission or a deployment.** Dot operates; Codex implements reviewed changes.
The book is separate and is not touched.

**Status, recorded 2026-11-27: this is a dated proposal from November 14, not
current instructions.** The handoff in §10 was not issued, and no agent should
act on it. Some statements here have since been superseded: the Chrome helper
was retired on November 19; since November 16 Dot posts to neither gradebook;
since November 23 there is no IC list, and Infinite Campus fills from the
Schoology sync; Google Forms have been historical only since November 20; and
Friday parent notes are now Sunday Biology Parent Notes in I-Tracker Pro. For
current rules, read `ai-ops/NAMES.md`, `ai-ops/HANDOFF.md` and the canonical
Pages.

Every statement is marked one of three ways:

- **Verified** — read in a saved configuration or record, with its date.
- **Reported** — Katherine's statement, or a Page's claim, not independently checked.
- **Proposed** — new, and unproven until a real run shows it.

## 1. Recommendation

Keep everything you have: Dot, the Pages, the Agenda, the Grading Checklist, the
dated handoffs, the same sole operator. Change four things.

1. **One morning run instead of three clocks.** Intake, grading and grade entry
   become stages of one job. Each stage starts when the stage before it has
   recorded that it finished, not because a time arrived.
2. **Split "prepare" from "screen".** Everything that can be done through
   connected services happens in the cloud and ends in a prepared list. Only
   the last step, typing into IC, Schoology or I-Tracker Pro, needs your Mac,
   and it runs as one short queue by one operator.
3. **An available/busy flag for your computer.** The screen queue runs only
   when the Mac is marked available, stops after any saved-and-read-back row,
   and resumes from that row later. It never moves your browser while you work.
4. **Short prompts.** The three morning prompts are each 5,600–7,300 characters
   and repeat the same paragraphs. Standing rules live once in the skill Page;
   each prompt becomes a few lines. This is the cheapest cost reduction available.

Later, and only after the above is stable: move the purely mechanical steps
into ordinary code, and add the private data layer that the Next Level work needs.

```mermaid
flowchart TD
    K[Katherine tells Dot what actually happened in class] --> A[Dot updates the Agenda]
    A --> P[Thursday two-week preparation]
    A --> R[Deck renewal: two lessons ahead, one behind]
    A --> M

    subgraph M[One morning run - cloud, no screen]
        direction TB
        I[1 Intake: roster, Forms, Drive, Schoology receipts] -->|intake recorded complete with cutoff| G[2 Score, feedback, print packet]
        G -->|prepared list recorded| Q[(Screen queue: exact student, section, assignment, score, destination)]
    end

    G --> B[School Daily Brief refreshed after stage 2]
    Q --> F{Mac marked available?}
    F -- no --> W[Wait. Queue keeps its last verified row]
    W --> F
    F -- yes --> S[3 One operator enters: IC, then Schoology]
    S -->|save, reload, read back each row| C[Grading Checklist updated; handoff row closed]
    S -->|uncertain save| H[Check destination before any retry]
    C --> N[Friday: Biology parent notes use verified records]
    C --> D[(Private event records: received, scored, saved, printed, returned)]
    D --> V[Next level: roster-by-lesson view, Biology teaching sheet, class growth]
```

## 2. What exists today

### Verified from saved configurations (captured November 13, 2026)

Source: `reference/schedules/2026-11-13/selected-enabled-definitions.json`, which
holds 11 of 51 scheduler entries.

| Job | Saved schedule | Enabled |
|---|---|---|
| Roster and submission intake | Mon–Fri 4:30 AM, exact | Yes |
| Grades feedback and printing | Mon–Fri 5:00 AM, exact | Yes |
| Grades–IC | **Every day** 5:45 AM, exact | Yes |
| Overnight Project List work | Every day, midnight, exact | **Yes** (definition updated Nov 13, 05:01 UTC) |
| After School Brief | Mon–Fri around 3 PM, flexible | Yes |
| Two week lesson preparation | Thursday around 3 PM, flexible | Yes |
| Friday Biology parent notes | Friday 4:00 PM, exact | Yes |
| Review school and book systems | Saturday around 8 AM, flexible | Yes |
| Saturday AI Tool Scout | Saturday around 8 AM, flexible | Yes |

Also verified:

- **Grade entry route.** The Grades–IC prompt drives school Chrome on the home
  Mac through Desktop Commander, with one operator, save and readback per row,
  then a green Checklist cell. It must finish before 6:30 AM; the Mac is closed
  6:30–7:45.
- **The Hub helper is not required.** Direct IC saving "without Hub Helper" was
  approved October 28, and Grading and Roster says the helper "is not mandatory".
  None of the eleven saved prompts mentions the Hub or its helper.
- **The Hub** (`kvond/school-workflow-hub`) serves a Lessons page from the
  Agenda. Its grading, feedback and helper code is still on `main` today; draft
  PR 370 would remove it. See section 7.
- **Grading Checklist** exists as one private spreadsheet, last modified
  November 13. I did not open its student rows.
- **Parent notes** are Biology only, Friday 4 PM, through I-Tracker Pro, with a
  due-date-plus-14-days window that applies to the reminder, not to grading.
- **Lesson renewal** scope is two lessons ahead and one behind, stated as
  separate from the Thursday two-week horizon in both skill Pages.
- **A cheaper-route hold** dated November 2 pauses trials, migrations and builds
  while the system stabilizes. This document is assessment only and starts none.

### Contradictions and stale items

| # | What disagrees | Evidence | Effect |
|---|---|---|---|
| 1 | Overnight Project List job: you say retired; saved config shows it enabled daily at midnight; the Schedule Page says the midnight routine was "previously unavailable; no replacement created" | Config updated Nov 13; Page updated Nov 12; Slack index Nov 13 lists it | Either it is still running and spending, or it was retired after capture. Check the live scheduler. |
| 2 | "Ready for tomorrow" on the School Daily Brief is assembled by that overnight job (approved Nov 11) | Schedule Page, "Consolidated preparation" | If the overnight job is gone, the brief has lost its input. It needs a new home (section 4). |
| 3 | Grades–IC runs seven days; intake and grading run five | Saved RRULEs | Saturday and Sunday runs drive your browser at 5:45 with nothing new prepared. |
| 4 | The Daily Brief (4:30 AM, per the Slack index) fires with intake, before grading and print pages exist | Slack index Nov 13 | The brief can describe yesterday's print list. Its definition was not in the 11 captured, so the time is **reported**. |
| 5 | Schoology grade entry by pasting an approved list into the Claude extension | Your statement | **Not written in any snapshot Page I searched.** An established route with no recorded procedure or readback rule. |
| 6 | Hub documentation describes weekday 7 AM helper entry as an authorized path | Hub `AGENTS.md` on `main` | Stale relative to the October 28 agreement. The extension is still installed and appears in IC. |
| 7 | Agreements still point to "Project List" as the instruction ledger | Agreements snapshot | Dot Projects replaced it November 12. |
| 8 | Two flexible jobs both start Saturday around 8 AM | Saved configs | Possible contention; low risk. |
| 9 | Each morning prompt carries dated corrections, a one-time November 5 follow-up, and a self-improvement loop on every run | Prompt bodies | Paid for on every run; one-time text never expires; behaviour drifts. |

### What I could not check

- **The live ChatGPT Pages.** They need your sign-in. I read the sanitized
  November 13 snapshots in this repository instead. Anything edited since is unseen.
- **Next Level Projects.** It is not among the snapshots. Section 6 is built
  from your message only.
- **The live scheduler.** 40 of 51 entries were not exported, including the
  Daily Brief definition. I cannot see run history, next-run times or whether
  any job actually completed.
- **Dated handoffs and Checklist contents.** Not opened, to keep student records private.
- **Actual costs and usage limits** for ChatGPT, Claude or Google Cloud.
- **Schoology and I-Tracker Pro.** Whether either offers an export, import or
  API on your district account is unknown.
- **Whether Desktop Commander can drive Chrome without taking focus.** Unknown.

## 3. One coordinator or staggered jobs?

| | Three staggered clocks (today) | One coordinator (proposed) |
|---|---|---|
| Start of each stage | A fixed time | The previous stage's recorded completion |
| If intake runs long | 5:00 starts anyway and "joins the existing owner" | Stage 2 simply starts later |
| If nothing is new | All three still run in full | Stage 1 finds nothing and the run ends |
| Shared state | Implied by prose in three prompts | One ledger line per stage |
| Failure of one stage | Later clocks fire regardless | Later stages do not start; one clear blocker |
| Cost | Three full context loads daily | One |
| Risk | Competing writers, by design avoided only through instructions | One long job; a crash loses the rest of the run |

**Recommendation: one coordinator, plus one separate "resume the screen queue"
trigger.** The single weakness of a coordinator, a crash mid-run, is covered
because every stage records its completion and the resume trigger picks up from
the last recorded point. Staggered jobs with shared state would also work, but
they keep three prompts to maintain and three places for rules to drift.

**The ledger is not a new tracker.** It is a fixed block at the top of the
existing dated handoff:

```text
Run date:            2026-11-16
Stage 1 intake:      complete 04:52 · cutoff 2026-11-16 04:30 ET · new items: 7
Stage 2 prepare:     complete 05:20 · prepared rows: 5 · print pages: 3
Stage 3 screen:      paused 06:28 · last verified row: 3 of 5 · reason: Mac busy window
Uncertain saves:     none
Owner:               Dot
```

## 4. Job table

Routes: **Cloud** = connected services, no computer needed. **Background** =
runs on the Mac without the screen. **Screen** = needs the signed-in school
browser, one operator.

| Job | Trigger | Prerequisite | Owner | Route | Destination | Completion evidence | Failure recovery |
|---|---|---|---|---|---|---|---|
| Class report | Katherine tells Dot | — | Katherine → Dot | Cloud | Agenda | Agenda row re-read after edit | Dot asks only if the lesson or date is ambiguous |
| Morning run, stage 1: intake | Weekdays 4:30 AM | Roster readable | Dot | Cloud; Schoology receipts may need Screen (**unknown**) | Grading Checklist links | Ledger line with cutoff and count | Record what was unread; do not infer "nothing submitted" |
| Stage 2: score, feedback, print packet | Stage 1 complete | Lesson's last teaching day reached for Notes; verified turn-in for Schoology | Dot | Cloud | Prepared list in the dated handoff; print packet | Ledger line; packet link | Hold only the affected rows; continue the rest |
| School Daily Brief refresh | Stage 2 complete | Agenda read; packet link | Dot | Cloud | School Daily Brief Page | Page shows today's date and cutoff | Publish with a clear "grading not finished" line rather than yesterday's list |
| Stage 3: IC entry | Stage 2 complete **and** Mac available | Signed in to IC | Dot, sole operator | Screen | IC | Per row: save, reload, read back; green cell | Pause at last verified row; on an uncertain save, read IC before any retry |
| Schoology entry | After IC rows, same operator, same window | Approved list | Dot or Katherine via the Claude extension | Screen | Schoology | Per row readback (**not established today**) | Same as IC. Never treat IC complete as Schoology complete |
| Resume screen queue | Mac marked available later in the day | Open rows in the queue | Dot | Screen | IC, Schoology | Ledger stage 3 "complete" | Stops again at any pause point |
| Ready for tomorrow | After School Brief run, about 3 PM | Agenda reflects today's actual teaching | Dot | Cloud | School Daily Brief | Dated section present | Morning run refreshes it; never reports planned teaching as done |
| Deck renewal | When the Agenda advances a lesson | VT Decks skill | Dot | Cloud; native Enhance needs Screen | The deck | Deck re-read; student release recorded separately | Leave the previous version; report the pending native step |
| Two-week preparation | Thursday about 3 PM | Agenda | Dot | Cloud | Buy / Bring / Mix / Print list | List saved with dates | Unchanged from today |
| Friday Biology parent notes | Friday 4 PM | Roster, guardian match, prior publication read | Dot | Screen (I-Tracker Pro; **route unconfirmed**) | I-Tracker Pro | Saved publication read back per student | On an uncertain send, read the published record first; never resend blind |
| Weekly review | Saturday about 8 AM | Week's ledgers | Dot | Cloud | Weekly Review Page | Keep / revise / reverse entries | Unchanged from today |
| Home briefs | Dot's schedule | — | Dot | Cloud | Personal brief | — | Carries only a first-period conflict or urgent arrival alert plus a link |

Not recreated: the overnight Project List job.

## 5. Protecting your computer

**Proposed availability flag.** One line Dot keeps, set by what you say:

- "Computer's yours until 7:30" → available until then.
- "I'm working" or no statement on a writing, Terminal or weekend session → busy.
- Defaults: Monday and Wednesday available through the school day; other days
  busy unless you say otherwise; 6:30–7:45 AM always busy when the Mac travels.

**Rules for the screen operator.**

- Check the flag before starting and before every row.
- A safe pause point is immediately after a row's readback. Never stop between
  a save and its readback.
- On pause, write the last verified row to the ledger and leave the browser as it was.
- One operator at a time for any gradebook. Other agents may prepare, never enter.
- Weekends: no browser control unless the queue has open rows and you marked the Mac available.

**Unknown, to be measured:** whether the operator can work in a separate Chrome
window without taking focus, and how much memory a run uses while you write.
If it cannot avoid focus, the honest answer is that screen work happens only in
marked windows.

## 6. Cost, and Qwen

**Where cost goes today (reasoned, not measured).** Three long prompts every
weekday, one on each weekend day, a midnight job that may still be running, and
a self-improvement pass at the end of every run. No task-level cost data
exists; the Weekly Review says the same.

**Cheapest reductions, in order.**

1. Confirm the midnight job is off.
2. Stop weekend Grades–IC runs when the queue is empty.
3. One morning run instead of three.
4. Move standing rules out of prompts; drop expired one-time text.
5. Move self-improvement to the Saturday review only.
6. Later: a plain-code "anything new since the cutoff?" check so the AI run does not start on empty mornings.

**Ordinary code versus stronger AI.**

| Ordinary code | AI, routine | Stronger AI |
|---|---|---|
| New-submission detection; roster diff; answered ÷ required × 10 completion; duplicate-credit checks; packet assembly; ledger writes; submission percentage with denominator and cutoff | Matching a misnamed file to a student; drafting feedback in the approved format | An ambiguous source or identity; diagnosing a repeated failure; the agency research reading |

**Qwen Code.** "Quan/Kwan" is almost certainly Qwen Code, Alibaba's open-source
terminal coding agent. What I found, from secondary sources that disagree with
each other:

- The command-line tool itself is free and open source.
- The free hosted allowance (once 1,000 requests a day) was reportedly cut and
  then ended on April 15, 2026. Older pages still advertise it. **Do not assume it is free.**
- Running it now needs a paid model API, a trial quota, a router service or a local model.
- Code and prompts sent to the hosted model are processed on Alibaba's servers.
  I found no official statement on training use.

Assessment: it is not a fit for anything touching student, family or school
records. As an optional background worker for bounded code or GitHub chores it
is possible, but you already pay for two agents that do this, and a third adds
coordination work, which is the thing you want less of. **Recommendation: do
not add it now.** If you want a trial later, use one synthetic repository task
with no credentials, and compare the result and your effort against Codex.

## 7. Phased plan

**Phase 0 — confirm (no changes).**

- Read the live scheduler: is the midnight job enabled? What is the Daily Brief's saved time?
- Check the Hub's Cloud Run request logs for the last 14 days: has anything
  other than the Lessons routes been called? If not, PR 370 is safe to merge.
  If yes, name the caller before merging.
- Write down the Schoology paste route as it is actually done, in Grading and Roster.

**Phase 1 — first useful improvement: the ledger and input-ready starts.**

- Change: add the ledger block to the dated handoff. Add one sentence to the
  5:00 and 5:45 prompts: start only when the previous stage's line says
  complete for today; otherwise wait and re-check, then record why. Move
  "Ready for tomorrow" to the After School Brief run. No schedule changes.
- Test: one dry run on a day with no new submissions, one on a normal day.
- Real-run verification: three consecutive school mornings where each ledger
  shows stages in order, with times, and stage 3 finished or paused cleanly before 6:30.
- Rollback: remove the added sentence. The ledger block is harmless if unused.

**Phase 2 — one coordinator and the availability flag.**

- Change: one weekday 4:30 job runs stages 1–3; a second trigger resumes the
  screen queue. Disable, do not delete, the 5:00 and 5:45 definitions.
  Grades–IC stops firing on weekends. Prompts shortened.
- Test: a morning where intake is deliberately slow; a morning where the Mac is
  marked busy at 5:30; a resumed queue in the afternoon.
- Verification: a week with no duplicate entry, no entry during a busy window,
  and every paused queue resumed from its recorded row.
- Rollback: re-enable the two disabled definitions.

**Phase 3 — Schoology with evidence.**

- Change: the same queue, operator and readback rule for Schoology as for IC.
  Keep the Claude-extension paste as the entry method until something better is proven.
- Test: five rows in one section, each read back after reload.
- Verification: Checklist shows Schoology and IC as two separate columns, each with its own evidence.
- Rollback: return to the manual paste with your confirmation recorded as user-confirmed.

**Phase 4 — mechanical steps in code.** Codex builds the "anything new" check
and the completion calculation as small tested scripts, on synthetic data
first. The Hub's removed scoring code is in Git history (`a460d3e`) as reference.

**Phase 5 — the data layer for the next level.** See section 8.

## 8. Room for the next level

**One private record per event, not more spreadsheet columns.** Each row:
student, section, lesson, event, time, source, evidence link. Events: received,
scored, feedback prepared, printed, delivered, returned, scanned, Schoology
saved, IC saved, parent note published. Views are generated from it and never
edited by hand. Where it lives is a later decision; the private Google Cloud
project the Hub already uses is one candidate. Nothing is migrated to produce this plan.

From those records:

- **Roster-by-lesson view** for each course, generated, read-only.
- **Biology teaching sheet**, one printable page: what the last available work
  suggests, points to revisit, interesting student ideas, and "submitted 18 of
  26 enrolled as of Thursday 3:00 PM". The denominator and cutoff are always printed.
- **Class growth across units** in conceptual understanding, science ideas,
  writing and vocabulary, with separate Biology, Anatomy and Forensics views.

Two rules built in from the start:

- **No evidence is not low understanding.** Students often submit Notes only
  when finished. A student with no submission shows "no evidence yet", never a low rating.
- **Agency research stays yours.** Categories come from your chapter and from
  what you and Dot develop on small samples. The data layer stores your coding;
  it does not invent it.

**Biology second look (for you to accept or reject).** Before a new unit, three
short questions on one half-sheet, drawn from the previous unit's critical
aspects, answered on paper in five minutes and scanned with the usual intake.
It gives every student a recent piece of evidence without a new assignment in Schoology.

## 9. Decisions needed from Katherine

1. **Is the midnight job off?** If yes, approve moving "Ready for tomorrow" to the After School Brief run.
2. **May the three morning triggers become one coordinator plus a resume trigger** (Phase 2)? Phase 1 does not need this answer.
3. **Weekend grade entry:** off unless the queue has rows and you marked the Mac available?

## 10. Handoff for Dot and Codex

```text
SCHOOL SYSTEM NEXT VERSION — HANDOFF (design by Claude Code, November 14, 2026)
Full design: kvond/optimized-system, ai-ops/architecture/school-system-next-version-2026-11-14.md
Status: proposal. No schedule, grade, message, permission or deployment has changed.

DOT — Phase 0, read-only, report results in the existing skill thread:
1. Live scheduler: is "Overnight Project List work" enabled? Katherine says it is retired.
   If it is still enabled, tell her; do not disable or recreate anything without her word.
2. Live scheduler: what is the Daily Brief's saved time and days?
3. In Grading and Roster, record the Schoology entry route as it is actually done today
   (approved list pasted into the Claude extension), and what readback exists.

DOT — Phase 1, after Katherine says go:
4. Add this block to the top of each dated handoff and keep it current:
   Run date / Stage 1 intake / Stage 2 prepare / Stage 3 screen / Uncertain saves / Owner
5. Grades feedback and printing, and Grades–IC: start only when the previous stage's
   line reads complete for today. If not, wait and re-check; record the reason.
6. Assemble "Ready for tomorrow" in the After School Brief run. Do not recreate the overnight job.
7. Refresh the School Daily Brief after stage 2, not at 4:30.
8. Verify on three consecutive school mornings. Record times. Do not call a trigger a result.

Unchanged rules: one operator per gradebook; save, reload and read back each row; check
before retrying an uncertain save or send; Schoology and IC are separate; preserve higher
and existing scores; no duplicate credit, feedback or parent message; Katherine's stated
completions are recorded at once as user-confirmed and stay closed; prepared, printed,
delivered, returned and scanned are separate events; student records stay private.

CODEX:
A. Hub PR 370 (kvond/school-workflow-hub) is on HOLD. Before review, check Cloud Run
   request logs for the last 14 days. If only /v2/, static files and /v2/api/day|weeks|agenda*
   were requested, proceed with independent review. If anything else was requested, name the
   caller in the PR and stop.
B. No build work for Phases 2–5 until Katherine answers the three decisions in section 9.
C. Phase 4, when opened: scripts on synthetic data only, with tests; no student data in any repository.

NOT TO DO: no Qwen install, no new credentials, no spending, no new tracker, no new approval
gates, no migration of private data, no revival of retired jobs.
```

## Sources for the Qwen assessment

Secondary sources, retrieved November 14, 2026; they conflict and none is official.

- https://inventivehq.com/blog/qwen-code-still-free-2026-shutdown
- https://sharkly.ai/blog/is-qwen-code-free/
- https://nerova.ai/costs-roi/qwen-code-pricing-explained-2026
- https://www.eesel.ai/blog/qwen-pricing
- https://qwen-ai.com/qwen-code/ (still advertises the older free allowance)
