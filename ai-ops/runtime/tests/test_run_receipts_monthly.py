"""A monthly clock job is expected only in its week of the month. No school data."""

from datetime import datetime
import importlib.util
from pathlib import Path
import unittest
from zoneinfo import ZoneInfo

RUNTIME = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('run_receipts_monthly', RUNTIME / 'run_receipts.py')
rr = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(rr)
ZONE = ZoneInfo('America/New_York')


def job(**extra):
    base = {'id': 'savings_scan', 'name': 'Savings scan', 'owner': 'AI', 'days': ['sat'], 'time': '08:00',
            'receipt_due_minutes': 60, 'work_bucket': 'savings_scan', 'skill': 'schedule/README.md',
            'runtime': 'verified_running', 'receipt_channel_verified': True, 'skip_non_school_days': False}
    base.update(extra)
    return rr.validate_jobs({'schema': 'expected-receipts/v1', 'time_zone': 'America/New_York', 'jobs': [base]})[0]


class MonthlyJob(unittest.TestCase):
    def test_first_saturday_only(self):
        found = rr.occurrences(job(week_of_month=1), datetime(2026, 12, 1, tzinfo=ZONE), datetime(2027, 1, 31, tzinfo=ZONE))
        self.assertEqual([d.date().isoformat() for d in found], ['2026-12-05', '2027-01-02'])

    def test_without_week_every_saturday(self):
        found = rr.occurrences(job(), datetime(2026, 12, 1, tzinfo=ZONE), datetime(2026, 12, 31, tzinfo=ZONE))
        self.assertEqual(len(found), 4)

    def test_bad_week_is_refused(self):
        with self.assertRaises(ValueError):
            job(week_of_month=6)


if __name__ == '__main__':
    unittest.main()
