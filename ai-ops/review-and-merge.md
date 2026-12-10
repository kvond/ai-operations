# Technical work, review and merge

Katherine's standing authorization, clarified 2026-10-18: complete routine,
reversible technical work within her stated goals through implementation,
testing and independent review. Do not ask her to approve each fix or issue
already covered by that authority. Since 2026-12-08 she merges the day's batch
PR herself (see Who merges) and may reject a change or request a correction/revert.
For routine technical repository work, this policy supersedes older “never
merge” or Katherine-only PR merge instructions, including skill handoffs.
Permission to release or publish lesson materials remains a separate contract.

Who merges (Katherine, 2026-12-08: "Yes, batch them"; replaces the December 3
and 4 rule that the reviewer merges each PR): every change is still reviewed by
a separate capable AI review session (a subagent) that did not write it, and
the checks still run. Fixes no longer go in one PR each. They go into one
**batch PR per repository**, which stays open through the day, and Katherine
merges it once, usually at the end of the evening or the next morning, from one
link. Nothing is switched to auto-merge. Her December 4, 2026 provider-neutral
correction still holds: the reviewer needs no second provider account and uses
existing approved GitHub access. Her yes is still needed, before anything is
added to a batch, for a change that deletes files, changes who has access,
changes `.github/`, or puts student data in a public repo.

## The daily batch

- **One open batch PR per repository.** Its branch is `claude/batch-YYYY-MM-DD`
  (the day it was opened) and its title is `Batch YYYY-MM-DD: <repo>`. If an
  earlier batch PR in that repo is still open, add to it; never open a second.
- **Adding a fix.** Commit on your own branch, run the checks, and get the
  independent review of your commits before they join the batch. Then fetch the
  batch branch, merge it into your work (never rebase or force-push a shared
  branch), and push to it. If no batch PR is open, the first fix of the day
  creates the branch from `main` and opens the PR. Add one line per fix to the
  PR description: what it changes, the review result and the SHA reviewed.
- **If you can push only to your own branch,** open your PR with the batch
  branch as its base, not `main`, and say so in your report. Once its
  independent review and checks pass on its exact head, the reviewer merges
  that PR into the batch branch (never into `main`); that only adds the fix to
  the batch, and Katherine still makes the one merge to `main`. If no batch
  branch exists yet and you cannot create one, open your PR to `main` titled
  `Batch YYYY-MM-DD: <repo>`: it is the day's batch PR, and later fixes that
  day use your branch as their base.
- **Urgent fix.** A fix that a run needs on `main` right away (School Claude
  reads `main`) may go as its own PR to `main`. Flag it as urgent in the
  report, with the link and why it can't wait for the evening batch.
- **Report** "Added to today's batch: <link>" instead of a merge.
- **After she merges,** the next fix starts a new batch branch from `main`.

## Completion path

1. Keep the change bounded to the stated goal on a `claude/` or `codex/` branch,
   with the problem, resulting behavior and validation evidence in the commit.
   It joins the day's batch PR after review (step 4), or goes as its own PR only
   when it is urgent or needs her yes first.
2. Run the applicable existing checks. An independent agent/session must review
   the actual latest diff, scope and results; the author cannot self-review or
   supply their own acceptance. Record review acceptance against the exact PR
   head SHA. Resolve actionable findings and repeat the affected checks and
   independent review after subsequent changes.
3. Verify all configured applicable CI and required checks pass on that same
   latest SHA, with no unresolved review findings or branch-protection failures.
   If this repository has no PR CI configured, record **no PR CI configured**,
   the exact SHA, applicable local validation commands/results and independent
   review acceptance. Absence of CI is not a passing CI run; it does not require
   inventing a workflow or permanently block an otherwise verified change.
   Never skip or override a configured required check.
4. Add the reviewed fix to the day's batch PR ([the daily batch](#the-daily-batch)).
   Katherine merges the batch PR; neither the author nor the reviewer merges it,
   and nothing is switched to auto-merge (Katherine, 2026-12-08: "Yes, batch them"). Before she is told it is
   ready, the batch head must have passing checks and every fix in it a review
   note naming the SHA reviewed. The ruleset
   "main: checks must pass" names the required checks: `tests` in `school-skills` and
   `lesson-host`, `check` and `docker-build` in `school-workflow-hub`.
   In `ai-operations` the required check is `checks`, from `repo-checks`,
   which runs on every PR: schedule validation, schedule tests, the map check
   and the runtime and receipt tests (Katherine, 2026-12-05, Decision 7 in
   `docs/system-architecture.md`).
   Do not add to a batch a change that deletes files, changes `.github/`,
   `CODEOWNERS`, the Slack app manifest, the retention policy or who has
   access, or that could put student data in a public repository
   (`ai-operations` and `school-skills` are public (checked 2026-12-10), not private since 2026-12-04 as earlier stated; check
   that a repository is still private before merging student data into it).
   Open that one as its own PR, label it `needs-katherine`
   and send it to Executive's decision queue; it is merged by hand after her
   yes. The old `reviewed` label is retired and the `merge-on-reviewed`
   workflow was deleted (Katherine, 2026-12-04): do not add the label. Never push directly to main, self-approve,
   use an administrator bypass, weaken branch protections or merge an
   unchecked later head.
5. Report the concrete result, the batch PR link, checks and any unverified live
   behavior to Katherine through Executive. After she merges, confirm the change on `main`. A merged fix is not proof of deployment, execution or delivery.

## Rejection and retained history

When Katherine rejects a result, make a targeted correction or revert through
the same testing, independent review and applicable checks. Preserve Git history
and unrelated work; do not reset or rewrite shared history. A code rejection is
not permission to undo student work, grades, delivery records or other live data
automatically. Identify any separately needed live recovery precisely.

## Decisions outside standing technical authority

Escalate a genuinely new teaching or grading policy, student identity judgment,
access/sharing change, billing or paid-scope increase, schedule change,
destructive action, or work outside Katherine's stated goals. Do the authorized
preparation first so the remaining decision is concrete. Routine engineering
choices, tests, fixes and reversible repository maintenance do not need another
permission request.

School writes, external messages, publishing school material and deployments
remain subject to their existing explicit contracts; merging code does not
grant those permissions. Existing standing-authorized jobs and their ownership,
cadence, budgets and verification requirements remain unchanged. This policy
creates no automation, new rubric, schedule, billing authority or data action.

