#!/usr/bin/env python3
"""Append new scanner findings to the single GitHub maintenance backlog."""

import os
import re
import subprocess
from pathlib import Path

MARKER = re.compile(
    r"<!-- maintenance:([a-f0-9]{64}) -->\n.*?<!-- /maintenance -->",
    re.DOTALL,
)
TITLE = "Weekly maintenance baseline backlog"
MAX_BODY_BYTES = 60_000


def merge_backlog(existing: str, report: str) -> str:
    known = {match.group(1) for match in MARKER.finditer(existing)}
    new_blocks = []
    for match in MARKER.finditer(report):
        if match.group(1) not in known:
            new_blocks.append(match.group(0))
            known.add(match.group(1))
    if not existing:
        existing = (
            "# Weekly maintenance baseline backlog\n\n"
            "Owner: repository maintainers. Review and resolve findings explicitly; "
            "the automated scan only adds new findings and does not erase existing work.\n"
        )
    merged = existing.rstrip() + ("\n\n" + "\n\n".join(new_blocks) if new_blocks else "") + "\n"
    if len(merged.encode("utf-8")) > MAX_BODY_BYTES:
        raise ValueError("Backlog exceeds safe issue size; retain and archive resolved work before retrying")
    return merged


def gh(*arguments: str) -> str:
    return subprocess.check_output(["gh", *arguments], text=True)


def main() -> None:
    import json

    repository = os.environ["REPOSITORY"]
    report = Path(os.environ["REPORT_PATH"]).read_text(encoding="utf-8")
    pages = json.loads(gh("api", "--paginate", "--slurp",
                          f"repos/{repository}/issues?state=all&per_page=100"))
    matches = [
        issue for page in pages for issue in page
        if "pull_request" not in issue and issue["title"] == TITLE
    ]
    if len(matches) > 1:
        raise SystemExit(f"Expected at most one backlog issue; found {len(matches)}")
    if matches and matches[0]["state"] != "open":
        raise SystemExit("The existing backlog is closed; an owner must reconcile it before another run")
    number = str(matches[0]["number"]) if matches else None
    existing = gh("issue", "view", number, "--repo", repository, "--json", "body", "--jq", ".body") if number else ""
    merged = merge_backlog(existing, report)
    if merged.rstrip() == existing.rstrip():
        return
    report_path = Path(os.environ["RUNNER_TEMP"]) / "maintenance-backlog.md"
    report_path.write_text(merged, encoding="utf-8")
    if number:
        subprocess.run(["gh", "issue", "edit", number, "--repo", repository, "--body-file", str(report_path)], check=True)
    else:
        subprocess.run(["gh", "issue", "create", "--repo", repository, "--title", TITLE, "--body-file", str(report_path)], check=True)


if __name__ == "__main__":
    main()
