"""
Unit tests for the pure parts of maintain.py: classification, planning, gating.
No network. Run with: python -m pytest -q
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import maintain as m  # noqa: E402

TODAY = dt.date(2026, 10, 1)
ROOT = Path(__file__).resolve().parents[1]


def iso(days_ago: int) -> str:
    return (dt.datetime(2026, 10, 1, tzinfo=dt.timezone.utc) - dt.timedelta(days=days_ago)).strftime("%Y-%m-%dT%H:%M:%SZ")


def policy(**overrides) -> dict:
    pol = m.load_policy(ROOT / "retention.yml")
    pol = m.deep_merge(pol, overrides)
    pol["owner"] = "kvond"
    pol["host_repo"] = "kvond/github-maintenance"
    return pol


def repo(name: str, **kw) -> dict:
    base = {
        "name": name, "full_name": f"kvond/{name}", "html_url": f"https://github.com/kvond/{name}",
        "private": True, "archived": False, "fork": False, "description": None,
        "created_at": iso(400), "pushed_at": iso(10), "updated_at": iso(10), "size_kb": 100,
        "default_branch": "main", "open_issues_count": 0, "protected": False,
        "last_issue_activity": None, "clones_14d": 0, "views_14d": 0,
        "open_items": [], "branches": [], "runs": [], "artifacts": [], "caches": [],
        "cache_bytes": 0, "large_files": [], "tree_truncated": False, "warnings": [],
    }
    base.update(kw)
    return base


def inventory(*repos: dict) -> dict:
    return {"generated": TODAY.isoformat(), "owner": "kvond", "scope_note": "test",
            "account": {"disk_usage_kb": None, "plan": "free"}, "repos": list(repos)}


def by_key(findings, key):
    return next((f for f in findings if f.key == key), None)


# ------------------------------------------------------------------ policy file

def test_shipped_policy_is_valid():
    pol = m.load_policy(ROOT / "retention.yml")
    assert m.validate_policy(pol) == []
    assert "github-maintenance" in pol["safety"]["protected_repos"]


def test_policy_rejects_any_scheduled_mode_but_dry_run():
    pol = policy(safety={"scheduled_mode": "archive"})
    assert any("scheduled_mode" in p for p in m.validate_policy(pol))


def test_policy_tolerates_empty_yaml_sections(tmp_path):
    f = tmp_path / "p.yml"
    f.write_text("owner: kvond\nhost_repo: kvond/github-maintenance\nsafety:\nvisibility:\n  public_allowed:\npath_rules:\n")
    pol = m.load_policy(f)
    assert m.validate_policy(pol) == []
    assert pol["safety"]["protected_branches"] and pol["visibility"]["public_allowed"] == []


# ------------------------------------------------------------------ repositories

def test_stale_repo_is_proposed_for_archive():
    inv = inventory(repo("old-thing", pushed_at=iso(200)))
    f = by_key(m.classify(inv, policy(), TODAY), "repo:kvond/old-thing")
    assert f is not None and f.proposal == "archive" and f.reversible


def test_recent_push_is_not_stale():
    inv = inventory(repo("busy", pushed_at=iso(30)))
    assert by_key(m.classify(inv, policy(), TODAY), "repo:kvond/busy") is None


def test_issue_activity_counts_as_activity():
    inv = inventory(repo("talky", pushed_at=iso(300), last_issue_activity=iso(20)))
    assert by_key(m.classify(inv, policy(), TODAY), "repo:kvond/talky") is None


def test_clones_keep_a_push_stale_repo():
    inv = inventory(repo("read-only-use", pushed_at=iso(300), clones_14d=4))
    f = by_key(m.classify(inv, policy(), TODAY), "repo:kvond/read-only-use")
    assert f is not None and f.proposal == "report" and "cloned" in f.reason


def test_protected_repo_is_never_proposed():
    inv = inventory(repo("scheduled-runs", pushed_at=iso(500), protected=True))
    findings = m.classify(inv, policy(), TODAY)
    assert by_key(findings, "repo:kvond/scheduled-runs") is None
    assert by_key(findings, "protected:kvond/scheduled-runs").proposal == "none"


def test_archived_repo_is_left_alone():
    inv = inventory(repo("done", pushed_at=iso(900), archived=True,
                         branches=[{"name": "x", "sha": "a", "tip_date": iso(900), "merged": True}]))
    findings = m.classify(inv, policy(), TODAY)
    assert all(f.proposal in ("none", "report") for f in findings)


def test_repositories_are_never_deleted():
    """There must be no code path that deletes a repository."""
    src = (ROOT / "maintain.py").read_text()
    assert 'request("DELETE", f"/repos/{full}")' not in src
    assert "DELETE\", f\"/repos/{full}\"" not in src
    assert all("delete" != m.DEFAULT_POLICY["repositories"]["proposal"] for _ in [0])
    pol = policy(repositories={"proposal": "delete"})
    assert m.validate_policy(pol)


# ------------------------------------------------------------------ branches

def test_merged_stale_branch_is_tag_then_remove():
    inv = inventory(repo("proj", branches=[{"name": "feature", "sha": "abc", "tip_date": iso(120), "merged": True}]))
    f = by_key(m.classify(inv, policy(), TODAY), "branch:kvond/proj:feature")
    assert f.proposal == "tag_then_remove" and f.reversible


def test_unmerged_stale_branch_is_report_only():
    inv = inventory(repo("proj", branches=[{"name": "wip", "sha": "abc", "tip_date": iso(120), "merged": False}]))
    f = by_key(m.classify(inv, policy(), TODAY), "branch:kvond/proj:wip")
    assert f.proposal == "report"


def test_fresh_branch_is_ignored():
    inv = inventory(repo("proj", branches=[{"name": "feature", "sha": "abc", "tip_date": iso(5), "merged": True}]))
    assert by_key(m.classify(inv, policy(), TODAY), "branch:kvond/proj:feature") is None


# ------------------------------------------------------------------ issues and pull requests

def item(number, days, labels=(), is_pr=False):
    return {"number": number, "title": f"item {number}", "is_pr": is_pr, "updated_at": iso(days),
            "labels": list(labels), "html_url": f"https://github.com/kvond/proj/issues/{number}"}


def test_quiet_issue_gets_stale_label_first():
    inv = inventory(repo("proj", open_items=[item(1, 100)]))
    f = by_key(m.classify(inv, policy(), TODAY), "issue:kvond/proj#1")
    assert f.proposal == "label_stale"


def test_labeled_issue_closes_after_warn_period():
    inv = inventory(repo("proj", open_items=[item(2, 31, labels=["stale"])]))
    f = by_key(m.classify(inv, policy(), TODAY), "issue:kvond/proj#2")
    assert f.proposal == "close"


def test_labeled_issue_inside_warn_period_waits():
    inv = inventory(repo("proj", open_items=[item(3, 10, labels=["stale"])]))
    assert by_key(m.classify(inv, policy(), TODAY), "issue:kvond/proj#3") is None


def test_keep_label_exempts():
    inv = inventory(repo("proj", open_items=[item(4, 400, labels=["keep"])]))
    assert by_key(m.classify(inv, policy(), TODAY), "issue:kvond/proj#4") is None


def test_pull_requests_respect_close_setting():
    inv = inventory(repo("proj", open_items=[item(5, 60, labels=["stale"], is_pr=True)]))
    assert by_key(m.classify(inv, policy(issues_and_prs={"close_pull_requests": False}), TODAY), "pr:kvond/proj#5") is None
    assert by_key(m.classify(inv, policy(), TODAY), "pr:kvond/proj#5").proposal == "close"


# ------------------------------------------------------------------ actions leftovers

def test_workflow_runs_keep_last_n_then_age():
    runs = [{"id": i, "workflow_id": 7, "name": "ci", "created_at": iso(200 - i), "status": "completed"} for i in range(15)]
    inv = inventory(repo("proj", runs=runs))
    findings = [f for f in m.classify(inv, policy(), TODAY) if f.kind == "run"]
    # 15 runs, keep the newest 10, the remaining 5 are all older than 90 days
    assert len(findings) == 5 and all(f.proposal == "delete" and not f.reversible for f in findings)


def test_in_progress_runs_are_never_deleted():
    runs = [{"id": i, "workflow_id": 7, "name": "ci", "created_at": iso(300), "status": "in_progress"} for i in range(12)]
    inv = inventory(repo("proj", runs=runs))
    assert not [f for f in m.classify(inv, policy(), TODAY) if f.kind == "run"]


def test_artifacts_and_caches():
    inv = inventory(repo("proj",
                         artifacts=[{"id": 1, "name": "a", "size_in_bytes": 5 * m.MB, "created_at": iso(20), "expired": False},
                                    {"id": 2, "name": "b", "size_in_bytes": 5 * m.MB, "created_at": iso(20), "expired": True},
                                    {"id": 3, "name": "c", "size_in_bytes": 5 * m.MB, "created_at": iso(2), "expired": False}],
                         caches=[{"id": 9, "key": "k", "size_in_bytes": 1, "last_accessed_at": iso(10)}]))
    findings = m.classify(inv, policy(), TODAY)
    assert {f.key for f in findings if f.proposal == "delete"} == {"artifact:kvond/proj:1", "cache:kvond/proj:9"}


# ------------------------------------------------------------------ storage and visibility

def test_public_repo_is_flagged_unless_allowed():
    inv = inventory(repo("answerable-skills", private=False, protected=True))
    assert by_key(m.classify(inv, policy(), TODAY), "visibility:kvond/answerable-skills").severity == "alert"
    assert by_key(m.classify(inv, policy(visibility={"public_allowed": ["answerable-skills"]}), TODAY),
                  "visibility:kvond/answerable-skills") is None


def test_large_repo_and_growth_are_reported_only():
    inv = inventory(repo("big", size_kb=1200 * 1024))
    f = by_key(m.classify(inv, policy(), TODAY), "storage:kvond/big:size")
    assert f.proposal == "report" and f.severity == "alert"
    prev = {"kvond/big": {"date": (TODAY - dt.timedelta(days=30)).isoformat(), "size_kb": 900 * 1024}}
    g = by_key(m.classify(inv, policy(), TODAY, previous_sizes=prev), "storage:kvond/big:growth")
    assert g is not None and g.proposal == "report"


def test_large_files_reported():
    inv = inventory(repo("decks", large_files=[{"path": "cycle01.pptx", "size": 30 * m.MB}]))
    f = by_key(m.classify(inv, policy(), TODAY), "file:kvond/decks:cycle01.pptx")
    assert f.proposal == "report"


# ------------------------------------------------------------------ path rules

def test_path_rule_by_filename_date():
    pol = policy(path_rules=[{"repo": "github-maintenance", "match": "reports/*.md", "age_by": "filename",
                              "older_than_days": 365, "move_to": "reports/_archive/{yyyy}/"}])
    r = repo("github-maintenance", protected=True)
    r["path_rule_files"] = [{"rule": pol["path_rules"][0],
                             "paths": ["reports/2024-01-01_dry-run.md", "reports/2026-09-01_dry-run.md", "reports/latest.md"],
                             "commit_dates": {}}]
    f = by_key(m.classify(inventory(r), pol, TODAY), "move:kvond/github-maintenance:reports/*.md")
    assert f.proposal == "move" and f.details["paths"] == ["reports/2024-01-01_dry-run.md"]


# ------------------------------------------------------------------ planning and gating

def stale_repo_findings():
    inv = inventory(repo("old-thing", pushed_at=iso(200)))
    return m.classify(inv, policy(), TODAY)


def test_dry_run_never_plans_anything():
    actions, flags = m.plan(stale_repo_findings(), {}, "dry-run", policy(), TODAY)
    assert all(a.status != "planned" for a in actions)
    assert flags["repo:kvond/old-thing"]["first_seen"] == TODAY.isoformat()


def test_first_sighting_waits_even_in_archive_mode():
    actions, _ = m.plan(stale_repo_findings(), {}, "archive", policy(), TODAY)
    a = next(a for a in actions if a.finding.key == "repo:kvond/old-thing")
    assert a.status == "waiting" and "first sighting" in a.note


def test_grace_period_then_planned():
    marker = by_key(stale_repo_findings(), "repo:kvond/old-thing").details["activity"]
    prior = {"repo:kvond/old-thing": {"first_seen": (TODAY - dt.timedelta(days=5)).isoformat(), "proposal": "archive", "activity": marker}}
    actions, _ = m.plan(stale_repo_findings(), prior, "archive", policy(), TODAY)
    assert next(a for a in actions if a.finding.key == "repo:kvond/old-thing").status == "waiting"
    prior["repo:kvond/old-thing"]["first_seen"] = (TODAY - dt.timedelta(days=14)).isoformat()
    actions, _ = m.plan(stale_repo_findings(), prior, "archive", policy(), TODAY)
    assert next(a for a in actions if a.finding.key == "repo:kvond/old-thing").status == "planned"


def test_flag_cleared_when_activity_resumes():
    prior = {"repo:kvond/old-thing": {"first_seen": "2026-01-01", "proposal": "archive"}}
    inv = inventory(repo("old-thing", pushed_at=iso(3)))
    _, flags = m.plan(m.classify(inv, policy(), TODAY), prior, "dry-run", policy(), TODAY)
    assert "repo:kvond/old-thing" not in flags


def test_delete_only_in_enforce():
    inv = inventory(repo("proj", caches=[{"id": 9, "key": "k", "size_in_bytes": 1, "last_accessed_at": iso(10)}]))
    findings = m.classify(inv, policy(), TODAY)
    for mode, expected in (("dry-run", "proposed"), ("archive", "proposed"), ("enforce", "planned")):
        actions, _ = m.plan(findings, {}, mode, policy(), TODAY)
        assert next(a for a in actions if a.finding.key == "cache:kvond/proj:9").status == expected


def test_caps_defer_extra_actions():
    repos = [repo(f"r{i}", pushed_at=iso(200)) for i in range(5)]
    findings = m.classify(inventory(*repos), policy(), TODAY)
    prior = {f.key: {"first_seen": "2026-01-01", "proposal": "archive", "activity": f.details["activity"]}
             for f in findings if f.proposal == "archive"}
    actions, _ = m.plan(findings, prior, "archive", policy(), TODAY)
    planned = [a for a in actions if a.status == "planned"]
    deferred = [a for a in actions if a.status == "deferred"]
    assert len(planned) == 3 and len(deferred) == 2  # max_repo_archives_per_run = 3


def test_labels_do_not_starve_other_actions():
    items = [item(i, 100) for i in range(1, 26)]
    repos = [repo("proj", open_items=items), repo("old-thing", pushed_at=iso(200))]
    findings = m.classify(inventory(*repos), policy(), TODAY)
    prior = {"repo:kvond/old-thing": {"first_seen": "2026-01-01", "proposal": "archive",
                                      "activity": next(f for f in findings if f.key == "repo:kvond/old-thing").details["activity"]}}
    actions, _ = m.plan(findings, prior, "archive", policy(), TODAY)
    assert next(a for a in actions if a.finding.key == "repo:kvond/old-thing").status == "planned"
    labels = [a for a in actions if a.finding.proposal == "label_stale"]
    assert sum(a.status == "planned" for a in labels) == 20 and sum(a.status == "deferred" for a in labels) == 5


def test_deletions_have_their_own_cap():
    runs = [{"id": i, "workflow_id": 7, "name": "ci", "created_at": iso(400), "status": "completed"} for i in range(300)]
    findings = m.classify(inventory(repo("proj", runs=runs)), policy(), TODAY)
    actions, _ = m.plan(findings, {}, "enforce", policy(), TODAY)
    deletes = [a for a in actions if a.finding.proposal == "delete"]
    assert sum(a.status == "planned" for a in deletes) == 200 and sum(a.status == "deferred" for a in deletes) == 90


def test_grace_restarts_when_activity_changes():
    inv = inventory(repo("proj", branches=[{"name": "feature", "sha": "new", "tip_date": iso(120), "merged": True}]))
    findings = m.classify(inv, policy(), TODAY)
    prior = {"branch:kvond/proj:feature": {"first_seen": "2026-01-01", "proposal": "tag_then_remove", "activity": "old"}}
    actions, flags = m.plan(findings, prior, "archive", policy(), TODAY)
    a = next(a for a in actions if a.finding.key == "branch:kvond/proj:feature")
    assert a.status == "waiting" and "restarted" in a.note
    assert flags["branch:kvond/proj:feature"]["first_seen"] == TODAY.isoformat()


def test_unknown_clones_or_issues_downgrade_archive_to_report():
    f = by_key(m.classify(inventory(repo("x", pushed_at=iso(300), clones_14d=None)), policy(), TODAY), "repo:kvond/x")
    assert f.proposal == "report" and "clone traffic" in f.reason
    f = by_key(m.classify(inventory(repo("x", pushed_at=iso(300), issues_unavailable=True)), policy(), TODAY), "repo:kvond/x")
    assert f.proposal == "report" and "issue activity" in f.reason


def test_engine_push_does_not_count_as_activity():
    r = repo("x", pushed_at="2026-09-20T10:00:00Z")
    pushes = {"kvond/x": {"before": iso(300), "at": "2026-09-20T09:58:00Z"}}
    f = by_key(m.classify(inventory(r), policy(), TODAY, engine_pushes=pushes), "repo:kvond/x")
    assert f is not None and f.proposal == "archive"


def test_path_glob_does_not_cross_directories():
    assert m.path_glob_match("reports/2024-01-01_dry-run.md", "reports/*.md")
    assert not m.path_glob_match("reports/_archive/2024/2024-01-01_dry-run.md", "reports/*.md")
    assert m.path_glob_match("reports/_archive/2024/x.md", "reports/**/*.md")


def test_inventory_file_is_dry_run_only(tmp_path):
    inv_file = tmp_path / "inv.json"
    inv_file.write_text(json.dumps(inventory(repo("old-thing", pushed_at=iso(200)))))
    rc = m.main(["--mode", "archive", "--policy", str(ROOT / "retention.yml"), "--inventory-file", str(inv_file),
                 "--state-dir", str(tmp_path), "--reports-dir", str(tmp_path)])
    assert rc == 3


def test_enforce_requires_its_own_credential(tmp_path, monkeypatch):
    monkeypatch.delenv("MAINT_TOKEN_ENFORCE", raising=False)
    rc = m.main(["--mode", "enforce", "--confirm", "ENFORCE", "--policy", str(ROOT / "retention.yml"),
                 "--state-dir", str(tmp_path), "--reports-dir", str(tmp_path)])
    assert rc == 3


def test_read_only_client_refuses_writes():
    gh = m.GitHub(token=None, read_only=True)
    with pytest.raises(m.RefusedWrite):
        gh.request("PATCH", "/repos/kvond/anything", json={"archived": True})
    with pytest.raises(m.RefusedWrite):
        gh.request("DELETE", "/repos/kvond/anything/git/refs/heads/main")


def test_key_repo_parsing():
    assert m.key_repo("repo:kvond/x") == "kvond/x"
    assert m.key_repo("branch:kvond/x:feature/one") == "kvond/x"
    assert m.key_repo("issue:kvond/x#12") == "kvond/x"


# ------------------------------------------------------------------ end to end from a saved inventory

def test_end_to_end_offline(tmp_path):
    inv = inventory(repo("old-thing", pushed_at=iso(200)), repo("busy"))
    inv_file = tmp_path / "inv.json"
    inv_file.write_text(json.dumps(inv))
    rc = m.main(["--mode", "dry-run", "--policy", str(ROOT / "retention.yml"), "--inventory-file", str(inv_file),
                 "--state-dir", str(tmp_path / "state"), "--reports-dir", str(tmp_path / "reports"), "--today", TODAY.isoformat()])
    assert rc == 0
    report = (tmp_path / "reports" / "latest.md").read_text()
    assert "kvond/old-thing" in report and "proposed" in report
    flags = json.loads((tmp_path / "state" / "flags.json").read_text())
    assert "repo:kvond/old-thing" in flags


def test_enforce_requires_confirmation(tmp_path):
    rc = m.main(["--mode", "enforce", "--policy", str(ROOT / "retention.yml"), "--state-dir", str(tmp_path), "--reports-dir", str(tmp_path)])
    assert rc == 3


def test_enforce_refused_from_schedule(tmp_path, monkeypatch):
    monkeypatch.setenv("GITHUB_EVENT_NAME", "schedule")
    rc = m.main(["--mode", "enforce", "--confirm", "ENFORCE", "--policy", str(ROOT / "retention.yml"),
                 "--state-dir", str(tmp_path), "--reports-dir", str(tmp_path)])
    assert rc == 3


def test_schedule_forces_archive_down_to_dry_run(tmp_path, monkeypatch):
    """Even if someone dispatches archive from the schedule, the engine forces dry-run."""
    monkeypatch.setenv("GITHUB_EVENT_NAME", "schedule")
    inv_file = tmp_path / "inv.json"
    inv_file.write_text(json.dumps(inventory(repo("old-thing", pushed_at=iso(200)))))
    rc = m.main(["--mode", "archive", "--policy", str(ROOT / "retention.yml"), "--inventory-file", str(inv_file),
                 "--state-dir", str(tmp_path / "state"), "--reports-dir", str(tmp_path / "reports"), "--today", TODAY.isoformat()])
    assert rc == 0
    assert "mode: dry-run" in (tmp_path / "reports" / "latest.md").read_text()
