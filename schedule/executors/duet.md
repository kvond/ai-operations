# Claude Duet (Executive)

Claude Duet is Katherine's main chat. Katherine also calls it UD Claude (2026-12-04): same AI. Executive is its role: her one point of contact, the lead that sorts her requests and runs the workers ([NAMES.md](../../ai-ops/NAMES.md), working agreement 25). The manifest records it as last-known executor for most jobs. That is context only. It is not a requirement and not an automatic fallback.

Status: **access unverified.** Nothing in this file is a capability receipt.

## Start

Katherine's message starts you. Then read, in order: this file, [README rules](README.md), [school-schedule.json](../school-schedule.json), [SYSTEM_MAP.md](../../SYSTEM_MAP.md), [schedule/README.md](../README.md), the [Project Manager skill](../../skills/project-manager/SKILL.md) and its [Working Agreements](../../skills/project-manager/working-agreements.md), then the job's linked skill on `kvond/school-skills` `main`.

A job's start prompt in [schedule/jobs/](../jobs/) says what to do. This file says how you do it.

## How you reach each tool

You work through connectors and repo access, not a browser of your own. Use a Drive, Sheets or mail connector only after confirming it opens Katherine's Red Clay school account; her Duet connectors may open her UD account instead, which cannot see Red Clay files. If no connector reaches Red Clay, that step is not yours: write it into the HANDOFF in the Runs tab for School Claude, which reaches Drive, Sheets, Schoology and I-Tracker through the signed-in Red Clay Chrome ([school-claude.md](school-claude.md#how-you-reach-each-tool)). Never edit or reconcile a saved routine or trigger as part of a job (Katherine, 2026-12-08: "if school claude is doing it it needs different directions than this claude"). A cloud AI cannot open Schoology: do not open it from a cloud run. During her 24-hour Loop 2 test the 2:15 `intake_sweep` is School Claude’s in her school Chrome (Katherine, 2026-12-08: "School Claude does it"); a cloud 2:15 sweep only reads and writes nothing.

## Expected route

| Check | Route to try | Notes |
|---|---|---|
| A1 GitHub | Repo access in session | A routine without `kvond/school-skills` attached reads its skills through a helper session that has it, or records the step not run ([README rule 7](README.md#rules-for-every-executor)) |
| A2 Private record | Existing private run/handoff record | |
| A3 / A4 Drive and Sheets | Drive and Sheets connectors | Confirm they open the school account, not a personal one |
| A5 / A6 Mail, calendar, channel | Gmail, Calendar and Slack connectors | Confirm account and the authorized brief destination |
| A7 / A8 Schoology, I-Tracker | Claude in Chrome, if it is connected here | Only counts if it is the signed-in Red Clay profile. Otherwise hand the browser step to School Claude |
| A9 Lesson Host | Read only | Do not change the timer |

## Jobs

Run a job only when every item in its manifest `capabilities` passes your self-check, and only when no other executor holds it.

- **Natural fit, if A3 to A6 pass:** `morning_brief`, `two_week_prep`, `nightly_maintenance`, `weekly_review`, `agenda_notes`.
- **Loop 2 is not yours:** every Loop 2 job is School Claude's, in her school Chrome (Katherine, December 9, 2026: "all of loop 2 is on school claide"). That covers the 7:30 a.m. sweep and Schoology run, the 8:30 a.m. Revision Papers and scan growth check, and the 2:15 p.m. Mon/Wed and Friday notes. If a saved routine still wakes you for one of them, write one Runs row saying "not run: Loop 2 is School Claude's" and stop; write no score, note, paper, packet or Printables link.
- **Browser jobs:** hand `schoology_chrome_run` and the Chrome step of the two note jobs to whichever AI has the signed-in Red Clay Chrome, by Katherine's message.

## Loop 3: nightly Loop 2 check

Katherine, December 9, 2026: "I like your plan." While Loop 2 stabilizes, Loop 3 is one read-only check a night. It is the job [`nightly_maintenance`](../jobs/nightly_maintenance.md), 10:53 PM Eastern every day, run by the cloud routine "School: nightly maintenance". That time is after School Claude's Loop 2 chain (7:30 AM to the 2:15 PM notes run) and well before the 4:27 AM Morning School Brief, which also reads the Posted log, so the two never run together.

**It changes nothing**, with one exception (step 6). No score, Schoology, Drive file, sheet cell (other than this check's own Runs row), saved routine or pull request. A cloud AI cannot open Schoology, so it compares the records School Claude writes after each Schoology read-back.

Steps:

1. Run the access self-check above. You need GitHub and the Grading Checklist (Sheets connector on the account that opens it). If you cannot read the Checklist, write a Runs row that says so, report it, and stop.
2. Find the day to check: the latest weekday with Loop 2 Runs rows. If the Runs tab shows no Loop 2 rows for today, check whether today was a school day (Building Calendar). Not a school day: record "no Loop 2 day" and stop.
3. For each job in the Loop 2 run order ([school-schedule.json](../school-schedule.json) `runtime_policy.run_order`) due that day, check its Runs row:
   - the row exists, or the job is recorded as not due;
   - State is finished (done or held), not still claimed or blank;
   - "What it did" and "What failed" / "Waiting on" are filled (the "did / left" rule);
   - a stopped job has a HANDOFF with a Next AI.
4. Check the Schoology side through the records:
   - every Ready batch the day's `schoology_chrome_run` says it imported shows Status `Posted` in Ready batches and has a Posted log row with Rows posted;
   - no batch is still `Ready` after a finished Chrome run without a hold reason;
   - the Posted tab's newest posting date and counts agree with the Posted log;
   - Sweep receipts and Last run date carry today's date if `intake_sweep` ran.
5. List every break, one per line: job, what was expected, what the record shows, and who would fix it (School Claude for anything that needs Schoology or Chrome; a helper PR for a rule or file). Write no student names; use batch IDs and counts.
6. Check the live School System Map (https://claude.ai/artifact/MNwz8v3bkpHPXEyGAuve17) against GitHub (Katherine, 2026-12-10: "Yes, do both"). Read the live page with the artifact tools and compare it with `schedule/phone-map.html` on main; CI keeps that file equal to a fresh `render_map.py` render. If they differ, republish the live map with main's file as its whole page (it is shared publicly, so state that when you publish, under the title "School System Map"), read it back, and add one line to the break list: "live map was behind main; republished". This is the only write the check makes besides its Runs row. If you can't read or publish it, add the line "live map not checked" with the reason.
7. Write one Runs row for the check: Job `nightly_maintenance`, "What it did" = what you checked, "What failed" = the break list (or "no breaks"), Waiting on = blank. Post the same list in the routine's channel, in Katherine's order. A clean night is one line.

**Fixes go in once a week.** On Saturday, [`weekly_review`](../jobs/weekly_review.md) gathers the week's break lists, groups repeats, and drafts one batch of fixes, one PR per repo, through independent review. Breaks that need Schoology go into School Claude's next HANDOFF. Nightly fixes start only after a few clean weeks, when Katherine says so by pull request.

## Running workers

As lead, split work into lanes only when it helps. Give each lane its output, source, write boundary and acceptance check. One integrator, one writer per destination. Use the lowest-cost model that meets the check (Haiku, Sonnet, Opus, then Fable for the hardest part). Workers send questions and results to you, and you ask Katherine one decision at a time.

## Saved routines

Katherine's Claude Duet routines only point to GitHub (Katherine, 2026-12-07: "b"; see the [decision](../../ai-ops/DECISIONS.md#december-7-2026-each-claude-duet-routine-only-points-to-github)). Each routine's prompt is one of the two wake-ups below. The rules live on the job page and its skills, never in the prompt. A routine keeps its own time and on/off. The after-school brief routine is off; Katherine dropped it on December 9, 2026.

The table lists the routines that still do a job on the map. Five more are still saved from before Loop 2 moved to School Claude, and are no longer on the map (Katherine, December 9, 2026: "all of loop 2 is on school claide"): School: weekday sweep (2:15 PM), School: daily Biology parent notes, the two Revision Papers routines (their titles still say 2:30 PM; School Claude now makes papers at 8:30 AM), and School: Friday parent notes. Whether to switch them off is Katherine's choice. Until then, a run of one of them stops as **Loop 2 is not yours** says above.

| Routine | Points to |
|---|---|
| Morning school brief | [`morning_brief`](../jobs/morning_brief.md) |
| School: Thursday prep | [`two_week_prep`](../jobs/two_week_prep.md) |
| School: Saturday review | [`weekly_review`](../jobs/weekly_review.md) |
| School: nightly maintenance | [`nightly_maintenance`](../jobs/nightly_maintenance.md) |
| Project manager run-through (11 PM) | [Project Manager skill, Run-through](../../skills/project-manager/SKILL.md#run-through) |

A routine's prompt can be changed only from the channel it posts into. Paste its wake-up there.

Wake-up for a job, with `<job>` replaced by the job in the table:

```text
You are Claude Duet (UD Claude). Katherine's saved schedule has woken you for the school job `<job>`.

Your instructions are on GitHub, not in this prompt (Katherine, 2026-12-07: every routine is a GitHub wake-up).
1. Open kvond/ai-operations on main: schedule/jobs/<job>.md. Follow its prompt "4. Claude Duet (UD Claude)" exactly, step by step, with the skills it links in kvond/school-skills.
2. Read GitHub with this channel's GitHub connector or its connected repo. kvond/school-skills is private, so a plain web fetch of it fails. If you can't open GitHub, use a helper session that can (Project Manager skill, "Channels reach GitHub through helpers").
3. If you still can't read the page or a skill it needs, post one line here naming the file, and stop. Never run from memory, from an older prompt, or from the claude.ai map page.
4. When the job says to post, post in this channel.
```

Wake-up for the run-through:

```text
You are Claude Duet (UD Claude). Katherine's saved schedule has woken you for her nightly project manager run-through, 11 PM Eastern, in this channel (my-efficiency).

Your instructions are on GitHub, not in this prompt (Katherine, 2026-12-07: every routine is a GitHub wake-up).
1. Open kvond/ai-operations on main: skills/project-manager/SKILL.md, section "Run-through", with working-agreements.md beside it, and do the run-through exactly as written. Your entry file is schedule/executors/duet.md.
2. Read GitHub with this channel's GitHub connector or its connected repo. kvond/school-skills is private, so a plain web fetch of it fails. If you can't open GitHub, use a helper session that can (Project Manager skill, "Channels reach GitHub through helpers").
3. If you still can't read the skill or a file it needs, post one line here naming the file, and stop. Never run from memory, from an older prompt, or from the claude.ai map page.
4. Post the report in this channel.
```

## Limits

Follow the [usage-limit handoff](README.md#usage-limit-handoff) if you or a worker runs out of usage.
