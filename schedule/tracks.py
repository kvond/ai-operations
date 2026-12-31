"""Tracks: which AI does each school job, and what happens when one is out.

Data lives in each job's `tracks` field in school-schedule.json. Saved cloud
routine names come from the "Saved routines" table in executors/duet.md.
This file only reads; render_map.py writes the pages.
"""
from __future__ import annotations
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

SC_ROLES = {'writes', 'browser_step', 'if_access', 'none'}
CLOUD_ROLES = {'runs', 'prepares', 'reads_only', 'none'}

SC_TEXT = {
    'writes': 'does it',
    'browser_step': 'enters it in Schoology or I-Tracker',
    'if_access': 'can do it if its checks pass',
    'none': '',
}
CLOUD_TEXT = {
    'runs': 'does it',
    'prepares': 'gets it ready',
    'reads_only': 'only reads; writes nothing',
    'none': '',
}
# A saved scheduled task in her OpenAI account. Optional; missing means none.
# It runs whether or not UD Chrome or the cloud routines are on.
OPENAI_ROLES = {'runs', 'none'}
OPENAI_TEXT = {'runs': 'does it', 'none': ''}
OPENAI_RUNS = 'Her OpenAI scheduled task does it; it needs neither UD Chrome nor a cloud routine.'
# A GitHub Actions timer that hands the job to GitHub Copilot by assigning it an
# issue (Katherine, 2026-12-28: "Draft it as designed"). Optional; missing means none.
GITHUB_ROLES = {'runs', 'none'}
GITHUB_TEXT = {'runs': 'opens the issue; Copilot does it', 'none': ''}
GITHUB_RUNS = 'A GitHub Actions timer opens the issue and GitHub Copilot does it; it needs neither UD Chrome nor a cloud routine.'
# Scenarios she can be in, by which AI is available.
SCENARIOS = [
    ('both', 'Both on', True, True),
    ('cloud', 'UD Chrome off', False, True),
    ('school', 'Cloud routines off', True, False),
    ('none', 'Neither', False, False),
]
YOUR_PART = {
    'draft_for_approval': 'You approve the drafts.',
    'direct_request': 'You ask for it.',
    'notes_on_own': 'You check the notes afterward.',
    'chrome_run': 'Keep your work computer awake, with the Chrome where Claude is signed in with UD open. If Schoology is signed out, Claude opens its sign-in tab first, then you sign in on that tab.',
}
NEXT_AI = 'AIHS ChatGPT or your personal school ChatGPT can pick it up when you open one, from the handoff in the Runs tab.'


def saved_routines(path=HERE / 'executors' / 'duet.md'):
    """Map job id -> saved Claude Duet routine name, from the duet.md table."""
    text = Path(path).read_text()
    section = text.split('## Saved routines', 1)[1].split('\n## ', 1)[0]
    out = {}
    for name, job in re.findall(r'^\| ([^|]+?) \| \[`(\w+)`\]', section, re.M):
        out[job] = name
    return out


def kind(job):
    t = job['trigger']['type']
    if t == 'window':
        return 'timer'
    if t == 'event':
        return 'ask'
    if t == 'off':
        return 'off'
    return 'clock'


def outcome(job, school_on, cloud_on):
    """Return (state, plain sentence) for one job in one scenario.

    state is one of: runs, part, waits, ask, unset.
    """
    k = kind(job)
    if k == 'off':
        if job['trigger'].get('action') == 'folded':
            return 'unset', f"Folded into `{job['trigger']['folded_into']}`; it runs as part of that job, not on its own."
        return 'unset', 'Off. Katherine turned it off; no AI runs it.'
    if k == 'timer':
        if job.get('owner_role') == 'Existing Red Clay Apps Script Schoology API timer':
            return 'runs', 'The existing Schoology API timer posts eligible Ready batches; an AI inspects its receipts.'
        return 'runs', 'Runs on its own (the Lesson Host timer); it posts the notes UD Chrome writes.'
    tr = job['tracks']
    sc, cl = tr['school_claude'], tr['cloud']
    if k == 'ask':
        if job.get('sole_writer'):
            return 'ask', f"When you tell {job['sole_writer']}, it does it. No other AI does it."
        if school_on or cloud_on:
            return 'ask', 'When you ask, whichever AI you are talking to does it.'
        return 'ask', 'When you ask, in any AI you open.'
    if tr.get('openai') == 'runs':
        return 'runs', OPENAI_RUNS
    if tr.get('github') == 'runs':
        return 'runs', GITHUB_RUNS
    if sc == 'writes':
        if school_on:
            if cl == 'prepares' and cloud_on:
                return 'runs', 'UD Chrome does it, or enters what the cloud routine got ready.'
            return 'runs', 'UD Chrome does it.' + (' The cloud sweep only reads.' if cl == 'reads_only' and cloud_on else '')
        if cl == 'prepares' and cloud_on:
            return 'part', 'Gets ready; entering it waits for UD Chrome.'
        return 'waits', 'Waits for UD Chrome. Nothing is entered; the morning brief lists it.'
    if sc == 'browser_step':
        if school_on and cloud_on:
            return 'runs', 'The cloud routine gets it ready; UD Chrome enters it.'
        if cloud_on:
            return 'part', 'Gets ready; entering it waits for UD Chrome.'
        if school_on:
            return 'part', 'UD Chrome can enter it, but getting it ready waits. ' + NEXT_AI
        return 'waits', 'Waits. ' + NEXT_AI
    if cl in ('runs', 'prepares'):
        if cloud_on:
            return 'runs', 'The cloud routine does it.'
        if sc == 'if_access' and school_on:
            return 'runs', 'UD Chrome can do it if its checks pass.'
        return 'waits', 'Waits. ' + NEXT_AI
    return 'unset', 'No AI is set up for it yet.'


GROUPS = ['School days', 'Some days of the week', 'Every night', 'When you ask', 'Off']


def group(job):
    t = job['trigger']
    if kind(job) == 'ask':
        return 'When you ask'
    if kind(job) == 'off':
        return 'Off'
    days = sorted(t.get('days', []))
    if days == [1, 2, 3, 4, 5, 6, 7]:
        return 'Every night'
    if days == [1, 2, 3, 4, 5] and not t.get('week_of_month'):
        return 'School days'
    return 'Some days of the week'


def sort_key(job):
    t = job['trigger']
    hhmm = t.get('time') or t.get('start') or '99:99'
    g = group(job)
    first_day = min(t.get('days') or [9])
    if g == 'Some days of the week':
        return (GROUPS.index(g), first_day, bool(t.get('week_of_month')), hhmm)
    return (GROUPS.index(g), 0, False, hhmm)


def clock(hhmm):
    h, m = map(int, hhmm.split(':'))
    return f'{(h - 1) % 12 + 1}:{m:02d} {"AM" if h < 12 else "PM"}'


def time_label(job):
    t = job['trigger']
    if kind(job) == 'ask':
        return 'When asked'
    if kind(job) == 'off':
        return 'Off'
    if kind(job) == 'timer':
        return f"{clock(t['start'])}–{clock(t['end'])}"
    return clock(t['time'])


def when(job):
    return job['eastern_cadence'].split(';')[0].strip()


def plan(data, routines=None):
    """Plain rows for every job, in time order."""
    routines = saved_routines() if routines is None else routines
    order = run_order(data)
    rows = []
    for job in sorted(data['jobs'], key=sort_key):
        tr = job.get('tracks', {'school_claude': 'none', 'cloud': 'none'})
        part = YOUR_PART.get(job['trigger'].get('action'), '')
        if job['trigger'].get('starts_itself') and not part:
            part = 'Nothing. It starts by itself; nobody has to tell it to run.'
        if job['status']['state'] == 'reported_broken_unverified_repair':
            part = (part + ' Reported broken; not yet proven fixed.').strip()
        rows.append({
            'id': job['id'],
            'title': job['title'],
            'loop': job['loop'],
            'time': time_label(job),
            'when': when(job),
            'days': when(job).split(',')[0].strip(),
            'group': group(job),
            'kind': kind(job),
            'school_claude': SC_TEXT[tr['school_claude']],
            'cloud': CLOUD_TEXT[tr['cloud']],
            'openai': OPENAI_TEXT[tr.get('openai', 'none')],
            'github': GITHUB_TEXT[tr.get('github', 'none')],
            'routine': routines.get(job['id'], ''),
            'step': order.index(job['id']) + 1 if job['id'] in order else 0,
            'your_part': part,
            'outcomes': {key: dict(zip(('state', 'text'), outcome(job, s, c))) for key, _, s, c in SCENARIOS},
            'job_file': f'https://github.com/kvond/ai-operations/blob/main/schedule/jobs/{job["id"]}.md',
        })
    return rows


def executor_bullet(name, label):
    """Backticked job ids in one '- **label...' bullet of an executor's Jobs section."""
    text = (HERE / 'executors' / name).read_text()
    jobs = text.split('## Jobs', 1)[1].split('\n## ', 1)[0]
    for line in jobs.splitlines():
        if line.startswith('- **' + label):
            return set(re.findall(r'`(\w+)`', line))
    return set()


def check(data, routines=None):
    """Return a list of problems; empty means tracks match the files."""
    routines = saved_routines() if routines is None else routines
    problems = []
    by_id = {j['id']: j.get('tracks', {}) for j in data['jobs']}
    for job_id in executor_bullet('school-claude.md', 'Natural fit'):
        if by_id.get(job_id, {}).get('school_claude') not in ('writes', 'browser_step'):
            problems.append(f'school-claude.md names {job_id} as a natural fit, but its track does not')
    for job_id, tr in by_id.items():
        if tr.get('school_claude') in ('writes', 'browser_step') and job_id not in executor_bullet('school-claude.md', 'Natural fit'):
            problems.append(f'{job_id}: UD Chrome writes it, but school-claude.md does not list it as a natural fit')
    problems += check_run_order(data)
    problems += check_loop_workers(data)
    for job_id in executor_bullet('duet.md', 'Natural fit'):
        if by_id.get(job_id, {}).get('cloud', 'none') == 'none':
            problems.append(f'duet.md names {job_id} as a natural fit, but it has no cloud role')
    ids = {j['id'] for j in data['jobs']}
    for job in data['jobs']:
        tr = job.get('tracks')
        if not tr:
            problems.append(f'{job["id"]}: missing tracks')
            continue
        if tr.get('school_claude') not in SC_ROLES:
            problems.append(f'{job["id"]}: bad school_claude {tr.get("school_claude")}')
        if tr.get('cloud') not in CLOUD_ROLES:
            problems.append(f'{job["id"]}: bad cloud {tr.get("cloud")}')
        if tr.get('openai', 'none') not in OPENAI_ROLES:
            problems.append(f'{job["id"]}: bad openai {tr.get("openai")}')
        if tr.get('github', 'none') not in GITHUB_ROLES:
            problems.append(f'{job["id"]}: bad github {tr.get("github")}')
        if job['id'] in routines and tr.get('cloud') == 'none':
            problems.append(f'{job["id"]}: has a saved routine but no cloud role')
    for job_id in routines:
        if job_id not in ids:
            problems.append(f'duet.md routine points to unknown job {job_id}')
    return problems


def run_order(data):
    """UD Chrome's Loop 2 chain: job ids in the order it runs them."""
    return list(data['runtime_policy'].get('run_order', {}).get('order', []))


def check_run_order(data):
    """The chain holds every clock Loop 2 job UD Chrome writes, once; it starts at the first job's time."""
    problems = []
    ro = data['runtime_policy'].get('run_order')
    if not ro:
        return ['runtime_policy.run_order is missing']
    jobs = {j['id']: j for j in data['jobs']}
    order = ro['order']
    if len(order) != len(set(order)):
        problems.append('run_order lists a job twice')
    for job_id in order:
        j = jobs.get(job_id)
        if j is None:
            problems.append(f'run_order names unknown job {job_id}')
            continue
        if j['loop'] != ro['loop'] or j['tracks']['school_claude'] not in ('writes', 'browser_step'):
            problems.append(f'run_order names {job_id}, but UD Chrome does not write it in Loop {ro["loop"]}')
    for j in data['jobs']:
        if j['loop'] == ro['loop'] and j['trigger']['type'] == 'clock' \
                and j['tracks']['school_claude'] in ('writes', 'browser_step') and j['id'] not in order:
            problems.append(f'{j["id"]}: UD Chrome writes it at a clock time, but it is not in run_order')
    shortcuts = ro.get('shortcuts', [])
    if [x for sc in shortcuts for x in sc['steps']] != order:
        problems.append('run_order shortcuts do not cover the order exactly once, in order')
    first = jobs.get(order[0]) if order else None
    if first and shortcuts and shortcuts[0]['time'] != first['trigger'].get('time'):
        problems.append('the first shortcut does not start at the first job\'s clock time')
    return problems


def check_loop_workers(data):
    """One slot per loop, each pointing to a how-to file that exists."""
    lw = data['runtime_policy'].get('loop_workers', {}).get('loops', [])
    problems = []
    if sorted(x['loop'] for x in lw) != sorted(l['id'] for l in data['loops']):
        problems.append('loop_workers needs exactly one slot per loop')
    for x in lw:
        if not (HERE.parent / x['how_to']).exists():
            problems.append(f'loop {x["loop"]} how-to file {x["how_to"]} does not exist')
        if x['state'] not in ('now', 'later'):
            problems.append(f'loop {x["loop"]}: bad state {x["state"]}')
    return problems
