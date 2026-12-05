"""Run receipts for scheduled school jobs, and the missing-receipt check.

Verified clock jobs and Ready-batch events have separate receipt lanes. This module:

* checks that a receipt has the shared fields and stays aggregate (no student data),
* lists the runs each job was expected to make in a time window, from
  ai-ops/architecture/expected-receipts.json, in America/New_York,
* matches receipts to those runs and flags any run whose receipt is missing or
  unfinished after its due time.

It reads JSON it is given and prints a report. It opens no Hub, school record or
scheduler, and it changes nothing. A missing receipt says the run did not report;
it does not prove the job failed, and a receipt does not prove the outcome it reports.

    python3 ai-ops/runtime/run_receipts.py check --receipts receipts.json \
        [--since 2026-11-30T00:00:00-05:00] [--now 2026-12-01T09:00:00-05:00] \
        [--non-school-dates dates.json] [--format text|json]

receipts.json is a JSON list of receipt objects (or {"receipts": [...]}).
A receipt may also carry two optional fields: route (script, chat plan or API model)
and estimated_cost (for example "$0.06 (prices 2026-12-05)", "plan" or "free tier").
dates.json is a JSON list of YYYY-MM-DD non-school dates from the Building Calendar.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path(__file__).resolve().parents[2]
EXPECTED = REPO / 'ai-ops' / 'architecture' / 'expected-receipts.json'
DAYS = ('mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun')
TRIGGERS = ('clock', 'ready_batch')
RUNTIMES = ('runtime_unverified', 'verified_running', 'paused', 'time_not_set')

REQUIRED = ('job_id', 'work_bucket', 'attempt_id', 'status',
            'started_at', 'evidence_url', 'result', 'next_action')
TIMES = ('scheduled_for', 'started_at', 'finished_at')
# Optional cost fields: the route the run took and its estimated cost (section 8 of
# docs/system-architecture.md, step 3 of the order of work Katherine approved on
# 2026-12-05). Both are estimates for choosing routes, never a bill.
ROUTES = ('script', 'chat_plan', 'api_model')
DOLLARS = re.compile(r'\$\s*\d')
PRICE_DATE = re.compile(r'\b\d{4}-\d{2}-\d{2}\b')
# Keys that would carry student-level detail. Receipts are aggregate; the job's own
# private record holds names, IDs, scores and guardians.
FORBIDDEN_KEY = re.compile(r'student|guardian|family|email|^(score|grade|answer)s?$', re.I)
EMAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+')


# ---------------------------------------------------------------- schedule

def load_jobs(path=EXPECTED):
    data = json.loads(Path(path).read_text())
    return validate_jobs(data)


def validate_jobs(data):
    if data.get('schema') != 'expected-receipts/v1':
        raise ValueError('Unknown expected-receipts schema')
    zone = ZoneInfo(data['time_zone'])
    seen = set()
    jobs = []
    for job in data['jobs']:
        jid = job['id']
        if not re.fullmatch(r'[a-z0-9_]+', jid) or jid in seen:
            raise ValueError(f'Bad or duplicate job id: {jid!r}')
        seen.add(jid)
        trigger = job.get('trigger', 'clock')
        if trigger not in TRIGGERS:
            raise ValueError(f'{jid}: trigger must be one of {TRIGGERS}')
        if job['runtime'] not in RUNTIMES:
            raise ValueError(f'{jid}: runtime must be one of {RUNTIMES}')
        channel_verified = job.get('receipt_channel_verified', False)
        if not isinstance(channel_verified, bool):
            raise ValueError(f'{jid}: receipt_channel_verified must be a boolean')
        if trigger == 'clock':
            if not job['days'] or any(d not in DAYS for d in job['days']):
                raise ValueError(f'{jid}: days must be from {DAYS}')
            if (job['time'] is None) != (job['runtime'] == 'time_not_set'):
                raise ValueError(f'{jid}: a clock job without a time must be marked time_not_set')
            week = job.get('week_of_month')
            if week is not None and (type(week) is not int or not 1 <= week <= 5):
                raise ValueError(f'{jid}: week_of_month must be 1 to 5')
        elif job['days'] or job['time'] is not None or job['runtime'] == 'time_not_set':
            raise ValueError(f'{jid}: Ready-batch jobs cannot have clock days or a time')
        if job['time'] is not None and not re.fullmatch(r'([01]\d|2[0-3]):[0-5]\d', job['time']):
            raise ValueError(f'{jid}: time must be HH:MM, 24-hour')
        if not isinstance(job['receipt_due_minutes'], int) or job['receipt_due_minutes'] <= 0:
            raise ValueError(f'{jid}: receipt_due_minutes must be a positive whole number')
        if not (REPO / job['skill']).is_file():
            raise ValueError(f'{jid}: skill file not found: {job["skill"]}')
        jobs.append({**job, 'zone': zone, 'trigger': trigger,
                     'receipt_channel_verified': channel_verified})
    return jobs


def instant(value):
    """Parse an ISO 8601 time that carries an offset or Z."""
    if not isinstance(value, str):
        raise ValueError('Time must be an ISO 8601 string')
    parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if parsed.tzinfo is None:
        raise ValueError(f'Time needs an offset or Z: {value}')
    return parsed


def clock_check_state(job):
    if job.get('trigger', 'clock') != 'clock':
        return 'ready_batch_event'
    if job['runtime'] != 'verified_running':
        return job['runtime']
    if not job.get('receipt_channel_verified', False):
        return 'receipt_channel_unverified'
    return 'expected'


def occurrences(job, since, until, non_school=frozenset()):
    """Verified enabled clock occurrences with a verified receipt path."""
    if clock_check_state(job) != 'expected':
        return []
    zone = job['zone']
    hour, minute = map(int, job['time'].split(':'))
    day = since.astimezone(zone).date() - timedelta(days=1)
    last = until.astimezone(zone).date()
    found = []
    while day <= last:
        in_week = not job.get('week_of_month') or (day.day - 1) // 7 + 1 == job['week_of_month']
        if DAYS[day.weekday()] in job['days'] and in_week and not (job['skip_non_school_days'] and day in non_school):
            run = datetime.combine(day, time(hour, minute), tzinfo=zone)
            if since <= run < until:
                found.append(run)
        day += timedelta(days=1)
    return found


# ---------------------------------------------------------------- receipts

def receipt_problems(receipt, job_ids=None, trigger='clock'):
    """Return a list of reasons the receipt cannot be accepted (empty when it is fine)."""
    if not isinstance(receipt, dict):
        return ['A receipt must be one JSON object']
    problems = []
    for key in REQUIRED:
        value = receipt.get(key)
        if not isinstance(value, str) or not value.strip():
            problems.append(f'Missing {key}')
    if job_ids is not None and receipt.get('job_id') not in job_ids:
        problems.append('Unknown job_id')
    if trigger == 'clock':
        if not isinstance(receipt.get('scheduled_for'), str) or not receipt['scheduled_for'].strip():
            problems.append('Missing scheduled_for')
        if 'batch_ref' in receipt:
            problems.append('Clock receipts cannot carry batch_ref')
    else:
        batch_ref = receipt.get('batch_ref')
        if not isinstance(batch_ref, str) or not re.fullmatch(r'[A-Za-z0-9_.:-]{1,96}', batch_ref):
            problems.append('Ready-batch receipts need an opaque batch_ref')
        if 'scheduled_for' in receipt:
            problems.append('Ready-batch receipts cannot carry scheduled_for')
    for key in TIMES:
        if key in receipt:
            try:
                instant(receipt[key])
            except ValueError as error:
                problems.append(f'{key}: {error}')
    if not problems and 'finished_at' in receipt and instant(receipt['finished_at']) < instant(receipt['started_at']):
        problems.append('finished_at is before started_at')
    if 'route' in receipt and route_name(receipt['route']) is None:
        problems.append('route must be one of: script, chat plan, API model')
    if 'estimated_cost' in receipt:
        cost = receipt['estimated_cost']
        if not isinstance(cost, str) or not cost.strip():
            problems.append('estimated_cost must be text, such as "$0.06 (prices 2026-12-05)", "plan" or "free tier"')
        elif DOLLARS.search(cost) and not PRICE_DATE.search(cost):
            problems.append('estimated_cost in dollars must name the date of the price it used (YYYY-MM-DD)')
    for path, key, value in _walk(receipt):
        if FORBIDDEN_KEY.search(key):
            problems.append(f'Student-level field not allowed in a receipt: {path}')
        if isinstance(value, str) and EMAIL.search(value):
            problems.append(f'Email address not allowed in a receipt: {path}')
    return problems


def route_name(value):
    """Normalize a route as an AI or the Runs tab writes it; None when it is not a known route."""
    if not isinstance(value, str):
        return None
    name = re.sub(r'[\s-]+', '_', value.strip().lower())
    return name if name in ROUTES else None


def _walk(value, path=''):
    if isinstance(value, dict):
        for key, inner in value.items():
            here = f'{path}.{key}' if path else key
            yield here, key, inner
            yield from _walk(inner, here)
    elif isinstance(value, list):
        for index, inner in enumerate(value):
            yield from _walk(inner, f'{path}[{index}]')


# ---------------------------------------------------------------- check

def check(jobs, receipts, now, since, non_school=frozenset()):
    """Match receipts to expected runs between since and now.

    Each expected run gets one state:
      received   a valid receipt for this run has a finished_at
      unfinished a valid receipt exists but has no finished_at after the due time
      missing    no valid receipt and the due time has passed
      not_due    no receipt yet and the due time is still ahead
    Only verified enabled clock jobs with a verified receipt path are checked.
    Ready-batch receipts are matched by batch_ref, never by attendance time.
    """
    if now.tzinfo is None or since.tzinfo is None:
        raise ValueError('now and since must carry a time zone')
    by_id = {job['id']: job for job in jobs}
    accepted, rejected = [], []
    ready_batches = {}
    observed_unverified = []
    for receipt in receipts:
        job_id = receipt.get('job_id') if isinstance(receipt, dict) else None
        job = by_id.get(job_id) if isinstance(job_id, str) else None
        trigger = job.get('trigger', 'clock') if job else 'clock'
        problems = receipt_problems(receipt, set(by_id), trigger) if job or isinstance(job_id, str) else (
            ['Missing or invalid job_id'] if isinstance(receipt, dict)
            else ['A receipt must be one JSON object'])
        if job and receipt.get('work_bucket') != job['work_bucket']:
            problems.append('work_bucket does not match job_id')
        if problems:
            rejected.append({'attempt_id': receipt.get('attempt_id') if isinstance(receipt, dict) else None,
                             'problems': problems})
        elif trigger == 'ready_batch':
            if since <= instant(receipt['started_at']) < now:
                key = (receipt['job_id'], receipt['batch_ref'])
                previous = ready_batches.get(key)
                if previous is None or instant(receipt['started_at']) > instant(previous['started_at']):
                    ready_batches[key] = receipt
        elif clock_check_state(job) != 'expected':
            if since <= instant(receipt['scheduled_for']) < now:
                observed_unverified.append(receipt['attempt_id'])
        else:
            accepted.append(receipt)

    used = set()
    runs = []
    for job in jobs:
        due_after = timedelta(minutes=job['receipt_due_minutes'])
        for run in occurrences(job, since, now, non_school):
            due = run + due_after
            match = _match(job, run, due, accepted, used)
            if match is not None:
                used.add(id(match))
                finished = 'finished_at' in match
                state = 'received' if finished else ('unfinished' if now >= due else 'not_due')
            else:
                state = 'missing' if now >= due else 'not_due'
            runs.append({
                'job_id': job['id'], 'name': job['name'], 'owner': job['owner'],
                'scheduled_for': run.isoformat(), 'due_by': due.isoformat(), 'state': state,
                'runtime': job['runtime'],
                'attempt_id': match['attempt_id'] if match else None,
                'status': match['status'] if match else None,
                'route': route_name(match.get('route')) if match else None,
                'estimated_cost': match.get('estimated_cost') if match else None,
            })
    runs.sort(key=lambda r: (r['scheduled_for'], r['job_id']))
    unmatched = [r['attempt_id'] for r in accepted if id(r) not in used]
    not_checked = [{'job_id': j['id'], 'name': j['name'], 'runtime': j['runtime'],
                    'reason': clock_check_state(j)}
                   for j in jobs if clock_check_state(j) != 'expected']
    return {
        'checked_at': now.isoformat(), 'since': since.isoformat(),
        'runs': runs,
        'missing': [r for r in runs if r['state'] == 'missing'],
        'unfinished': [r for r in runs if r['state'] == 'unfinished'],
        'not_checked': not_checked,
        'ready_batch_receipts': [
            {key: receipt[key] for key in ('job_id', 'batch_ref', 'attempt_id', 'status', 'started_at', 'finished_at',
                                          'route', 'estimated_cost')
             if key in receipt} for _, receipt in sorted(ready_batches.items())
        ],
        'observed_unverified_receipts': observed_unverified,
        'rejected_receipts': rejected,
        'unmatched_receipts': unmatched,
    }


def _match(job, run, due, receipts, used):
    exact = [r for r in receipts if id(r) not in used and r['job_id'] == job['id']
             and instant(r['scheduled_for']) == run]
    if exact:
        # Several attempts for one run: the latest start answers for it.
        return max(exact, key=lambda r: instant(r['started_at']))
    return None


# ---------------------------------------------------------------- report

def eastern(value, zone=ZoneInfo('America/New_York')):
    moment = instant(value).astimezone(zone)
    clock = moment.strftime('%I:%M %p').lstrip('0').replace('AM', 'a.m.').replace('PM', 'p.m.')
    return f'{moment:%a %b} {moment.day}, {clock}'


def summary_lines(report):
    """Short lines for the Morning School Brief and the Hub's Runs & Problems."""
    lines = []
    for run in report['missing']:
        lines.append(f'No receipt from {run["name"]} for {eastern(run["scheduled_for"])} '
                     f'(due by {eastern(run["due_by"])}). Owner: {run["owner"]}.')
    for run in report['unfinished']:
        lines.append(f'{run["name"]} for {eastern(run["scheduled_for"])} started but reported no finish '
                     f'by {eastern(run["due_by"])}. Owner: {run["owner"]}.')
    for item in report['rejected_receipts']:
        lines.append(f'Receipt {item["attempt_id"] or "(no attempt ID)"} was not accepted: '
                     + '; '.join(item['problems']) + '.')
    if not lines:
        if not report['runs']:
            lines.append('No verified clock receipts were expected in this window.')
        elif any(run['state'] == 'not_due' for run in report['runs']):
            lines.append('No clock receipt is overdue in this window.')
        else:
            lines.append('Every expected clock receipt in this window arrived.')
    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    sub = parser.add_subparsers(dest='command', required=True)
    run = sub.add_parser('check', help='Flag expected receipts that are missing or unfinished')
    run.add_argument('--receipts', required=True, type=Path)
    run.add_argument('--expected', default=EXPECTED, type=Path)
    run.add_argument('--now', help='ISO time with offset; default is the current time')
    run.add_argument('--since', help='ISO time with offset; default is 48 hours before now')
    run.add_argument('--non-school-dates', type=Path)
    run.add_argument('--format', choices=('text', 'json'), default='text')
    args = parser.parse_args(argv)

    now = instant(args.now) if args.now else datetime.now(timezone.utc)
    since = instant(args.since) if args.since else now - timedelta(hours=48)
    data = json.loads(args.receipts.read_text())
    receipts = data['receipts'] if isinstance(data, dict) else data
    non_school = frozenset()
    if args.non_school_dates:
        non_school = frozenset(date.fromisoformat(d) for d in json.loads(args.non_school_dates.read_text()))
    report = check(load_jobs(args.expected), receipts, now, since, non_school)
    if args.format == 'json':
        print(json.dumps(report, indent=1))
    else:
        print('\n'.join(summary_lines(report)))
    return 1 if report['missing'] or report['unfinished'] or report['rejected_receipts'] else 0


if __name__ == '__main__':
    sys.exit(main())
