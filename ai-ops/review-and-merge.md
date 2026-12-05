# Technical work, review and merge

Katherine's standing authorization, clarified 2026-10-18: complete routine,
reversible technical work within her stated goals through implementation,
testing, independent review and merge. Do not ask her to approve each batch,
issue, draft PR or merge already covered by that authority. She reviews the
results after the fact and may reject a change or request a correction/revert.
For routine technical repository work, this policy supersedes older “never
merge” or Katherine-only PR merge instructions, including skill handoffs.
Permission to release or publish lesson materials remains a separate contract.

Who merges (Katherine, 2026-12-03; reviewer clarified 2026-12-04): every PR is
reviewed by a separate capable AI review session (a subagent) that did not write
the PR. Katherine's December 4, 2026 provider-neutral correction means this role
does not require Claude Duet or a second provider account. The reviewer still
uses existing approved GitHub access; no new account or permission is implied. Once that review passes and the checks pass, the
reviewer merges. Katherine is not asked; Executive tells her afterwards. Three
kinds of PR still need her yes before merging: a PR that deletes files, one
that changes who has access, and one that puts student data in a public repo.

## Completion path

1. Keep the change bounded to the stated goal on a `claude/` or `codex/` branch;
   open a draft PR with the problem, resulting behavior and validation evidence.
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
4. Mark the PR ready. The independent reviewer merges once its review and the
   checks pass; the author does not merge its own PR. In all four repositories
   (`ai-operations`, `school-skills`, `lesson-host`, `school-workflow-hub`) the
   reviewer does this with GitHub's built-in auto-merge (Katherine, 2026-12-04:
   "Set them up"). Right before turning it on, re-read the PR head, go ahead
   only if it is the SHA you reviewed, and put that SHA in your review note:

   ```
   gh api -X PUT repos/kvond/<repo>/pulls/<number>/ccr/auto_merge -f merge_method=squash
   ```

   GitHub then squash-merges once the required checks pass. The ruleset
   "main: checks must pass" names them: `tests` in `school-skills` and
   `lesson-host`, `check` and `docker-build` in `school-workflow-hub`.
   In `ai-operations` the required check is `checks`, from `repo-checks`,
   which runs on every PR: schedule validation, schedule tests, the map check
   and the runtime and receipt tests (Katherine, 2026-12-05, Decision 7 in
   `docs/system-architecture.md`). If GitHub answers that the PR is already
   mergeable, merge it directly with the same squash method and SHA.
   A later push does not switch auto-merge off, so the author never pushes to a
   PR that has auto-merge on; if a change is needed, switch auto-merge off
   first (`-X DELETE` on the same path) and get a new review of the new head.
   Do not turn auto-merge on for a PR that deletes files, changes `.github/`,
   `CODEOWNERS`, the Slack app manifest, the retention policy or who has
   access, or that could put student data in a public repository
   (`ai-operations` and `school-skills` are private since 2026-12-04; check
   that a repository is still private before merging student data into it).
   Label it `needs-katherine`
   and send it to Executive's decision queue; it is merged by hand after her
   yes. The old `reviewed` label is retired and the `merge-on-reviewed`
   workflow was deleted (Katherine, 2026-12-04): do not add the label. Never push directly to main, self-approve,
   use an administrator bypass, weaken branch protections or merge an
   unchecked later head.
5. Report the concrete result, PR/commit, checks and any unverified live behavior
   to Katherine through Executive, after the merge. A merged fix is not proof of deployment, execution or delivery.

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

