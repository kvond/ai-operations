"""Render the reference-only optimized-system audit. No network or work execution."""
import argparse
from datetime import datetime, timedelta, timezone
import html
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'ai-ops/architecture/system-state.json'
OUTPUT = ROOT / 'ai-ops/architecture/overview.md'
STATES = {'verified_done': 'Verified done', 'in_progress': 'In progress',
          'still_needed': 'Still needed', 'blocked': 'Blocked',
          'no_longer_needed': 'No longer needed', 'unverified': 'Unverified'}
TRUNKS = {'ic': 'IC interactions', 'hub': 'Teaching Hub', 'slides': 'Lesson Slides'}
NODE_FIELDS = {'id', 'label', 'owner', 'runs_on', 'ref'}
DEVICES = {'home_laptop', 'school_computer', 'other'}


def instant(value):
    if not isinstance(value, str):
        raise ValueError('Timestamp must include a timezone.')
    try:
        result = datetime.fromisoformat(value.replace('Z', '+00:00'))
        if result.utcoffset() is None:
            raise ValueError()
        return result.astimezone(timezone.utc)
    except (ValueError, TypeError):
        raise ValueError('Timestamp must include a timezone.') from None


def text(value):
    if not isinstance(value, str) or not value.strip() or len(value) > 700 or any(ord(c) < 32 for c in value):
        raise ValueError('Expected bounded, nonempty plain text.')
    return value


def url(value):
    value = text(value)
    if re.search(r'[\s<>()\[\]`"\\]', value):
        raise ValueError('Unsafe evidence URL characters.')
    parsed = urlsplit(value)
    if (parsed.scheme != 'https' or parsed.username or parsed.password or parsed.port
            or parsed.query or parsed.netloc not in {'github.com', 'answerableteaching.slack.com'}):
        raise ValueError('Evidence must use a canonical GitHub or public Slack reference.')
    if (any(part in {'.', '..'} for part in parsed.path.split('/')) or '//' in parsed.path
            or (parsed.fragment and not re.fullmatch(r'[A-Za-z0-9_-]{1,160}', parsed.fragment))):
        raise ValueError('Unsafe evidence path or fragment.')
    if parsed.netloc == 'github.com':
        if not re.fullmatch(r'/kvond/(?:optimized-system|school-workflow-hub|school-skills|ai-operations)(?:/[A-Za-z0-9_./-]+)?', parsed.path):
            raise ValueError('Unrecognized repository reference.')
    elif not re.fullmatch(r'/archives/C[A-Z0-9]+/p[0-9]+', parsed.path):
        raise ValueError('Evidence must use an original Slack permalink.')
    return value


def validate_handoffs(routes):
    if not isinstance(routes, list) or len(routes) > 10:
        raise ValueError('Invalid handoff routes.')
    ids = set()
    fields = {'id', 'title', 'runtime_state', 'trigger', 'source', 'sender',
              'receiver', 'pickup', 'steps', 'receipt', 'hold', 'teacher_action',
              'acceptance', 'next_route', 'refs'}
    for route in routes:
        if not isinstance(route, dict) or set(route) != fields:
            raise ValueError('Invalid handoff fields.')
        ident = route['id']
        if (not isinstance(ident, str) or not re.fullmatch(r'[a-z][a-z0-9_]{0,40}', ident)
                or ident in ids):
            raise ValueError('Invalid or duplicate handoff id.')
        ids.add(ident)
        if route['runtime_state'] != 'unverified':
            raise ValueError('Live handoff proof belongs in private run receipts.')
        for key in ('title', 'trigger', 'source', 'sender', 'receiver', 'pickup',
                    'receipt', 'hold', 'teacher_action', 'acceptance'):
            text(route[key])
        steps = route['steps']
        if not isinstance(steps, list) or not 1 <= len(steps) <= 10:
            raise ValueError('Expected bounded handoff steps.')
        for item in steps:
            text(item)
        refs = route['refs']
        if not isinstance(refs, list) or not 1 <= len(refs) <= 8:
            raise ValueError('Expected canonical handoff references.')
        for item in refs:
            if not isinstance(item, dict) or set(item) != {'label', 'url'}:
                raise ValueError('Invalid handoff reference.')
            text(item['label']); url(item['url'])
        if route['next_route'] is not None and not isinstance(route['next_route'], str):
            raise ValueError('Invalid next handoff route.')
    for route in routes:
        if route['next_route'] is not None and (route['next_route'] not in ids or route['next_route'] == route['id']):
            raise ValueError('Dangling or self-referential handoff route.')


def handoff_lines(data):
    routes = data.get('handoffs', [])
    if not routes:
        return []
    lines = ['## Operational handoffs', '', "Read these routes before coordinating across accounts. They are procedure references, not dated live observations, a dispatch API, or permission to change a saved task. Verify the actual owner, source, authorization and receipt at runtime; do not claim unverified handoffs ran.", '']
    fields = [('Trigger', 'trigger'), ('Source', 'source'), ('Sender', 'sender'),
              ('Receiver', 'receiver'), ('Pickup', 'pickup'), ('Receipt', 'receipt'),
              ('Hold / recovery', 'hold'), ('Teacher action', 'teacher_action'),
              ('Verified working when', 'acceptance')]
    for route in routes:
        lines += ['### ' + md(route['title']), '',
                  'Route ID: `' + route['id'] + '` · Runtime: **' + md(route['runtime_state']) + '**', '',
                  '| Boundary | Contract |', '| --- | --- |']
        lines += ['| ' + title + ' | ' + md(route[key]) + ' |' for title, key in fields]
        lines += ['', 'Steps:', '']
        lines += [f'{i}. {md(item)}' for i, item in enumerate(route['steps'], 1)]
        lines.append('')
        if route['next_route']:
            lines += ['Next route: `' + route['next_route'] + '`.', '']
        lines += [f"- [{md(item['label'])}]({item['url']})" for item in route['refs']]
        lines.append('')
    lines += ["Lookup from the repository root: `python3 ai-ops/runtime/architecture_map.py --handoff school_claude_handoff` or `--handoff returned_scan_intake`. Any AI with GitHub read access can read the same `handoffs` array in [system-state.json](system-state.json). This lookup does not execute anything.", '']
    return lines


def lookup_handoff(data, ident):
    validate(data)
    for route in data.get('handoffs', []):
        if route['id'] == ident:
            return route
    raise ValueError('Unknown handoff route.')


def validate(data):
    required = {'schema', 'updated_at', 'trunks', 'nodes', 'dependencies', 'costs', 'my_actions'}
    if (not isinstance(data, dict) or set(data) - {'policy_notes', 'handoffs', 'topology'} != required
            or data['schema'] != 'classroom-map/v1'):
        raise ValueError('Invalid classroom map schema.')
    notes = data.get('policy_notes', [])
    if not isinstance(notes, list) or len(notes) > 10:
        raise ValueError('Invalid policy notes.')
    for note in notes:
        if (not isinstance(note, dict) or set(note) != {'decided_on', 'text'}
                or not isinstance(note['decided_on'], str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', note['decided_on'])):
            raise ValueError('A policy note needs a decision date and text.')
        text(note['text'])
    validate_handoffs(data.get('handoffs', []))
    if 'topology' in data:
        validate_topology(data['topology'])
    updated = instant(data['updated_at'])
    if data['trunks'] != TRUNKS:
        raise ValueError('Keep the three canonical trunks.')
    if not isinstance(data['nodes'], list) or not 3 <= len(data['nodes']) <= 30:
        raise ValueError('Expected bounded map nodes.')
    ids = set()
    for node in data['nodes']:
        if not isinstance(node, dict) or set(node) != {'id', 'trunk', 'label', 'state', 'owner', 'observed_at', 'evidence', 'recovery_ref', 'next_action', 'teacher_action', 'blocker'}:
            raise ValueError('Invalid node fields.')
        ident = node['id']
        if (not isinstance(ident, str) or not re.fullmatch(r'[a-z][a-z0-9_]{0,40}', ident)
                or ident in ids or ident in {'classroom', 'my_actions'}):
            raise ValueError('Invalid or duplicate node id.')
        ids.add(ident)
        if node['trunk'] not in TRUNKS or node['state'] not in STATES:
            raise ValueError('Invalid trunk or state.')
        for key in ('label', 'owner', 'recovery_ref', 'next_action', 'teacher_action', 'blocker'):
            text(node[key])
        if instant(node['observed_at']) > updated:
            raise ValueError('An observation cannot be newer than the snapshot.')
        if not isinstance(node['evidence'], list) or not 1 <= len(node['evidence']) <= 5:
            raise ValueError('Every state needs reference evidence, including unknown/held states.')
        for item in node['evidence']:
            if not isinstance(item, dict) or set(item) != {'label', 'url'}:
                raise ValueError('Invalid evidence fields.')
            text(item['label']); url(item['url'])
    if not set(TRUNKS).issubset(ids) or any(n['id'] in TRUNKS and n['id'] != n['trunk'] for n in data['nodes']):
        raise ValueError('Every trunk needs its own state node.')
    if not isinstance(data['dependencies'], list) or len(data['dependencies']) > 50:
        raise ValueError('Invalid dependency list.')
    pairs = set()
    for edge in data['dependencies']:
        if not isinstance(edge, dict) or set(edge) != {'from', 'to', 'state', 'reason'}:
            raise ValueError('Invalid dependency fields.')
        pair = (edge['from'], edge['to'])
        if pair[0] not in ids or pair[1] not in ids or pair[0] == pair[1] or pair in pairs or edge['state'] not in STATES:
            raise ValueError('Dangling, duplicate or invalid dependency.')
        pairs.add(pair); text(edge['reason'])
    if not isinstance(data['costs'], dict) or set(data['costs']) != {'API', 'Google Cloud', 'Subscriptions'}:
        raise ValueError('Keep all three cost categories explicit.')
    for value in data['costs'].values(): text(value)
    if not isinstance(data['my_actions'], dict) or set(data['my_actions']) != {'summary', 'detail'}:
        raise ValueError('My actions needs a concise branch summary and full conditions.')
    text(data['my_actions']['summary']); text(data['my_actions']['detail'])
    if len(data['my_actions']['summary']) > 150:
        raise ValueError('Keep the My actions branch concise.')
    return data


def md(value):
    return re.sub(r'([\\`*_{}\[\]()#+.!|>~-])', r'\\\1', html.escape(value))


def label(value):
    return json.dumps(html.escape(value), ensure_ascii=False)


def policy_lines(data):
    notes = data.get('policy_notes', [])
    if not notes:
        return []
    lines = ['## Current policy notes', '',
             'Dated decisions, kept apart from the dated observations below. A policy note does not refresh an observation or change its recorded owner.', '']
    lines.extend(f"- {note['decided_on']}: {md(note['text'])}" for note in notes)
    return lines + ['']


def validate_topology(topology):
    if not isinstance(topology, dict) or set(topology) != {'nodes', 'edges'}:
        raise ValueError('Invalid generic topology.')
    nodes, edges = topology['nodes'], topology['edges']
    if not isinstance(nodes, list) or not 1 <= len(nodes) <= 30:
        raise ValueError('Invalid topology nodes.')
    ids = set()
    for node in nodes:
        if not isinstance(node, dict) or set(node) != NODE_FIELDS:
            raise ValueError('Every stage needs an owner, a device and a governing reference.')
        ident = node['id']
        if not isinstance(ident, str) or not re.fullmatch(r'[a-z][a-z0-9_]{0,40}', ident) or ident in ids:
            raise ValueError('Invalid or duplicate topology id.')
        ids.add(ident)
        if node['runs_on'] not in DEVICES:
            raise ValueError('Invalid device for a job.')
        for key in ('label', 'owner'):
            text(node[key])
        url(node['ref'])
    if not isinstance(edges, list) or len(edges) > 60:
        raise ValueError('Invalid topology edges.')
    pairs = set()
    for edge in edges:
        if not isinstance(edge, dict) or set(edge) != {'from', 'to', 'label'}:
            raise ValueError('Invalid topology edge.')
        pair = (edge['from'], edge['to'])
        if pair[0] not in ids or pair[1] not in ids or pair[0] == pair[1] or pair in pairs:
            raise ValueError('Invalid topology dependency.')
        pairs.add(pair); text(edge['label'])


def render(data):
    validate(data)
    if 'topology' not in data:
        return render_observations(data)
    topology = data['topology']
    lines = ['# School system architecture', '',
             'Permanent, provider-neutral routes. This map is not a live health check or a work list. Specific lessons, assignments, students and run outcomes belong in existing private work records or dated audit observations, not the architecture.', '',
             '## System map', '', '```mermaid', 'flowchart TB']
    for node in topology['nodes']:
        lines.append(f"  {node['id']}[{label(node['label'])}]")
    for edge in topology['edges']:
        lines.append(f"  {edge['from']} -->|{label(edge['label'])}| {edge['to']}")
    lines += ['  classDef home_device fill:#e0e7ff,stroke:#4338ca,color:#312e81;',
              '  classDef school_device fill:#d1fae5,stroke:#047857,color:#064e3b;']
    for device, css in (('home_laptop', 'home_device'), ('school_computer', 'school_device')):
        members = [n['id'] for n in topology['nodes'] if n['runs_on'] == device]
        if members:
            lines.append(f"  class {','.join(members)} {css};")
    lines += ['```', '', 'Blue: the home laptop, where Dot works and opened School Claude through Desktop Commander; School Claude is paused (2026-12-10), and who does this now is not decided. Green: the school computer, the alternative.', '',
              '## My actions', '', md(data['my_actions']['detail']), '',
              '## Who does each step', '',
              'Each step\u2019s writer, timing, access, governing skill and completion check is in the [Operating map](https://github.com/kvond/ai-operations/blob/main/OPERATING_MAP.md), the one step list. This page draws how the work moves and defines the two handoffs below.', '']
    lines += [*handoff_lines(data),
              '## Documented and verified', '',
              'Everything above is documented procedure. A route counts as working automation only after its own run receipts meet the check below; a merged change, a saved task or a passing test does not.', '',
              '| Route | Working automation verified? | Verified working when |', '| --- | --- | --- |']
    lines += [f"| `{route['id']}` | No: runtime {md(route['runtime_state'])} | {md(route['acceptance'])} |"
              for route in data.get('handoffs', [])]
    lines += ['',
              'Actual work, readiness and results stay in the private Grading Checklist.', '',
              'Historical audit observations are retained unchanged in [system-state.json](system-state.json) under nodes and dependencies. Read them separately with `python3 ai-ops/runtime/architecture_map.py --observations`. Their timestamp is not the date of this architecture and does not certify live execution.', '',
              '## Update the same architecture', '',
              'The machine-readable topology and handoffs are in [system-state.json](system-state.json). The [renderer](../runtime/architecture_map.py) and [tests](../runtime/tests/test_architecture_map.py) generate and check this view. Use the reviewed PR process; do not change individual assignments here.', '',
              'CI uses `--check-render` to compare the document to validated data without consulting the clock. Use `--check` before relying on operational evidence: it rejects snapshots more than 24 hours old or dated in the future. Do not refresh timestamps without evidence.', '',
              'Read [current decisions](../DECISIONS.md), [current skills](https://github.com/kvond/school-skills#skills), [ownership guide](../worker-registry/roles-and-schedules.md) and [review/merge policy](../review-and-merge.md). GitHub is the procedure source, not a second posting log or runtime dispatcher. Existing source privacy, authorization, sole writer, schedule and native readback requirements remain unchanged.', '']
    return '\n'.join(lines)


def render_observations(data):
    validate(data)
    lines = ['# optimized-system audit', '',
        f"Snapshot: **{data['updated_at']}**. These are dated observations, not a live health check or an execution grant.", '',
        '## My actions', '', md(data['my_actions']['detail']), '',
        *policy_lines(data),
        *handoff_lines(data),
        '## Dependency map', '', 'Red arrows identify held dependencies; the exact blocker is written on the arrow and below. Clickable evidence and recovery references follow the diagram.', '',
        '```mermaid', 'flowchart TB', '  classroom["Classroom system"]']
    for node in data['nodes']:
        lines.append(f"  {node['id']}[{label(node['label'] + ' — ' + STATES[node['state']])}]")
    lines.append(f"  my_actions[{label('My actions: ' + data['my_actions']['summary'])}]")
    lines.append('  classroom --> my_actions')
    lines.append('  style my_actions fill:#f3e8ff,stroke:#7e22ce,color:#43146d;')
    links = 1
    for trunk in TRUNKS:
        lines.append(f'  classroom --> {trunk}'); links += 1
    for node in data['nodes']:
        if node['id'] not in TRUNKS:
            lines.append(f"  {node['trunk']} --- {node['id']}"); links += 1
    held = []
    for edge in data['dependencies']:
        lines.append(f"  {edge['from']} -->|{label(edge['reason'])}| {edge['to']}")
        if edge['state'] == 'blocked': held.append(links)
        links += 1
    lines.extend(['  classDef verified_done fill:#e8f5e9,stroke:#2e7d32,color:#163d20;',
        '  classDef in_progress fill:#e3f2fd,stroke:#1565c0,color:#123b62;',
        '  classDef blocked fill:#ffebee,stroke:#b42318,color:#7a1910;',
        '  classDef still_needed fill:#fff8e1,stroke:#8d6e00,color:#514000;',
        '  classDef unverified fill:#f1f3f5,stroke:#6b7280,color:#30343b;',
        '  classDef no_longer_needed fill:#f1f3f5,stroke:#9ca3af,color:#535963;'])
    for node in data['nodes']: lines.append(f"  class {node['id']} {node['state']};")
    if held: lines.append('  linkStyle ' + ','.join(map(str, held)) + ' stroke:#b42318,stroke-width:3px;')
    lines.extend(['```', '', '## Owners, evidence and remaining work', ''])
    for trunk, title in TRUNKS.items():
        lines.extend([f'### {title}', '', '| Item / state | Existing owner | Evidence observed | Recovery / remaining action | Katherine action |',
                      '| --- | --- | --- | --- | --- |'])
        for node in (n for n in data['nodes'] if n['trunk'] == trunk):
            evidence = '; '.join(f"[{md(e['label'])}]({e['url']})" for e in node['evidence'])
            recovery = f"{md(node['recovery_ref'])}. Next: {md(node['next_action'])}. Hold: {md(node['blocker'])}"
            lines.append(f"| {md(node['label'])}<br>**{STATES[node['state']]}** | {md(node['owner'])} | {node['observed_at']}<br>{evidence} | {recovery} | {md(node['teacher_action'])} |")
        lines.append('')
    lines.extend(['## Costs', '', '| Category | Measurement |', '| --- | --- |'])
    lines.extend(f'| {key} | {md(value)} |' for key, value in data['costs'].items())
    lines.extend(['', 'Unknown usage is unavailable, never zero or proof of savings. Existing API caps, billing scope and subscriptions remain unchanged.', '',
        '## Update the same map with code', '',
        'Canonical input: [system-state.json](system-state.json). Renderer: [architecture_map.py](../runtime/architecture_map.py). Tests: [test_architecture_map.py](../runtime/tests/test_architecture_map.py).', '',
        'After reading the original evidence, update only the sanitized observations and their timestamps. Preserve private records in their canonical systems; the audit stores references, not grades, student work, credentials or raw receipts.', '',
        '```sh', 'python3 ai-ops/runtime/architecture_map.py', 'python3 ai-ops/runtime/architecture_map.py --check',
        'python3 ai-ops/runtime/architecture_map.py --check-render',
        "python3 -m unittest discover -s ai-ops/runtime/tests -p 'test_architecture_map.py' -v", '```', '',
        'Both checks return 2 for drift or a missing document. The operational `--check` also returns 2 when the snapshot is older than 24 hours or dated in the future. `--check-render` checks document consistency only, without a wall-clock requirement. Invalid input returns 1. Updating the clock field alone does not refresh evidence. The renderer never fetches sources, invokes AI, posts to Slack, starts work, acquires a lease or changes a schedule.', '',
        'Dot can invoke this checked-in renderer after a verified evidence update, check the result, and submit changed source through the existing reviewed PR path. Link the optimized-system audit in the existing project thread. No automatic Dot refresh or daily report execution is established by publishing this implementation.', '',
        '## Authorities and boundaries', '',
        'The optimized-system audit is a reference projection, not a second posting log, checklist or execution authority. See the [current handoff](../HANDOFF.md), [ownership guide](../worker-registry/roles-and-schedules.md), [workflow contracts](../workflow-contracts/INDEX.md), [routing interface](../runtime/README.md), and [review/merge policy](../review-and-merge.md).', '',
        'The current grade policy is stated in the dated policy notes above. Owners in the observation rows are the owners recorded when each row was observed; a later policy note does not refresh or relabel an observation. Current source revisions, exact identities, private mappings, ownership, uncertainty fences and native destination readback remain mandatory. An audit status, source publication, PR, deployment, visible browser tab or helper queue cannot establish a saved grade, refreshed feedback, physical delivery or classroom learning.', '',
        'Canonical content and private recovery records remain in their existing authorized systems. Keep the provider-neutral deterministic runtime and existing private-state/storage contracts; no new always-on platform, service, API budget, public asset release, schedule or student-data store is created here.', ''])
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=DATA)
    parser.add_argument('--output', type=Path, default=OUTPUT)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true', help='Check the rendered map and 24-hour operational freshness.')
    mode.add_argument('--check-render', action='store_true', help='Check only render consistency for CI, without a wall clock.')
    mode.add_argument('--handoff', metavar='ROUTE_ID', help='Print a reference-only route as JSON; never dispatch.')
    mode.add_argument('--observations', action='store_true', help='Print dated audit observations separately.')
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.data.read_text())
        if args.handoff is not None:
            print(json.dumps(lookup_handoff(data, args.handoff), ensure_ascii=False, indent=2))
            return 0
        if args.observations:
            print(render_observations(data), end='')
            return 0
        rendered = render(data)
        if args.check or args.check_render:
            failed = []
            if args.check:
                age = datetime.now(timezone.utc) - instant(data['updated_at'])
                if age > timedelta(hours=24):
                    failed.append(f"snapshot too old: updated_at {data['updated_at']} is older than 24 hours")
                elif age < timedelta(0):
                    failed.append(f"snapshot dated in the future: updated_at {data['updated_at']} is later than now")
            try:
                if not args.output.exists():
                    failed.append(f'output missing: {args.output}')
                elif args.output.read_text() != rendered:
                    failed.append(f'output differs from the rebuild of the data file: '
                                  f'{args.output} does not match a fresh render of {args.data}')
            except Exception as error:
                # Once freshness has failed, an unreadable output still returns 2.
                # Otherwise the error propagates unchanged (exit 1).
                if not failed:
                    raise
                failed.append(f'output could not be checked: {args.output} ({type(error).__name__})')
            if failed:
                print('Map check failed (exit 2):', file=sys.stderr)
                for item in failed:
                    print('- ' + item, file=sys.stderr)
                return 2
            if args.check_render:
                print('Map matches its validated data file; operational freshness was not checked.')
            else:
                print('Map matches its validated data file and passes the snapshot age check.')
        else:
            args.output.write_text(rendered)
            print('Rendered the reference map; no sources checked or workflows executed.')
        return 0
    except (ValueError, OSError, TypeError, KeyError) as error:
        print('Map input invalid or unavailable: ' + type(error).__name__, file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
