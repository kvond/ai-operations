# Dispatcher (design only, not active)

Status: **proposed, off.** Nothing here is installed, scheduled or funded as a verified receipt. It needs Katherine's yes, and an independent review of the exact code before it runs.

The API access is UD Claude's, not School Claude's (Katherine, 2026-12-10: "also school claude idn't have an api but ud claude does"). On 2026-12-04 this file recorded that School Claude has $20 a month in API credits; that figure stays as history, now unconfirmed for which account. She gave no amount or budget for UD Claude's API. The Chrome extension itself runs on her plan, not on API credits. The proposed budget ceiling stays [$1/day and $20/month](../../ai-ops/cost-routing/budget.md); it is not funded.

## What it does

One small program on a timer. Each run:

1. Check the stop switch and the budget ledger. If either says stop, end.
2. Read the Runs tab ([ledger](README.md#run-ledger)). Pick the next task by the README rule: school-day check, handed-off rows, then earliest open occurrence. Skip claimed rows and jobs that need Katherine.
3. If the job needs only Drive, Sheets, mail or calendar, claim it and run the model step with the lowest sufficient model ([ladder](../../ai-ops/worker-registry/ladder.md)). Verify, read back, release the claim.
4. If the job needs Schoology or I-Tracker, write a handoff row naming UD Chrome, the only Schoology writer since 2026-12-10 ([school-claude.md](school-claude.md)). Dot opened School Claude on the home laptop; School Claude is paused (2026-12-10), and who starts UD Chrome for a handed-off row is not decided. The dispatcher never drives Chrome.
5. If the model step hits a limit, write the handoff row and start the next AI in [the order](README.md#nightly-relay-and-the-next-day) by its verified route. Skip AIs that cannot start. End when the order is used up.

## What credits cannot do

- Drive Chrome, Schoology or I-Tracker.
- Wake a free ChatGPT account. Those hops still go through UD Chrome (School Claude until 2026-12-10) or Katherine.

## Guardrails

- Off until Katherine approves. Off switch is one cell she can change.
- Hard stop at the ceiling. Reserve before each call, settle after, per the budget ledger.
- No student names in the Runs tab or in logs. Student data stays in approved school tools.
- Keys live in the host's secret store, never in this repo.
- No writes to Infinite Campus. No sends or releases beyond what the job's manifest entry already allows.
- One claim per occurrence. It never starts a second writer.

## Open before it can run

- Where it runs (a GitHub Action, a saved task, or Katherine's laptop) and who holds the key.
- How it gets read/write access to the Runs tab without a personal login.
- What API balance UD Claude's account has. The 2026-12-04 "$20 a month" is unconfirmed for which account.
- The private run record location.
