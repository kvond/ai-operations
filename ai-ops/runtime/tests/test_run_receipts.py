"""Tests for the optional route and estimated cost fields on run receipts.

Made-up job rows only; no student data.
"""
import importlib.util
import unittest
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[3]
SPEC = importlib.util.spec_from_file_location('run_receipts', ROOT / 'ai-ops/runtime/run_receipts.py')
rr = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(rr)

NY = ZoneInfo('America/New_York')


def receipt(**extra):
    base = {
        'job_id': 'test_job', 'work_bucket': 'test_bucket', 'attempt_id': 'test_job-2026-12-07-a1',
        'status': 'done', 'scheduled_for': '2026-12-07T14:15:00-05:00',
        'started_at': '2026-12-07T14:16:00-05:00', 'finished_at': '2026-12-07T14:20:00-05:00',
        'evidence_url': 'https://example.invalid/run', 'result': 'Staged 0 batches.',
        'next_action': 'None.',
    }
    base.update(extra)
    return base


def jobs():
    return rr.validate_jobs({
        'schema': 'expected-receipts/v1', 'time_zone': 'America/New_York',
        'jobs': [{'id': 'test_job', 'name': 'Test job', 'owner': 'AI', 'work_bucket': 'test_bucket',
                  'trigger': 'clock', 'days': ['mon'], 'time': '14:15', 'runtime': 'verified_running',
                  'receipt_channel_verified': True, 'receipt_due_minutes': 30, 'skill': 'README.md',
                  'skip_non_school_days': True}],
    })


class RouteAndCost(unittest.TestCase):
    def test_receipt_without_route_or_cost_is_accepted(self):
        self.assertEqual(rr.receipt_problems(receipt()), [])

    def test_known_routes_accepted_as_written_in_the_runs_tab(self):
        for written in ('script', 'Chat plan', 'API model', 'api_model', 'chat-plan'):
            self.assertEqual(rr.receipt_problems(receipt(route=written)), [], written)

    def test_unknown_route_refused(self):
        problems = rr.receipt_problems(receipt(route='Claude'))
        self.assertTrue(any('route must be' in p for p in problems))

    def test_dollar_cost_needs_its_price_date(self):
        self.assertTrue(any('date of the price' in p
                            for p in rr.receipt_problems(receipt(estimated_cost='$0.06'))))
        self.assertEqual(rr.receipt_problems(receipt(estimated_cost='$0.06 (prices 2026-12-05)')), [])

    def test_plan_and_free_tier_costs_accepted(self):
        for cost in ('plan', 'free tier'):
            self.assertEqual(rr.receipt_problems(receipt(estimated_cost=cost)), [], cost)

    def test_empty_cost_refused(self):
        self.assertTrue(rr.receipt_problems(receipt(estimated_cost='  ')))

    def test_route_and_cost_reach_the_report(self):
        report = rr.check(jobs(), [receipt(route='Chat plan', estimated_cost='plan')],
                          now=datetime(2026, 12, 7, 16, 0, tzinfo=NY),
                          since=datetime(2026, 12, 7, 0, 0, tzinfo=NY))
        self.assertEqual(len(report['runs']), 1)
        run = report['runs'][0]
        self.assertEqual(run['state'], 'received')
        self.assertEqual(run['route'], 'chat_plan')
        self.assertEqual(run['estimated_cost'], 'plan')

    def test_missing_run_has_no_route(self):
        report = rr.check(jobs(), [], now=datetime(2026, 12, 7, 16, 0, tzinfo=NY),
                          since=datetime(2026, 12, 7, 0, 0, tzinfo=NY))
        self.assertEqual(report['missing'][0]['route'], None)


if __name__ == '__main__':
    unittest.main()
