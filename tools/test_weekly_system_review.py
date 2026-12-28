"""Offline tests for tools/weekly_system_review.py. No network."""

import unittest
from datetime import datetime, timezone

from tools import weekly_system_review as w

NOW = datetime(2026, 12, 27, 13, 17, tzinfo=timezone.utc)


class WeeklySystemReviewTest(unittest.TestCase):
    def test_problem_runs_in_the_last_week_are_listed_and_skips_counted(self):
        runs = [
            {"created_at": "2026-12-26T10:00:00Z", "conclusion": "failure", "name": "repo-checks", "html_url": "u1"},
            {"created_at": "2026-12-26T11:00:00Z", "conclusion": "skipped", "name": "x", "html_url": "u2"},
            {"created_at": "2026-12-26T12:00:00Z", "conclusion": "success", "name": "y", "html_url": "u3"},
            {"created_at": "2026-12-10T12:00:00Z", "conclusion": "failure", "name": "old", "html_url": "u4"},
        ]
        lines, skipped = w.run_facts("kvond/ai-operations", runs, NOW)
        self.assertEqual(skipped, 1)
        self.assertEqual(len(lines), 1)
        self.assertIn("repo-checks · failure · Dec 26 · u1", lines[0])

    def test_pull_requests_are_flagged_for_conflicts_and_quiet_weeks(self):
        pulls = [
            {"number": 1, "title": "A", "created_at": "2026-12-01T00:00:00Z", "updated_at": "2026-12-02T00:00:00Z",
             "mergeable_state": "dirty", "draft": True, "html_url": "p1"},
            {"number": 2, "title": "B", "created_at": "2026-12-26T00:00:00Z", "updated_at": "2026-12-26T00:00:00Z",
             "mergeable_state": "clean", "draft": False, "html_url": "p2"},
        ]
        lines = w.pr_facts("kvond/school-skills", pulls, NOW)
        self.assertIn("conflicts with main", lines[0])
        self.assertIn("no change in 25 days", lines[0])
        self.assertIn("draft", lines[0])
        self.assertIn("nothing flagged", lines[1])

    def test_quiet_issues_skip_the_page_reviews_and_pull_requests(self):
        issues = [
            {"number": 41, "title": "System Hub", "updated_at": "2026-12-01T00:00:00Z",
             "labels": [{"name": "system hub page"}]},
            {"number": 56, "title": "Give Drive tidy an owner", "updated_at": "2026-12-05T00:00:00Z",
             "labels": [{"name": "status: waiting on Katherine"}]},
            {"number": 160, "title": "A PR", "updated_at": "2026-12-01T00:00:00Z", "labels": [], "pull_request": {}},
            {"number": 170, "title": "Weekly system review, December 20, 2026", "updated_at": "2026-12-01T00:00:00Z",
             "labels": []},
        ]
        lines = w.quiet_issue_facts(issues, NOW)
        self.assertEqual(len(lines), 1)
        self.assertIn("#56 Give Drive tidy an owner · status: waiting on Katherine", lines[0])

    def test_an_open_review_issue_stops_a_second_session(self):
        issues = [{"number": 160, "title": "Weekly system review PR", "pull_request": {}},
                  {"number": 170, "title": "Weekly system review, December 20, 2026"}]
        self.assertEqual(w.previous_open_review(issues)["number"], 170)
        self.assertIsNone(w.previous_open_review(issues[:1]))

    def test_title_and_ledger_use_the_eastern_date(self):
        late = datetime(2026, 12, 28, 3, 0, tzinfo=timezone.utc)  # Dec 27, 10 PM Eastern
        self.assertEqual(w.issue_title(late), "Weekly system review, December 27, 2026")
        self.assertTrue(w.ledger_line(late, "x").startswith("2026-12-27 · weekly-system-review workflow · "))

    def test_body_follows_the_system_hub_format_and_names_the_checklist(self):
        body = w.issue_body("kvond/ai-operations", {"runs": [], "skipped": 0, "pulls": [], "quiet": []}, NOW)
        for heading in ("### Outcome", "### Related", "### Owner", "### Source"):
            self.assertIn(heading, body)
        self.assertIn(w.CHECKLIST, body)
        self.assertIn("Private repositories were not read", body)
        self.assertNotIn("(", w.issue_title(NOW))


    def test_copilot_assignment_is_read_from_what_github_returned(self):
        self.assertTrue(w.copilot_assigned({"assignees": [{"login": "Copilot"}]}))
        self.assertTrue(w.copilot_assigned({"assignees": [{"login": "copilot-swe-agent[bot]"}]}))
        self.assertFalse(w.copilot_assigned({"assignees": []}))
        self.assertFalse(w.copilot_assigned({"assignees": None}))


    def test_the_skip_line_says_what_the_open_issue_waits_on(self):
        waiting = {"number": 170, "labels": [{"name": "status: waiting on Katherine"}]}
        working = {"number": 171, "labels": [{"name": "status: in progress"}]}
        self.assertIn("no Copilot report exists", w.skip_note(waiting, NOW))
        self.assertIn("reads the report and closes it", w.skip_note(working, NOW))


if __name__ == "__main__":
    unittest.main()
