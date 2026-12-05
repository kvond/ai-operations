#!/usr/bin/env python3
"""Generate the human map and receipt projection from the portable schedule.

No scheduler or school system is contacted. Run --check in review to catch drift.
"""
from __future__ import annotations
import argparse
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
GITHUB = 'https://github.com/kvond/ai-operations/blob/main/'
COLORS = {1: '#509c47', 2: '#315bd7', 3: '#7650ce'}
LOOPS = {1: 'Plan and teach', 2: 'Turn-ins and grades', 3: 'Maintain and improve'}
EMOJI = {1: '🟩', 2: '🟦', 3: '🟪'}
DAY_NAMES = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun']
STATES = {
    'trigger_reported_unverified': 'Trigger reported; not verified',
    'reported_broken_unverified_repair': 'Reported broken; repair unverified',
    'on_demand_runtime_unverified': 'When asked; outcome unverified',
}

def state_label(state):
    return STATES.get(state, state.replace('_', ' '))

def esc(value):
    return html.escape(str(value), quote=True)

def link(label, url):
    if not url.startswith(('https://', '#')):
        raise ValueError(f'Unsupported map link: {url}')
    return f'<a href="{esc(url)}">{esc(label)}</a>'

def job_detail(job):
    status = job['status']
    fields = [
        ('When / trigger', job['eastern_cadence']),
        ('Who runs it', 'Existing Red Clay Apps Script timer' if job['trigger']['type'] == 'window' else 'AI with usage and the required access'),
        ('State', state_label(status['state']) + ': ' + status['detail']),
        ('Required access', '; '.join(job['capabilities'])),
        ('Dependencies', '; '.join(job['dependencies']) or 'None'),
        ('Proof of completion', '; '.join(job['completion_evidence'])),
        ('If missed', job['catch_up']),
        ('Avoid duplicates', job['idempotency']),
    ]
    out = '<dl>' + ''.join(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>' for k, v in fields) + '</dl>'
    out += '<h4>Job instructions</h4><ol>' + ''.join(f'<li>{esc(s)}</li>' for s in job['startup_instructions']) + '</ol>'
    if job.get('shared_packet_policy'):
        out += '<h4>Shared print packet</h4><ul>' + ''.join(f'<li>{esc(s)}</li>' for s in job['shared_packet_policy'].values()) + '</ul>'
    out += '<p class="links">' + ' '.join(link(x['title'], x['url']) for x in job['skill_urls']) + '</p>'
    return out

def map_html(data, pieces):
    by_id = {j['id']: j for j in data['jobs']}
    schedule = []
    for j in data['jobs']:
        schedule.append(f'<details class="job searchable l{j["loop"]}" id="job-{esc(j["id"])}"><summary><span class="when">{esc(j["eastern_cadence"])}</span><strong>{esc(j["title"])}</strong><span class="tag">Loop {j["loop"]}</span></summary>{job_detail(j)}</details>')
    sections = []
    for group in pieces['groups']:
        cards = []
        for p in group['pieces']:
            j = by_id.get(p.get('job_id'))
            if p.get('job_id') and j is None:
                raise ValueError(f'Unknown job {p["job_id"]}')
            body = f'<p>{esc(p["summary"])}</p>'
            if p.get('your_part'):
                body += '<div class="your-part"><strong>Your part</strong><ul>' + ''.join(f'<li>{esc(s)}</li>' for s in p['your_part']) + '</ul></div>'
            if j:
                body += job_detail(j)
            if p.get('links'):
                body += '<p class="links">' + ' '.join(link(label, url) for label, url in p['links']) + '</p>'
            state = state_label(j['status']['state']) if j else p.get('state', '')
            cards.append(f'<details class="piece searchable" id="piece-{esc(p["id"])}"><summary><strong>{esc(p["title"])}</strong><span class="tag">{esc(state)}</span></summary>{body}</details>')
        sections.append(f'<section id="{group["id"]}" class="group l{group.get("loop", 0)}"><h2>{esc(group["title"])}</h2><p>{esc(group["summary"])}</p>{"".join(cards)}</section>')
    retired = ''.join(f'<tr><td>{esc(old)}</td><td>{esc(now)}</td></tr>' for old, now in pieces['retired_jobs'])
    changes = ''.join(f'<li>{esc(s)}</li>' for s in pieces['changes'])
    css = '''
    :root{font-family:system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#15191e;background:#fff;line-height:1.55}*{box-sizing:border-box}body{margin:0}main{max-width:1180px;margin:auto;padding:2.5rem 1.5rem 4rem}h1{font-size:clamp(2.2rem,5vw,3.2rem);line-height:1.1;letter-spacing:-.04em;margin:.5rem 0}h2{font-size:1.7rem;line-height:1.2}h3{font-size:1.2rem}h4{font-size:1rem;margin-bottom:.4rem}p{max-width:85ch}a{color:#1d4e97;text-underline-offset:.15em}a:focus-visible,summary:focus-visible,input:focus-visible{outline:3px solid #ad6000;outline-offset:4px}.eyebrow{font-weight:700;color:#4b5563;font-size:.9rem;letter-spacing:.05em;text-transform:uppercase}.intro{font-size:1.1rem;color:#424b58}.note{border-left:4px solid #243351;background:#f1f4f9;padding:1rem 1.2rem;border-radius:.4rem}.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:.8rem;margin:1.8rem 0}.tiles a{color:white;text-decoration:none;padding:1.2rem;border-radius:1rem;min-height:135px;display:flex;flex-direction:column;justify-content:space-between;background:#243351}.tiles strong{font-size:1.3rem;line-height:1.25}.tiles small{font-size:1rem;margin-top:.6rem}.tiles .l1{background:#509c47}.tiles .l2{background:#315bd7}.tiles .l3{background:#7650ce}.toolbar{display:flex;gap:1rem;align-items:center;flex-wrap:wrap;margin:1.5rem 0}.toolbar input{font:inherit;padding:.8rem 1rem;border:1px solid #bac1ce;border-radius:.6rem;flex:1;min-width:240px}.toolbar label{font-weight:700}.legend{display:flex;gap:1.3rem;flex-wrap:wrap}.legend span:before{content:"";display:inline-block;width:.7rem;height:.7rem;border-radius:3px;background:var(--c);margin-right:.4rem}.group,#schedule{scroll-margin-top:1rem;border:1px solid #d8dde6;border-radius:1rem;padding:1.2rem 1.5rem;margin:1.2rem 0}.group.l1{border-top:6px solid #509c47}.group.l2{border-top:6px solid #315bd7}.group.l3{border-top:6px solid #7650ce}.job,.piece{background:#f5f7fa;border:1px solid #dce1e9;border-radius:.6rem;margin:.7rem 0;padding:0 1rem}.job.l1{border-left:6px solid #509c47}.job.l2{border-left:6px solid #315bd7}.job.l3{border-left:6px solid #7650ce}summary{cursor:pointer;padding:1rem 0;font-size:1rem}summary strong{margin-right:.7rem}.when{display:inline-block;min-width:16rem;font-weight:600;margin-right:1rem}.tag{display:inline-block;color:#354254;background:#e6ebf2;border-radius:1rem;padding:.15rem .6rem;font-size:.875rem;vertical-align:middle}.job[open],.piece[open]{padding-bottom:1rem}dl{display:grid;grid-template-columns:11rem 1fr;gap:.35rem 1rem;font-size:.95rem}dt{font-weight:700}dd{margin:0;overflow-wrap:anywhere}.links{display:flex;gap:.5rem;flex-wrap:wrap}.links a{padding:.35rem .7rem;border-radius:.5rem;background:#e4efff;text-decoration:none;font-size:.95rem}.your-part{border-left:4px solid #c54a35;padding:.5rem 1rem;background:#fff3f0;color:#8b2e20}.your-part ul{margin:.4rem 0}li{margin:.4rem 0}table{border-collapse:collapse;width:100%;font-size:.95rem}th,td{text-align:left;vertical-align:top;border-bottom:1px solid #dce1e9;padding:.7rem}footer{color:#546071;margin-top:2rem;font-size:.9rem}.hidden{display:none!important}#noresults{padding:1rem;background:#fff3d9}pre{white-space:pre-wrap;overflow-wrap:anywhere;padding:1rem;background:#edf2f8;border-radius:.6rem;font-size:.95rem}@media(max-width:760px){main{padding:1.5rem 1rem}.tiles{grid-template-columns:repeat(2,1fr)}.tiles a{min-height:120px}dl{grid-template-columns:1fr;gap:.1rem}dd{margin-bottom:.6rem}.when{display:block;min-width:0;margin-bottom:.25rem}.group,#schedule{padding:1rem}}@media print{.toolbar{display:none}.tiles{display:none}details{break-inside:avoid}a{color:inherit}}
    '''
    prompt = 'Read kvond/ai-operations SYSTEM_MAP.md and schedule/README.md on main. Read schedule/school-schedule.json, the current Project Manager skill and Working Agreements. Identify what is due now in America/New_York, verify school-day status, existing ownership and private completion records, then follow the linked skill for one eligible job. Do not duplicate a saved trigger or repeat completed work. Keep parent-note browser steps started by a reply from Katherine; the 2:30 Schoology run needs no Go tap. Report verified outcomes and blocked prerequisites; GitHub schedule intent is not proof that a job ran.'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>My school system · maintained GitHub map</title><style>{css}</style></head><body><main>
<div class="eyebrow">Maintained in GitHub · Updated {esc(data['updated'])} · Eastern time</div><h1>My school system</h1><p class="intro">Tap a loop or open a piece for its trigger, access, instructions, evidence and your part in red.</p>
<p class="note"><strong>Any authorized AI, one executor at a time.</strong> The loop colors describe the work, not an AI brand. The map names no specific AI; if the AI running a job is out of usage, the next AI with usage takes it (handoff rule below). Saved tasks and completed outcomes still need separate verification.</p>
<p class="links">{link('GitHub systems map', GITHUB+'SYSTEM_MAP.md')} {link('Schedule and startup prompts', GITHUB+'schedule/README.md')} {link('Schedule JSON', GITHUB+'schedule/school-schedule.json')}</p>
<nav class="tiles" aria-label="System loops"><a href="#schedule"><strong>Weekly schedule</strong><small>{len(data['jobs'])} timed and requested jobs</small></a><a class="l1" href="#loop1"><strong>Loop 1 · Plan and teach</strong><small>Lessons, materials and dates</small></a><a class="l2" href="#loop2"><strong>Loop 2 · Turn-ins and grades</strong><small>Feedback, revisions and posting</small></a><a class="l3" href="#loop3"><strong>Loop 3 · Maintain and improve</strong><small>Check, repair and verify</small></a></nav>
<div class="toolbar"><label for="q">Find a piece</label><input id="q" type="search" placeholder="e.g. grades, scans, notes or a job ID"><span id="search-count" aria-live="polite"></span></div><p id="noresults" hidden>No matching pieces. Try another word.</p>
<section id="schedule"><h2>Weekly schedule</h2><p>Intended times in America/New_York, including daylight saving time. School-day jobs require the verified school calendar. A browser prompt is separate from permission to start its browser work.</p><div class="legend">{''.join(f'<span style="--c:{COLORS[i]}">Loop {i} · {LOOPS[i]}</span>' for i in LOOPS)}</div>{''.join(schedule)}</section>
{''.join(sections)}
<section class="group" id="start"><h2>Start an AI from GitHub</h2><p>Give an AI this prompt, or use the complete startup and scheduler-setup prompts in the schedule guide.</p><pre>{esc(prompt)}</pre><p>A document cannot wake an AI by itself. A scheduler must read this manifest, bind an approved executor, verify existing triggers and read back the saved setup. No live triggers were installed or changed by this map update.</p></section>
<section class="group" id="retired"><h2>Old Dot jobs</h2><p>Historical jobs and their replacement or remaining gap. These are not instructions to restart retired triggers.</p><table><thead><tr><th>Old job</th><th>Current route</th></tr></thead><tbody>{retired}</tbody></table></section>
<section class="group" id="handoff"><h2>When an AI runs out of usage</h2><p>{esc(data['runtime_policy']['handoff'])}</p></section>
<section class="group" id="changes"><h2>Recent changes</h2><ul>{changes}</ul></section>
<footer>This page is generated by schedule/render_map.py from school-schedule.json and map-pieces.json. Keep GitHub as the maintained source. Last-run evidence stays in approved school records; no student records belong here. {link('Original Claude snapshot',pieces['original_artifact'])}</footer>
</main><script>const q=document.getElementById('q'),items=[...document.querySelectorAll('.searchable')];q.addEventListener('input',()=>{{const v=q.value.toLowerCase().trim();let n=0;items.forEach(el=>{{let match=!v||(el.textContent+' '+el.id).toLowerCase().includes(v);el.classList.toggle('hidden',!match);if(match)n++;if(v&&match)el.open=true;}});document.getElementById('search-count').textContent=v?n+' matching pieces':'';document.getElementById('noresults').hidden=n>0;}});</script></body></html>
'''

def markdown(data, pieces):
    text = ['# School systems map', '', '> Maintained schedule and workflow entry point. Updated '+data['updated']+'. Times use America/New_York.', '',
            'Any authorized AI may execute an eligible job after checking its required access and the current owner. The map names no specific AI; School Claude is one of the AIs that can run jobs. If the AI running a job is out of usage for the day, the next AI with usage takes it. Keep one writer per job and destination; this update does not install or move saved triggers.', '',
            '**Start here:** [Schedule, startup prompt and scheduler setup](schedule/README.md) · [Machine-readable schedule](schedule/school-schedule.json) · [Interactive HTML map](schedule/system-map.html)', '',
            'The schedule JSON is timing and trigger intent. The linked skills own procedures. Saved scheduler bindings and verified private readbacks establish runtime and outcomes; a GitHub file does neither.', '',
            '```mermaid', 'flowchart LR', '  L1["Loop 1 · Plan and teach"] --> L2["Loop 2 · Turn-ins and grades"]', '  L2 --> L1', '  L1 --> L3["Loop 3 · Maintain and improve"]', '  L2 --> L3', '  L3 --> L1', '  style L1 fill:#509c47,color:#fff', '  style L2 fill:#315bd7,color:#fff', '  style L3 fill:#7650ce,color:#fff', '```', '', '## Schedule', '', '| Loop | Job | Eastern time or trigger | Runtime evidence |', '|---|---|---|---|']
    for j in data['jobs']:
        text.append(f'| {EMOJI[j["loop"]]} {j["loop"]} | [{j["title"]}](schedule/README.md) (`{j["id"]}`) | {j["eastern_cadence"]} | {state_label(j["status"]["state"])} |')
    for group in pieces['groups']:
        text += ['', '## '+group['title'], '', group['summary']]
        for p in group['pieces']:
            text += ['', '### '+p['title'], '', p['summary']]
            if p.get('your_part'):
                text += ['', '**Your part:** '+' '.join(p['your_part'])]
            if p.get('links'):
                text += ['', ' · '.join(f'[{label}]({url})' for label,url in p['links'])]
    text += ['', '## Old Dot jobs', '', '| Old job | Current route or gap |', '|---|---|']
    text += [f'| {old} | {now} |' for old,now in pieces['retired_jobs']]
    text += ['', '## When an AI runs out of usage', '', data['runtime_policy']['handoff']]
    text += ['', '## Recent changes', ''] + ['- '+s for s in pieces['changes']]
    text += ['', '## Maintain this map', '', 'Change `schedule/school-schedule.json` for timing/trigger intent and `schedule/map-pieces.json` for explanations. Run `python3 schedule/render_map.py`, then `python3 schedule/render_map.py --check`, review the exact diff and follow the existing independent review process. The renderer updates this page, the portable HTML and the legacy receipt projection together.', '', '[Original Claude artifact]('+pieces['original_artifact']+') is a historical view-only snapshot from this session. Do not use it as a separate maintained schedule.', '']
    return '\n'.join(text)

def receipt_projection(data, old):
    projected = []
    for job in data['jobs']:
        trigger = job['trigger']
        if trigger['type'] not in ('clock','window'):
            continue
        projected.append({
            'id':job['id'], 'name':job['title'], 'owner':'Assigned authorized AI' if job['id'] != 'lesson_host_dismissal_feedback' else 'Existing Red Clay Apps Script',
            'days':[DAY_NAMES[d-1] for d in trigger['days']], 'time':trigger.get('time',trigger.get('start')),
            'receipt_due_minutes':60, 'work_bucket':job['id'], 'skill':'schedule/README.md',
            'procedure_urls':[s['url'] for s in job['skill_urls']],
            'runtime':'runtime_unverified', 'receipt_channel_verified':False,
            'skip_non_school_days':trigger['school_day_required'],
            'note':'Generated intent only. '+job['status']['detail']+' Verify the saved trigger and receipt path before enabling expectations.'
        })
    projected.append({'id':'schoology_ready_batch_import','name':'Schoology import of a Ready batch','owner':'Assigned authorized AI in approved UD Chrome',
                      'trigger':'ready_batch','days':[],'time':None,'receipt_due_minutes':60,'work_bucket':'schoology_import','skill':'schedule/README.md',
                      'runtime':'runtime_unverified','receipt_channel_verified':False,'skip_non_school_days':False,
                      'note':'Event receipt by opaque Ready-batch ID inside the 2:30 Chrome run; one import per batch, never a second upload.'})
    historical = old.get('historical_jobs', old.get('jobs',[]))
    return json.dumps({'schema':'expected-receipts/v1','updated_at':data['updated'],'time_zone':data['timezone'],
                       'about':'Generated by schedule/render_map.py from schedule/school-schedule.json. Intended schedule only; no live triggers or receipt expectations are enabled by this file. Receipt grace is a compatibility default, not a delivery promise. Historical job rows below are retained for reference and never evaluated as active jobs.',
                       'sources':['schedule/school-schedule.json','schedule/README.md'], 'jobs':projected, 'historical_jobs':historical},indent=2,ensure_ascii=False)+'\n'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    data=json.loads((HERE/'school-schedule.json').read_text())
    pieces=json.loads((HERE/'map-pieces.json').read_text())
    receipt_path=ROOT/'ai-ops/architecture/expected-receipts.json'
    old=json.loads(receipt_path.read_text())
    outputs={HERE/'system-map.html':map_html(data,pieces),ROOT/'SYSTEM_MAP.md':markdown(data,pieces),receipt_path:receipt_projection(data,old)}
    dirty=[]
    for path,content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text()!=content:
                dirty.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(content)
    if dirty:
        raise SystemExit('Regenerate stale map files: '+', '.join(dirty))
    print(('Checked' if args.check else 'Generated')+' map, HTML and receipt projection.')

if __name__=='__main__':
    main()
