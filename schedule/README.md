# Portable school schedule

[school-schedule.json](school-schedule.json) is the canonical timing and trigger inventory for the rows of the maintained [School System Map](../SYSTEM_MAP.md): dependencies, access, current skill links, completion checks, recovery rules and copyable startup instructions. Katherine approved these provider-neutral timings on December 4, 2026. The earlier Claude artifact is historical source material. [START_HERE.md](START_HERE.md) gives a prompt for any eligible AI and a separate prompt for reconciling an actual scheduler.

The durable owner is the job and its assigned executor. The map names no specific AI as executor, and current execution is unverified. Katherine's current request or standing delegation can assign any eligible AI; already assigned work needs no fresh approval. This file enables no job and wakes no AI. Follow [the exclusive-writer rule and usage-limit handoff](executors/README.md#rules-for-every-executor) for claims, releases and retries; the ledger does not provide a lock. Reconciling a saved trigger is scheduler setup, done only with the scheduler prompt in [START_HERE.md](START_HERE.md); a job run never edits, rewrites or reconciles a saved routine or trigger. The old Schoology: Import CSV routine is off and retired (the morning schoology_chrome_run replaced it).

Each AI that may run this schedule has its own entry file in [executors/](executors/README.md): its access self-check, the jobs it can take, and what to do when it runs out of usage partway through a job.

## Times and authority

All times use `America/New_York`, including daylight saving changes. This manifest supplies approved timing; linked skills on GitHub `main` supply procedures. If an older skill or saved task disagrees, record the discrepancy in the report; reconciling the actual saved task is scheduler setup, not job work, and is needed before claiming live alignment. The after-school brief is off (Katherine, December 9, 2026); it was 2:20 p.m.

ISO weekdays are Monday `1` through Sunday `7`. A weekday is only a candidate school day: check the Building Calendar for holidays and closures and the section Agenda for actual class meetings. Thursday prep and Saturday/nightly maintenance have their own cadence; their school-work targets still use the verified teaching calendar. A clock trigger with `week_of_month` runs only in that week of the month: `savings_scan` has `days: [6]` and `week_of_month: 1`, so it runs on the first Saturday.

Each job also carries a part card: `owner_role`, `inputs`, `outputs`, `receipt_location`, `cost_route` (`now` is `script`, `chat_plan` or `api_model`, plus the cheapest route that fits and the fallback), `model_level` (the model an AI should run the job on, from the [Models rule](executors/README.md#rules-for-every-executor); a guide that nothing enforces) and `cost_estimate`. A dollar estimate names the date its prices were read. The [System Map](../SYSTEM_MAP.md#part-cards) prints the cards.

| Trigger | Meaning |
|---|---|
| `clock` / `authorized_work` | Inspect the existing scheduled occurrence and authorized executor; the manifest itself starts nothing. |
| `clock` / `notes_on_own` | Starts on its own at the clock time once Biology met, with no prompt and no reply. The run finds that day's attendance itself, and a student who was present and did no work gets a note that says the child "was in class but chose not to work" (Katherine, December 14, 2026). Notes go in without her approval, and she checks the saved notes afterward. |
| `clock` / `draft_for_approval` | Starts on its own at the clock time once its inputs are verified, with no reply from Katherine, and stops at drafts. Nothing is entered or sent until she approves them. Used by the Friday letter. |
| `window` / `existing_timer_only` | Inspect the existing Lesson Host timer window, 2:15–2:59. No polling interval is asserted and no new timer is requested. |
| `clock` / `chrome_run` | On school days at 2:15 p.m., after the Loop 2 cloud run (routine loop 2 grading, 6:30 a.m.) has marked its batches Ready, the scheduled task "loop2 closure (2:15 PM)" in her main chat starts the closure: UD Chrome, Claude in Chrome on her work Windows computer signed in to Red Clay Schoology, posts what the 7 AM Schoology timer has not and syncs to Infinite Campus (Katherine, December 21, 2026: "I don't want to be the one to trigger this"; "change the time to 2:15 and the notes to 2:30 so Im still at school"); no Go tap (Katherine, 2026-12-05). Her own message can also start it. |
| `event` / `direct_request` | Make the specific requested Agenda edit; no clock occurrence exists. |

The Friday letter starts on its own at 2:30 p.m., in the after-school notes run (the scheduled task "parent notes (2:30 PM Mon/Wed/Fri)" since December 21, 2026), once the morning grade posting is verified, with no reply from Katherine and no attendance, and stops at drafts: the letters go out in her name, so nothing is entered in I-Tracker until she approves the drafts ([DECISIONS.md](../ai-ops/DECISIONS.md), December 5, morning answers). Mon/Wed notes start on their own and find that day's attendance themselves (Katherine, December 14, 2026); entered Mon/Wed notes need no per-note approval.

## Keep the live map current

Since December 15, 2026 the live map is the **Schedule** section of her private [School dashboard](https://claude.ai/artifact/DgKDZHbgzFZKTU7uxC2iFc) on claude.ai (Katherine, 2026-12-15: "Can we change the school system map to a dashboard"; her pick: "Fold into School dashboard"). Each time she opens it, it reads the last runs from the Runs tab, live. The cloud routines' on/off, schedule and last wake are rows too, copied in by the 4:27 a.m. `morning_brief`, because a dashboard cannot query Claude Duet's saved scheduled tasks at all. The plan itself comes from [phone-map.html](phone-map.html) on GitHub `main`, copied into the dashboard by the 11 p.m. `overnight_review`, because the page cannot read a GitHub file itself: the connector returns a file's text as an attachment the page cannot open (Katherine, 2026-12-15: "yes"). Its Loops section reads the same copied plan, and AI checks reads the Runs tab. Nobody republishes the page: a merged batch reaches it on the first night after the merge.

What keeps it current:

1. **`phone-map.html` on main.** CI checks that it equals a fresh `python3 schedule/render_map.py` render, so a batch that changes `schedule/` regenerates it. The same check covers every generated file, `SYSTEM_MAP.md` among them, and some of their wording is hard-coded in `render_map.py`: a sentence edited only in the generated file is reverted by the next render and fails the check.
2. **Its plan rows.** The 11 p.m. `overnight_review` reads the JSON in the page's `<script type="application/json" id="data">` element (its `rows` and `loops`) and rewrites the dashboard's `data/plan/jobs` and `data/plan/loops` rows from it ([duet.md, Part A step 7](executors/duet.md#part-a-every-night-the-loop-2-check)). A batch that changes that element's id or shape updates those steps before the batch merges. Past 48 hours without a refresh the page marks the rows stale.

The old public School System Map page on claude.ai was deleted on December 15, 2026 (Katherine, 2026-12-15: "yes delete the old map"). Its link no longer works.

## Loop workers and run order

`runtime_policy.loop_workers` gives each loop one main worker and one how-to file: Loop 2 is the Loop 2 cloud run for the work and UD Chrome for the Schoology step (since 2026-12-10; School Claude until that morning); Loop 3 (UD Claude cloud routines) is on for one job, the 11 p.m. `overnight_review` (Katherine, 2026-12-10); Loop 1 runs on either AI Katherine starts, UD Claude or OpenAI (school ChatGPT), with one how-to, [executors/loop1.md](executors/loop1.md) (Katherine, 2026-12-09 and 2026-12-11); preflight (`two_week_prep`) and brand-new lessons are done in OpenAI Astra, her current pick, and Claude runs hand them to Astra ([loop1.md](executors/loop1.md#current-pick-astra-for-preflight-and-new-lessons); Katherine, 2026-12-15); since December 15, 2026 her OpenAI scheduled task is the only Thursday prep schedule and the Claude routine School: Thursday prep is paused (Katherine: "Loop 1 is now set to run through open ai on its schedule"; "yes pause the Claude Thursday prep routine"). `runtime_policy.run_order.cloud_run` is the one cloud routine, `loop 2 grading`, weekdays 6:30 a.m. on Sonnet 5.6: intake, both Revision Paper jobs and the scan growth check, marking batches Ready last ([duet.md, Loop 2: cloud run](executors/duet.md#loop-2-cloud-run)). `runtime_policy.run_order` is then UD Chrome's chain: `loop2 closure` for the short Schoology run, typed by Katherine in her main chat after the cloud run (about 8:30 a.m.), and `loop2-notes` at 2:15 p.m. on Sonnet for the Mon/Wed notes and the Friday letter (Katherine, 2026-12-10: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step"). The old `loop2-feedback` shortcut and `loop 2 feedback` routine are retired.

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

The compatibility expected-receipts registry is generated from the same manifest as an unverified inventory; no receipt expectations are enabled. This does not repurpose the old runtime. Qualify actual receipt delivery/readback and reconcile saved triggers before activating any expectations.
