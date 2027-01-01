# ChatGPT (two free accounts)

Katherine has two free ChatGPT accounts and decided on 2026-12-04 that they are full executors, with the rule keeping school records out of personal AI accounts overridden for them ([DECISIONS.md](../../ai-ops/DECISIONS.md)). She confirmed the override in her own message on 2026-12-05: "7 confirm both for now". Account identifiers stay in the private record, never in this repository. Her labels for them are **AIHS ChatGPT** and **personal school ChatGPT**. Treat them as two executors, each with its own self-check and its own claims. They never hold the same job.

Status: **access unverified.** Nothing in this file is a capability receipt.

**Student records:** confirmed "for now" in Katherine's own message on 2026-12-05. Once an account's self-check passes, it may take a job that reads or writes student records, with the job's listed access. Student records still never go in Slack, nor in any repository GitHub reports public — this one included, since it is public today (agreement 19, changed 2026-12-19). Her second December 4 quote, about student data in public repositories, was confirmed in words but not applied, because applying it would publish student records ([DECISIONS.md](../../ai-ops/DECISIONS.md), December 5, morning answers). [Challenge: these are free personal accounts. A school district usually needs a signed data agreement before a tool holds student records; whether Red Clay's agreements cover ChatGPT is not verified.]

## Start

Katherine's message, or a handoff from another AI, starts an account. Then read, in order: this file, [README rules](README.md), [school-schedule.json](../school-schedule.json), [SYSTEM_MAP.md](../../SYSTEM_MAP.md), [schedule/README.md](../README.md), the [Project Manager skill](../../skills/project-manager/SKILL.md), then the job's linked skill on `kvond/school-skills` `main`. If the chat cannot open GitHub, Katherine or a helper pastes those exact files. Do not work from older copies.

A job's start prompt in [schedule/jobs/](../jobs/) says what to do. This file says how you do it.

## How you reach each tool

You work through whatever this account has connected, if anything. Use a Drive, Sheets or mail connector only after confirming it opens Katherine's Red Clay school account; a connector may open a personal account instead, which cannot see Red Clay files. If no connector reaches Red Clay, that step is not yours: write it into the HANDOFF in the Runs tab for UD Chrome, which reaches Drive, Sheets, Schoology and I-Tracker through Chrome tabs signed in to Red Clay ([school-claude.md](school-claude.md#how-you-reach-each-tool)). Never edit or reconcile a saved routine or trigger as part of a job (Katherine, 2026-12-08: "if school claude is doing it it needs different directions than this claude"). A cloud AI cannot open Schoology: do not open it from a cloud run. Since December 10, 2026 the Loop 2 work (intake, Revision Papers, scan growth check) belongs to the Loop 2 cloud run (schedule/executors/duet.md) and the Schoology step to UD Chrome; any other AI only reads Loop 2 sources.

## Expected route

A free account may have no connectors, no browser and no scheduled tasks. The self-check decides. Do not assume any of these.

| Check | Route to try | Notes |
|---|---|---|
| A1 GitHub | Open the repo, or have the files pasted | |
| A2 Private record | Whatever the existing private record needs | If it cannot be reached, you cannot claim anything |
| A3 / A4 Drive and Sheets | Any connected Google access | Probably not available on a free plan |
| A5 / A6 Mail, calendar, channel | Any connected access | Probably not available |
| A7 / A8 Schoology, I-Tracker | A signed-in browser, if one exists | Probably not available; hand these to UD Chrome |
| A9 Lesson Host | Read only | |

## Jobs

Run a job only when every item in its manifest `capabilities` passes this account's self-check, and only when no other executor holds it. A pasted file is not a verified read of the real Drive or Sheet. Without the school sources and a destination for the result, an account can still draft, check and prepare, and write a handoff for an AI that can finish the job.

## Loop 1

Loop 1 runs on either AI Katherine starts ([loop1.md](loop1.md)). Katherine, December 11, 2026: "Although I'm likely to use it on open ai I'm just as likely to use it with UD claude". The ready-to-paste preflight prompt is [chatgpt-loop1-preflight.md](chatgpt-loop1-preflight.md) (Katherine, 2027-01-01). When she starts a Loop 1 job here, follow [loop1.md](loop1.md) for the order and the end-of-run rules, and run the self-check above plus these two checks, recorded in the Runs tab:

| Check | What passes | Why |
|---|---|---|
| L1 Decks | It opens one of her Red Clay Slides decks and can edit it, not only read it | Deck catch-ups need edits. Without L1, name each deck in the HANDOFF |
| L2 Trigger | It can save a scheduled task that wakes it on Thursday afternoon | Her December 9 plan gives Thursday prep its own scheduled trigger |

Thursday prep now runs on her OpenAI scheduled task, the only Thursday schedule (Katherine, December 15, 2026: "Loop 1 is now set to run through open ai on its schedule", then "yes pause the Claude Thursday prep routine"). The Claude routine "School: Thursday prep" is paused, so the job never runs twice. Record L1 and L2 in the Runs tab on its first run. A pointer change the skill asks for goes as a handoff if this account cannot open a pull request.

Preflight (Thursday prep) and brand-new lessons are done in OpenAI Astra on GPT-6.3, her current pick (Katherine, December 15, 2026: "Currently Open AI astra GPT 6.3 is the best for preflight and new lesson creating"). When Astra runs in one of the two accounts above, it uses this file's self-check and claims as that account; in another OpenAI account it uses [other-ai.md](other-ai.md), and her request to run the job makes it that job's Writer. It follows [loop1.md](loop1.md#current-pick-astra-for-preflight-and-new-lessons); its preflight also checks the visuals, simulations and conceptual sequencing. Before December 15, brand-new lessons went to UD ChatGPT Codex.

## Limits

Free plans cap messages and can lock a chat until the limit resets. Follow the [usage-limit handoff](README.md#usage-limit-handoff) as soon as a limit is near. Unless check L2 has passed, this account cannot be woken by a saved task, so after releasing it waits for Katherine to open it again.
