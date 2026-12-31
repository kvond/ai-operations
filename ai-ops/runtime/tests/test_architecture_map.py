"""Deterministic school architecture map: evidence boundaries, drift and invalid input."""
from contextlib import nullcontext
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

PATH = Path(__file__).resolve().parents[1] / 'architecture_map.py'
spec = importlib.util.spec_from_file_location('architecture_map', PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ArchitectureMapTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(module.DATA.read_text())
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.source = Path(self.temp.name) / 'state.json'
        self.output = Path(self.temp.name) / 'map.md'
        self.dated(timedelta(seconds=-1))

    def invoke(self, check=False):
        self.source.write_text(json.dumps(self.data))
        args = ['--data', str(self.source), '--output', str(self.output)]
        if check: args.append('--check' if check is True else check)
        with patch('sys.stdout', new_callable=io.StringIO), patch('sys.stderr', new_callable=io.StringIO) as err:
            code = module.main(args)
        self.stderr = err.getvalue()
        return code

    CONDITIONS = {'future': 'snapshot dated in the future',
                  'missing': 'output missing', 'differs': 'output differs from the rebuild of the data file'}

    def assertNamesOnly(self, *expected):
        """The --check message names each expected condition and no other."""
        for key, phrase in self.CONDITIONS.items():
            with self.subTest(condition=key):
                (self.assertIn if key in expected else self.assertNotIn)(phrase, self.stderr)

    def dated(self, change):
        """Move the snapshot and every observation to now + change, as the old/future test does."""
        stamp = (datetime.now(timezone.utc) + change).isoformat()
        self.data['updated_at'] = stamp
        for node in self.data['nodes']: node['observed_at'] = stamp
        return stamp

    def test_canonical_map_has_three_trunks_real_links_and_conditional_actions(self):
        document = module.render_observations(self.data)
        for title in module.TRUNKS.values(): self.assertIn(title, document)
        self.assertIn('## My actions', document)
        self.assertIn('None newly required', document)
        self.assertIn('classroom --> my_actions', document)
        self.assertIn('Schoology', document)
        self.assertIn('linkStyle', document)
        self.assertIn('Usage unavailable', document)
        self.assertIn('not a live health check', document)
        self.assertIn('not a second posting log', document)
        self.assertIn('## Current policy notes', document)

    def test_unchanged_render_is_reproducible_and_check_is_read_only(self):
        self.assertEqual(self.invoke(), 0)
        original = self.output.read_bytes()
        self.assertEqual(self.invoke(check=True), 0)
        self.assertEqual(self.output.read_bytes(), original)
        self.assertEqual(module.render(self.data), module.render(deepcopy(self.data)))

    def test_drift_or_missing_output_never_claims_updated_or_rewrites_it(self):
        self.assertEqual(self.invoke(check=True), 2)
        self.assertFalse(self.output.exists())
        self.output.write_text('Teacher review text')
        self.assertEqual(self.invoke(check=True), 2)
        self.assertEqual(self.output.read_text(), 'Teacher review text')

    def test_future_snapshot_holds_even_when_document_matches(self):
        self.dated(timedelta(days=1))
        self.assertEqual(self.invoke(), 0)
        before = self.output.read_bytes()
        self.assertEqual(self.invoke(check=True), 2)
        self.assertEqual(self.output.read_bytes(), before)

    def test_render_check_never_consults_the_wall_clock(self):
        class NoClock(datetime):
            @classmethod
            def now(cls, *args, **kwargs):
                raise AssertionError('Render-only check consulted the wall clock')

        for change in (timedelta(days=-400), timedelta(days=400)):
            with self.subTest(change=change):
                self.dated(change)
                self.assertEqual(self.invoke(), 0)
                before = self.output.read_bytes()
                with patch.object(module, 'datetime', NoClock):
                    self.assertEqual(self.invoke(check='--check-render'), 0)
                    self.assertEqual(self.stderr, '')
                    self.assertEqual(self.output.read_bytes(), before)
                    self.output.write_text('Drift')
                    self.assertEqual(self.invoke(check='--check-render'), 2)
                    self.assertNamesOnly('differs')
                    self.output.unlink()
                    self.assertEqual(self.invoke(check='--check-render'), 2)
                    self.assertNamesOnly('missing')

    def test_committed_map_matches_its_data(self):
        self.assertEqual(module.main(['--check-render']), 0)

    def test_check_names_a_future_snapshot_with_its_timestamp(self):
        stamp = self.dated(timedelta(days=1))
        self.assertEqual(self.invoke(), 0)
        self.assertEqual(self.invoke(check=True), 2)
        self.assertNamesOnly('future')
        self.assertIn(f'updated_at {stamp} is later than now', self.stderr)

    def test_check_names_a_missing_output_with_its_path(self):
        self.assertEqual(self.invoke(check=True), 2)
        self.assertFalse(self.output.exists())
        self.assertNamesOnly('missing')
        self.assertIn(f'output missing: {self.output}', self.stderr)

    def test_check_names_an_output_that_differs_from_the_rebuild(self):
        self.output.write_text('Teacher review text')
        self.assertEqual(self.invoke(check=True), 2)
        self.assertEqual(self.output.read_text(), 'Teacher review text')
        self.assertNamesOnly('differs')
        self.assertIn(f'{self.output} does not match a fresh render of {self.source}', self.stderr)

    def test_check_names_every_failed_condition_not_only_the_first(self):
        self.dated(timedelta(days=1))
        self.output.write_text('Teacher review text')
        self.assertEqual(self.invoke(check=True), 2)
        self.assertNamesOnly('future', 'differs')
        self.output.unlink()
        self.assertEqual(self.invoke(check=True), 2)
        self.assertNamesOnly('future', 'missing')

    def test_matching_check_reports_no_failed_condition(self):
        self.assertEqual(self.invoke(), 0)
        self.assertEqual(self.invoke(check=True), 0)
        self.assertEqual(self.stderr, '')

    def test_unreadable_output_keeps_its_exit_codes(self):
        """Exit 1 for a past or current snapshot; exit 2 once a future-dated snapshot has failed."""
        real_exists = Path.exists
        def exists_denied(path, *args, **kwargs):
            if path == self.output: raise PermissionError(13, 'Permission denied', str(path))
            return real_exists(path, *args, **kwargs)
        cases = {'directory': (lambda: self.output.mkdir(), None, 'IsADirectoryError'),
                 'not utf-8': (lambda: self.output.write_bytes(b'\xff\xfe\x00 not text'), None, 'UnicodeDecodeError'),
                 'exists() denied': (lambda: None, exists_denied, 'PermissionError')}
        fresh_data = deepcopy(self.data)
        for name, (make, exists, error) in cases.items():
            for change, expected in ((None, 1), (timedelta(days=-2), 1), (timedelta(days=1), 2)):
                with self.subTest(output=name, change=change):
                    self.data = deepcopy(fresh_data)
                    if change is not None: self.dated(change)
                    if self.output.is_dir(): self.output.rmdir()
                    elif self.output.exists(): self.output.unlink()
                    make()
                    denied = patch.object(Path, 'exists', exists_denied) if exists else nullcontext()
                    with denied:
                        self.assertEqual(self.invoke(check=True), expected)
                    if expected == 1:
                        self.assertEqual(self.stderr.strip(), f'Map input invalid or unavailable: {error}')
                    else:
                        self.assertNamesOnly('future')
                        self.assertIn(f'output could not be checked: {self.output} ({error})', self.stderr)

    def test_check_age_edges_are_inclusive_and_exact(self):
        """Any past snapshot passes, including one older than 24 hours; one microsecond in the future fails."""
        frozen_at = datetime(2026, 11, 28, 12, 0, tzinfo=timezone.utc)
        class FrozenClock(datetime):
            @classmethod
            def now(cls, tz=None): return frozen_at.astimezone(tz)
        cases = [(timedelta(days=-400), 0, ()),
                 (timedelta(hours=-24, microseconds=-1), 0, ()),
                 (timedelta(hours=-24), 0, ()),
                 (timedelta(0), 0, ()),
                 (timedelta(microseconds=1), 2, ('future',))]
        for offset, expected, named in cases:
            with self.subTest(offset=offset):
                stamp = (frozen_at + offset).isoformat()
                self.data['updated_at'] = stamp
                for node in self.data['nodes']: node['observed_at'] = stamp
                self.assertEqual(self.invoke(), 0)
                with patch.object(module, 'datetime', FrozenClock):
                    self.assertEqual(self.invoke(check=True), expected)
                self.assertNamesOnly(*named)
                if named == ('future',):
                    self.assertIn(f'updated_at {stamp} is later than now', self.stderr)
                else:
                    self.assertEqual(self.stderr, '')

    def test_unknown_grade_state_is_not_promoted_by_a_verified_deployment(self):
        document = module.render_observations(self.data)
        self.assertEqual(next(n for n in self.data['nodes'] if n['id'] == 'ic')['state'], 'unverified')
        self.assertIn('Current saved', document)
        self.assertIn('Changed', document)
        self.assertIn('Class notes: deployed and readable', document)
        self.assertIn('verified_done', document)
        self.assertIn('no live report acceptance', document)

    def test_missing_evidence_invalid_status_and_foreign_trunk_are_refused(self):
        for key, value in [('evidence', []), ('state', 'probably_done'), ('trunk', 'new_platform')]:
            data = deepcopy(self.data); data['nodes'][0][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError): module.render(data)

    def test_duplicate_nodes_and_dangling_or_duplicate_edges_are_refused(self):
        changes = [lambda d: d['nodes'].append(deepcopy(d['nodes'][0])),
                   lambda d: d['nodes'][0].update(id='classroom'),
                   lambda d: d['dependencies'][0].update(to='missing'),
                   lambda d: d['dependencies'].append(deepcopy(d['dependencies'][0]))]
        for change in changes:
            data = deepcopy(self.data); change(data)
            with self.assertRaises(ValueError): module.render(data)

    def test_url_guard_rejects_credentials_active_schemes_and_query_payloads(self):
        for address in ['javascript:alert(1)', 'https://github.com@evil.example/kvond/optimized-system',
                        'https://user:password@github.com/kvond/optimized-system',
                        'https://github.com/kvond/optimized-system?token=private',
                        'https://github.com/kvond/optimized-system/../../someone/another-repo',
                        'https://github.com/kvond/optimized-system#x)![remote](https://example.invalid/pixel)',
                        'https://github.com/kvond/optimized-system#space fragment',
                        'https://github.com/kvond/optimized-system//ambiguous',
                        'https://drive.google.com/file/d/private', 'file:///private/history',
                        'https://answerableteaching.slack.com/client/private']:
            data = deepcopy(self.data); data['nodes'][0]['evidence'][0]['url'] = address
            with self.subTest(address=address), self.assertRaises(ValueError): module.render(data)

    def test_text_cannot_inject_markup_or_new_mermaid_statements(self):
        data = deepcopy(self.data)
        data['nodes'][0]['label'] = '<script>alert("x")</script> [another] | link'
        document = module.render_observations(data)
        self.assertNotIn('<script>', document)
        self.assertIn('&lt;script&gt;', document)
        data['nodes'][0]['label'] = 'title\nnew_node["hidden"]'
        with self.assertRaises(ValueError): module.render(data)

    def test_future_observation_naive_timestamp_and_unknown_payload_fields_hold(self):
        changes = [lambda d: d['nodes'][0].update(observed_at='2099-01-01T00:00:00Z'),
                   lambda d: d.update(updated_at='2026-10-25T00:00:00'),
                   lambda d: d.update(student_rows=[]),
                   lambda d: d['policy_notes'].append({'decided_on': '2026-11-23', 'text': 'x', 'owner': 'y'}),
                   lambda d: d['policy_notes'].append({'decided_on': 'November 23', 'text': 'x'})]
        for change in changes:
            data = deepcopy(self.data); change(data)
            with self.assertRaises(ValueError): module.render(data)

    def test_invalid_source_cannot_replace_an_existing_map(self):
        self.output.write_text('Existing verified map')
        self.data['nodes'][0]['evidence'] = []
        self.assertEqual(self.invoke(), 1)
        self.assertEqual(self.output.read_text(), 'Existing verified map')


    def test_handoffs_are_rendered_and_lookup_is_reference_only(self):
        document = module.render(self.data)
        self.assertIn('## Operational handoffs', document)
        self.assertIn('school_claude_handoff', document)
        self.assertIn('returned_scan_intake', document)
        scan = module.lookup_handoff(self.data, 'returned_scan_intake')
        self.assertEqual(scan['next_route'], 'school_claude_handoff')
        self.assertEqual(scan['runtime_state'], 'unverified')
        self.source.write_text(json.dumps(self.data))
        with patch('sys.stdout', new_callable=io.StringIO) as out:
            self.assertEqual(module.main(['--data', str(self.source), '--output',
                                         str(self.output), '--handoff', 'returned_scan_intake']), 0)
        self.assertEqual(json.loads(out.getvalue()), scan)
        self.assertFalse(self.output.exists())
        with self.assertRaises(ValueError):
            module.lookup_handoff(self.data, 'not_a_route')

    def test_handoff_rejects_false_live_proof_dangling_routes_and_private_urls(self):
        changes = [
            lambda d: d['handoffs'][0].update(runtime_state='verified'),
            lambda d: d['handoffs'][1].update(next_route='unknown_route'),
            lambda d: d['handoffs'].append(deepcopy(d['handoffs'][0])),
            lambda d: d['handoffs'][0].update(student_rows=[]),
            lambda d: d['handoffs'][0]['refs'][0].update(url='https://drive.google.com/file/d/private'),
        ]
        for change in changes:
            data = deepcopy(self.data)
            change(data)
            with self.assertRaises(ValueError):
                module.render(data)


    def test_generic_topology_has_two_course_routes_and_two_devices(self):
        document = module.render(self.data)
        for title in ('Biology: HTML Lesson Host', 'Forensics and Anatomy: slide decks',
                      'Home laptop', 'School computer', 'Operational handoffs'):
            self.assertIn(title, document)
        self.assertIn('biology -->', document)
        self.assertIn('slide_courses -->', document)
        self.assertIn('home -->', document)
        self.assertNotIn('Cycle 08', document)
        self.assertNotIn('SageModeler', document)
        self.assertIn('Cycle 08', module.render_observations(self.data))
        route = module.lookup_handoff(self.data, 'school_claude_handoff')
        # The Import CSV pickup was retired on December 3, 2026; the morning
        # schoology_chrome_run in the signed-in Red Clay Chrome replaced it.
        self.assertIn('Retired', route['title'])
        self.assertIn('schoology_chrome_run', route['trigger'])
        self.assertIn('no run edits or reconciles the old routine', route['trigger'])
        self.assertIn('Red Clay Chrome', route['receiver'])

    def test_one_route_through_desktop_commander_and_no_school_claude_schedule(self):
        document = module.render(self.data)
        route = module.lookup_handoff(self.data, 'school_claude_handoff')
        self.assertNotIn('school_schedule', document)
        self.assertNotIn('2:15', document)
        self.assertIn('One route', route['pickup'])
        self.assertIn('No Desktop Commander pickup and no second queue', route['pickup'])
        self.assertIn('only Schoology writer', route['receiver'])
        self.assertEqual([e['to'] for e in self.data['topology']['edges'] if e['from'] == 'home'],
                         ['school', 'school_alt'])
        scan = module.lookup_handoff(self.data, 'returned_scan_intake')
        self.assertNotIn('four daily', scan['pickup'])
        self.assertIn('next sweep', scan['pickup'])

    def test_claude_duet_is_the_only_agenda_notes_writer(self):
        # Katherine, 2026-12-30: "lets mae it be duet - duet is basically running school now."
        writers = [n for n in self.data['topology']['nodes'] if 'writes agenda notes' in n['owner']]
        self.assertEqual([n['id'] for n in writers], ['dates'])
        self.assertTrue(writers[0]['owner'].startswith('Claude Duet'))
        self.assertFalse([n for n in self.data['topology']['nodes'] if 'writes the Agenda' in n['owner']])
        plan = next(n for n in self.data['topology']['nodes'] if n['id'] == 'plan')
        self.assertIn('never writes it', plan['owner'])

    def test_steps_live_in_the_operating_map_not_here(self):
        document = module.render(self.data)
        self.assertIn('## Who does each step', document)
        self.assertIn('(https://github.com/kvond/ai-operations/blob/main/OPERATING_MAP.md)', document)
        self.assertNotIn('| Job | Owner |', document)
        for key in ('owner', 'runs_on', 'ref'):
            data = deepcopy(self.data)
            del data['topology']['nodes'][0][key]
            with self.assertRaises(ValueError):
                module.render(data)
        for change in (lambda n: n.update(trigger='a second home for timing'),
                       lambda n: n.update(runs_on='phone')):
            data = deepcopy(self.data)
            change(data['topology']['nodes'][0])
            with self.assertRaises(ValueError):
                module.render(data)

    def test_documented_routes_are_not_reported_as_verified_automation(self):
        document = module.render(self.data)
        section = document.split('## Documented and verified', 1)[1]
        for route in self.data['handoffs']:
            self.assertIn('`' + route['id'] + '` | No: runtime unverified', section)
        data = deepcopy(self.data)
        del data['handoffs'][0]['acceptance']
        with self.assertRaises(ValueError):
            module.render(data)

    def test_topology_rejects_dangling_edges_and_private_refs(self):
        for change in (lambda d: d['topology']['edges'][0].update(to='unknown'),
                       lambda d: d['topology']['nodes'][0].update(ref='https://drive.google.com/private'),
                       lambda d: d['topology']['nodes'].append(deepcopy(d['topology']['nodes'][0]))):
            data = deepcopy(self.data)
            change(data)
            with self.assertRaises(ValueError):
                module.render(data)


if __name__ == '__main__':
    unittest.main()
