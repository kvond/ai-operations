import tempfile
import unittest
import json
from datetime import datetime, timezone
from unittest.mock import MagicMock, patch
from pathlib import Path
from urllib.error import URLError

from tools.maintenance_backlog import merge_backlog
from tools.maintenance_baseline import (
    fetch_action_runs,
    render_markdown,
    scan_markdown_links,
    scan_schedule_contract,
)


class MarkdownLinkTests(unittest.TestCase):
    def test_checks_local_files_and_heading_anchors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "guide.md").write_text("# Good heading\n", encoding="utf-8")
            (root / "guide-pages").mkdir()
            (root / "index.md").write_text(
                "[good](guide.md#good-heading) [directory](guide-pages/) "
                "[root-relative](/guide.md) [missing](absent.md) "
                "[bad anchor](guide.md#nope)\n",
                encoding="utf-8",
            )

            findings = scan_markdown_links({"kvond/ai-operations": root})

        self.assertEqual(
            [item["category"] for item in findings],
            ["broken_local_link", "broken_local_anchor"],
        )

    def test_checks_links_into_second_repository(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            school_skills = root / "school-skills"
            ai_operations = root / "ai-operations"
            (school_skills / "skills" / "sample").mkdir(parents=True)
            (school_skills / "skills" / "sample" / "SKILL.md").write_text(
                "# Sample\n", encoding="utf-8"
            )
            ai_operations.mkdir()
            (ai_operations / "index.md").write_text(
                "[skill](https://github.com/kvond/school-skills/blob/main/skills/sample/SKILL.md)\n",
                encoding="utf-8",
            )

            findings = scan_markdown_links(
                {
                    "kvond/ai-operations": ai_operations,
                    "kvond/school-skills": school_skills,
                }
            )

        self.assertEqual(findings, [])


class ScheduleContractTests(unittest.TestCase):
    def test_reports_missing_owner_trigger_result_and_receipt_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            schedule = Path(tmp) / "school-schedule.json"
            schedule.write_text(
                '{"jobs":[{"id":"example","owner_role":"","trigger":{},'
                '"completion_evidence":[],"outputs":[],"receipt_location":"",'
                '"skill_urls":[]}]}\n',
                encoding="utf-8",
            )

            findings = scan_schedule_contract(schedule, {})

        self.assertEqual(
            {item["detail"] for item in findings},
            {
                "example has no owner_role",
                "example has no trigger",
                "example has no completion_evidence",
                "example has no outputs",
                "example has no receipt_location",
                "example has no skill_urls",
            },
        )

    def test_invalid_schedule_is_reported_instead_of_crashing(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "schedule.json"
            for content in ('{bad', '{"jobs": "not-an-array"}', '{"jobs": [null]}'):
                with self.subTest(content=content):
                    path.write_text(content, encoding="utf-8")
                    findings = scan_schedule_contract(path, {})
                    self.assertEqual(findings[0]["category"], "invalid_schedule_contract")

    def test_invalid_job_field_types_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "schedule.json"
            path.write_text(json.dumps({"jobs": [{
                "id": "sample", "owner_role": 4, "trigger": "wrong",
                "completion_evidence": "wrong", "outputs": [None],
                "receipt_location": 1, "skill_urls": ["not an object"],
            }]}), encoding="utf-8")
            details = {finding["detail"] for finding in scan_schedule_contract(path, {})}
        self.assertIn("sample trigger must be an object", details)
        self.assertIn("sample completion_evidence must be an array", details)
        self.assertIn("sample outputs entries must be nonempty strings", details)
        self.assertIn("sample skill entries must contain a URL", details)

    def test_job_identifier_must_be_a_nonempty_string(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "schedule.json"
            for value in (None, 42, ""):
                with self.subTest(value=value):
                    path.write_text(json.dumps({"jobs": [{"id": value}]}), encoding="utf-8")
                    findings = scan_schedule_contract(path, {})
                    self.assertTrue(any("nonempty string id" in item["detail"] for item in findings))

    @patch("tools.maintenance_baseline.urlopen", side_effect=URLError("offline"))
    def test_actions_api_failure_is_returned_as_incomplete_evidence(self, _urlopen):
        findings, error = fetch_action_runs("kvond/ai-operations")

        self.assertEqual(findings, [])
        self.assertIn("Could not read public Actions metadata", error)

    @patch("tools.maintenance_baseline.urlopen")
    def test_scans_more_than_one_page_and_ignores_non_main_runs(self, urlopen):
        created = datetime.now(timezone.utc).isoformat()
        run = {"created_at": created, "head_branch": "main", "conclusion": "success"}
        failure = {"created_at": created, "head_branch": "main", "conclusion": "failure",
                   "html_url": "https://github.com/kvond/ai-operations/actions/runs/10"}
        other = dict(failure, head_branch="feature")
        responses = []
        for runs in ([run] * 100, [failure, other]):
            response = MagicMock()
            response.__enter__.return_value.read.return_value = json.dumps({"workflow_runs": runs}).encode()
            responses.append(response)
        urlopen.side_effect = responses

        findings, error = fetch_action_runs("kvond/ai-operations")

        self.assertIsNone(error)
        self.assertEqual(len(findings), 1)
        self.assertEqual(urlopen.call_count, 2)


class BacklogTests(unittest.TestCase):
    def test_preserves_existing_work_and_deduplicates_future_reports(self):
        finding = {"category": "broken_local_link", "repository": "kvond/ai-operations",
                   "path": "file.md", "detail": "missing target"}
        report = render_markdown([finding, finding], ["Private receipt is unverified."])
        original = "Human note: still investigating.\n"
        merged = merge_backlog(original, report)

        self.assertIn("Human note: still investigating.", merged)
        self.assertEqual(merged.count("missing target"), 1)
        self.assertIn("Private receipt is unverified.", merged)
        self.assertEqual(merge_backlog(merged, render_markdown([], [])), merged)
        self.assertEqual(merge_backlog(merged, report), merged)

    def test_fails_instead_of_truncating_an_oversized_backlog(self):
        with self.assertRaises(ValueError):
            merge_backlog("x" * 60_001, "")

    @patch("tools.maintenance_backlog.gh")
    @patch.dict("os.environ", {"REPOSITORY": "kvond/ai-operations"})
    def test_detects_existing_closed_backlog_across_pages(self, gh):
        from tools.maintenance_backlog import main

        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "report.md"
            report.write_text("report", encoding="utf-8")
            gh.return_value = json.dumps([
                [{"title": "other", "state": "open"}],
                [{"title": "Weekly maintenance baseline backlog", "state": "closed"}],
            ])
            with patch.dict("os.environ", {"REPORT_PATH": str(report)}):
                with self.assertRaisesRegex(SystemExit, "existing backlog is closed"):
                    main()


if __name__ == "__main__":
    unittest.main()
