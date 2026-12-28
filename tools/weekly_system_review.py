#!/usr/bin/env python3
"""Open the weekly system review issue and hand it to GitHub Copilot.

Katherine, 2026-12-28: "how can we set up co-pilot to automate the system project
manager - that is its looking for errors, ways to be more efficient or cost cutting,
anything else it notices", then "Draft it as designed".

The scheduled workflow .github/workflows/weekly-system-review.yml runs this script
every Sunday morning. It does the fixed part of the job, so the AI does only the
judgment (her December 1 design: scripts for fixed jobs, agents for judgment):

1. It gathers facts from the public repositories with the workflow's own read-only
   token: failed and skipped workflow runs in the last 7 days, open pull requests
   with their age and conflict state, and System Hub issues with no change in 14 days.
2. If last week's review issue is still open, it writes one ledger line there and
   stops, so no second Copilot session starts and no AI credits are spent.
3. Otherwise it opens this week's System Hub issue, with the facts in its body, and
   assigns it to Copilot with Katherine's token (COPILOT_ASSIGN_TOKEN). Copilot then
   follows skills/project-manager/weekly-system-review.md and answers in a draft
   pull request.

Without --publish the script prints the issue it would open and changes nothing.
It never reads private repositories, school systems or student records.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

EASTERN = ZoneInfo("America/New_York")
TITLE_PREFIX = "Weekly system review"
COPILOT = "copilot-swe-agent[bot]"
PUBLIC_REPOS = ("kvond/ai-operations", "kvond/school-skills")
PROBLEM_CONCLUSIONS = {"failure", "cancelled", "timed_out", "startup_failure", "action_required"}
STALE_PR_DAYS = 7
STALE_ISSUE_DAYS = 14
LABELS = ["status: in progress", "loop 3: maintain and improve"]
CHECKLIST = "skills/project-manager/weekly-system-review.md"
LEDGER_NAME = "weekly-system-review workflow"


def gh_json(path: str, token: str | None = None) -> object:
    env = dict(os.environ)
    if token:
        env["GH_TOKEN"] = token
    out = subprocess.check_output(
        ["gh", "api", "-H", "Accept: application/vnd.github+json",
         "-H", "X-GitHub-Api-Version: 2022-11-28", path],
        text=True, env=env)
    return json.loads(out)


def gh_post(path: str, payload: dict, token: str) -> dict:
    env = dict(os.environ, GH_TOKEN=token)
    out = subprocess.check_output(
        ["gh", "api", "--method", "POST", "-H", "Accept: application/vnd.github+json",
         "-H", "X-GitHub-Api-Version: 2022-11-28", path, "--input", "-"],
        text=True, env=env, input=json.dumps(payload))
    return json.loads(out)


def parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def days_since(value: str, now: datetime) -> int:
    return (now - parse_time(value)).days


# ---------- Facts (pure functions, tested offline) ----------

def run_facts(repo: str, runs: list[dict], now: datetime) -> tuple[list[str], int]:
    """Return lines for problem runs in the last 7 days, and the count of skipped runs."""
    since = now - timedelta(days=7)
    lines, skipped = [], 0
    for run in runs:
        if parse_time(run["created_at"]) < since:
            continue
        conclusion = run.get("conclusion") or ""
        if conclusion == "skipped":
            skipped += 1
        elif conclusion in PROBLEM_CONCLUSIONS:
            day = parse_time(run["created_at"]).astimezone(EASTERN).strftime("%b %-d")
            lines.append(f"- {repo} · {run.get('name') or 'workflow'} · {conclusion} · {day} · {run['html_url']}")
    return lines, skipped


def pr_facts(repo: str, pulls: list[dict], now: datetime) -> list[str]:
    lines = []
    for pr in pulls:
        age = days_since(pr["created_at"], now)
        quiet = days_since(pr["updated_at"], now)
        state = pr.get("mergeable_state") or "unknown"
        flags = []
        if state == "dirty":
            flags.append("conflicts with main")
        if quiet >= STALE_PR_DAYS:
            flags.append(f"no change in {quiet} days")
        if pr.get("draft"):
            flags.append("draft")
        flag_text = "; ".join(flags) if flags else "nothing flagged"
        lines.append(f"- {repo} #{pr['number']} {pr['title']} · open {age} days · {flag_text} · {pr['html_url']}")
    return lines


def quiet_issue_facts(issues: list[dict], now: datetime) -> list[str]:
    lines = []
    for issue in issues:
        if "pull_request" in issue:
            continue
        names = [label["name"] for label in issue.get("labels", [])]
        if "system hub page" in names or issue["title"].startswith(TITLE_PREFIX):
            continue
        quiet = days_since(issue["updated_at"], now)
        if quiet >= STALE_ISSUE_DAYS:
            status = next((n for n in names if n.startswith("status:")), "no status label")
            lines.append(f"- #{issue['number']} {issue['title']} · {status} · no change in {quiet} days")
    return lines


def previous_open_review(issues: list[dict]) -> dict | None:
    for issue in issues:
        if "pull_request" not in issue and issue["title"].startswith(TITLE_PREFIX):
            return issue
    return None


def issue_title(now: datetime) -> str:
    day = now.astimezone(EASTERN)
    return f"{TITLE_PREFIX}, {day.strftime('%B')} {day.day}, {day.year}"


def issue_body(repository: str, facts: dict, now: datetime) -> str:
    day = now.astimezone(EASTERN).strftime("%Y-%m-%d")

    def section(lines: list[str], empty: str) -> str:
        return "\n".join(lines) if lines else empty

    return f"""### Outcome
Katherine, 2026-12-28: "looking for errors, ways to be more efficient or cost cutting, anything else it notices". This week's review is done when its report is written in her order and every proposed fix is a draft pull request that waits for review.

### What to do
Copilot, or any AI that takes this issue: follow [{CHECKLIST}](https://github.com/{repository}/blob/main/{CHECKLIST}) on `main`. Report only. Put the report in your pull request description. Change no schedule, workflow, secret or setting, and merge nothing.

### Related
- [Weekly review checklist](https://github.com/{repository}/blob/main/{CHECKLIST})
- [System Map](https://github.com/{repository}/blob/main/SYSTEM_MAP.md)
- [Project Manager skill](https://github.com/{repository}/blob/main/skills/project-manager/SKILL.md)
- Weekly maintenance baseline backlog: the open issue with that title in this repository.

### Owner
GitHub Copilot drafts the report. The Sunday night weekly review in the overnight review reads it, writes the ledger line and closes this issue.

### Source
The weekly-system-review workflow, {day}. Katherine's ask of 2026-12-28 and her pick "Draft it as designed".

### Facts the timer gathered
Public repositories only ({", ".join(PUBLIC_REPOS)}). Private repositories were not read.

**Failed or stopped workflow runs, last 7 days**
{section(facts["runs"], "- None.")}

Skipped runs, last 7 days: {facts["skipped"]}.

**Open pull requests**
{section(facts["pulls"], "- None.")}

**System Hub issues with no change in {STALE_ISSUE_DAYS} days or more**
{section(facts["quiet"], "- None.")}
"""


CUSTOM_INSTRUCTIONS = (
    "Follow skills/project-manager/weekly-system-review.md on main and nothing else. "
    "Report only: write the report in the pull request description in Katherine's order "
    "(her ask, then Done, In progress, Waiting on you). Make a file change only for a small, "
    "clearly correct fix the checklist allows. Never change .github, schedules, secrets or "
    "settings, never merge, and never write student names or other student data."
)


def ledger_line(now: datetime, text: str) -> str:
    return f"{now.astimezone(EASTERN).strftime('%Y-%m-%d')} · {LEDGER_NAME} · {text}"


# ---------- Wiring ----------

def gather(now: datetime) -> dict:
    runs, skipped, pulls = [], 0, []
    for repo in PUBLIC_REPOS:
        data = gh_json(f"repos/{repo}/actions/runs?per_page=100")
        lines, count = run_facts(repo, data.get("workflow_runs", []), now)
        runs += lines
        skipped += count
        listed = gh_json(f"repos/{repo}/pulls?state=open&per_page=100")
        detailed = [gh_json(f"repos/{repo}/pulls/{pr['number']}") for pr in listed]
        pulls += pr_facts(repo, detailed, now)
    return {"runs": runs, "skipped": skipped, "pulls": pulls}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "kvond/ai-operations"))
    parser.add_argument("--publish", action="store_true",
                        help="open the issue and assign it to Copilot; without it, print only")
    args = parser.parse_args()
    now = datetime.now(timezone.utc)

    open_issues = gh_json(f"repos/{args.repo}/issues?state=open&per_page=100")
    previous = previous_open_review(open_issues)
    if previous:
        note = ledger_line(now, (
            f"This week's review was not started, because #{previous['number']} is still open. "
            "Now: close it after its report is read; the next Sunday run then starts a new one. "
            "Next: the Sunday night weekly review."))
        print(note)
        if args.publish:
            gh_post(f"repos/{args.repo}/issues/{previous['number']}/comments",
                    {"body": note}, os.environ["COPILOT_ASSIGN_TOKEN"])
        return 0

    facts = gather(now)
    facts["quiet"] = quiet_issue_facts(open_issues, now)
    title, body = issue_title(now), issue_body(args.repo, facts, now)
    if not args.publish:
        print(f"# {title}\n\n{body}")
        return 0

    token = os.environ.get("COPILOT_ASSIGN_TOKEN", "")
    if not token:
        print("COPILOT_ASSIGN_TOKEN is not set. Katherine adds it once; see "
              "skills/project-manager/weekly-system-review.md, Setup.", file=sys.stderr)
        return 1
    assignment = {"target_repo": args.repo, "base_branch": "main",
                  "custom_instructions": CUSTOM_INSTRUCTIONS}
    model = os.environ.get("COPILOT_REVIEW_MODEL", "").strip()
    if model:
        assignment["model"] = model
    issue = gh_post(f"repos/{args.repo}/issues", {
        "title": title, "body": body, "labels": LABELS,
        "assignees": [COPILOT], "agent_assignment": assignment}, token)
    assignees = [a["login"] for a in issue.get("assignees", [])]
    note = ledger_line(now, (
        f"Opened this week's review and assigned it to GitHub Copilot. "
        "Now: in progress; Copilot answers in a draft pull request. "
        "Next: the Sunday night weekly review reads the report and closes this issue."))
    gh_post(f"repos/{args.repo}/issues/{issue['number']}/comments", {"body": note}, token)
    print(issue["html_url"])
    if COPILOT not in assignees and "Copilot" not in assignees:
        print(f"Copilot was not assigned (assignees: {assignees}). Check that the Copilot cloud "
              "agent is on for this repository and that the token has the permissions in the "
              "checklist's Setup.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
