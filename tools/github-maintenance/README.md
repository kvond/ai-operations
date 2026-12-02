# github-maintenance

> **Location.** This system lives in `kvond/ai-operations` at `tools/github-maintenance/` (copied from `kvond/optimized-system` on 2026-12-02).
> Its workflows are `.github/workflows/maintenance.yml` and `github-maintenance-ci.yml` at the
> repository root, and its secrets and variables belong to `ai-operations`. Paths below such as
> `reports/` and `retention.yml` are relative to this folder. The former `kvond/github-maintenance`
> repository is kept only as an archive.

Safe, periodic maintenance for the `kvond` GitHub account. It finds stale items,
moves what can be archived into GitHub's own reversible archive states, watches
storage, and deletes only the ephemeral leftovers that `retention.yml` explicitly
allows. Archiving is always preferred over deletion, and repositories are never
deleted by this system in any mode.

The policy lives in `retention.yml`. The engine is `maintain.py`. GitHub Actions runs
the engine on the 1st of every month in report-only mode and on demand in the other
modes. Reports land in `reports/` and on the rolling **Maintenance log** issue.
Claude and ChatGPT read and change this repository through their GitHub connectors;
`AGENTS.md` tells them how.

## Terms used here

| Term | Meaning in this repository |
|---|---|
| Stale | No activity for at least the number of days the policy names. Activity means a push, an issue or pull request update, or (for repositories) a clone in the last 14 days. |
| Archive (repository) | GitHub's archive setting: the repository becomes read only and is marked archived. Undo: Settings → General → Danger Zone → Unarchive. |
| Archive (branch) | A tag `archive/<branch>/<yyyymmdd>` placed on the branch tip, after which the branch reference is removed. The commits stay reachable through the tag. |
| Dry run | Report only. The engine's HTTP client refuses every write call in this mode. |
| Retention rule | A line in `retention.yml` that names how long something is kept and what happens after. |
| Flag first | An item must appear in an earlier report, at least `grace_days` ago and unchanged since, before the archive, close, tag-then-remove, or move actions are performed. |
| Fine-grained personal access token | A GitHub credential limited to named permissions and repositories. The schedule needs one to reach repositories other than this one. See `docs/TOKEN_SETUP.md`. |

## The three modes

| Mode | What it may do | Who starts it |
|---|---|---|
| `dry-run` | Inventory, classify, report. Nothing outside this repository changes. | The monthly schedule, or anyone by hand. |
| `archive` | Reversible actions only: archive a repository, tag then remove a merged branch, label or close a stale issue or pull request, move aged files by pull request. | By hand (Actions → Run workflow), or an agent through the dispatch API. |
| `enforce` | The deletion run: old workflow runs, artifacts and caches, as `actions_cleanup` permits. Nothing else (run `archive` for the reversible actions). | By hand only, with the word `ENFORCE` typed into the confirm box **and** a separate short-lived credential (`MAINT_TOKEN_ENFORCE`) that only exists when you create it. The schedule can never run it. |

## What counts as an item, and what happens to it

| Item | Stale when | Reversible action (archive mode) | Deletion (enforce mode) |
|---|---|---|---|
| Repository | No push, issue activity or clones for 180 days | Archive on GitHub | Never |
| Branch | No commits for 90 days and fully merged into the default branch | Tag `archive/<branch>/<date>`, then remove the branch | Never (unmerged branches are only reported) |
| Issue or pull request | Quiet for 90 days | Label `stale` with a comment; close after 30 more quiet days | Never |
| Workflow run logs | Older than 90 days and beyond the newest 10 of their workflow | — | Yes |
| Artifacts | Older than 14 days | — | Yes |
| Caches | Not accessed for 7 days | — | Yes |
| Files inside a repository | Only under a `path_rules` entry you add | Move to `_archive/…` by a pull request you merge | Never |
| Storage, large files, visibility | Reported against thresholds | — | Never |

Every threshold above is a line in `retention.yml`.

## Safety gates

1. **Protected repositories** (`safety.protected_repos`) are never archived or pruned:
   `Answerable-Teaching`, `answerable-skills`, `optimized-system`, `github-maintenance`,
   and this repository. `optimized-system` is the current name of `answerable-skills`;
   both names stay protected because the policy matches repository names.
2. **Flag first.** Nothing is archived, closed, tagged or moved the first time it is seen.
   The item appears in a report, `state/flags.json` records the date, and only a later run
   at least `grace_days` (14) afterwards may act. If activity resumes, the flag clears.
3. **Caps.** At most `max_actions_per_run` (20) reversible actions, `max_repo_archives_per_run` (3)
   repository archives, `max_labels_per_run` (20) stale labels and `max_deletions_per_run` (200)
   deletions per run. The rest wait for the next run.
4. **Enforce has two locks.** The typed word `ENFORCE`, and a credential the standing token does
   not have: `MAINT_TOKEN` carries Actions *read* only, so it cannot delete a run, artifact or cache
   even if asked. Deletions need `MAINT_TOKEN_ENFORCE`, a token you create with Actions *write* and a
   short expiry when you actually want a cleanup, and which expires on its own. The engine also refuses
   enforce on the schedule. (A GitHub Environment with a required reviewer would be the cleaner gate,
   but it is not available for private repositories on the Free plan.)
5. **Off switch.** Repository variable `MAINT_ENABLED` = `false`
   (Settings → Secrets and variables → Actions → Variables) stops the schedule.
6. **Read-only client in dry run.** In `dry-run` the engine raises on any non-GET request,
   so a bug in the policy cannot turn a report into an action.
7. **Re-check before removal.** A branch is removed only after its tip is re-read and found
   unchanged since the inventory; a saved inventory can only be replayed in dry run.
8. **Private host only.** The engine refuses to write reports if this repository is public,
   because reports name your private repositories.
9. **Tests on every push** (`.github/workflows/ci.yml`) pin the classification rules.

## Starting a run by hand

GitHub → this repository → **Actions** → **maintenance** (left column) → **Run workflow** (right).
Choose the mode; for enforce, type `ENFORCE` in the confirm box. The optional `only`
box limits the run to named repositories, for example `answerableteaching-com,field-notes`.

An agent can start the same run:

```
POST https://api.github.com/repos/kvond/ai-operations/actions/workflows/maintenance.yml/dispatches
{"ref": "main", "inputs": {"mode": "archive"}}
```

## Reading a report

`reports/latest.md` is always the most recent run; dated copies sit beside it, and
`reports/latest.json` holds the same findings for programs. Sections, in order:
actions performed, deferred by a cap, waiting in the grace period, proposed (would be
acted on in a higher mode), storage table, storage and visibility flags, protected and
archived repositories, warnings, how to undo.

The **Maintenance log** issue receives one comment per run, which is also the email
notification. Closing the issue is harmless; the next run opens a new one.

## Changing a rule

Edit `retention.yml`, commit. The CI workflow validates the file and runs the tests.
To exempt one issue, add the label `keep`. To exempt a repository from everything, add
it to `safety.protected_repos`. To allow a repository to stay public without being
flagged, add its name under `visibility.public_allowed`.

## Path rules (archiving files inside a repository)

Off by default. To fold aged files into an archive folder by pull request, add an entry:

```yaml
path_rules:
  - repo: github-maintenance
    match: "reports/*.md"
    age_by: filename          # first YYYY-MM-DD in the file name; or commit (last commit date)
    older_than_days: 365
    move_to: "reports/_archive/{yyyy}/"
```

Archive mode then opens one pull request per rule that moves the aged files in a single
commit. Merge it to archive them; close it without merging to keep them where they are, and
the rule leaves those files alone for a year. Files already under the archive folder are
never matched again. In `match`, `*` stays inside one directory level; use `**` to cross levels.

## Storage: what is measured and the limits it is measured against

Per repository size and the account total from the API, growth since the previous run,
Actions artifact totals against the 500 MB included with GitHub Free, cache totals
against the 10 GB per repository cache limit, and a scan of the default branch for files
over 50 MB or office and media file types over 5 MB (these belong in Drive, not git).
GitHub blocks pushes of files over 100 MB and recommends keeping repositories under 1 GB.
Git LFS on GitHub Free includes 10 GiB of storage and 10 GiB of bandwidth per month.
All storage findings are report only.

## Running locally (a person or an agent)

```
pip install -r requirements.txt
export MAINT_TOKEN=...            # or GITHUB_TOKEN; on a Mac with gh: export MAINT_TOKEN=$(gh auth token)
python maintain.py --mode dry-run --no-state
python maintain.py --check-policy
python -m pytest -q
```

`--no-state` keeps a local experiment from touching `state/`. `--only name1,name2`
limits the run. `--inventory-file reports/latest_inventory.json` replays the last
inventory without calling GitHub (dry run only, since the inventory may be stale).

## Layout

```
retention.yml                  the policy; the only file you need to edit
maintain.py                    the engine
.github/workflows/maintenance.yml   schedule + manual runs
.github/workflows/ci.yml       tests and policy validation on every push
reports/                       one report per run, plus latest.md / latest.json / latest_inventory.json
state/flags.json               what was flagged and when (flag first)
state/sizes.json               repository sizes per run, for growth checks
state/engine_pushes.json       the engine's own tag pushes, so they do not count as activity
tests/test_rules.py            the rules, pinned
docs/TOKEN_SETUP.md            creating and storing MAINT_TOKEN
docs/UNDO.md                   reversing each kind of action
AGENTS.md / CLAUDE.md          instructions for ChatGPT, Claude and other agents
```
