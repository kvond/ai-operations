# Operating map

> School skills are maintained in [kvond/school-skills](https://github.com/kvond/school-skills). This page describes handoffs, not whether jobs are enabled. Confirm live state in the saved task. The [System Map](SYSTEM_MAP.md) is the entry point; [schedule/school-schedule.json](schedule/school-schedule.json) is the maintained timing and trigger source. There is one verified grade importer per batch. No automatic fallback for an active or uncertain owner: a batch passes to the next AI only under the [exclusive-writer rule and usage-limit handoff](schedule/executors/README.md#rules-for-every-executor) (Katherine, December 4 and 5, 2026).

The whole school system on one page: what happens in what order, who may do each step, and what access it needs. It is written for any AI.

This map gives order and roles only. The procedure for each step is its linked skill. Katherine's December 4, 2026 correction makes the [GitHub schedule](schedule/README.md) provider neutral: any eligible AI can follow the job's trigger, required access, dependencies and completion checks. A scheduler still has to wake that AI; a repository file does not activate a job. Compare each saved task with the schedule and report drift rather than silently treating an old saved task as the intended time. Live private bindings stay in the authorized school workspace, never in the schedule. Decisions are in [`ai-ops/DECISIONS.md`](ai-ops/DECISIONS.md), names in [`ai-ops/NAMES.md`](ai-ops/NAMES.md), and the shared rules in the [Working Agreements](skills/project-manager/working-agreements.md).

## How any AI uses this map

1. Start at [SYSTEM_MAP.md](SYSTEM_MAP.md), then read the current [schedule and startup instructions](schedule/README.md). Find the step you were asked to do in the three loops below. Steps run in the order listed.

2. Read its **Needs** column. If you do not have that access, stop that step. Say which access is missing and who holds the step. Do not work around it. Go on only to a step whose input is verified (step 5).

3. Read its **Writer** column. If you are not that writer, prepare only: read, check, draft or propose, then hand the result to the writer.

4. Open the linked skill on GitHub `main` and follow it. Do not work from a copy in another account, a Page or Slack.

5. Asked "what's next?": find the first step in the loop whose input is verified and whose result is not, and start there.

6. Finish the batch, then report once: what was verified, the links and the next owner, in the order [Report back in her order](skills/project-manager/SKILL.md#report-back-in-her-order) sets. Record each unresolved school decision once in the existing Waiting on you tab; the AI Katherine is talking to asks the oldest first with options and the exact link ([agreement 11](skills/project-manager/working-agreements.md)). A saved schedule, a draft or a passing test is not a finished outcome.

A browser extension is named in **Needs** only where the step cannot be done without one.

Use [the current Schoology procedure](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) for grade import and due dates. The [architecture snapshot](ai-ops/architecture/overview.md) can be older than the current skill; do not use it to start jobs.

## Run a loop for a day

When Katherine says "run Loop N" for today, tonight, tomorrow or a date:

1. **That day's jobs.** List them with the Eastern offset, `-05:00` in standard time (as in December) or `-04:00` in daylight time, and keep the occurrences whose `loop` field is N. For Loop 2 on December 8, 2026:

   ```sh
   python3 schedule/schedule.py due --since 2026-12-08T00:00:00-05:00 --at 2026-12-08T23:59:00-05:00 --json | python3 -c "import json,sys; [print(o['scheduled_for'], o['id'], o['calendar_status']) for o in json.load(sys.stdin)['occurrences'] if o['loop'] == 2]"
   ```

   Without Python, read each job's `trigger` in [school-schedule.json](schedule/school-schedule.json). A school-day job shows `needs_school_calendar_check` until you read the Building Calendar and the section Agenda for that date (step 2); the optional private calendar file in the [schedule README](schedule/README.md#inspect-due-and-upcoming-work) only marks dates already checked. Add any step she names. Skip an occurrence the Runs tab already shows done.

   Jobs by step: `two_week_prep` 1.1; `morning_brief` 1.9; `after_school_brief` 1.10; `agenda_notes` 1.13 (on request, listed under `event_jobs`); `intake_sweep` 2.1; `revision_papers_biology`, `revision_papers_slides` and `lesson_host_dismissal_feedback` 2.3; `schoology_chrome_run` 2.6 and 1.14; `biology_lesson_notes` and `friday_grade_letter` 2.8; `overnight_review` and `savings_scan` 3.2 (`nightly_maintenance` and `weekly_review` are folded into `overnight_review`).
2. **School days.** A school-day job runs only after the Building Calendar and section Agenda show a school day ([run ledger, step 0](schedule/executors/README.md#run-ledger)).
3. **On request.** A row whose only **When** is her request runs only when she asks for that row: 1.13 ("On request") and 2.10 ("Only when Katherine asks"). 1.11 ("On demand, or according to an enabled verified task") runs when she asks or when an enabled, verified task runs it.
4. **Gates.** A step whose **When** names a time, an earlier step, a condition or her yes waits for it, and your report says which gate it waits for (step 5 above; [rules for every step](#rules-for-every-step)). That includes every job on a later date. Her request starts a timed job early only where its **When** or **Writer** says so: 2.1 ("or an on-demand request"), 2.6 ("or Katherine's direct request") and 3.2 ("on demand"; Writer "any AI on demand"; [improve-system](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md): "on demand or on Saturday"). A job whose time today has passed follows its own `catch_up` rule in [school-schedule.json](schedule/school-schedule.json) ([nightly relay, step 4](schedule/executors/README.md#nightly-relay-and-the-next-day)); a job still ahead waits for its time unless it is one of these early-start rows.
5. **Loop 2 with no course, section or assignment named.** The day's intake sweep (2.1) covers every in-scope section and assignment in one run ([intake step 1](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)). Then take each item it found through [grading-manager](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/SKILL.md#what-starts-a-grading-manager-run), from its last verified stage.
6. **Loop 3.** Step 3.2 follows [improve-system](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md), the home of its rules, which sets the procedure for each route. Run now at her request, 3.2 is the review on demand: if her message names no scope, it asks her [one question](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md#0-set-the-scope-one-question) and waits. Tonight, 3.2 is the 11 p.m. `overnight_review` run, which this map's Project Manager skill leads. That run is unattended, so it asks nothing and follows its job entry and the skill's [troubleshooting playbook](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md#stopped-parts-the-troubleshooting-playbook). Steps 3.3 to 3.5 follow only for what 3.2 finds; 3.4 and 3.5 belong to a separate review session. If it finds nothing to fix, report 3.2 under Done with its proof, expected and observed outcomes compared.

## Rules for every step

- Katherine decides teaching changes, releases and anything new. Questions and proposals do not authorize a step.
- One writer per live place per batch. If the writer is blocked, the batch waits; no second writer starts.
- Schoology is the one grade destination. No AI acts in Infinite Campus; it fills from the Schoology sync.
- Student and family records stay in school tools: never in GitHub, Slack or a personal AI account. The one exception is Katherine's: her two ChatGPT accounts may take jobs that read or write student records, which she confirmed "for now" in her own message on 2026-12-05 (see `schedule/executors/chatgpt.md`). Student records still never go in GitHub or Slack. A second exception: a standing rule Katherine gives about one student may go in the skill that acts on it, by first name, in a private repository only, with no grades, IDs, health or family details (Katherine, 2026-12-04; [storage rules](ai-ops/privacy-rules/storage.md)).
- No publishing, sending, deleting or changing a canonical file without a standing rule or Katherine's approval. The standing rules are named in the steps below.
- No step reads from, writes to or depends on the Teaching Hub. Its job is to display Katherine's agenda (Katherine, 2026-12-09: "Its real job is to just make the agenda attractive for me to display"; "I think you should take the hub out of it"). The records are the Grading Checklist (with its Runs tab) and the CSV Upload sheet. Two ties wait on her answers and stay as they are until then: the student standing rules file in the Hub repository's `records/` folder, and the morning brief's Hub row (1.9).
- Tests use fictional students only.
- No new rubric criteria, scales or tallies. Use Katherine's own measures.
- The November 2 book hold stands: no automated chapter or manuscript writes.

## Roles

An AI provider is not a role requirement (Katherine, December 4, 2026: "It doesn't have to be Claude Duet"). Any capable AI with the job's existing approved school access may be assigned. Claude Duet is the last reported executor for many saved tasks, not a permanent provider requirement or proof they ran. Before transferring a live job, reconcile the saved task and existing run record, settle any in-flight batch, and establish one executor. Do not start a second writer because the first is blocked. A provider-neutral definition does not grant access or verify a cutover.

| Role | Writes to | Needs | Holder now, and source |
|---|---|---|---|
| Coordinator | Grading Checklist, Schoology CSV Upload, returned scans, and school Drive filing | Authorized school Drive access | The assigned eligible AI; stages grades but does not import them. Dot is active again once its access is verified, and is not a step in the relay order (Katherine, 2026-12-04; [dot.md](schedule/executors/dot.md)) |
| Agenda writer | `Agenda 26-27 CLEAN` | Authorized Agenda editor | The agent Katherine directs for a specific edit, or Katherine in Hub Lessons |
| Schoology writer | Schoology assignments, due dates, and gradebook | Katherine’s signed-in school (Red Clay) Chrome on her Mac or Windows computer | One assigned eligible AI under [the Chrome run](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run); for now School Claude (Katherine, December 7, 2026: "for now school claude using school browser on either machine") |
| Lesson site releaser | The live Lesson Host | Authorized Apps Script editor and release approval | The assigned releaser, following the [lesson-site-release skill](https://github.com/kvond/school-skills/blob/main/skills/lesson-site-release/SKILL.md) |
| Parent notes poster | I-Tracker Pro notes for Biology families | Authorized UDEL school browser, verified recipients and the current parent-notes rules; no per-note approval for Mon/Wed notes; Friday letters only after Katherine approves the drafts | Assigned worker following [parent-notes](https://github.com/kvond/school-skills/blob/main/skills/parent-notes/SKILL.md) |
| Drafter | Draft files, guides, deck copies and GitHub branches only | GitHub; read access to publisher materials and decks | Any capable assigned AI with the approved source access |
| Light deck updater | VT decks in the school Drive | Edit access to the deck | School OpenAI (plan; edit access not yet verified) |
| Image, video and notebook helper | Files handed back only | Gemini and NotebookLM | School Gemini (plan; each pilot unverified) |
| Reviewer | Review comments only | GitHub | A separate capable AI review session that did not write the change; no second provider account is required |
| Katherine | Teaching, printing, handing out, scanning, approvals | | Katherine |

## Loop 1: plan, teach, reflect, update

| # | Step | When, or after | Writer | Needs | Skill | Done when |
|---|---|---|---|---|---|---|
| 1.1 | Two-week change list and readiness | Thursday 3 p.m. Eastern | Coordinator | Building Calendar, Agenda, decks, guides | [Two Week Lesson Preparation](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#two-week-lesson-preparation) | A readiness list and one Buy / Bring / Mix or test / Print handoff. Katherine confirms any change that affects teaching |
| 1.2 | Independent title and date check | Right after 1.1 | Any second AI, read-only | Agenda and the skills | No separate check yet: [Two Week Lesson Preparation](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#two-week-lesson-preparation) has no independent title and date step | A discrepancy list, or "no discrepancies" |
| 1.3 | Teacher Guide | When a lesson has no reviewed guide | Drafter | Publisher teacher materials | [teacher-guide](https://github.com/kvond/school-skills/blob/main/skills/teacher-guide/SKILL.md) | The guide meets the skill. Katherine reads it |
| 1.4 | Deck images, video notes, unit notebook (optional) | When 1.3 or 1.5 needs them | Image, video and notebook helper | Gemini, NotebookLM | From the [prompts list](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/README.md): [16, image set for one VT deck](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/16-gemini-deck-images.md), when a deck job needs images; [17, video notes with a timestamp for each point](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/17-gemini-video-notes.md), when a guide or deck draws on a video; [18, NotebookLM notebook for one unit](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/18-gemini-notebooklm-unit.md), before the unit's first Teacher Guide | Files handed back; nothing live written |
| 1.5 | Deck work | After 1.1 is confirmed | Drafter for heavy work, light deck updater for light work; the coordinator places a finished deck | Edit access to the deck to place it | [vt-skill](https://github.com/kvond/school-skills/blob/main/skills/vt-skill/SKILL.md) | The deck passes the vt-skill checks. Katherine reviews it |
| 1.6 | Worksheets and handouts | With 1.5 | Drafter | Read access to the lesson | [simplify-teaching-materials](https://github.com/kvond/school-skills/blob/main/skills/simplify-teaching-materials/SKILL.md) | Ready to print |
| 1.7 | Biology lesson page: build, check, stage | After the deck is finished | Drafter | GitHub; a headless browser for checks | [vt-lesson-site](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md) | A staged bundle with passing checks. Staged is not live |
| 1.8 | Biology lesson page: go live | Only after Katherine's yes for that release | Lesson site releaser | Red Clay Chrome profile with a browser extension | [lesson-site-release](https://github.com/kvond/school-skills/blob/main/skills/lesson-site-release/SKILL.md) | "Now serving" recorded, pages checked, rollback ready |
| 1.9 | Morning School Brief | School days, 4:27 a.m. Eastern | Assigned eligible AI, posted in her morning-school-brief channel; last reported executor Claude Duet | Master Agenda, her calendar, udel mail, Grading Checklist Posted log, Ready batches and `overnight_review` Runs rows, her main chat's decisions and open loops; writes one row to the "Hub morning brief" sheet | [Morning School Brief](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#morning-school-brief) | One message with Schedule, Email, To do, Last night, Loops, Anatomy and Posted to Schoology, in that order; Last night comes from the `overnight_review` Runs rows; Posted to Schoology is its own section, always included; Hub row written |
| 1.10 | After-school brief (off) | Off since December 9, 2026 (Katherine: "can we drop the 2:20 after school brief?"); its routine is off | No AI runs it | Her main chat, the school channels and the Grading Checklist | [School-day text reminders, step 2](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#school-day-text-reminders) | What she needs to do after school; no texts sent |
| 1.11 | Lesson site daily check (read-only) | On demand, or according to an enabled verified task | Assigned lesson-site checker | Authorized school session | [lesson-site-release](https://github.com/kvond/school-skills/blob/main/skills/lesson-site-release/SKILL.md) | Short report only if there is a problem |
| 1.12 | Teach and reflect | The school day | Katherine | | No AI skill required | Record what was taught or moved |
| 1.13 | Update the Agenda from Katherine’s changes | On request | Agenda writer | Edit access to the Agenda | [schoology-interface §1](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#1-update-the-agenda-from-katherines-end-of-day-changes) | Reopen the exact cells and verify the requested changes |
| 1.14 | Carry approved Agenda changes into Schoology | At the end of the authorized afternoon Chrome run, even if no grades were eligible | Schoology writer | For now, School Claude in Katherine's school (Red Clay) Chrome on her Mac or Windows computer, signed in to Schoology (Katherine, December 7, 2026: "for now school claude using school browser on either machine") | [schoology-interface §6](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) | Reopen the exact assignment and confirm its due date |
| 1.15 | Create a lesson's Schoology assignment | Only with existing authorization | Schoology writer | Signed-in school (Red Clay) Chrome on her Mac or Windows computer | [schoology-interface §3](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#3-create-a-lessons-assignment) | Saved and read back |

## Loop 2: take in work, give feedback, revise, grade

Start with [grading-manager](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/SKILL.md#run-loop-2-for-a-course-section-and-assignment), the Loop 2 entry point in school-skills. For each piece of student work it gives the next step, its owner and how to check it happened. The steps below keep their order.

| # | Step | When, or after | Writer | Needs | Skill | Done when |
|---|---|---|---|---|---|---|
| 2.1 | Intake sweep | Weekdays 2:15 p.m. when enabled and aligned, or an on-demand request | For her 24-hour Loop 2 test, School Claude in her school Chrome (Katherine, 2026-12-08: "School Claude does it"); a cloud sweep only reads | Her school (Red Clay) Chrome reading Schoology Notifications, SCANS, School Drive FILES, the CSV Upload sheet, the Grading Checklist’s Submission audit and Lesson Host answers from Cycle 09 | [Intake and CSV staging](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) | Write the sweep receipt to the Grading Checklist, not the Hub. Name any unchecked source |
| 2.2 | Stage verified scores and mark the batch Ready | Same run | Coordinator | Edit access to Schoology CSV Upload and the Grading Checklist | Same skill, steps 3–4 | The CSV checked against the verified rows, then marked Ready. For a taught Lesson Host day, no saved answer by the end of that day gets 0 under the existing rule; later work replaces it, higher scores are kept, and an unreadable source produces no zeros |
| 2.3 | Feedback and Revision Papers | Weekdays 3:15 p.m., in the feedback run on Opus (shortcut `loop2-feedback`), not the 2:15 run: two jobs, one for the Biology Lesson Host and one for Google Slides decks in Forensics and A&P. Both add to the same day's all-class packet. Revision notes for each answered slide; once a student's second answer is in, growth is judged and one growth-and-writing paper takes one revision question further, for extra credit (Katherine, December 9, 2026: "a 3:15 feedback run on a higher model"; earlier, December 4: "Those should be two different runs. 215 is too early"). The 2:15 run judges no growth. The 3:15 trigger stays off until Katherine says it is on. Biology Lesson Host inline feedback (job `lesson_host_dismissal_feedback`) is separate: the existing Lesson Host timer posts it in the 2:15–2:59 window, a script, not an AI | School Claude, in its [Loop 2 run order](schedule/executors/school-claude.md#run-order) in the 3:15 feedback run, Biology then Slides; one packet writer at a time. A cloud routine only reads (Katherine's Loop 2 project brief, December 9, 2026) | Grading Checklist; approved private student folders and print location | [Intake and CSV staging, step 3](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging), "Write the Revision Papers" (Grading Manager stage [`paper.written`](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/STAGES.md#paper-revisions)); [student-feedback, the 3:15 feedback run](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md#feedback-run-2026-12-09); [Lesson Host feedback](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md#cycle-09-biology-lesson-host-feedback-and-inline-revision) | A new-only dated packet in the approved private print location, and the count in the Printables column of today's Grading Checklist **Last run date** row. Both paper jobs are marked reported broken, repair unverified: nothing on the [next-task list](schedule/executors/README.md#run-ledger) skips them, and the next real run, read back, proves the repair ([troubleshooting playbook](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md#stopped-parts-the-troubleshooting-playbook), last row; [duet.md](schedule/executors/duet.md#jobs): "stay reported broken until a real run is verified"). A Missing or Partial run goes to that playbook |
| 2.4 | Print, hand out, collect, scan | In class | Katherine | | No AI skill required | Scans uploaded to the school Drive SCANS folder |
| 2.5 | Scan growth check on returned Revision Papers (job `scan_growth_check`) | Weekdays 3:15 p.m., last in the feedback run on Opus, after Katherine uploads scans to the school Drive SCANS folder. Scans of other completion work stay with the 2:15 sweep | School Claude in her school Chrome; no cloud routine (Katherine, December 9, 2026: "those scans need to be evaluated for growth then stored in individual student folders and the final step - revision completions get graded") | SCANS, the approved private student folders, the teacher-only Growth record, Schoology CSV Upload and the Grading Checklist, and Schoology in her school Chrome | [student-feedback, scan growth check](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md#feedback-run-2026-12-09); Grading Manager stages [`paper.growth_checked` to `paper.posted`](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/STAGES.md#paper-revisions) | In order: each scan matched once, growth compared or held, filed once in the student's folder, the completion score in the lesson's extra credit Revision Paper column, then imported into Schoology and read back (or left Ready for the next 2:30 run). One Runs row, no duplicates |
| 2.6 | Import the Ready batch into Schoology | Weekdays 2:30 p.m. with no Go tap, or Katherine's direct request, subject to the [exclusive-writer rule](schedule/executors/README.md#rules-for-every-executor) | One verified exclusive Schoology writer; for now School Claude | For now, School Claude in Katherine's school (Red Clay) Chrome on her Mac or Windows computer, signed in to Schoology (Katherine, December 7, 2026: "for now school claude using school browser on either machine") | [schoology-interface §6](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) | In order: import existing Ready batches and read back; record turned-in work; score what it logged and import it in the same run, with readback; stage/import applicable native undone-work zeros and read back; reconcile due dates. Write the Posted log and Checklist updates. One grade writer |
| 2.7 | Infinite Campus | Whenever Schoology syncs | No AI | | No AI skill required | IC matches Schoology |
| 2.8 | Biology parent notes: the Mon/Wed lesson notes (job `biology_lesson_notes`) and the Friday letter (job `friday_grade_letter`) | Mon/Wed 2:15 p.m. the notes start on their own, with no attendance step (Katherine, December 8, 2026); Fri 2:30 p.m. the letter drafts on its own once posting is verified and stops at drafts for her approval; the old Sunday run is retired | Parent notes poster | Verified intended recipients; authorized UDEL browser | [parent-notes](https://github.com/kvond/school-skills/blob/main/skills/parent-notes/SKILL.md) | Mon/Wed: save without per-note approval, then reopen the posted note; Katherine checks afterward. Friday: enter only the letters she approved, then reopen each. A draft is not a posted note |
| 2.9 | Class growth summary and teaching note (preview) | After a completed lesson | Any AI, read-only | Verified school records | [whole-class-records-and-teaching-notes](https://github.com/kvond/school-skills/blob/main/skills/whole-class-records-and-teaching-notes/SKILL.md) | An aggregate table only |
| 2.10 | Parent email | Only when Katherine asks | The AI she asks | Gmail drafts | No skill yet. Draft only: use her request, verify the intended audience, follow [agreement 19](skills/project-manager/working-agreements.md) and do not send | A draft. Katherine sends it |

## Loop 3: maintain and improve

| # | Step | When, or after | Writer | Needs | Skill | Done when |
|---|---|---|---|---|---|---|
| 3.1 | Find the owner, if unclear | Before any work whose owner is unknown | Any AI | This repo | [ai-operations-router](skills/ai-operations-router/SKILL.md) | One owner and executor named |
| 3.2 | Find problems | Nightly 11 p.m. Eastern overnight review ([duet.md](schedule/executors/duet.md#loop-3-overnight-review); Katherine, 2026-12-10): the Loop 2 check and the project manager run-through every night, the weekly review and its batch of fixes on Saturdays, the skill prune on the 1st; on demand | The saved task's owner; any AI on demand | Run receipts and this repo | [improve-system](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md) | Expected and observed outcomes compared |
| 3.3 | Draft one bounded fix | After 3.2 | Drafter | GitHub; a `claude/` or `codex/` branch | [review and merge](ai-ops/review-and-merge.md) | Commits with passing checks and fictional-data tests, ready for the day's batch PR |
| 3.4 | Independent review | After 3.3 | Reviewer | GitHub | Same | The exact latest commit reviewed |
| 3.5 | Merge | After 3.4 and passing checks | The fix joins the day's batch PR; Katherine merges the batch once (Katherine, 2026-12-08: "Yes, batch them"; [agreement 22](skills/project-manager/working-agreements.md)) | GitHub | Same | In the batch PR; merged when she merges it, then checked on `main` |
| 3.6 | Turn a schedule on or change it | Only after its pilot passes | The assigned scheduler owner | The chosen scheduler and approved executor bindings | [Schedule](schedule/README.md) | The existing saved task is reconciled and read back, with one executor and no duplicate trigger. GitHub defines intended triggers; the scheduler supplies runtime |
| 3.7 | Check the next real run | After 3.5 or 3.6 | The saved task's owner | Run receipts | [improve-system](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md) | Keep, revise or reverse the fix |
| 3.8 | Drive tidy | When needed | Report-only for other AIs; Dot is the one named runner (2026-12-01) and moves files only once its self-check is recorded (2026-12-04), unless Katherine names another runner | School Drive | [drive-tidy](https://github.com/kvond/school-skills/blob/main/skills/drive-tidy/SKILL.md) | Every move logged; live files refused. Only Katherine empties `~delete` |
| 3.9 | GitHub maintenance | Monthly is the plan. The schedule is off in this repository; [`.github/workflows/maintenance.yml`](.github/workflows/maintenance.yml) says the job is still scheduled in the retired `kvond/optimized-system` | The GitHub Action, started by hand here; an archive or enforce run only when Katherine approves it | GitHub | [github-maintenance](https://github.com/kvond/school-skills/blob/main/skills/github-maintenance/SKILL.md) | Report read; proposals decided |
| 3.10 | Record a decision | When Katherine decides | Any AI | GitHub | [`ai-ops/DECISIONS.md`](ai-ops/DECISIONS.md) | Merged through a PR |

## What passes between the loops

| Route | What carries over |
|---|---|
| 1 → 2 | The reviewed assignment, verified student links and due date for the exact lesson and section |
| 2 → 1 | Verified completion, revision and writing-growth evidence for reflection and the next lesson |
| 1 and 2 → 3 | Missing links, filing or scoring gaps, and recurring problems, with expected and observed outcomes |
| 3 → 1 and 2 | The approved skill revision and any separately verified schedule change, for the next run |

## A week at a glance

See the [GitHub schedule](schedule/README.md) for the maintained timing, triggers, dependencies, access and verification status. This table summarizes that source; the actual saved task supplies runtime and must be reconciled before claiming alignment. The [older Claude artifact](https://claude.ai/artifact/Nop4sPaa641N53KidExAfE) is historical, not the maintained schedule.

| When (Eastern) | What |
|---|---|
| School mornings | Morning School Brief at 4:27 (1.9). Other work only if assigned or an enabled task actually ran |
| School day | Katherine teaches (1.12) |
| Weekdays 2:15 p.m. | Intake sweep (2.1). It writes no Revision Papers |
| Weekdays 3:15 p.m. (trigger off until Katherine turns it on) | The feedback run on Opus, last in School Claude's [run order](schedule/executors/school-claude.md#run-order): two Revision Paper jobs (2.3), Biology Lesson Host then Google Slides (Forensics, A&P), sharing one all-class packet, then the scan growth check on returned papers (2.5); Katherine prints and hands out the packet (2.4) |
| Weekdays 2:30 p.m., no Go tap | The authorized Chrome run: import, read turn-ins, score and import what it logged, native undone-work zeros, then due dates (2.6, 1.14); due-date check still runs with no eligible batch |
| Evening | Apply an Agenda change only when requested (1.13) |
| Thursday 3 p.m. | Two Week Lesson Preparation (1.1) |
| Nightly 11 p.m. | Overnight review (3.2): Loop 2 check and run-through; Saturdays add the weekly review, the 1st adds the skill prune. Drive tidy is report-only for other AIs; Dot moves files only once its self-check is recorded (3.8) |

The afternoon Chrome run reconciles approved due dates even when there is no eligible grade batch or an import has to stop. Verify a no-batch run separately from grade-posting evidence. Do not enable the old 3 p.m. writer or any paused schedule from this map.

## Not verified in this repository

Treat these as unknown, not as done or failed.

- **Hub Grading view:** [Hub PR 477](https://github.com/kvond/school-workflow-hub/pull/477) adds a view that displays Sweep receipts, Last run date, Ready batches and Posted log from the Grading Checklist. It is display only; no loop step checks or depends on it (Katherine, 2026-12-09). Its live reader connection is unverified, and no step waits on it. Workers write grading records to the Checklist, never to the Hub.
- **Revision Paper delivery:** merged instructions and the one-lesson writer test do not prove that either Revision Paper job saved papers and a verified all-class packet in school Drive. The Batch API candidate remains off.
- **Intake scope:** the current Lesson Host intake rule still launches at Cycle 09; the wider current/preceding-cycle rule is not evidence that every live cycle has been checked.

- **Retired route:** home Mac → School Claude is historical evidence, not an active handoff. Do not use it to post grades.
- **Schoology posting evidence:** look for the exact batch in the Grading Checklist’s Posted log; a Ready CSV or a sweep receipt does not establish a saved grade.
- **Current run state:** schedules and browser access are not verified by this map. Check the applicable saved job and current evidence before claiming a run or a cutover.
- **The School AI Workflow Plan 2026-27.** It is a plan. Nothing in it is installed or scheduled unless that account's saved task shows it.
- **Which Lesson Host version is live.** Check the editor and the release record before a release.

## Open questions

No standing decision is implied by this map. Ask Katherine only for an unresolved decision that changes her outcome or requires her authorization.

