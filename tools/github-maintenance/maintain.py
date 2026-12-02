#!/usr/bin/env python3
"""
maintain.py — safe maintenance for a personal GitHub account.

Reads retention.yml, inventories the account, classifies items, and then either
reports (dry-run), performs reversible actions (archive), or performs the explicitly
permitted deletions of Actions leftovers (enforce). Every run writes a Markdown report
and a JSON copy of its findings to reports/, and remembers what it flagged in
state/flags.json so that nothing is acted on the first time it is seen.

Structural guarantees, independent of the policy file:
  * In dry-run the HTTP client refuses every non-GET call (RefusedWrite).
  * Repositories are never deleted. There is no code path for it.
  * The schedule always runs dry-run; enforce is refused when GITHUB_EVENT_NAME is
    "schedule" and otherwise requires --confirm ENFORCE plus a separate credential
    (MAINT_TOKEN_ENFORCE), which is the only token that may carry Actions: write.
  * Deletions exist only for workflow runs, artifacts and caches.
  * A saved inventory (--inventory-file) can only be replayed in dry-run.
  * A branch is removed only after re-reading its tip and finding it unchanged.
  * Reports are refused if the host repository is public (they name private repos).

Usage (see README.md):
  python maintain.py --mode dry-run
  python maintain.py --mode archive
  python maintain.py --mode enforce --confirm ENFORCE
  python maintain.py --check-policy
Tokens: MAINT_TOKEN (else GITHUB_TOKEN, else GH_TOKEN) for dry-run and archive;
        MAINT_TOKEN_ENFORCE for enforce.
"""
from __future__ import annotations

import argparse
import datetime as dt
import fnmatch
import json
import os
import re
import sys
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterator
from urllib.parse import quote

try:
    import requests
    import yaml
except ImportError as exc:  # pragma: no cover
    sys.exit(f"missing dependency: {exc}. Run: pip install -r requirements.txt")

API = "https://api.github.com"
MODES = ("dry-run", "archive", "enforce")
MB = 1024 * 1024
COMMENT_LIMIT = 60000  # bytes; GitHub allows 65536 characters per comment

# Which proposals each mode may carry out. Everything else is reported only.
ACTIONABLE = {
    "dry-run": frozenset(),
    "archive": frozenset({"archive", "tag_then_remove", "label_stale", "close", "move"}),
    "enforce": frozenset({"delete"}),   # the deletion run; reversible actions belong to archive mode
}
# Proposals that must have been visible in an earlier report, unchanged, before they are performed.
GRACE_APPLIES_TO = frozenset({"archive", "tag_then_remove", "close", "move"})
REVERSIBLE = frozenset({"archive", "tag_then_remove", "label_stale", "close", "move"})

DEFAULT_POLICY: dict[str, Any] = {
    "version": 1,
    "owner": "",
    "host_repo": "",
    "safety": {
        "grace_days": 14,
        "max_actions_per_run": 20,
        "max_repo_archives_per_run": 3,
        "max_labels_per_run": 20,
        "max_deletions_per_run": 200,
        "protected_repos": [],
        "protected_branches": ["main", "master", "release/*", "archive/*"],
        "keep_labels": ["keep", "pinned"],
    },
    "repositories": {
        "stale_after_days": 180,
        "count_clones_as_activity": True,
        "include_forks": False,
        "proposal": "archive",
    },
    "branches": {
        "enabled": True,
        "stale_after_days": 90,
        "merged_only": True,
        "max_branches_checked_per_repo": 50,
    },
    "issues_and_prs": {
        "enabled": True,
        "stale_after_days": 90,
        "warn_label": "stale",
        "close_after_warn_days": 30,
        "close_pull_requests": True,
    },
    "actions_cleanup": {
        "workflow_runs": {"delete": True, "keep_days": 90, "keep_last_n_per_workflow": 10},
        "artifacts": {"delete": True, "keep_days": 14},
        "caches": {"delete": True, "keep_days": 7},
    },
    "storage": {
        "warn_repo_mb": 500,
        "alert_repo_mb": 1000,
        "warn_account_mb": 2000,
        "warn_growth_mb_per_month": 100,
        "actions_storage_included_mb": 500,
        "large_file_mb": 50,
        "flag_extensions": [],
        "flag_extension_min_mb": 5,
    },
    "visibility": {"public_allowed": []},
    "path_rules": [],
}


# --------------------------------------------------------------------------- helpers

def parse_ts(value: str | None) -> dt.datetime | None:
    """GitHub timestamps look like 2026-09-15T02:12:30Z."""
    if not value:
        return None
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00"))


def days_since(value: str | None, today: dt.date) -> int | None:
    ts = parse_ts(value)
    if ts is None:
        return None
    return (today - ts.date()).days


def deep_merge(base: dict, override: dict) -> dict:
    out = dict(base)
    for key, val in (override or {}).items():
        if isinstance(val, dict) and isinstance(out.get(key), dict):
            out[key] = deep_merge(out[key], val)
        elif val is None and key in out:
            continue  # an empty YAML key keeps the default rather than becoming null
        else:
            out[key] = val
    return out


def short_name(full_name: str) -> str:
    return full_name.split("/", 1)[1] if "/" in full_name else full_name


def key_repo(key: str) -> str:
    """'branch:kvond/x:feature' -> 'kvond/x'; 'issue:kvond/x#12' -> 'kvond/x'."""
    rest = key.split(":", 1)[1] if ":" in key else key
    return re.split(r"[:#]", rest, maxsplit=1)[0]


def cell(text: Any) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def fmt_mb(n_bytes: float | None) -> str:
    if n_bytes is None:
        return "n/a"
    return f"{n_bytes / MB:.1f} MB"


def matches_any(name: str, patterns: list[str]) -> bool:
    """Branch-name patterns; '*' may cross '/' here (release/* matches release/1.0)."""
    return any(fnmatch.fnmatchcase(name, p) for p in patterns or [])


def path_glob_match(path: str, pattern: str) -> bool:
    """File-path patterns: '*' stays inside one directory level, '**' crosses levels."""
    regex = ""
    i = 0
    while i < len(pattern):
        c = pattern[i]
        if c == "*":
            if pattern[i:i + 2] == "**":
                regex += ".*"
                i += 2
                continue
            regex += "[^/]*"
        elif c == "?":
            regex += "[^/]"
        else:
            regex += re.escape(c)
        i += 1
    return re.fullmatch(regex, path) is not None


def ref_path(name: str) -> str:
    return quote(name, safe="/")


def truncate_utf8(text: str, limit: int) -> str:
    data = text.encode("utf-8")
    if len(data) <= limit:
        return text
    return data[:limit].decode("utf-8", errors="ignore") + "\n\n_(truncated; the full report is in reports/)_\n"


# --------------------------------------------------------------------------- policy

def load_policy(path: str | Path) -> dict:
    with open(path, encoding="utf-8") as fh:
        raw = yaml.safe_load(fh) or {}
    pol = deep_merge(DEFAULT_POLICY, raw)
    for section in ("safety", "repositories", "branches", "issues_and_prs", "actions_cleanup", "storage", "visibility"):
        if not isinstance(pol.get(section), dict):
            pol[section] = dict(DEFAULT_POLICY[section])
    for key in ("protected_repos", "protected_branches", "keep_labels"):
        if not isinstance(pol["safety"].get(key), list):
            pol["safety"][key] = list(DEFAULT_POLICY["safety"][key])
    if not isinstance(pol["visibility"].get("public_allowed"), list):
        pol["visibility"]["public_allowed"] = []
    if not isinstance(pol["storage"].get("flag_extensions"), list):
        pol["storage"]["flag_extensions"] = []
    if not isinstance(pol.get("path_rules"), list):
        pol["path_rules"] = []
    return pol


def validate_policy(pol: dict) -> list[str]:
    """Return a list of problems; empty means the policy is usable."""
    problems: list[str] = []
    if not pol.get("owner"):
        problems.append("owner is required")
    if not pol.get("host_repo") or "/" not in str(pol["host_repo"]):
        problems.append("host_repo must look like owner/name")
    s = pol["safety"]
    for key in ("grace_days", "max_actions_per_run", "max_repo_archives_per_run", "max_labels_per_run", "max_deletions_per_run"):
        if not isinstance(s.get(key), int) or isinstance(s.get(key), bool) or s[key] < 0:
            problems.append(f"safety.{key} must be a non-negative integer")
    if "scheduled_mode" in s and s["scheduled_mode"] != "dry-run":
        problems.append("safety.scheduled_mode: the schedule always runs dry-run; this key cannot change that")
    if pol["repositories"].get("proposal") not in ("archive", "report"):
        problems.append("repositories.proposal must be archive or report")
    for section in ("repositories", "branches", "issues_and_prs"):
        v = pol[section].get("stale_after_days")
        if not isinstance(v, int) or isinstance(v, bool) or v < 1:
            problems.append(f"{section}.stale_after_days must be a positive integer")
    for name, rule in pol["actions_cleanup"].items():
        if not isinstance(rule, dict) or not isinstance(rule.get("keep_days"), int) or rule["keep_days"] < 1:
            problems.append(f"actions_cleanup.{name}.keep_days must be a positive integer")
    for i, rule in enumerate(pol.get("path_rules") or []):
        if not isinstance(rule, dict):
            problems.append(f"path_rules[{i}] must be a mapping")
            continue
        for key in ("repo", "match", "older_than_days", "move_to"):
            if key not in rule:
                problems.append(f"path_rules[{i}] is missing {key}")
        if not isinstance(rule.get("older_than_days"), int) or rule.get("older_than_days", 0) < 1:
            problems.append(f"path_rules[{i}].older_than_days must be a positive integer")
        if rule.get("age_by", "filename") not in ("filename", "commit"):
            problems.append(f"path_rules[{i}].age_by must be filename or commit")
    return problems


# --------------------------------------------------------------------------- GitHub client

class RefusedWrite(RuntimeError):
    """Raised when a write is attempted while the client is read-only."""


class GitHub:
    MAX_TOTAL_SLEEP = 600  # seconds per run spent waiting on rate limits

    def __init__(self, token: str | None, read_only: bool):
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "github-maintenance/1.0",
        })
        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"
        self.read_only = read_only
        self.calls = 0
        self.slept = 0
        self.writes: list[str] = []

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        method = method.upper()
        if self.read_only and method != "GET":
            raise RefusedWrite(f"{method} {path} refused: engine is read-only in this mode")
        url = path if path.startswith("http") else API + path
        response = None
        for attempt in range(4):
            response = self.session.request(method, url, timeout=60, **kwargs)
            self.calls += 1
            if response.status_code in (403, 429):
                retry_after = response.headers.get("Retry-After")
                remaining = response.headers.get("X-RateLimit-Remaining")
                wait = 0
                if retry_after and retry_after.isdigit():
                    wait = int(retry_after)
                elif remaining == "0":
                    wait = int(response.headers.get("X-RateLimit-Reset", "0")) - int(time.time())
                if wait > 0 and self.slept + wait <= self.MAX_TOTAL_SLEEP:
                    time.sleep(min(max(wait, 5), 300))
                    self.slept += wait
                    continue
                break
            if response.status_code >= 500 and method in ("GET", "PATCH", "PUT", "DELETE"):
                time.sleep(3 * (attempt + 1))
                continue
            break
        if method != "GET":
            self.writes.append(f"{method} {path} -> {response.status_code}")
        return response

    def get(self, path: str, params: dict | None = None, tolerate: tuple[int, ...] = ()) -> Any:
        r = self.request("GET", path, params=params)
        if r.status_code == 200:
            return r.json()
        if r.status_code in tolerate:
            return None
        raise RuntimeError(f"GET {path} -> {r.status_code}: {r.text[:200]}")

    def paginate(self, path: str, params: dict | None = None, key: str | None = None,
                 max_pages: int = 10, tolerate: tuple[int, ...] = ()) -> Iterator[dict]:
        params = dict(params or {})
        params.setdefault("per_page", 100)
        url: str | None = path
        pages = 0
        while url and pages < max_pages:
            r = self.request("GET", url, params=params if pages == 0 else None)
            if r.status_code != 200:
                if r.status_code in tolerate:
                    return
                raise RuntimeError(f"GET {url} -> {r.status_code}: {r.text[:200]}")
            data = r.json()
            items = data.get(key, []) if key else data
            yield from items
            url = r.links.get("next", {}).get("url")
            pages += 1


# --------------------------------------------------------------------------- inventory

def list_owned_repos(gh: GitHub, owner: str, host_repo: str, include_forks: bool) -> tuple[list[dict], str, bool]:
    """Return (repos, scope_note, complete). Falls back to the public listing when the token is not a user token."""
    repos: list[dict] = []
    complete = True
    note = "user token: all repositories the token can see"
    r = gh.request("GET", "/user/repos", params={"affiliation": "owner", "per_page": 100})
    if r.status_code == 200:
        repos.extend(r.json())
        url = r.links.get("next", {}).get("url")
        while url:
            r = gh.request("GET", url)
            r.raise_for_status()
            repos.extend(r.json())
            url = r.links.get("next", {}).get("url")
    else:
        complete = False
        note = f"public listing only (GET /user/repos -> {r.status_code}); the host repository is added explicitly"
        repos.extend(gh.paginate(f"/users/{owner}/repos", params={"type": "owner"}))
    if host_repo and not any(x["full_name"].lower() == host_repo.lower() for x in repos):
        host = gh.get(f"/repos/{host_repo}", tolerate=(404, 403))
        if host:
            repos.append(host)
    out = []
    seen = set()
    for repo in repos:
        if repo["owner"]["login"].lower() != owner.lower():
            continue
        if repo.get("fork") and not include_forks:
            continue
        if repo["full_name"] in seen:
            continue
        seen.add(repo["full_name"])
        out.append(repo)
    out.sort(key=lambda x: x["full_name"].lower())
    return out, note, complete


def inventory_repo(gh: GitHub, repo: dict, pol: dict, today: dt.date, protected: bool) -> dict:
    full = repo["full_name"]
    default_branch = repo.get("default_branch") or "main"
    warn_label = pol["issues_and_prs"]["warn_label"]
    info: dict[str, Any] = {
        "name": repo["name"],
        "full_name": full,
        "html_url": repo.get("html_url"),
        "private": bool(repo.get("private")),
        "archived": bool(repo.get("archived")),
        "fork": bool(repo.get("fork")),
        "description": repo.get("description"),
        "created_at": repo.get("created_at"),
        "pushed_at": repo.get("pushed_at"),
        "updated_at": repo.get("updated_at"),
        "size_kb": repo.get("size") or 0,
        "default_branch": default_branch,
        "open_issues_count": repo.get("open_issues_count", 0),
        "protected": protected,
        "last_issue_activity": None,
        "issues_unavailable": False,
        "clones_14d": None,
        "views_14d": None,
        "traffic_unavailable": False,
        "open_items": [],
        "branches": [],
        "runs": [],
        "artifacts": [],
        "caches": [],
        "cache_bytes": None,
        "large_files": [],
        "tree_truncated": False,
        "warnings": [],
    }

    def warn(msg: str) -> None:
        info["warnings"].append(msg)

    # Latest issue / pull request activity of any state, ignoring items the engine itself touched
    # (they carry the warn label), so that labeling and closing do not count as activity.
    try:
        r = gh.request("GET", f"/repos/{full}/issues", params={"state": "all", "sort": "updated", "direction": "desc", "per_page": 100})
        if r.status_code == 200:
            for item in r.json():
                if warn_label not in [lab["name"] for lab in item.get("labels", [])]:
                    info["last_issue_activity"] = item.get("updated_at")
                    break
        elif r.status_code in (404, 410):
            pass  # issues disabled on this repository
        else:
            info["issues_unavailable"] = True
            warn(f"issue activity unavailable (HTTP {r.status_code}); archive proposals are downgraded to report")
    except Exception as exc:  # noqa: BLE001
        info["issues_unavailable"] = True
        warn(f"issue activity: {exc}")

    # Traffic (needs Administration read; tolerated when the token cannot read it).
    for kind in ("clones", "views"):
        try:
            r = gh.request("GET", f"/repos/{full}/traffic/{kind}", params={"per": "week"})
            if r.status_code == 200:
                info[f"{kind}_14d"] = r.json().get("count", 0)
            else:
                info["traffic_unavailable"] = True
        except Exception as exc:  # noqa: BLE001
            info["traffic_unavailable"] = True
            warn(f"traffic {kind}: {exc}")
    if info["traffic_unavailable"]:
        warn("clone traffic unavailable (token lacks Administration read or is not a user token)")

    if info["archived"]:
        return info  # archived repositories are read-only; nothing more to inspect

    # Open issues and pull requests.
    if pol["issues_and_prs"]["enabled"]:
        try:
            for item in gh.paginate(f"/repos/{full}/issues", params={"state": "open"}, max_pages=3, tolerate=(403, 404, 410)):
                info["open_items"].append({
                    "number": item["number"],
                    "title": item.get("title", ""),
                    "is_pr": "pull_request" in item,
                    "updated_at": item.get("updated_at"),
                    "labels": [lab["name"] for lab in item.get("labels", [])],
                    "html_url": item.get("html_url"),
                })
        except Exception as exc:  # noqa: BLE001
            warn(f"open items: {exc}")

    # Branches: tip dates for every candidate, merged status only for stale ones.
    if pol["branches"]["enabled"] and not protected:
        try:
            cap = pol["branches"]["max_branches_checked_per_repo"]
            protected_patterns = pol["safety"]["protected_branches"]
            branches = list(gh.paginate(f"/repos/{full}/branches", max_pages=2, tolerate=(403, 404, 409)))
            candidates = [b for b in branches if b["name"] != default_branch
                          and not b.get("protected") and not matches_any(b["name"], protected_patterns)]
            if len(candidates) > cap:
                warn(f"{len(candidates)} branches; only the first {cap} were checked")
            for b in candidates[:cap]:
                entry = {"name": b["name"], "sha": b["commit"]["sha"], "tip_date": None, "merged": None}
                commit = gh.get(f"/repos/{full}/commits/{b['commit']['sha']}", tolerate=(404, 422))
                if commit:
                    entry["tip_date"] = commit["commit"]["committer"]["date"]
                age = days_since(entry["tip_date"], today)
                if age is not None and age >= pol["branches"]["stale_after_days"]:
                    cmp = gh.get(f"/repos/{full}/compare/{ref_path(default_branch)}...{ref_path(b['name'])}", tolerate=(404, 422))
                    if cmp is not None:
                        entry["merged"] = cmp.get("ahead_by", 1) == 0
                info["branches"].append(entry)
        except Exception as exc:  # noqa: BLE001
            warn(f"branches: {exc}")

    # GitHub Actions leftovers.
    try:
        for run in gh.paginate(f"/repos/{full}/actions/runs", key="workflow_runs", max_pages=5, tolerate=(403, 404)):
            info["runs"].append({"id": run["id"], "workflow_id": run.get("workflow_id"), "name": run.get("name"),
                                 "created_at": run.get("created_at"), "status": run.get("status")})
        for art in gh.paginate(f"/repos/{full}/actions/artifacts", key="artifacts", max_pages=5, tolerate=(403, 404)):
            info["artifacts"].append({"id": art["id"], "name": art.get("name"), "size_in_bytes": art.get("size_in_bytes", 0),
                                      "created_at": art.get("created_at"), "expired": art.get("expired", False)})
        for cache in gh.paginate(f"/repos/{full}/actions/caches", key="actions_caches", max_pages=5, tolerate=(403, 404)):
            info["caches"].append({"id": cache["id"], "key": cache.get("key"), "size_in_bytes": cache.get("size_in_bytes", 0),
                                   "last_accessed_at": cache.get("last_accessed_at")})
        usage = gh.get(f"/repos/{full}/actions/cache/usage", tolerate=(403, 404))
        if usage:
            info["cache_bytes"] = usage.get("active_caches_size_in_bytes")
    except Exception as exc:  # noqa: BLE001
        warn(f"actions: {exc}")

    # Current tree: large files and file types that do not belong in git.
    try:
        st = pol["storage"]
        tree = gh.get(f"/repos/{full}/git/trees/{ref_path(default_branch)}", params={"recursive": "1"}, tolerate=(403, 404, 409))
        if tree:
            info["tree_truncated"] = bool(tree.get("truncated"))
            exts = {str(e).lower().lstrip(".") for e in st.get("flag_extensions") or []}
            for node in tree.get("tree", []):
                if node.get("type") != "blob":
                    continue
                size = node.get("size") or 0
                ext = node["path"].rsplit(".", 1)[-1].lower() if "." in node["path"] else ""
                if size >= st["large_file_mb"] * MB or (ext in exts and size >= st["flag_extension_min_mb"] * MB):
                    info["large_files"].append({"path": node["path"], "size": size})
            info["large_files"].sort(key=lambda x: -x["size"])
            info["tree_paths"] = [n["path"] for n in tree.get("tree", []) if n.get("type") == "blob"]
    except Exception as exc:  # noqa: BLE001
        warn(f"tree: {exc}")

    return info


def inventory_account(gh: GitHub, pol: dict, today: dt.date, only: set[str] | None) -> dict:
    owner = pol["owner"]
    host_repo = pol["host_repo"]
    repos, scope_note, complete = list_owned_repos(gh, owner, host_repo, pol["repositories"]["include_forks"])
    protected_names = {n.lower() for n in pol["safety"]["protected_repos"]} | {short_name(host_repo).lower()}
    inv: dict[str, Any] = {
        "generated": today.isoformat(),
        "owner": owner,
        "scope_note": scope_note,
        "complete": complete and not only,
        "account": {"disk_usage_kb": None, "plan": None},
        "repos": [],
    }
    try:
        me = gh.get("/user", tolerate=(401, 403))
        if me:
            inv["account"]["disk_usage_kb"] = me.get("disk_usage")
            inv["account"]["plan"] = (me.get("plan") or {}).get("name")
    except Exception as exc:  # noqa: BLE001
        inv["account"]["warning"] = str(exc)
    for repo in repos:
        if only and repo["name"].lower() not in only:
            continue
        protected = repo["name"].lower() in protected_names
        inv["repos"].append(inventory_repo(gh, repo, pol, today, protected))
    # Path rules need file ages; commit dates are fetched here, file-name dates need no call.
    for rule in pol.get("path_rules") or []:
        rule_repo = next((r for r in inv["repos"] if r["name"].lower() == str(rule["repo"]).lower()), None)
        if not rule_repo or rule_repo.get("archived"):
            continue
        if rule_repo.get("tree_truncated"):
            rule_repo["warnings"].append(f"path rule {rule['match']} skipped: the tree listing was truncated")
            continue
        move_root = str(rule["move_to"]).split("{")[0].rstrip("/")
        matched = [p for p in rule_repo.get("tree_paths", [])
                   if path_glob_match(p, rule["match"]) and not (move_root and p.startswith(move_root + "/"))]
        ages: dict[str, str | None] = {}
        if rule.get("age_by", "filename") == "commit":
            for path in matched[:200]:
                commits = gh.get(f"/repos/{rule_repo['full_name']}/commits", params={"path": path, "per_page": 1}, tolerate=(404, 409))
                ages[path] = commits[0]["commit"]["committer"]["date"] if commits else None
        rule_repo.setdefault("path_rule_files", []).append({"rule": rule, "paths": matched, "commit_dates": ages})
    return inv


# --------------------------------------------------------------------------- findings

@dataclass
class Finding:
    key: str
    kind: str           # repo | branch | issue | pr | run | artifact | cache | file | visibility | storage | protected | note
    repo: str
    title: str
    reason: str
    proposal: str       # none | report | archive | tag_then_remove | label_stale | close | delete | move
    reversible: bool = True
    severity: str = "info"   # info | warn | alert
    details: dict = field(default_factory=dict)


@dataclass
class Action:
    finding: Finding
    status: str         # reported | noted | proposed | waiting | planned | deferred | done | failed | skipped
    note: str = ""


def filename_date(path: str) -> dt.date | None:
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", path)
    if not m:
        return None
    try:
        return dt.date(int(m[1]), int(m[2]), int(m[3]))
    except ValueError:
        return None


def effective_pushed_at(repo: dict, engine_pushes: dict) -> str | None:
    """A tag push or branch removal done by this engine updates pushed_at; use the value from before it."""
    rec = engine_pushes.get(repo["full_name"])
    pushed = repo.get("pushed_at")
    if not rec or not pushed or not rec.get("at") or not rec.get("before"):
        return pushed
    at, seen = parse_ts(rec["at"]), parse_ts(pushed)
    if at and seen and abs((seen - at).total_seconds()) <= 15 * 60:
        return rec["before"]
    return pushed


def classify(inv: dict, pol: dict, today: dt.date, previous_sizes: dict | None = None,
             engine_pushes: dict | None = None) -> list[Finding]:
    findings: list[Finding] = []
    s, st, vis = pol["safety"], pol["storage"], pol["visibility"]
    keep_labels = set(s["keep_labels"])
    total_bytes = 0
    artifact_bytes = 0
    previous_sizes = previous_sizes or {}
    engine_pushes = engine_pushes or {}

    for repo in inv["repos"]:
        full = repo["full_name"]
        name = repo["name"]
        size_bytes = repo["size_kb"] * 1024
        total_bytes += size_bytes

        # Visibility
        if not repo["private"] and not matches_any(name, vis.get("public_allowed") or []):
            findings.append(Finding(f"visibility:{full}", "visibility", full, f"{full} is public",
                                    "public but not listed in visibility.public_allowed", "report", severity="alert"))

        # Storage: size, growth, large files
        size_mb = size_bytes / MB
        if size_mb >= st["alert_repo_mb"]:
            findings.append(Finding(f"storage:{full}:size", "storage", full, f"{full} is {size_mb:.0f} MB",
                                    f"at or above alert_repo_mb ({st['alert_repo_mb']} MB)", "report", severity="alert"))
        elif size_mb >= st["warn_repo_mb"]:
            findings.append(Finding(f"storage:{full}:size", "storage", full, f"{full} is {size_mb:.0f} MB",
                                    f"at or above warn_repo_mb ({st['warn_repo_mb']} MB)", "report", severity="warn"))
        prev = previous_sizes.get(full)
        if prev and prev.get("date"):
            months = max((today - dt.date.fromisoformat(prev["date"])).days / 30.4, 0.25)
            growth_mb = (repo["size_kb"] - prev["size_kb"]) / 1024
            if growth_mb / months >= st["warn_growth_mb_per_month"]:
                findings.append(Finding(f"storage:{full}:growth", "storage", full,
                                        f"{full} grew {growth_mb:.0f} MB since {prev['date']}",
                                        f"about {growth_mb / months:.0f} MB per month (warn_growth_mb_per_month {st['warn_growth_mb_per_month']})",
                                        "report", severity="warn"))
        for lf in repo.get("large_files", [])[:20]:
            findings.append(Finding(f"file:{full}:{lf['path']}", "file", full, f"{full}: {lf['path']} ({fmt_mb(lf['size'])})",
                                    "large file or a file type that does not belong in git (report only)", "report", severity="warn"))
        for art in repo.get("artifacts", []):
            if not art.get("expired"):
                artifact_bytes += art.get("size_in_bytes") or 0

        if repo["protected"]:
            findings.append(Finding(f"protected:{full}", "protected", full, f"{full} is protected",
                                    "listed in safety.protected_repos (or is the host repository); never archived or pruned", "none"))
            continue
        if repo["archived"]:
            findings.append(Finding(f"archived:{full}", "note", full, f"{full} is already archived", "read-only on GitHub; nothing to do", "none"))
            continue

        # Repository staleness
        rp = pol["repositories"]
        pushed = effective_pushed_at(repo, engine_pushes)
        last = max(filter(None, [pushed, repo.get("last_issue_activity"), repo.get("created_at")]), default=None)
        age = days_since(last, today)
        clones = repo.get("clones_14d")
        if age is not None and age >= rp["stale_after_days"]:
            title = f"{full}: no push or issue activity for {age} days"
            marker = {"activity": last}
            if rp["count_clones_as_activity"] and (clones or 0) > 0:
                findings.append(Finding(f"repo:{full}", "repo", full, title, f"kept: cloned {clones} times in the last 14 days", "report"))
            elif rp["proposal"] != "archive":
                findings.append(Finding(f"repo:{full}", "repo", full, title, "repositories.proposal is report", "report", severity="warn"))
            elif repo.get("issues_unavailable"):
                findings.append(Finding(f"repo:{full}", "repo", full, title,
                                        "downgraded to report: issue activity could not be read with this token", "report", severity="warn"))
            elif rp["count_clones_as_activity"] and clones is None:
                findings.append(Finding(f"repo:{full}", "repo", full, title,
                                        "downgraded to report: clone traffic could not be read with this token", "report", severity="warn"))
            else:
                findings.append(Finding(f"repo:{full}", "repo", full, title,
                                        f"threshold {rp['stale_after_days']} days; clones in last 14 days: {clones}",
                                        "archive", reversible=True, severity="warn",
                                        details={"last_activity": last, "html_url": repo.get("html_url"), **marker}))

        # Branches
        bp = pol["branches"]
        if bp["enabled"]:
            for b in repo.get("branches", []):
                bage = days_since(b.get("tip_date"), today)
                if bage is None or bage < bp["stale_after_days"]:
                    continue
                key = f"branch:{full}:{b['name']}"
                details = {"sha": b["sha"], "branch": b["name"], "activity": b["sha"]}
                if b.get("merged") is True:
                    findings.append(Finding(key, "branch", full, f"{full} branch {b['name']}: no commits for {bage} days, merged",
                                            f"tag archive/{b['name']}/{today.strftime('%Y%m%d')} at the tip, then remove the branch",
                                            "tag_then_remove", details=details))
                elif b.get("merged") is False and not bp["merged_only"]:
                    findings.append(Finding(key, "branch", full, f"{full} branch {b['name']}: no commits for {bage} days, unmerged",
                                            "tag then remove (merged_only is false)", "tag_then_remove", details=details))
                else:
                    findings.append(Finding(key, "branch", full, f"{full} branch {b['name']}: no commits for {bage} days, "
                                            f"{'unmerged' if b.get('merged') is False else 'merge status unknown'}",
                                            "kept: only merged branches are archived", "report"))

        # Issues and pull requests
        ip = pol["issues_and_prs"]
        if ip["enabled"]:
            for it in repo.get("open_items", []):
                if keep_labels & set(it.get("labels", [])):
                    continue
                iage = days_since(it.get("updated_at"), today)
                if iage is None:
                    continue
                kind = "pr" if it["is_pr"] else "issue"
                key = f"{kind}:{full}#{it['number']}"
                title = f"{full}#{it['number']} {it['title']!r}"
                details = {"number": it["number"], "is_pr": it["is_pr"], "html_url": it.get("html_url"), "activity": it.get("updated_at")}
                if ip["warn_label"] in it.get("labels", []):
                    if iage >= ip["close_after_warn_days"] and (not it["is_pr"] or ip["close_pull_requests"]):
                        findings.append(Finding(key, kind, full, title, f"labeled {ip['warn_label']} and quiet for {iage} more days", "close", details=details))
                elif iage >= ip["stale_after_days"]:
                    findings.append(Finding(key, kind, full, title, f"no activity for {iage} days (threshold {ip['stale_after_days']})",
                                            "label_stale", details=details))

        # Actions leftovers (enforce only)
        ac = pol["actions_cleanup"]
        wr = ac["workflow_runs"]
        if wr.get("delete"):
            by_workflow: dict[Any, list[dict]] = {}
            for run in repo.get("runs", []):
                by_workflow.setdefault(run.get("workflow_id"), []).append(run)
            for runs in by_workflow.values():
                runs.sort(key=lambda r: r.get("created_at") or "", reverse=True)
                for run in runs[wr["keep_last_n_per_workflow"]:]:
                    if run.get("status") in ("in_progress", "queued", "requested", "waiting", "pending"):
                        continue
                    rage = days_since(run.get("created_at"), today)
                    if rage is not None and rage >= wr["keep_days"]:
                        findings.append(Finding(f"run:{full}:{run['id']}", "run", full, f"{full} run {run['id']} ({run.get('name')})",
                                                f"{rage} days old, beyond the last {wr['keep_last_n_per_workflow']} of its workflow",
                                                "delete", reversible=False, details={"id": run["id"]}))
        ar = ac["artifacts"]
        if ar.get("delete"):
            for art in repo.get("artifacts", []):
                aage = days_since(art.get("created_at"), today)
                if not art.get("expired") and aage is not None and aage >= ar["keep_days"]:
                    findings.append(Finding(f"artifact:{full}:{art['id']}", "artifact", full,
                                            f"{full} artifact {art.get('name')} ({fmt_mb(art.get('size_in_bytes'))})",
                                            f"{aage} days old (keep_days {ar['keep_days']})", "delete", reversible=False, details={"id": art["id"]}))
        cr = ac["caches"]
        if cr.get("delete"):
            for cache in repo.get("caches", []):
                cage = days_since(cache.get("last_accessed_at"), today)
                if cage is not None and cage >= cr["keep_days"]:
                    findings.append(Finding(f"cache:{full}:{cache['id']}", "cache", full,
                                            f"{full} cache {cache.get('key')} ({fmt_mb(cache.get('size_in_bytes'))})",
                                            f"not accessed for {cage} days (keep_days {cr['keep_days']})", "delete", reversible=False, details={"id": cache["id"]}))

    # Path rules (explicit opt-in per repository, protected or not)
    for repo in inv["repos"]:
        for entry in repo.get("path_rule_files", []):
            rule = entry["rule"]
            aged: list[str] = []
            for path in entry["paths"]:
                if rule.get("age_by", "filename") == "commit":
                    fage = days_since(entry["commit_dates"].get(path), today)
                else:
                    fdate = filename_date(path)
                    fage = (today - fdate).days if fdate else None
                if fage is not None and fage >= int(rule["older_than_days"]):
                    aged.append(path)
            if aged:
                aged.sort()
                findings.append(Finding(f"move:{repo['full_name']}:{rule['match']}", "file", repo["full_name"],
                                        f"{repo['full_name']}: {len(aged)} file(s) matching {rule['match']} older than {rule['older_than_days']} days",
                                        f"move to {rule['move_to']} by pull request", "move",
                                        details={"paths": aged, "move_to": rule["move_to"], "default_branch": repo["default_branch"],
                                                 "match": rule["match"], "activity": ",".join(aged)}))

    # Account-level storage
    acct = inv.get("account", {})
    account_bytes = (acct.get("disk_usage_kb") or 0) * 1024 or total_bytes
    if account_bytes / MB >= st["warn_account_mb"]:
        findings.append(Finding("storage:account", "storage", "(account)", f"account uses {fmt_mb(account_bytes)}",
                                f"at or above warn_account_mb ({st['warn_account_mb']} MB)", "report", severity="warn"))
    included = st["actions_storage_included_mb"] * MB
    if included and artifact_bytes >= 0.8 * included:
        findings.append(Finding("storage:actions", "storage", "(account)", f"Actions artifacts use {fmt_mb(artifact_bytes)}",
                                f"80% or more of the {st['actions_storage_included_mb']} MB included allowance", "report", severity="warn"))
    return findings


# --------------------------------------------------------------------------- planning

def plan(findings: list[Finding], flags: dict, mode: str, pol: dict, today: dt.date) -> tuple[list[Action], dict]:
    """Decide what happens to each finding under this mode. Pure; no network."""
    s = pol["safety"]
    grace = int(s["grace_days"])
    allowed = ACTIONABLE[mode]
    actions: list[Action] = []
    new_flags: dict[str, dict] = {}
    n_actions = n_archives = n_labels = n_deletions = 0
    order = {"label_stale": 0, "close": 1, "tag_then_remove": 2, "move": 3, "archive": 4, "delete": 5}
    for f in sorted(findings, key=lambda x: (order.get(x.proposal, 9), x.key)):
        if f.proposal in ("none", "report"):
            actions.append(Action(f, "noted" if f.kind in ("protected", "note") else "reported"))
            continue
        eligible = True
        note = ""
        if f.proposal in GRACE_APPLIES_TO:
            prior = flags.get(f.key)
            marker = str(f.details.get("activity", ""))
            same = bool(prior) and prior.get("proposal") == f.proposal and str(prior.get("activity", "")) == marker
            first_seen = prior["first_seen"] if same else today.isoformat()
            new_flags[f.key] = {"first_seen": first_seen, "last_seen": today.isoformat(), "proposal": f.proposal,
                                "activity": marker, "title": f.title}
            flagged_days = (today - dt.date.fromisoformat(first_seen)).days
            if not same:
                eligible, note = False, ("first sighting; eligible on a later run after the grace period" if not prior
                                         else "activity changed since it was flagged; the grace period restarted")
            elif flagged_days < grace:
                eligible, note = False, f"in grace: {grace - flagged_days} day(s) remaining"
        if f.proposal not in allowed:
            needed = "archive" if f.proposal in REVERSIBLE else "enforce"
            actions.append(Action(f, "proposed", note or f"would be performed in {needed} mode"))
            continue
        if not eligible:
            actions.append(Action(f, "waiting", note))
            continue
        if f.proposal == "label_stale":
            if n_labels >= int(s["max_labels_per_run"]):
                actions.append(Action(f, "deferred", f"max_labels_per_run ({s['max_labels_per_run']}) reached"))
                continue
            n_labels += 1
        elif f.proposal == "delete":
            if n_deletions >= int(s["max_deletions_per_run"]):
                actions.append(Action(f, "deferred", f"max_deletions_per_run ({s['max_deletions_per_run']}) reached"))
                continue
            n_deletions += 1
        else:
            if n_actions >= int(s["max_actions_per_run"]):
                actions.append(Action(f, "deferred", f"max_actions_per_run ({s['max_actions_per_run']}) reached"))
                continue
            if f.proposal == "archive" and n_archives >= int(s["max_repo_archives_per_run"]):
                actions.append(Action(f, "deferred", f"max_repo_archives_per_run ({s['max_repo_archives_per_run']}) reached"))
                continue
            n_actions += 1
            if f.proposal == "archive":
                n_archives += 1
        actions.append(Action(f, "planned"))
    return actions, new_flags


# --------------------------------------------------------------------------- execution

STALE_COMMENT = ("This item has had no activity for a while, so the maintenance process labeled it `{label}`. "
                 "If it stays quiet it will be closed on a later maintenance run (at the earliest {days} days from now). "
                 "Add the label `keep` to exempt it, or simply reply.")
CLOSE_COMMENT = ("Closed by the maintenance process after staying quiet with the `{label}` label. "
                 "Reopen it at any time; nothing is lost.")


def ensure_label(gh: GitHub, full: str, label: str) -> None:
    r = gh.request("POST", f"/repos/{full}/labels", json={"name": label, "color": "ededed",
                   "description": "Flagged by github-maintenance; will close if it stays quiet"})
    if r.status_code not in (201, 422):
        raise RuntimeError(f"create label -> {r.status_code}: {r.text[:200]}")


def rule_slug(match: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", match.lower()).strip("-")[:40] or "rule"


def move_files_by_pr(gh: GitHub, full: str, default_branch: str, paths: list[str], move_to: str,
                     match: str, today: dt.date) -> str:
    """One commit on a new branch that moves the files, then a pull request. Returns the PR URL or a skip note."""
    owner = full.split("/")[0]
    branch = f"maintenance/archive-{rule_slug(match)}"
    # An open pull request for this rule means the human has not decided yet; a closed, unmerged one means "keep".
    open_prs = gh.get(f"/repos/{full}/pulls", params={"state": "open", "head": f"{owner}:{branch}", "per_page": 5}) or []
    if open_prs:
        return f"skipped: pull request already open: {open_prs[0]['html_url']}"
    closed = gh.get(f"/repos/{full}/pulls", params={"state": "closed", "head": f"{owner}:{branch}", "per_page": 5,
                                                   "sort": "updated", "direction": "desc"}) or []
    for pr in closed:
        if not pr.get("merged_at"):
            closed_days = days_since(pr.get("closed_at"), today) or 0
            if closed_days < 365:
                return f"skipped: an earlier pull request for this rule was closed without merging ({pr['html_url']}); treated as keep for a year"
    head = gh.get(f"/repos/{full}/git/ref/heads/{ref_path(default_branch)}")
    base_sha = head["object"]["sha"]
    commit = gh.get(f"/repos/{full}/git/commits/{base_sha}")
    base_tree = commit["tree"]["sha"]
    tree = gh.get(f"/repos/{full}/git/trees/{base_tree}", params={"recursive": "1"})
    if tree.get("truncated"):
        raise RuntimeError("tree listing truncated; refusing to build a move commit from an incomplete tree")
    blobs = {n["path"]: n for n in tree.get("tree", []) if n.get("type") == "blob"}
    entries = []
    moved = []
    for path in paths:
        node = blobs.get(path)
        if not node:
            continue
        dest_dir = move_to.replace("{yyyy}", str((filename_date(path) or today).year)).rstrip("/")
        dest = f"{dest_dir}/{Path(path).name}"
        if dest == path or dest in blobs:
            continue  # already there, or a file with that name already exists at the destination
        entries.append({"path": dest, "mode": node["mode"], "type": "blob", "sha": node["sha"]})
        entries.append({"path": path, "mode": node["mode"], "type": "blob", "sha": None})
        moved.append((path, dest))
    if not entries:
        return "skipped: nothing to move (files already archived or destinations occupied)"
    new_tree = gh.request("POST", f"/repos/{full}/git/trees", json={"base_tree": base_tree, "tree": entries})
    new_tree.raise_for_status()
    msg = f"maintenance: move {len(moved)} aged file(s) to {move_to}"
    new_commit = gh.request("POST", f"/repos/{full}/git/commits", json={"message": msg, "tree": new_tree.json()["sha"], "parents": [base_sha]})
    new_commit.raise_for_status()
    ref = gh.request("POST", f"/repos/{full}/git/refs", json={"ref": f"refs/heads/{branch}", "sha": new_commit.json()["sha"]})
    if ref.status_code == 422:  # branch left over from an earlier, merged run; move its tip
        ref = gh.request("PATCH", f"/repos/{full}/git/refs/heads/{ref_path(branch)}", json={"sha": new_commit.json()["sha"], "force": True})
    ref.raise_for_status()
    body = ("Opened by github-maintenance under a path rule in retention.yml. Merge to archive these files; "
            "close without merging to keep them where they are (the rule then leaves them alone for a year).\n\n"
            + "\n".join(f"- `{p}` → `{d}`" for p, d in moved))
    pr = gh.request("POST", f"/repos/{full}/pulls", json={"title": msg, "head": branch, "base": default_branch, "body": body})
    pr.raise_for_status()
    return f"pull request opened: {pr.json()['html_url']}"


def execute(gh: GitHub, actions: list[Action], pol: dict, today: dt.date, engine_pushes: dict, repos_by_name: dict) -> None:
    label = pol["issues_and_prs"]["warn_label"]
    close_after = pol["issues_and_prs"]["close_after_warn_days"]
    for a in actions:
        if a.status != "planned":
            continue
        f = a.finding
        full = f.repo
        try:
            if f.proposal == "archive":
                r = gh.request("PATCH", f"/repos/{full}", json={"archived": True})
                r.raise_for_status()
                a.note = "archived on GitHub (Settings -> Unarchive to reverse)"
            elif f.proposal == "tag_then_remove":
                branch, sha = f.details["branch"], f.details["sha"]
                live = gh.get(f"/repos/{full}/git/ref/heads/{ref_path(branch)}", tolerate=(404,))
                if not live:
                    raise RuntimeError("branch no longer exists; nothing done")
                if live["object"]["sha"] != sha:
                    raise RuntimeError("branch tip changed since it was inventoried; left in place")
                tag = f"archive/{branch}/{today.strftime('%Y%m%d')}"
                r = gh.request("POST", f"/repos/{full}/git/refs", json={"ref": f"refs/tags/{tag}", "sha": sha})
                if r.status_code not in (201, 422):
                    r.raise_for_status()
                check = gh.get(f"/repos/{full}/git/ref/tags/{ref_path(tag)}")
                if check["object"]["sha"] != sha:
                    raise RuntimeError(f"tag {tag} exists but points elsewhere; branch left in place")
                r = gh.request("DELETE", f"/repos/{full}/git/refs/heads/{ref_path(branch)}")
                if r.status_code != 204:
                    raise RuntimeError(f"delete branch ref -> {r.status_code}")
                before = (repos_by_name.get(full) or {}).get("pushed_at")
                engine_pushes[full] = {"before": before, "at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
                a.note = f"tagged {tag}, branch removed (restore: git checkout -b {branch} {tag})"
            elif f.proposal == "label_stale":
                n = f.details["number"]
                ensure_label(gh, full, label)
                gh.request("POST", f"/repos/{full}/issues/{n}/labels", json={"labels": [label]}).raise_for_status()
                gh.request("POST", f"/repos/{full}/issues/{n}/comments", json={"body": STALE_COMMENT.format(label=label, days=close_after)}).raise_for_status()
                a.note = f"labeled {label}"
            elif f.proposal == "close":
                n = f.details["number"]
                if f.details.get("is_pr"):
                    gh.request("PATCH", f"/repos/{full}/pulls/{n}", json={"state": "closed"}).raise_for_status()
                else:
                    gh.request("PATCH", f"/repos/{full}/issues/{n}", json={"state": "closed", "state_reason": "not_planned"}).raise_for_status()
                gh.request("POST", f"/repos/{full}/issues/{n}/comments", json={"body": CLOSE_COMMENT.format(label=label)}).raise_for_status()
                a.note = "closed (reopen at any time)"
            elif f.proposal == "delete":
                path = {"run": "actions/runs", "artifact": "actions/artifacts", "cache": "actions/caches"}[f.kind]
                r = gh.request("DELETE", f"/repos/{full}/{path}/{f.details['id']}")
                if r.status_code not in (204, 404):
                    raise RuntimeError(f"delete -> {r.status_code}: {r.text[:120]}")
                a.note = "deleted (not recoverable)"
            elif f.proposal == "move":
                a.note = move_files_by_pr(gh, full, f.details["default_branch"], f.details["paths"], f.details["move_to"],
                                          f.details.get("match", ""), today)
                if a.note.startswith("skipped"):
                    a.status = "skipped"
                    continue
            else:
                a.status = "skipped"
                a.note = f"no executor for {f.proposal}"
                continue
            a.status = "done"
        except Exception as exc:  # noqa: BLE001
            a.status = "failed"
            a.note = str(exc)[:300]


# --------------------------------------------------------------------------- report

def render_report(inv: dict, actions: list[Action], mode: str, pol: dict, today: dt.date, gh_calls: int, event: str) -> str:
    counts: dict[str, int] = {}
    for a in actions:
        counts[a.status] = counts.get(a.status, 0) + 1
    lines: list[str] = []
    lines.append(f"# Maintenance report — {today.isoformat()} — mode: {mode}")
    lines.append("")
    lines.append(f"Owner `{inv['owner']}` · started by `{event}` · {len(inv['repos'])} repositories inspected · "
                 f"{gh_calls} API calls · scope: {inv.get('scope_note')}")
    lines.append("")
    flags_n = sum(1 for a in actions if a.status == "reported" and a.finding.kind in ("storage", "file", "visibility"))
    kept_n = sum(1 for a in actions if a.status == "reported" and a.finding.kind not in ("storage", "file", "visibility"))
    parts = [f"{counts.get('done', 0)} performed", f"{counts.get('failed', 0)} failed", f"{counts.get('skipped', 0)} skipped",
             f"{counts.get('deferred', 0)} deferred", f"{counts.get('waiting', 0)} waiting", f"{counts.get('proposed', 0)} proposed",
             f"{flags_n} storage/visibility flag(s)", f"{kept_n} kept with a note", f"{counts.get('noted', 0)} protected or archived"]
    lines.append(f"**Outcome:** {' · '.join(parts)}.")
    if mode == "dry-run":
        lines.append("Dry run: nothing outside this repository was changed. Items marked *proposed* would be acted on in archive or enforce mode; "
                     "items marked *waiting* are inside the flag-first grace period.")
    lines.append("")

    def section(title: str, statuses: tuple[str, ...], empty: str) -> None:
        rows = [a for a in actions if a.status in statuses]
        lines.append(f"## {title}")
        lines.append("")
        if not rows:
            lines.append(f"_{empty}_")
            lines.append("")
            return
        lines.append("| Item | Proposal | Why | Status |")
        lines.append("|---|---|---|---|")
        for a in rows[:200]:
            f = a.finding
            title_cell = f"[{cell(f.title)}]({f.details['html_url']})" if f.details.get("html_url") else cell(f.title)
            lines.append(f"| {title_cell} | {f.proposal} | {cell(f.reason)} | {a.status}{' — ' + cell(a.note) if a.note else ''} |")
        if len(rows) > 200:
            lines.append(f"| … {len(rows) - 200} more … | | | |")
        lines.append("")

    section("Actions performed this run", ("done", "failed", "skipped"), "No actions were performed.")
    section("Planned but deferred by a cap", ("deferred",), "None.")
    section("Waiting (flagged; grace period running)", ("waiting",), "None.")
    section("Proposed (needs archive or enforce mode)", ("proposed",), "None.")

    st = pol["storage"]
    lines.append("## Storage")
    lines.append("")
    acct = inv.get("account", {})
    total_kb = sum(r["size_kb"] for r in inv["repos"])
    disk = acct.get("disk_usage_kb")
    lines.append(f"Account total: {fmt_mb((disk or total_kb) * 1024)}"
                 f"{' (GitHub disk_usage)' if disk else ' (sum of repository sizes)'} · plan: {acct.get('plan') or 'unknown'} · "
                 f"warning threshold {st['warn_account_mb']} MB.")
    art_total = sum(a.get("size_in_bytes") or 0 for r in inv["repos"] for a in r.get("artifacts", []) if not a.get("expired"))
    cache_total = sum(r.get("cache_bytes") or 0 for r in inv["repos"])
    lines.append(f"Actions artifacts: {fmt_mb(art_total)} of {st['actions_storage_included_mb']} MB included · caches: {fmt_mb(cache_total)}.")
    lines.append("")
    lines.append("| Repository | Size | Last push | Issue activity | Clones 14d | Branches checked | Open items | Runs | Note |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for r in sorted(inv["repos"], key=lambda x: -x["size_kb"]):
        note = "protected" if r["protected"] else ("archived" if r["archived"] else ("public" if not r["private"] else ""))
        lines.append(f"| {r['full_name']} | {fmt_mb(r['size_kb'] * 1024)} | {(r.get('pushed_at') or '')[:10]} | "
                     f"{(r.get('last_issue_activity') or '—')[:10]} | {r.get('clones_14d') if r.get('clones_14d') is not None else 'n/a'} | "
                     f"{len(r.get('branches', []))} | {len(r.get('open_items', []))} | {len(r.get('runs', []))} | {note} |")
    lines.append("")

    storage_rows = [a for a in actions if a.finding.kind in ("storage", "file", "visibility")]
    if storage_rows:
        lines.append("### Storage and visibility flags")
        lines.append("")
        for a in storage_rows:
            f = a.finding
            lines.append(f"- **{f.severity}** {f.title}: {f.reason}")
        lines.append("")

    protected_rows = [a for a in actions if a.finding.kind in ("protected", "note")]
    lines.append("## Protected and archived repositories")
    lines.append("")
    for a in protected_rows:
        lines.append(f"- {a.finding.title}: {a.finding.reason}")
    lines.append("")

    warnings = [(r["full_name"], w) for r in inv["repos"] for w in r.get("warnings", [])]
    if acct.get("warning"):
        warnings.append(("(account)", acct["warning"]))
    lines.append("## Warnings")
    lines.append("")
    if warnings:
        for repo_name, w in warnings:
            lines.append(f"- {repo_name}: {w}")
    else:
        lines.append("_None._")
    lines.append("")
    lines.append("## How to undo")
    lines.append("")
    lines.append("Repository archived → Settings → General → Danger Zone → Unarchive. Branch removed → `git checkout -b <branch> archive/<branch>/<date>` then push. "
                 "Issue closed → Reopen. Files moved → close or revert the pull request. Deleted runs, artifacts and caches cannot be recovered, "
                 "which is why enforce mode requires a typed confirmation and its own credential. See docs/UNDO.md.")
    lines.append("")
    return "\n".join(lines)


# --------------------------------------------------------------------------- state

def load_json(path: Path, default: Any) -> Any:
    if path.exists():
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    return default


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, sort_keys=True)
        fh.write("\n")


# --------------------------------------------------------------------------- main

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", choices=MODES, default="dry-run")
    ap.add_argument("--policy", default="retention.yml")
    ap.add_argument("--state-dir", default="state")
    ap.add_argument("--reports-dir", default="reports")
    ap.add_argument("--confirm", default="", help="type ENFORCE to permit deletions in enforce mode")
    ap.add_argument("--only", default="", help="comma-separated repository names to limit the run")
    ap.add_argument("--today", default="", help="YYYY-MM-DD (tests and reproducibility)")
    ap.add_argument("--check-policy", action="store_true", help="validate retention.yml and exit")
    ap.add_argument("--inventory-file", default="", help="replay a saved inventory JSON instead of calling GitHub (dry-run only)")
    ap.add_argument("--save-inventory", default="", help="write the inventory JSON to this path")
    ap.add_argument("--no-state", action="store_true", help="do not update state/ (local experiments)")
    args = ap.parse_args(argv)

    pol = load_policy(args.policy)
    problems = validate_policy(pol)
    if problems:
        for p in problems:
            print(f"policy error: {p}", file=sys.stderr)
        return 2
    if args.check_policy:
        print(f"policy ok: owner={pol['owner']} host_repo={pol['host_repo']} protected={pol['safety']['protected_repos']}")
        return 0

    today = dt.date.fromisoformat(args.today) if args.today else dt.datetime.now(dt.timezone.utc).date()
    event = os.environ.get("GITHUB_EVENT_NAME", "local")
    mode = args.mode
    if mode == "enforce":
        if event == "schedule":
            print("refused: enforce mode can never run from the schedule", file=sys.stderr)
            return 3
        if args.confirm != "ENFORCE":
            print("refused: enforce mode requires --confirm ENFORCE", file=sys.stderr)
            return 3
        if not os.environ.get("MAINT_TOKEN_ENFORCE"):
            print("refused: enforce mode requires the MAINT_TOKEN_ENFORCE credential (see docs/TOKEN_SETUP.md)", file=sys.stderr)
            return 3
    if event == "schedule" and mode != "dry-run":
        print(f"scheduled run: mode forced from {mode} to dry-run (the schedule only reports)")
        mode = "dry-run"
    if args.inventory_file and mode != "dry-run":
        print("refused: a saved inventory can only be replayed in dry-run (it may be stale)", file=sys.stderr)
        return 3

    if mode == "enforce":
        token = os.environ.get("MAINT_TOKEN_ENFORCE")
    else:
        token = os.environ.get("MAINT_TOKEN") or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    gh = GitHub(token, read_only=(mode == "dry-run"))
    only = {x.strip().lower() for x in args.only.split(",") if x.strip()} or None

    state_dir, reports_dir = Path(args.state_dir), Path(args.reports_dir)
    flags = load_json(state_dir / "flags.json", {})
    sizes = load_json(state_dir / "sizes.json", {})
    engine_pushes = load_json(state_dir / "engine_pushes.json", {})

    if args.inventory_file:
        inv = load_json(Path(args.inventory_file), None)
        if inv is None:
            print(f"inventory file not found: {args.inventory_file}", file=sys.stderr)
            return 4
    else:
        try:
            host = gh.get(f"/repos/{pol['host_repo']}", tolerate=(401, 403, 404))
            if host is not None and not host.get("private", True):
                print(f"refused: {pol['host_repo']} is public; reports would expose private repository names. Make it private first.", file=sys.stderr)
                return 5
            inv = inventory_account(gh, pol, today, only)
        except Exception as exc:  # noqa: BLE001
            print(f"inventory failed: {exc}", file=sys.stderr)
            return 4
    if args.save_inventory:
        inv_copy = json.loads(json.dumps(inv))
        for r in inv_copy["repos"]:
            r.pop("tree_paths", None)
        save_json(Path(args.save_inventory), inv_copy)

    findings = classify(inv, pol, today, previous_sizes=sizes, engine_pushes=engine_pushes)
    actions, new_flags = plan(findings, flags, mode, pol, today)
    repos_by_name = {r["full_name"]: r for r in inv["repos"]}
    try:
        if mode != "dry-run":
            execute(gh, actions, pol, today, engine_pushes, repos_by_name)
    finally:
        report = render_report(inv, actions, mode, pol, today, gh.calls, event)
        reports_dir.mkdir(parents=True, exist_ok=True)
        stamp = today.isoformat()
        (reports_dir / f"{stamp}_{mode}.md").write_text(report, encoding="utf-8")
        (reports_dir / "latest.md").write_text(report, encoding="utf-8")
        (reports_dir / "latest_comment.md").write_text(truncate_utf8(report, COMMENT_LIMIT), encoding="utf-8")
        save_json(reports_dir / "latest.json", {
            "date": stamp, "mode": mode, "event": event, "owner": inv["owner"],
            "actions": [{"status": a.status, "note": a.note, **asdict(a.finding)} for a in actions],
            "repos": [{k: v for k, v in r.items() if k not in ("tree_paths",)} for r in inv["repos"]],
            "writes": gh.writes,
        })
        if not args.no_state:
            inspected = {r["full_name"] for r in inv["repos"]}
            # A partial run (--only, or a token that cannot list private repositories) must not forget
            # flags on repositories it did not look at; flags unseen for 400 days are dropped.
            for key, value in flags.items():
                if key_repo(key) not in inspected:
                    last_seen = value.get("last_seen") or value.get("first_seen") or today.isoformat()
                    if (today - dt.date.fromisoformat(last_seen)).days <= 400:
                        new_flags.setdefault(key, value)
            save_json(state_dir / "flags.json", new_flags)
            for r in inv["repos"]:
                sizes[r["full_name"]] = {"date": stamp, "size_kb": r["size_kb"]}
            save_json(state_dir / "sizes.json", sizes)
            save_json(state_dir / "engine_pushes.json", engine_pushes)

    done = [a for a in actions if a.status == "done"]
    failed = [a for a in actions if a.status == "failed"]
    outcome = next((ln for ln in report.splitlines() if ln.startswith("**Outcome:**")), "")
    print(outcome)
    print(f"report written: {reports_dir / f'{stamp}_{mode}.md'} · actions done {len(done)} · failed {len(failed)} · API calls {gh.calls}")
    if gh.writes:
        print("writes:", *gh.writes, sep="\n  ")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
