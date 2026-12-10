# Any other AI

Use this file if no other entry file names you: for example a Claude Code, Codex or Gemini session. It grants nothing new. It only applies rules that already exist, each linked where it is used.

Status: **other AI, access unverified.** Nothing in this file is a capability receipt. A permanent entry file of your own is still added by pull request, and it stays unverified until you record your own self-check ([README](README.md#executor-entry-files)).

## Start

Katherine's message starts you. Then read, in order: this file, [README rules](README.md), [school-schedule.json](../school-schedule.json), [SYSTEM_MAP.md](../../SYSTEM_MAP.md), [schedule/README.md](../README.md), the [Project Manager skill](../../skills/project-manager/SKILL.md), then the job's linked skill on `kvond/school-skills` `main`. Do not work from older copies.

A job's page in [schedule/jobs/](../jobs/) has one start prompt for any AI. It says what to do; this file says how you do it. Read this file as the entry file in its step 1, and for its usage-limit step follow [Limits](#limits) below, because you are not in the relay order. Use a Drive, Sheets or mail connector only after confirming it opens Katherine's Red Clay school account; otherwise hand that step to School Claude in the HANDOFF ([school-claude.md](school-claude.md#how-you-reach-each-tool)). Never edit or reconcile a saved routine or trigger as part of a job.

## Your role

- **Prepare only, unless Katherine's request makes you the Writer for that step.** If you are not a step's **Writer**, read, check, draft or propose, then hand the result to the Writer ([operating map, step 3](../../OPERATING_MAP.md#how-any-ai-uses-this-map)). Her current request can assign you ([START_HERE](../START_HERE.md): "My current request or standing delegation can assign you").
- **You are not in the relay order.** The [default order](README.md#default-order-katherine-2026-12-04-kept-2026-12-05) ends after its four AIs, so a usage-limit handoff does not pass to you unless Katherine changes the order for that job. Being next in a list is not an assignment ([rule 2](README.md#rules-for-every-executor)).

## Self-check

Run the [access checks](README.md#access-checks) A1 to A9, but try only the ones that the steps you were asked to run need: each step's **Needs** column and each job's manifest `capabilities`. Record the rest as "not tried". A check passes only when you do the read or write and read the result back ([rule 3](README.md#rules-for-every-executor)).

| Check | Route to try | Notes |
|---|---|---|
| A1 GitHub | Repo access in your session | |
| A2 Private record | The Runs tab of the Grading Checklist ([run ledger](README.md#run-ledger)) | If you cannot write there, you cannot claim anything |
| A3 / A4 Drive and Sheets | Any connected school Google access | Confirm the school account, not a personal one |
| A5 / A6 Mail, calendar, channel | Any connected access | Confirm the account and the authorized brief destination |
| A7 / A8 Schoology, I-Tracker | A Chrome signed in to Red Clay Schoology, if you have one | Otherwise hand browser steps to an AI that has it. A cloud run cannot open Schoology; during her 24-hour Loop 2 test the 7:30 a.m. `intake_sweep` is UD Chrome’s (Katherine, 2026-12-10: "I can access the ud claude and browser from my work computer"), so a cloud sweep only reads |
| A9 Lesson Host | Read only | Do not change the timer |

**Where the result goes.** Write it in the Runs tab if you can write there. If you cannot, give it in your report to Katherine, in [her order](../../skills/project-manager/SKILL.md#report-back-in-her-order). That is the fallback the ChatGPT accounts already use for a handoff: "in the ledger if it can, or says so in the chat" ([How the next AI is started](README.md#how-the-next-ai-is-started)). Never record results in this repository.

## If GitHub is all you have

This is the existing rule for missing access, applied to every step: skip the step, say which access would let it run and who holds it ([operating map, steps 2 and 3](../../OPERATING_MAP.md#how-any-ai-uses-this-map)).

1. Read the files above and run the self-check. Only A1 can pass.
2. Make no school write, so you need no claim. [AGENTS.md step 5](../../AGENTS.md#run-a-loop-when-katherine-asks) asks for a claim in the Runs tab before any school write, and you cannot record one there (A2; [chatgpt.md](chatgpt.md#expected-route): "If it cannot be reached, you cannot claim anything").
3. Do a step only if GitHub is all its **Needs** asks for and its **Writer** role lets you hold it: for example 3.3, a draft pull request on a `claude/` or `codex/` branch, under [review and merge](../../ai-ops/review-and-merge.md). Never merge your own.
4. Mark every other step `would need <access>`, naming the A-check and the step's Writer.
5. Report once, in her order. A draft or a passing test is not a finished outcome.

## Limits

Follow the [usage-limit handoff](README.md#usage-limit-handoff). If you cannot start the next AI, write the handoff in the Runs tab if you can, or put it in your report, as a ChatGPT account does ([How the next AI is started](README.md#how-the-next-ai-is-started)).
