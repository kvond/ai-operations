# Portable school schedule

[school-schedule.json](school-schedule.json) is the canonical timing and trigger inventory for the rows of the maintained [School System Map](../SYSTEM_MAP.md): dependencies, access, current skill links, completion checks, recovery rules and copyable startup instructions. Katherine approved these provider-neutral timings on December 4, 2026. The earlier Claude artifact is historical source material. [START_HERE.md](START_HERE.md) gives a prompt for any eligible AI and a separate prompt for reconciling an actual scheduler.

The durable owner is the job and its assigned executor. The map names no specific AI as executor, and current execution is unverified. Katherine's current request or standing delegation can assign any eligible AI; already assigned work needs no fresh approval. This file enables no job and wakes no AI. Follow [the exclusive-writer rule and usage-limit handoff](executors/README.md#rules-for-every-executor) for claims, releases and retries; the ledger does not provide a lock. Reconciling a saved trigger is scheduler setup, done only with the scheduler prompt in [START_HERE.md](START_HERE.md); a job run never edits, rewrites or reconciles a saved routine or trigger. The old Schoology: Import CSV routine is off and retired (the morning schoology_chrome_run replaced it).

Each AI that may run this schedule has its own entry file in [executors/](executors/README.md): its access self-check, the jobs it can take, and what to do when it runs out of usage partway through a job.

## Times and authority

All times use `America/New_York`, including daylight saving changes. This manifest supplies approved timing; linked skills on GitHub `main` supply procedures. If an older skill or saved task disagrees, record the discrepancy in the report; reconciling the actual saved task is scheduler setup, not job work, and is needed before claiming live alignment. The after-school brief is off (Katherine, December 9, 2026); it was 2:20 p.m.

ISO weekdays are Monday `1` through Sunday `7`. A weekday is only a candidate school day: check the Building Calendar for holidays and closures and the section Agenda for actual class meetings. Thursday prep and the nightly overnight review (Sunday through Thursday nights) have their own cadence; their school-work targets still use the verified teaching calendar. A clock trigger with `week_of_month` runs only in that week of the month: `savings_scan` has `days: [6]` and `week_of_month: 1`, so it runs on the first Saturday.

Each job also carries a part card: `owner_role`, `inputs`, `outputs`, `receipt_location`, `cost_route` (`now` is `script`, `chat_plan` or `api_model`, plus the cheapest route that fits and the fallback), `model_level` (the model an AI should run the job on, from the [Models rule](executors/README.md#rules-for-every-executor); a guide that nothing enforces) and `cost_estimate`. A dollar estimate names the date its prices were read. The [System Map](../SYSTEM_MAP.md#part-cards) prints the cards.

| Trigger | Meaning |
|---|---|
| `clock` / `authorized_work` | Inspect the existing scheduled occurrence and authorized executor; the manifest itself starts nothing. |
| `clock` / `notes_on_own` | Starts on its own at the clock time once Biology met, with no prompt and no reply. The run finds that day's attendance itself, and a student who was present and did no work gets a note that says the child "was in class but chose not to work" (Katherine, December 14, 2026). Notes go in without her approval, and she checks the saved notes afterward. |
| `clock` / `draft_for_approval` | Starts on its own at the clock time once its inputs are verified, with no reply from Katherine, and stops at drafts. Nothing is entered or sent until she approves them. Used by the Friday letter. |
| `window` / `existing_timer_only` | Inventory an existing timer window only. The Schoology API timer's 7 a.m. pass and approximately 3:00–3:30 p.m. backup post eligible staged score batches; the separate Lesson Host feedback timer is not a grade-posting route. No polling interval or new timer is implied. |
| `clock` / `chrome_run` | On school days at 2:15 p.m., after the Loop 2 cloud run (routine loop 2 grading, 6:30 a.m.) has marked its batches Ready, the scheduled task "loop2 closure (2:15 PM)" in her main chat starts browser-only work: UD Chrome, Claude in Chrome on her work Windows computer signed in to Red Clay Schoology, records turn-ins, stages that day's due-date zeros in the CSV Upload for the timer's afternoon pass (Katherine, 2026-12-28: "keep same day zeros"), applies due-date changes, delivers Duet-staged feedback and syncs to Infinite Campus. The existing Schoology API timer alone posts eligible staged scores in its weekday 7 a.m. run and independent 3:00–3:30 p.m. backup; the 2:15 closure never posts grades. Because the backup follows Sync Changes, scores posted in that backup remain pending sync until the next authorized closure. Do not take over Ready batches or add/alter a timer, apart from the one December 28 reinstall that moves the afternoon pass to about 3:00 p.m.; no Go tap. Her own message can also start the closure. |
| `event` / `direct_request` | Make the specific requested Agenda edit; no clock occurrence exists. |

The Friday letter starts on its own at 2:30 p.m., in the after-school notes run (the scheduled task "parent notes (2:30 PM Mon/Wed/Fri)" since December 21, 2026), once the morning grade posting is verified, with no reply from Katherine and no attendance, and stops at drafts: the letters go out in her name, so nothing is entered in I-Tracker until she approves the drafts ([DECISIONS.md](../ai-ops/DECISIONS.md), December 5, morning answers). Mon/Wed notes start on their own and find that day's attendance themselves (Katherine, December 14, 2026); entered Mon/Wed notes need no per-note approval.

## Keep the live map current

Since December 15, 2026 the live map is the **Schedule** section of her private [School dashboard](https://claude.ai/artifact/DgKDZHbgzFZKTU7uxC2iFc) on claude.ai (Katherine, 2026-12-15: "Can we change the school system map to a dashboard"; her pick: "Fold into School dashboard"). Each time she opens it, it reads the last runs from the Runs tab, live. The cloud routines' on/off, schedule and last wake are rows too, copied in by the 4:27 a.m. `morning_brief`, because a dashboard cannot query Claude Duet's saved scheduled tasks at all. The plan itself comes from [phone-map.html](phone-map.html) on GitHub `main`, copied into the dashboard by the 11 p.m. `overnight_review`, because the page cannot read a GitHub file itself: the connector returns a file's text as an attachment the page cannot open (Katherine, 2026-12-15: "yes"). Its Loops section reads the same copied plan, and AI checks reads the Runs tab. Nobody republishes the page: a merged batch reaches it on the first night after the merge.

What keeps it current:

1. **`phone-map.html` on main.** CI checks that it equals a fresh `python3 schedule/render_map.py` render, so a batch that changes `schedule/` regenerates it. The same check covers every generated file, `SYSTEM_MAP.md` among them, and some of their wording is hard-coded in `render_map.py`: a sentence edited only in the generated file is reverted by the next render and fails the check.
2. **Its plan rows.** The 11 p.m. `overnight_review` reads the JSON in the page's `<script type="application/json" id="data">` element (its `rows` and `loops`) and rewrites the dashboard's `data/plan/jobs` and `data/plan/loops` rows from it ([duet.md, Part A step 7](executors/duet.md#part-a-every-night-the-loop-2-check)). A batch that changes that element's id or shape updates those steps before the batch merges. Past 48 hours without a refresh the page marks the rows stale.

The old public School System Map page on claude.ai was deleted on December 15, 2026 (Katherine, 2026-12-15: "yes delete the old map"). Its link no longer works.

## Loop workers and run order

Claude Duet owns Loop 2 grading and feedback staging; the existing Schoology API timer posts eligible staged score batches in its weekday 7 a.m. hour and existing approximate 3:00–3:30 p.m. backup window; UD Chrome runs the 2:15 p.m. closure for browser-only work and stages that day's due-date zeros for the timer's afternoon pass; it never takes over a still-Ready batch. Loop 1 uses OpenAI for two-week lesson preparation/preflight and brand-new lessons (Katherine, 2026-12-15); its OpenAI task is the only Thursday prep schedule. `runtime_policy.run_order.cloud_run` is the Claude Duet routine `loop 2 grading`, weekdays 6:30 a.m. on Sonnet 5.6: intake, Revision Papers, feedback staging and scan growth check, marking batches Ready last ([duet.md, Loop 2: cloud run](executors/duet.md#loop-2-cloud-run)). The API timer is a separate existing script, not an AI executor or an added trigger. The 2:30 p.m. notes run follows the browser closure.

## Inspect due and upcoming work

Use Python 3.9 or newer with a system IANA timezone database or the Python `tzdata` package. Windows often needs `python -m pip install tzdata`; no third-party library is otherwise required. These commands read local JSON and print results; they make no network request, launch no work, save no claim and change no file.

```sh
python3 schedule/schedule.py validate
python3 schedule/schedule.py list
python3 schedule/schedule.py show revision_papers_biology
python3 schedule/schedule.py due --at 2026-12-04T14:35:00-05:00
python3 schedule/schedule.py next --at 2026-12-04T19:35:00Z --days 7 --json
```

`due` lists clock candidates since local midnight, or `--since` an offset-aware ISO timestamp. It does **not** label them missed: completion is unknown until the existing private record is checked. `next` lists upcoming clock candidates and any currently open feedback window. The interval is not expanded into imaginary timer ticks. Event jobs (Agenda requests) are reported separately in JSON and never become overdue. `trigger_action` distinguishes prompts from work and the existing timer.

Use a private calendar file to mark verified school dates. Never commit private calendar bindings or school records. Dates absent from the file remain `needs_school_calendar_check`; explicit `false` suppresses school-day candidates for that date. Non-school-day maintenance cadences are unaffected.

```json
{
  "dates": {
    "2026-12-04": true,
    "2026-12-25": false
  }
}
```

```sh
python3 schedule/schedule.py due --calendar /approved/private/calendar.json --json
python3 -m unittest discover -s schedule -p 'test_schedule.py'
```

## Claim, recover and prove completion

Use the existing approved private handoff/run record, with `job_id`, stable `occurrence_id`, executor, claim/start time, source cutoff and state. The CLI prints an occurrence key for clock candidates. It does not create a tracker or claim. An unresolved existing owner means hold and reconcile; a later due time is not permission for another AI to take over. For Agenda work, use the existing private request reference rather than inventing a clock deadline.

Read the last verified stage before acting. Check saved work after an interruption before retrying. Do not resend notes, re-import batches, recreate papers, or re-release lessons to fill a missing receipt. Recovery is job-specific: a later intake resumes its cutoff, a paper run resumes owed papers, and a late note/brief first checks whether the message is still wanted/useful.

The two morning paper lanes own separate inputs but one all-class packet. Follow their `shared_packet_policy` and the [exclusive-writer rule](executors/README.md#rules-for-every-executor). Only one verified builder may rebuild the packet; an ordinary Printables row read/write is not proof of exclusivity. Verify individual copies, class-tab links, packet pages and the Printables hyperlink. Print-ready remains distinct from Katherine printing/handing out.

Keep all student records, private bindings, credentials, claims and run bodies in approved school tools. Agreement 19 (changed 2026-12-19) permits student records only in a repository GitHub reports **private**; both of hers are public today, so this still holds. A configured trigger, merged instruction, candidate time or passing test proves no completed run. Record actual private readback evidence. The two paper jobs remain **reported broken, repair unverified** until a real successful save/run is checked; the API batch writer and personalized follow-ups remain off/test proposals.

The compatibility expected-receipts registry is generated from the same manifest. Clock jobs remain unverified inventory and no receipt expectations are enabled. Existing timer windows are listed separately from clock deadlines: the API timer's empty pass is evidenced by today's **Last run date** readback; a posted batch requires gradebook readback for every intended cell and a matching **Posted log** row by Batch ID. Katherine reports those API posting/readbacks on Dec 22 and timer checks Dec 23–25 were independently verified through the private Grading Checklist; that report does not verify the 2:15 browser trigger, Lesson Host feedback route or Lesson Host release. No timer is installed or changed here.
