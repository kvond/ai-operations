#!/usr/bin/env python3
"""Deterministic, read-only baseline checks for the public school-system repos."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

GITHUB_HOSTS = {"github.com", "www.github.com"}
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)\s]+)(?:\s+[^)]*)?\)")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$")
RETIRED_REPOSITORIES = ("kvond/optimized-system",)
REQUIRED_JOB_FIELDS = (
    "owner_role",
    "trigger",
    "completion_evidence",
    "outputs",
    "receipt_location",
    "skill_urls",
)
EXCLUDED_DIRS = {".git", ".venv", "node_modules", "__pycache__"}


def _markdown_files(root: Path) -> list[Path]:
    return sorted(
        path
        for path in root.rglob("*.md")
        if not any(part in EXCLUDED_DIRS for part in path.parts)
    )


def _slug(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-").strip("-")


def _anchors(path: Path) -> set[str]:
    headings: set[str] = set()
    counts: dict[str, int] = {}
    text = path.read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines():
        for explicit in re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)', line, re.I):
            headings.add(explicit)
        match = HEADING.match(line)
        if not match:
            continue
        slug = _slug(match.group(1))
        suffix = counts.get(slug, 0)
        counts[slug] = suffix + 1
        headings.add(slug if suffix == 0 else f"{slug}-{suffix}")
    return headings


def _github_target(url: str, roots: dict[str, Path]) -> tuple[Path, str] | None:
    parts = urlsplit(url)
    if parts.hostname not in GITHUB_HOSTS:
        return None
    segments = [unquote(segment) for segment in parts.path.split("/") if segment]
    if len(segments) < 2:
        return None
    repository = "/".join(segments[:2]).lower()
    root = roots.get(repository)
    if root is None or len(segments) < 4 or segments[2] not in {"blob", "tree"}:
        return None
    return root.joinpath(*segments[4:]), unquote(parts.fragment)


def _resolve_link(
    source: Path, raw_target: str, roots: dict[str, Path], current_root: Path
) -> tuple[Path, str] | None:
    target = raw_target.strip().strip("<>")
    if target.startswith("["):
        return None
    parts = urlsplit(target)
    if parts.scheme in {"http", "https", "mailto", "tel"}:
        return _github_target(target, roots)
    if parts.scheme or parts.netloc:
        return None
    decoded_path = unquote(parts.path)
    if decoded_path.startswith("/"):
        target_path = (current_root / decoded_path.lstrip("/")).resolve()
    else:
        target_path = (source.parent / decoded_path).resolve() if decoded_path else source
    return target_path, unquote(parts.fragment)


def _resolve_directory(path: Path) -> Path | None:
    if path.is_file():
        return path
    if path.is_dir():
        for name in ("README.md", "index.md", "INDEX.md"):
            candidate = path / name
            if candidate.is_file():
                return candidate
    return None


def scan_markdown_links(roots: dict[str, Path]) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    for repository, root in roots.items():
        for source in _markdown_files(root):
            text = source.read_text(encoding="utf-8", errors="replace")
            for match in MARKDOWN_LINK.finditer(text):
                resolved = _resolve_link(source, match.group(1), roots, root)
                if resolved is None:
                    continue
                destination, fragment = resolved
                try:
                    destination.relative_to(root)
                except ValueError:
                    # Cross-repository links are checked against their own root.
                    if not any(destination.is_relative_to(other) for other in roots.values()):
                        continue
                target_file = _resolve_directory(destination)
                if target_file is None:
                    if destination.is_dir() and not fragment:
                        continue
                    findings.append(
                        {
                            "category": "broken_local_link",
                            "repository": repository,
                            "path": source.relative_to(root).as_posix(),
                            "detail": f"Target does not exist: {match.group(1).strip('<>')}",
                        }
                    )
                    continue
                if fragment and fragment not in _anchors(target_file):
                    target_root = next(
                        (
                            other_root
                            for other_root in roots.values()
                            if target_file == other_root or target_file.is_relative_to(other_root)
                        ),
                        root,
                    )
                    findings.append(
                        {
                            "category": "broken_local_anchor",
                            "repository": repository,
                            "path": source.relative_to(root).as_posix(),
                            "detail": f"Anchor #{fragment} not found in {target_file.relative_to(target_root).as_posix()}",
                        }
                    )
    return findings


def scan_schedule_contract(
    schedule_path: Path, roots: dict[str, Path]
) -> list[dict[str, str]]:
    findings = []

    def invalid(detail: str) -> None:
        findings.append(
            {
                "category": "invalid_schedule_contract",
                "repository": "kvond/ai-operations",
                "path": "schedule/school-schedule.json",
                "detail": detail,
            }
        )

    try:
        schedule = json.loads(schedule_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        invalid(f"Cannot read schedule JSON: {type(error).__name__}")
        return findings
    if not isinstance(schedule, dict) or not isinstance(schedule.get("jobs"), list):
        invalid("Schedule must have a jobs array")
        return findings
    for index, job in enumerate(schedule["jobs"]):
        if not isinstance(job, dict):
            invalid(f"Job at index {index} must be an object")
            continue
        job_id = job.get("id")
        if not isinstance(job_id, str) or not job_id.strip():
            invalid(f"Job at index {index} must have a nonempty string id")
            job_id = f"<job at index {index}>"
        for field in REQUIRED_JOB_FIELDS:
            value = job.get(field)
            if value is None or value == "" or value == [] or value == {}:
                findings.append(
                    {
                        "category": "incomplete_job_contract",
                        "repository": "kvond/ai-operations",
                        "path": "schedule/school-schedule.json",
                        "detail": f"{job_id} has no {field}",
                    }
                )
        trigger = job.get("trigger")
        if trigger is not None and not isinstance(trigger, dict):
            invalid(f"{job_id} trigger must be an object")
        for field in ("owner_role", "receipt_location"):
            if field in job and not isinstance(job[field], str):
                invalid(f"{job_id} {field} must be a string")
        for field in ("completion_evidence", "outputs", "skill_urls"):
            if field in job and not isinstance(job[field], list):
                invalid(f"{job_id} {field} must be an array")
        for field in ("completion_evidence", "outputs"):
            if isinstance(job.get(field), list) and any(
                not isinstance(item, str) or not item.strip() for item in job[field]
            ):
                invalid(f"{job_id} {field} entries must be nonempty strings")
        skills = job.get("skill_urls", [])
        if not isinstance(skills, list):
            continue
        for skill in skills:
            if not isinstance(skill, dict) or not isinstance(skill.get("url"), str) or not skill["url"].strip():
                invalid(f"{job_id} skill entries must contain a URL")
                continue
            url = skill["url"]
            parsed = _github_target(url, roots)
            if parsed is not None:
                target, _ = parsed
                if not target.exists():
                    findings.append(
                        {
                            "category": "missing_job_skill",
                            "repository": "kvond/ai-operations",
                            "path": "schedule/school-schedule.json",
                            "detail": f"{job_id} links to missing skill file: {url}",
                        }
                    )
    return findings


def scan_retired_references(roots: dict[str, Path]) -> list[dict[str, str]]:
    findings = []
    active_roots = ("AGENTS.md", "OPERATING_MAP.md", "SYSTEM_INDEX.md", "SYSTEM_MAP.md", "schedule", "skills", "docs")
    for repository, root in roots.items():
        if repository != "kvond/ai-operations":
            continue
        for path in _markdown_files(root):
            relative = path.relative_to(root).as_posix()
            if relative == "docs/weekly-maintenance-baseline.md":
                continue
            if not any(relative == item or relative.startswith(item + "/") for item in active_roots):
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for retired in RETIRED_REPOSITORIES:
                if retired in text:
                    findings.append(
                        {
                            "category": "retired_repository_reference_review",
                            "repository": repository,
                            "path": relative,
                            "detail": f"Contains {retired}; may be historical and needs owner interpretation.",
                        }
                    )
    return findings


def fetch_action_runs(repository: str, days: int = 30) -> tuple[list[dict[str, str]], str | None]:
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    findings = []
    for page in range(1, 101):
        endpoint = f"https://api.github.com/repos/{repository}/actions/runs?branch=main&per_page=100&page={page}"
        request = Request(endpoint, headers={"Accept": "application/vnd.github+json", "User-Agent": "school-maintenance-baseline"})
        try:
            with urlopen(request, timeout=20) as response:
                runs = json.load(response)["workflow_runs"]
        except (HTTPError, URLError, TimeoutError, ValueError, KeyError) as error:
            return findings, f"Could not read public Actions metadata for {repository}: {error}"
        for run in runs:
            created = datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))
            if created < cutoff or run.get("head_branch") != "main":
                continue
            conclusion = run.get("conclusion")
            if conclusion in {"failure", "timed_out", "action_required"}:
                findings.append(
                    {
                        "category": "github_actions_run_needs_review",
                        "repository": repository,
                        "path": run.get("html_url", ""),
                        "detail": f"{run.get('name', 'workflow')} run on main concluded {conclusion} ({run['created_at']}).",
                    }
                )
        if len(runs) < 100 or any(datetime.fromisoformat(run["created_at"].replace("Z", "+00:00")) < cutoff for run in runs):
            return findings, None
    return findings, f"Could not read public Actions metadata for {repository}: pagination limit reached"


def collect_findings(root: Path, school_skills_root: Path) -> tuple[list[dict[str, str]], list[str]]:
    roots = {
        "kvond/ai-operations": root.resolve(),
        "kvond/school-skills": school_skills_root.resolve(),
    }
    findings = scan_markdown_links(roots)
    findings.extend(scan_schedule_contract(root / "schedule" / "school-schedule.json", roots))
    findings.extend(scan_retired_references(roots))
    unknowns = [
        "Private lesson-host and school-workflow-hub content, Actions runs, receipts, and release state are outside this public-only scan.",
        "Schoology/Grading Checklist receipts and actual saved triggers are private runtime evidence and were not accessed.",
        "Dependency freshness, skipped test details, and whether a skill is used at runtime need further registry or owner evidence.",
        "Retired-repository references are candidates for review, not automatically treated as broken links.",
        "Cancelled workflow runs are not classified as failures without owner context.",
        "Pull-request branch runs are not checked by this main-branch baseline.",
    ]
    for repository in roots:
        run_findings, error = fetch_action_runs(repository)
        findings.extend(run_findings)
        if error:
            unknowns.append(error)
    return findings, unknowns


def render_markdown(findings: list[dict[str, str]], unknowns: list[str]) -> str:
    lines = [
        "# Weekly maintenance baseline",
        "",
        f"Generated: {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
        "",
        "Scope: public `kvond/ai-operations` and public `kvond/school-skills`; deterministic checks only.",
        "This report contains paths, check results and public GitHub run links only. It contains no school records.",
        "",
        "## Findings",
        "",
    ]
    if not findings:
        lines.append("No deterministic findings in the checks that ran.")
    else:
        for finding in findings:
            identity = "\0".join(finding[key] for key in ("category", "repository", "path", "detail"))
            marker = hashlib.sha256(identity.encode("utf-8")).hexdigest()
            lines.append(f"<!-- maintenance:{marker} -->")
            if finding["category"] == "github_actions_run_needs_review":
                location = f"[Actions run]({finding['path']})"
            else:
                location = f"`{finding['repository']}/{finding['path']}`"
            lines.append(f"- [ ] **{finding['category']}** — {location}: {finding['detail']}")
            owner = f"{finding['repository']} maintainer"
            if finding["category"] == "github_actions_run_needs_review":
                next_action = "Inspect the run and its checks; obtain any required approval, then rerun only if the failure remains relevant."
                verification = "The same workflow completes successfully on the intended head."
            elif finding["category"] == "retired_repository_reference_review":
                next_action = "Confirm whether the reference is historical; update only if it routes current work incorrectly."
                verification = "The source points to the maintained destination, or is clearly marked historical."
            elif finding["category"] == "broken_local_anchor":
                next_action = "Check the target heading and correct the link in a reviewed repository batch."
                verification = "The link scanner resolves the target anchor."
            elif finding["category"] == "broken_local_link":
                next_action = "Confirm the intended target and repair the reference in a reviewed repository batch."
                verification = "The link scanner resolves the target file."
            else:
                next_action = "Repair the job-to-skill or schedule contract in a reviewed repository batch."
                verification = "Schedule validation and the link scanner pass."
            lines.extend(
                [
                    f"  - Owner: {owner} (unassigned).",
                    f"  - Next: {next_action}",
                    f"  - Verify: {verification}",
                ]
            )
            lines.append("<!-- /maintenance -->")
    lines.extend(["", "## Not verified by this run", ""])
    for unknown in unknowns:
        marker = hashlib.sha256(("scope\0" + unknown).encode("utf-8")).hexdigest()
        lines.extend(
            [
                f"<!-- maintenance:{marker} -->",
                f"- [ ] {unknown}",
                "  - Owner: the authorized repository or workflow owner.",
                "  - Next: use an approved private read path or registry check; do not widen this workflow's access.",
                "  - Verify: record the source readback or dependency/test evidence in the authorized destination.",
                "<!-- /maintenance -->",
            ]
        )
    lines.extend(
        [
            "",
            "## Handoff",
            "",
            "The repository maintainer owns interpretation and repairs. Fixes require tests and independent review in one PR per affected repository; this workflow does not create PRs, change schedules, or write to school systems.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--school-skills-root", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not args.repo_root.is_dir() or not args.school_skills_root.is_dir():
        parser.error("both repository roots must exist")
    findings, unknowns = collect_findings(args.repo_root, args.school_skills_root)
    report = render_markdown(findings, unknowns)
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    else:
        sys.stdout.write(report)
    print(f"Baseline checks completed: {len(findings)} finding(s); {len(unknowns)} scope limit(s).", file=sys.stderr)
    incomplete = any(item.startswith("Could not read public Actions metadata") for item in unknowns)
    invalid_schedule = any(item["category"] == "invalid_schedule_contract" for item in findings)
    return 2 if incomplete or invalid_schedule else 0


if __name__ == "__main__":
    raise SystemExit(main())
