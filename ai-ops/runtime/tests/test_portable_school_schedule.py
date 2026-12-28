"""Run portable scheduling behavior and generated-map checks in existing CI."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


class GeneratedSchedule(unittest.TestCase):
    def test_map_and_receipt_projection_match_source(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / 'schedule/render_map.py'), '--check'],
            cwd=ROOT, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_receipt_inventory_does_not_enable_unverified_jobs(self):
        spec = importlib.util.spec_from_file_location(
            'portable_receipt_validation', ROOT / 'ai-ops/runtime/run_receipts.py')
        receipts = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(receipts)
        jobs = receipts.load_jobs()
        self.assertTrue(jobs)
        self.assertTrue(all(j['runtime'] == 'runtime_unverified' for j in jobs))
        self.assertTrue(all(not j['receipt_channel_verified'] for j in jobs))
        registry = json.loads((ROOT / 'ai-ops/architecture/expected-receipts.json').read_text())
        timer_windows = {item['id']: item for item in registry['timer_windows']}
        self.assertEqual(timer_windows['schoology_api_post_morning']['start'], '07:00')
        self.assertEqual(timer_windows['schoology_api_post_backup']['start'], '15:00')
        self.assertNotIn('schoology_api_post_morning', {job['id'] for job in jobs})
        self.assertNotIn('schoology_api_post_backup', {job['id'] for job in jobs})
        self.assertIn('Last run date', timer_windows['schoology_api_post_morning']['receipt_contract']['empty_pass'])
        self.assertIn('Posted log', timer_windows['schoology_api_post_morning']['receipt_contract']['posted_batch'])


def load_tests(loader, standard_tests, pattern):
    spec = importlib.util.spec_from_file_location(
        'portable_school_behavior_tests', ROOT / 'schedule/test_schedule.py')
    behavior = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(behavior)
    standard_tests.addTests(loader.loadTestsFromModule(behavior))
    return standard_tests
