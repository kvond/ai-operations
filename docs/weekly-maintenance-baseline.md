# Weekly maintenance baseline

The manual-only `weekly-maintenance-baseline` workflow checks public
`kvond/ai-operations` and public `kvond/school-skills`. It checks local Markdown
links and anchors, the schedule job-card fields and links, public Actions runs
on `main`, and candidate references to the retired `kvond/optimized-system`.
Retired repository references are review candidates, not automatically broken
links.

The workflow is `workflow_dispatch` only. It creates or appends new findings to
one `Weekly maintenance baseline backlog` issue in `ai-operations`; existing
work is preserved. Duplicate or closed backlog issues cause the run to fail
visibly. Owners verify a fix, check its box and record the evidence alongside
the finding without deleting its marker. Absence from a later scan is not proof
of repair. It does not open pull requests,
edit source files, change schedules, access school records, or deploy.

Private `lesson-host` and `school-workflow-hub` contents and Actions runs are
out of scope. Schoology receipts, actual saved triggers, runtime skill use,
dependency freshness, pull-request branch runs, and skipped test details are not verified by this
baseline. Keep those items with their authorized owners. Interpretation and
repair require one reviewed, tested PR per affected repository.

Before adding a recurring trigger, record the manual run's elapsed time and
repository billing estimate in this file, calculate the monthly estimate from
the measured run multiplied by 4.33, and obtain Katherine's approval. This
workflow has no AI-model calls or third-party dependencies; the GitHub Actions
charge depends on the account's available minutes and billing plan, which must
be checked before activation. Do not add a schedule as part of this PR.

Run locally:

```sh
git clone --depth 1 https://github.com/kvond/school-skills.git /tmp/school-skills
python tools/maintenance_baseline.py --school-skills-root /tmp/school-skills
python -m unittest tools.test_maintenance_baseline
```
