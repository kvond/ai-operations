# Decisions

This file is the one record of Katherine's decisions about how the system works. Read it before you change a rule, a skill or a workflow. Add each new decision here through a pull request, newest first, with the date, Katherine's choice in her words, what it means, and where the rule now lives.

Slack is not a record of decisions. Older decisions are in `ai-ops/decision-log/` (history only) and in the dated sections of `ai-ops/HANDOFF.md`; where they disagree with an entry here, this file wins.

## December 30, 2026: Claude Duet is the only agenda-notes writer and writes the Lab / prep cells; agenda notes right after each class

Katherine, December 30, 2026, in a Claude Code session, after hearing that any assigned AI could still write the Agenda: **"Im going to give agenda notes right after I teach each class - not an issue. lets mae it be duet - duet is basically running school now. keeping ai for certain categories is less mentally stressful for me"**. Earlier in the same session: "duet should be the agenda writer".

What it means:

1. **Only Claude Duet writes agenda notes into the Agenda:** what was taught or moved, and its dates. Any other AI asked to make such a change makes no edit and tells her to give it to Claude Duet. For agenda notes, this replaces item 6 of the December 4 entry ("any assigned executor may write it, one at a time") and the December 1 School Claude lines. Every other AI and the 2:35 closure still read the Agenda.
2. **She gives agenda notes right after each class she teaches.** 2:30 p.m. stays the latest time, so the 2:35 closure carries that day's changes into Schoology before it stages same-day zeros. Nothing else in the December 28 entries changes: she decides each change, and Claude Duet changes only what she says.
3. **Not changed:** no saved routine, timer or schedule. Her own edits to the Agenda or Hub Lessons stay hers. Deck link passes still update lesson links (vt-skill).
4. **The Agenda's Lab / prep cells move to Claude Duet.** Asked in the same session "Should Thursday prep's Lab / prep cells stay with prep, or move to Duet?", she answered **"Move to Duet"**. Thursday prep writes no Agenda cell. It lists each Lab / prep line (course tab, class date, a `Get:` line and a `Prep:` line) in its private readiness report and names that report in its Runs row. Claude Duet writes the lines into the Agenda in that night's School Workflow Review (`overnight_review`, Part E), reads each cell back and changes no other cell. The December 2 plain-basics rule for the cell is unchanged. The AI's reading, not her words: the night run carries it because it is Claude Duet's next scheduled run after the 3 p.m. Thursday prep, so the cells are in the Agenda before Friday's buy-ahead.

Where it lives: [school-schedule.json](../schedule/school-schedule.json) (`agenda_notes`, its new `sole_writer` field; `overnight_review` Part E; `two_week_prep`), [OPERATING_MAP.md](../OPERATING_MAP.md) (Agenda writer role and steps 1.1, 1.10 and 3.2), the [executor files](../schedule/executors/README.md) ([duet.md, Part E](../schedule/executors/duet.md#part-e-every-night-the-agendas-lab--prep-cells)), and in school-skills: [schoology-interface §1](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#1-update-the-agenda-from-the-notes-katherine-dictates) and [scheduled-school-work, Buy / Bring / Mix or test / Print list](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#buy--bring--mix-or-test--print-list).

## December 29, 2026: student names go on her Roam daily page

Katherine, December 29, 2026, in a Claude Code session: **"I need student names on my roam daily page because if I have to contact them or parents I need to know who it is AND roam is very protected"**.

What it means: on any line that needs her to act on a student's work, or to contact or answer a student or parent, the Workplan names them on her Roam daily page. This replaces the no-names rule for that page. The AI's reading, not her words: the page follows the same limit as her main-chat brief, the name and the action and no grades. Runs rows, GitHub and Slack still carry no student names.

Where it lives: [duet.md](../schedule/executors/duet.md), [school-schedule.json](../schedule/school-schedule.json), and in school-skills, [Morning School Brief, steps 5 and 6](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#morning-school-brief).

## December 29, 2026: one 4:30 Workplan run writes the Morning School Brief

Katherine's scheduled tasks, read back December 29, 2026, have a daily task named "Workplan" (4:30 a.m. Eastern, Claude Duet, in her main chat). The 4:27 a.m. task "Morning school brief" is gone. Asked in a Claude Code session "Should I update the GitHub map to show the 4:30 Workplan?", she answered **"Update the map"**.

What it means:

1. **One run, one page.** The Workplan builds her Roam daily page every day. On school days it also writes the Morning School Brief in her main chat, and puts the same parts in the page's School brief section (with names; see the entry above).
2. **From the saved task, not her answer:** its prompt, as read that day, put the no-names version on the page "in place of the separate Roam brief page" (names since replaced that rule; see the entry above. The saved prompt itself can be changed only in her main chat). This replaces item 1 ("8a", "Keep Duet summary") of the December 28 entry on both morning briefs: no separate 4:27 brief, and no separate summary page for Muse to link.
3. **Not decided:** whether Muse takes the page over later. In her own list that day, the personal brief line said "Muse or Duet is undecided" and the school brief line said "It stays here until Muse is set up."

The job ID stays `morning_brief`. Where it lives: [school-schedule.json](../schedule/school-schedule.json), [OPERATING_MAP.md](../OPERATING_MAP.md), [duet.md](../schedule/executors/duet.md), and in school-skills, [Morning School Brief](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#morning-school-brief).

## December 29, 2026: an unfinished lesson's due date moves with it

Katherine, December 29, 2026, in a Claude Code session. Asked "If a lesson isn't finished and moves to another day, should its due date move too?", she chose **"Move the due date"**.

What it means: when the Agenda moves an assigned lesson's last class day later for a section, the 2:35 closure moves that lesson's Schoology due date before it stages same-day zeros, so students get no zero that day for a lesson the class has not finished. For a one-assignment-per-lesson item the due date is the new last class day. This replaces the older rule, noted in item 5 of the entry below, that work already given out keeps its due date.

The details are the AI's: once work is given out, a due date only ever moves later; a date she set herself stays; older separate items keep their spacing; a lesson moved with no date on the Agenda is held, with no zero, until it has one; a 0 already posted stays until a turn-in replaces it.

Where it lives: school-skills, schoology-interface §4 and §6, and one-assignment-per-lesson.

## December 28, 2026: School Workflow Review; agenda notes by 2:30; the closure moves to 2:35

Katherine, December 28, 2026, in a Claude Code session, working through her own copy of the schedule:

1. **"o don't call it an overnight review call it School Workflow review".** The 11 p.m. run has a new name everywhere an AI reads it. Its job ID stays `overnight_review`, so its Runs rows and dashboard history stay joined, and its saved task keeps the old name until it is renamed. Entries below keep the old name. She answered "yes" to preparing this for her approval.
2. **Agenda notes: "Weekdays by 2:30 pm: Dictate agenda notes to Claude Duet"; "I say what moved, and it changes those dates on the agenda."** This replaces the end-of-day time in the December 28 entry. Updated December 30, 2026 (entry above): right after each class, and only Claude Duet.
3. **The closure moves from 2:15 to 2:35 p.m.; the parent notes and Friday letter follow at about 2:50.** Her list kept 2:15, which starts before the notes it needs are due. She then wrote: "feel free to adjust times - just realize any changes need to go on github and claude duet scheduler may need to be changed". The exact time is the AI's choice under that. It replaces 2:15, which she chose on December 21 so she would still be at school.
4. **The backup posting pass stays at about 3:00 to 3:30 p.m.** She asked for 2:45 only if it needs her computer. It does not: it is an Apps Script timer on Google's servers. A batch the closure stages too late for it waits for the 7 a.m. pass.
5. **A lesson whose due date moves off today gets no zero today.** The closure stages zeros before it updates due dates, so it now applies the existing due-date rule (schoology-interface §4) first. That rule is unchanged: once students have been given the work, moving a later class day does not move its due date. This safeguard is the AI's, added so her 2:30 notes work as she expects.
6. **Not changed:** the Lesson Host's own 2:15 to 2:59 feedback window, which is in its code.

Where it lives: [school-schedule.json](../schedule/school-schedule.json), [OPERATING_MAP.md](../OPERATING_MAP.md), [duet.md](../schedule/executors/duet.md), [school-claude.md](../schedule/executors/school-claude.md), [NAMES.md](NAMES.md), and in school-skills: improve-system, scheduled-school-work, schoology-interface and parent-notes.

## December 28, 2026: the School dashboard is deleted

Katherine, December 28, 2026, in one Claude Code session: "Im not going to keep a school dashboard - roam will be my interface instead take that off". That evening another session told her the page was public and its link was in this public repository, and asked whether to delete it, saying "If you say yes, I'll also remove the steps that write to it each morning and night." She answered: **"Delete the dashboard"**. It was deleted on December 29, 2026, and read back as gone.

What it means:

1. **Nothing writes to it.** The 4:27 a.m. brief no longer copies its lines or the saved routines' states there, and the 11 p.m. run no longer copies the plan rows. The brief is still one message in her main chat.
2. **The map is on GitHub only:** [SYSTEM_MAP.md](../SYSTEM_MAP.md). Last runs are in the Runs tab, and her open decisions are in the "Waiting on you" tab.
3. **Roam is her interface.** The AI's reading, not her words: do not offer or build another school dashboard. The school brief's own Roam page is the AI's design, set in the skill and not live yet.

This ends both December 15 dashboard entries below. Where it lives: [schedule README, Keep the map current](../schedule/README.md#keep-the-map-current), [duet.md](../schedule/executors/duet.md), [school-schedule.json](../schedule/school-schedule.json), and in school-skills, [Morning School Brief](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#morning-school-brief).

## December 28, 2026: both morning briefs by Muse at 4:30; class growth starts with one Biology section; the map check stops failing on age

Katherine's answers to a numbered menu, December 28, 2026, in a Claude Code session. The menu text is the AI's; her reply was the code.

1. **"8a": both briefs at 4:30, by Muse.** (Changed December 29: one Workplan run by Claude Duet. See the entry above.) On the 4:30 a.m. row of her schedule table she had written "Morning Brief AND School Brief" and "Muse will do it." Muse is to put the Morning School Brief and her personal Morning Brief on her Roam daily page; that is not live yet. Muse has no access to school records, so she was then asked, "Should Claude Duet keep writing that no-names school summary for Muse's 4:30 brief?" She chose **"Keep Duet summary"**. So Claude Duet's 4:27 task stays on after Muse's first good brief: it posts the school brief in her main chat, with the student names she asked for there, and is to write a summary with no names for Muse. How the summary reaches Roam (one page of its own, which the daily page links to) is the AI's design, not her words; it is in the skill and not live yet.
2. **"10a": the class growth summary starts small.** `class_growth_summary` takes one verified Biology section per run until its first summary is read back. After that it takes every section with a completed lesson.
3. **"17a": age no longer fails the architecture map check.** `architecture_map.py --check` had failed any snapshot more than 24 hours old, so it failed almost every day. The dated observations are history. A future date still fails.
4. **"12 a but don't remind me I will do it organically":** option 12A was "Check each job after its first school-day run (January 4–8) and report once". So: one check per job, that week only, one report, and no reminders to her. What she meant by "it" was not asked. This is a one-time check, recorded only here.

Where it lives: [school-schedule.json](../schedule/school-schedule.json), [OPERATING_MAP.md](../OPERATING_MAP.md), the [Loop 2 cloud runbook](../schedule/executors/loop2-cloud-runbook.md) and [architecture_map.py](runtime/architecture_map.py). The no-names summary (ended December 29; her Roam page now has names): school-skills, [Morning School Brief, step 6](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#morning-school-brief).

## December 28, 2026: fold three checks into Thursday prep; Katherine writes the Agenda; the class growth summary runs itself; keep the backup timer

Katherine's notes on the full schedule, December 28, 2026, in a Claude Code session:

1. **Independent title and date check:** "can't this be done with the thursday preflight?" Thursday prep (`two_week_prep`) now checks every lesson's title and dates against the Agenda and Schoology. The separate step is gone; it had never run.
2. **Teacher Guide:** "should go with preflight work." Thursday prep writes the guide, or names the gap, for any lesson in its window with no reviewed guide.
3. **Lesson site daily check:** "do we still need this? isn't this preflight?" Thursday prep opens the upcoming Biology Lesson Host pages and day links. The separate step is gone; it was on demand and had no task. The read-only check in lesson-site-release stays available when she asks.
4. **Agenda:** "me end of day." Katherine updates the Agenda herself at the end of the day. An AI edits it only for a specific change she asks for; the next 2:15 closure carries due-date changes into Schoology.
5. **Class growth summary:** "claude duet should automate this." New job `class_growth_summary`, last in the 6:30 a.m. Loop 2 cloud run: for each lesson that completed for a section since the last cutoff, an aggregate summary and teaching note in its own Runs row, with no student names, under whole-class-records-and-teaching-notes. The overnight review carries the teaching note to the Morning Brief. The first real run is the skill's pilot.
6. **Backup posting timer:** "Keep the backup." The 3:00 to 3:30 p.m. pass stays, so the 2:15 closure's same-day zeros post that afternoon. Its live reinstall is still "Waiting on you" row 36.

Where it lives: [OPERATING_MAP.md](../OPERATING_MAP.md), [school-schedule.json](../schedule/school-schedule.json), the [Loop 2 cloud runbook](../schedule/executors/loop2-cloud-runbook.md), and in school-skills, scheduled-school-work and whole-class-records-and-teaching-notes.

## December 28, 2026: the morning brief moves to Muse; the savings scan is deleted

Katherine, December 28, 2026, in a Claude Code session: "morning brief moves out of claude duet to muse"; "Savings scan can be deleted"; "fix the map and times"; "Thursday is scheduled on open ai".

1. **Morning brief: Muse.** The handover is not done: Muse's schedule and access are not set up or checked. Claude Duet stays the one sender until one Muse brief is read back; then its scheduled task is switched off. (Changed later that day: the task stays on. See "8a" in the entry above.)
2. **Savings scan: deleted** from the schedule and the map.
3. **Times.** Parent notes and the Friday letter start right after the 2:15 closure (Katherine, 2026-12-22: "Yes, chain them"); the separate 2:30 task is off. The afternoon Schoology timer keeps its live time, about 2:20 to 2:50 p.m., until its reinstall is read back. Two-week prep on Thursday runs on her OpenAI scheduled task.
4. **Overnight review: unchanged here.** GitHub Copilot has its own weekly system review (next entry).

Where it lives: [school-schedule.json](../schedule/school-schedule.json) and the [System Map](../SYSTEM_MAP.md).

## December 28, 2026: a weekly system review by GitHub Copilot

Katherine, December 28, 2026, in her Claude Duet main chat: "how can we set up co-pilot to automate the system project manager - that is its looking for errors, ways to be more efficient or cost cutting, anything else it notices". Offered a design (a weekly GitHub timer that assigns Copilot one issue, instructions kept in this repository, report only, fixes as draft pull requests), she answered: "Draft it as designed".

What it means:

1. **A weekly timer.** The `weekly-system-review` workflow runs Sundays at 8:17 a.m. Eastern (9:17 a.m. in summer). It gathers facts from the public repositories, opens one System Hub issue and assigns it to GitHub Copilot with her token. If last week's issue is still open, it writes one ledger line and starts no new Copilot session.
2. **One checklist any AI can follow.** Copilot follows [weekly-system-review.md](../skills/project-manager/weekly-system-review.md), part of the Project Manager skill, so Claude, Codex or another AI can run the same review by hand. The job is not tied to one AI (her December 1 rule).
3. **Report only.** Copilot writes the report in its draft pull request, in her report order. A fix is a commit in that pull request and waits for review; nothing merges on its own. The Sunday night weekly review writes the ledger line and closes the issue.
4. **Her one step.** The workflow needs a fine-grained token she makes and saves as the secret `COPILOT_ASSIGN_TOKEN`, because GitHub starts Copilot only for an assignment made with a person's token. Until then the Sunday run fails visibly and spends nothing.
5. **Cost, an estimate.** Each Copilot session uses AI credits from her Copilot Pro allowance, which GitHub gives as 1,500 credits a month at $0.01 each, charged by model and tokens (GitHub, Usage-based billing for individuals, read 2026-12-28). The first run's use is to be recorded. Actions minutes are free in this public repository. Setting `COPILOT_REVIEW_MODEL` to a Sonnet model keeps the job under her December 22 model rule.

Where it lives: the [checklist](../skills/project-manager/weekly-system-review.md), the [Project Manager skill](../skills/project-manager/SKILL.md#weekly-system-review), `copilot_system_review` in [school-schedule.json](../schedule/school-schedule.json) and the [System Map](../SYSTEM_MAP.md), Part C of the [overnight review](../schedule/executors/duet.md#part-c-sundays-only-the-weekly-review), and `.github/workflows/weekly-system-review.yml`.

## December 28, 2026: name the coordination role System Project Manager

Katherine approved **System Project Manager** as the canonical display name for the role previously known as Playbook Steward, including in GitHub Copilot and other AI handoffs. Keep the existing `project-manager` skill identifier and triggers, Executive and operational ownership, schedules, review requirements and permissions unchanged. Copilot can use this role name when assigned; this does not create or activate an agent, confer access, or schedule recurring work.

Where it lives: [canonical names](NAMES.md), the [existing project-manager skill](../skills/project-manager/SKILL.md), and the repository's Copilot instructions. Historical quotations retain their original wording.

## December 28, 2026: the monthly GitHub maintenance check is retired

Katherine, December 28, 2026, in a Claude Code session: "Archive the repo", answering whether to archive `kvond/github-maintenance` and fix the pages that point to it.

What it means:

1. **The monthly account check stops.** It looked for abandoned repositories, old branches and storage problems. Its five reports, September 15 to December 2, 2026, proposed no actions; the November 1 report raised two visibility flags. No replacement is set up here.
2. **The repository is archived, not deleted.** Its reports stay as history, and archiving can be undone in the repository's settings.
3. **Not affected:** the overnight review with its Sunday weekly review, and the manual `weekly-maintenance-baseline` workflow in this repository.

Where it lives: row 3.9 of the [operating map](../OPERATING_MAP.md) and the retired [github-maintenance skill](https://github.com/kvond/school-skills/blob/main/skills/github-maintenance/SKILL.md).

## December 28, 2026: zeros still go in on the due date; the afternoon timer pass moves to about 3 PM

Katherine, December 28, 2026, 9:20 AM ET, in her Claude Duet main chat: "keep same day zeros". She was answering the task question "Should Sunday's pull requests keep your Dec 16 zeros rule?", whose option read "The 2:15 closure stages the day's zeros; the afternoon timer moves to about 3 PM."

What it means:

1. **Her December 16 rule stands** ("always give zeros on the same day it is due. zeros can be upgraded if they turn the work in within 2 weeks"). The batch of December 27 made the Schoology API timer the only score poster and left same-day zeros pending, because the only grading run is at 6:30 a.m.
2. **The 2:15 closure stages that day's due-date zeros.** Right after its Notifications read, it writes them in its Chrome tab of the CSV Upload, never through a connector (her December 8 rule for that Chrome), one Ready batches row per class tab and assignment column, and marks each batch Ready. It still never imports, types a grade in Schoology or posts. This is its one staging step.
3. **The timer's afternoon pass moves** from about 2:20 to 2:50 p.m. to about 3:00 to 3:30 p.m. (Apps Script hour 15, nearMinute 15), so it runs after that staging. A batch that misses it waits for the 7 a.m. pass, and the Runs row says so. The live trigger changes only after school-skills PR 149 merges and someone in her Red Clay Chrome pastes the new `SchoologyTimer.gs` into the live `Timer.gs`, checks its SHA-256, runs `loop2InstallTimer` and reads back `loop2TimerStatus` (ten `loop2PostReadyBatches` CLOCK triggers) and the project's Triggers page (five weekday entries in the 3 p.m. hour). Owner: Katherine, or an AI in her Red Clay Chrome on her work computer when she asks for it in her main chat (Grading Checklist, Waiting on you). Until then the live backup still fires at about 2:20 to 2:50 p.m.

Where it lives: [schoology-interface §6](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-closure) step 2, the zero rule in [scheduled-school-work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md), [one assignment per lesson](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/one-assignment-per-lesson.md#when-it-posts), the [timer README](https://github.com/kvond/school-skills/blob/main/scripts/schoology-api/README.md#the-7-am-timer-and-the-3-pm-backup), and `schoology_chrome_run` in [school-schedule.json](../schedule/school-schedule.json).

## December 22, 2026: scheduled work runs on Sonnet 5.6; Opus only for complex failures or architectural changes

Katherine, December 22, 2026, 8:39 AM ET, in her main chat: "looking over my scheduled tasks and routines in github Claude thinks Sonnet 5.6 can handle almost all of it with opus researved for complext failures or architectural changes - can you fix each workflow to follow this?"

1. **Sonnet 5.6 by default.** Every scheduled job, routine and shortcut, including the Loop 2 cloud run `loop 2 grading` and its Revision Paper and scan growth jobs (on Opus since December 10), names Sonnet 5.6.
2. **Opus only on escalation:** a complex failure (a run that still fails after one retry, or a cause Sonnet cannot find) or an architectural change (a new workflow, repository structure or integration). Haiku keeps the trivial steps a skill already gives it; Fable is not used for scheduled work.
3. **Where it lives:** the Models rule in [schedule/executors/README.md](../schedule/executors/README.md#rules-for-every-executor) and working agreement 25. Older dated entries below keep the models they had at the time.
4. **Not changed by this:** a Claude Duet routine's real model is the Model setting in her Claude Duet app, which no AI changes from here; the API scripts keep the model IDs Katherine picked for them.

## December 16, 2026: one 100-point assignment per lesson, all classes

Katherine, December 16, 2026, in her Claude Duet main chat: "From cycle 10 forward all assignments will be merged into 1 , and be worth 100 formative points (though later I'll have to make every other biology assignment be summative. Can you write a prompt to that end I can put in school claude ext?", "also update relevant skills in github" and "do it for ALL assignments moving forward in all classes".

What it means:

1. **One assignment per lesson.** Biology: one per cycle from Cycle 10, `Cycle NN · <title>`. A&P and Forensics: one per Agenda lesson, from the first lesson not yet made on December 16. Each is 100 points, Formative. Notes, labs, activities, revisions and Revision Papers are its parts; no separate part column is added in Schoology. Cycle 09 keeps its day columns.
2. **How the parts make the 100** (her answer, December 16, 2026: "Use share of points"): each part keeps its own points (10 per Biology notes day); score = earned ÷ possible × 100 to the tenth; extra credit adds points up to 100. Parts sit in CSV Upload part columns that are never imported. The combined score, and any zero, is staged for the due date in the first Loop 2 run after that day's classes end. Old items keep counting until she says to turn them off; none is deleted without her yes. A part that needs its own turn-in is held until she says where students turn it in.
3. **Not in force yet:** her note that later every other Biology assignment will be summative.

Where it lives: [one assignment per lesson](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/one-assignment-per-lesson.md) in kvond/school-skills.

## December 15, 2026: the dashboard keeps its own plan rows

**Ended December 28, 2026:** the School dashboard is deleted (entry above).

Katherine, December 15, 2026, in a Claude Code session, asked why two of the dashboard's sources did not load, and approved the fix: "yes".

What it means:

1. **Why they did not load.** Both sources read `schedule/phone-map.html` from `main` through the GitHub connector. The connector returns a file's text as an attachment and only a one-line note in the answer, so the page was handed 81 characters instead of the file, and its Schedule and Loops sections stayed empty. It was not the file, its size or access: the dashboard's GitHub pull-request sources, whose answers are JSON in the answer itself, load.
2. **The plan rows live in the dashboard.** `data/plan/jobs` and `data/plan/loops` hold one row per job and one per loop. The Schedule and Loops sections read those rows, and the last runs stay live from the Runs tab. The cloud routines' state became rows as well, written by the 4:27 a.m. `morning_brief`: a dashboard cannot query Claude Duet's saved scheduled tasks, which failed with "A dashboard can't query Claude Code Remote: it isn't a data connector".
3. **The 11 p.m. `overnight_review` rewrites them** each night from `schedule/phone-map.html` on `main`, which stays the one source of truth. Past 48 hours without a refresh the page marks the rows stale.
4. **Unchanged:** nothing is republished, and [SYSTEM_MAP.md](../SYSTEM_MAP.md) is still the one map any AI reads.

Where it lives: [duet.md overnight review, Part A step 7](../schedule/executors/duet.md#part-a-every-night-the-loop-2-check) (step removed when the School dashboard was deleted), [schedule README, Keep the map current](../schedule/README.md#keep-the-map-current), [Project Manager skill](../skills/project-manager/SKILL.md) step 5. This amends item 1 of the entry below: the dashboard no longer reads `schedule/phone-map.html` each time she opens it.

## December 15, 2026: the live map is a section of her School dashboard

**Ended December 28, 2026:** the School dashboard is deleted (entry above).

Katherine, December 15, 2026, in a Claude Code session: "Can we change the school system map to a dashboard". Offered three ways, she chose "Fold into School dashboard": add a Schedule section to her School dashboard that reads the plan live from GitHub, so no more republishing, with the old public map page staying until the docs and the overnight review switch to the dashboard.

What it means:

1. **One live map.** The Schedule section of her private [School dashboard](https://claude.ai/artifact/DgKDZHbgzFZKTU7uxC2iFc) shows each school job, its time, who runs it, what happens when an AI is off, the routine's on/off state and last wake, and the job's last Runs row. Its Loops and AI checks sections show the loops and each AI's latest self-check. The dashboard reads `schedule/phone-map.html` from GitHub `main` each time she opens it.
2. **Nothing is republished.** No helper republishes a map after a merge, and the 11 PM `overnight_review` no longer checks or republishes one.
3. **The old public page is deleted.** After she merged pull request 130, Katherine answered the question whether to delete the public School System Map page on claude.ai: "yes delete the old map". It was deleted on December 15, 2026, and its link no longer works.
4. **Unchanged:** [SYSTEM_MAP.md](../SYSTEM_MAP.md), generated from `schedule/school-schedule.json`, is still the one map any AI reads.

This replaces the "live map is republished" part of the December 10 entry "all of Loop 2 on School Claude, and the live map kept current", and the live map compare in item 1 of the December 10 (evening) entry. Where it lives: [schedule README, Keep the map current](../schedule/README.md#keep-the-map-current), [Project Manager skill](../skills/project-manager/SKILL.md) step 5, [duet.md overnight review, Part A step 6](../schedule/executors/duet.md#part-a-every-night-the-loop-2-check) (step removed when the School dashboard was deleted), and the `overnight_review` job in [school-schedule.json](../schedule/school-schedule.json).

## December 15, 2026: Thursday prep runs on her OpenAI schedule; the Claude routine is paused

Katherine, December 15, 2026, in a Claude Code session: "Loop 1 is now set to run through open ai on its schedule". Asked whether to pause the Claude routine so Thursday prep would not run twice, she answered: "yes pause the Claude Thursday prep routine". The routine "School: Thursday prep" was paused in that session (December 15, 2026); its next run would have been Thursday, December 17, at 2:57 p.m.

What it means:

1. **One Thursday schedule.** Her OpenAI scheduled task runs `two_week_prep`. The Claude routine stays paused and is not deleted, so it can be switched back on.
2. **Claude still routes, never runs, prep.** A typed "run loop 1" in a Claude chat hands the job to Astra, as the December 15 current pick says.
3. **Not yet read back:** the OpenAI task's saved time, its enabled state and its first run. Its first run records the chatgpt.md self-check, L1 and L2 included, in the Runs tab.

This updates the December 11 entry below, where the Claude routine was Loop 1's one schedule. Where it lives: [loop1.md, How a run starts](../schedule/executors/loop1.md#how-a-run-starts), [chatgpt.md, Loop 1](../schedule/executors/chatgpt.md#loop-1), [duet.md, Saved routines](../schedule/executors/duet.md#saved-routines), and the `two_week_prep` job and `runtime_policy.loop_workers` in [`schedule/school-schedule.json`](../schedule/school-schedule.json).

## December 14 and 15, 2026: Mon/Wed lesson notes find attendance again, in Infinite Campus, read only

Katherine, December 14, 2026, 2:57 p.m., in her main chat: "can you change the schedule daily biology notes to back to finding attendance and then letting parents know there child was in class but chose not to work - that wording is important".

1. **The run finds attendance.** The Monday and Wednesday Biology lesson notes still start on their own at 2:15 p.m. The AI reads that day's attendance for the section itself, in her UD Chrome, and does not ask her.
2. **Her words, exactly.** A student the attendance record shows present who did no work gets a note that says the child "was in class but chose not to work".
3. **Absent students** get no such line; their note gives the 2-week make-up date. A student who did no work and whose attendance can't be confirmed has the note held and listed in the report.
4. **Gone:** the December 8 make-up line on every note and the rule of no attendance step.
5. **Source (December 15):** the run reads the section's attendance for that date in Infinite Campus, read only, and changes nothing there. Katherine, December 15, answering whether the notes run may read Biology attendance in Infinite Campus, read only: "Read it", then "Add it to the PRs". This is a read-only exception to the November 28 rule that no AI reads or writes Infinite Campus. A sign-in page or an Infinite Campus that won't open means attendance is not confirmed; no AI types a password.
6. **Unchanged:** notes go in without her approval and she checks them afterward; the Friday letter is grades only and stops at drafts.

This replaces the December 8 entry below. Where it lives: the [parent-notes skill](https://github.com/kvond/school-skills/blob/main/skills/parent-notes/SKILL.md) and the `biology_lesson_notes` job in [`schedule/school-schedule.json`](../schedule/school-schedule.json).

## December 12, 2026: Slides revision questions are comments; one growth paper when a new unit starts

Katherine, December 10, 2026, asking about Biology: "I also think it would be assume to treat the slides turned in in a similar fashion - is it possible?" On December 12 her Red Clay account's comment was checked: her "Approve" to a new private Slides file of her own, one comment saved on a text box and read back after a reload. Asked when Forensics and A&P students get their one growth paper, she answered "when I start a new unit".

What it means: for Forensics and A&P, the Loop 2 cloud run writes one revision question per answered slide of each new `_F` turn-in and stages it as a Submission audit row; UD Chrome's short run posts each as a comment on that slide of the student's turned-in copy, never @-mentioning anyone or changing sharing. Students revise in the same copy and turn it in as `_S`, scored as before. There is no per-lesson Slides paper. In the first run on or after the first taught day of a new unit on the verified Agenda, each student with a turn-in in the unit just finished gets one growth-and-writing paper, extra credit in the unit's `<unit> · Revision Paper` column, never `_S`. This replaces for Slides the December 9 rule that wrote a paper once a student's second answer was in.

Where it lives: [student-feedback, 2026-12-12](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md#slides-comments-2026-12-12), [schoology-interface §6](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) step 4, `revision_papers_slides` in [school-schedule.json](../schedule/school-schedule.json) and [operating map](../OPERATING_MAP.md) row 2.3.

## December 11, 2026: Loop 1 runs on either AI she starts

Katherine, December 9, 2026, in her main chat: "I have now decided loop 1 preflights can happen via school chatgpt and get a scheduled trigger. Initial or brand new lessons can be done via UD chatgpt codex. Wherever the latest directions are for updating vt decks will be followed at the preflight - preflight prepares two lessons ahead and one from the beginning of the year forward starting with all week or cycle 2s." On December 11 she answered "Approve" to recording it, then asked for Loop 1 to meet the new standards: "Although I'm likely to use it on open ai I'm just as likely to use it with UD claude".

What it means: Loop 1 is not tied to one AI. Its job pages say what to do; one how-to, [loop1.md](../schedule/executors/loop1.md), gives the run order, each AI's route per tool and the end-of-run rules (claim in the Runs tab, one Runs row with what it did and what's left, at most one decision with a recommendation). UD Claude follows [duet.md](../schedule/executors/duet.md#loop-1-plan-and-teach); school ChatGPT follows [chatgpt.md](../schedule/executors/chatgpt.md#loop-1), with two extra checks, deck edits and a saved Thursday task. The Claude routine "School: Thursday prep" stays the only Thursday schedule; an OpenAI saved task replaces it only after those checks pass and she says yes. No trigger or job track changes here. Brand-new lessons go to UD ChatGPT Codex. The preflight already follows the vt-skill directions, two lessons ahead and one past week from week 2 forward ([Two Week Lesson Preparation](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#two-week-lesson-preparation)).

Where it lives: `runtime_policy.loop_workers` in [school-schedule.json](../schedule/school-schedule.json), [SYSTEM_MAP.md, Loop workers](../SYSTEM_MAP.md#loop-workers) and [loop1.md](../schedule/executors/loop1.md).

## December 10, 2026: the Schoology run is named "loop2 closure"

Katherine, December 10, 2026, in this session: "change it to loop2 closure", after asking what directions "run loop2" follows ("I don't want a mystery step").

What it means: the short UD Chrome Schoology run, called `loop2-daily` in the entry below, is now `loop2 closure`. She starts it by typing "loop2 closure" in her main chat with Chrome open; "run loop2" means the same. Its prompt and steps are unchanged. No rule changes.

Where it lives: [school-claude.md, Scheduled shortcuts](../schedule/executors/school-claude.md#scheduled-shortcuts) and `runtime_policy.run_order.shortcuts` in [school-schedule.json](../schedule/school-schedule.json).

## December 10, 2026: Loop 2 work moves to the cloud; UD Chrome does the Schoology step

Katherine, December 10, 2026, in this session: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome) does only the Schoology step", with the split she proposed: a cloud routine on Opus reads new turn-ins, scans and Lesson Host answers from the school Drive and the Grading Checklist, writes feedback and Revision Papers, judges growth on returned scans, stages scores in the Schoology CSV Upload and marks each batch Ready; UD Chrome, in one short run, imports Ready batches into Schoology, reads the gradebook back and marks them Posted, with an extension step to list turn-ins only if some exist only in Schoology and not in Drive. After the access check, she connected the Google Drive connector, which opened her Red Clay account, then said "run tests now" (all three passed), then: "the district allows Red Clay student data in my UD Claude account", and "approve".

What it means:

1. **Red Clay student data may be handled in her UD Claude account**, through the cloud and the extension. This answers the question left open in the December 10 entry "Loop 2 moves to UD Chrome on her work computer", item 5, as far as the UD Claude account goes.
2. **One cloud routine does the Loop 2 work.** `loop 2 grading`, weekdays 6:30 AM ET, on Opus: `intake_sweep`, `revision_papers_biology`, `revision_papers_slides`, `scan_growth_check`, staging, then Ready. It reads School Drive FILES and the `Schoology Google Drive Assignments` folders (where Schoology saves each student's copy, owned by her), SCANS and Biology answers with the connectors. It never opens Schoology or I-Tracker. This replaces "a cloud routine only reads" for these four jobs (December 9 project brief).
3. **UD Chrome does the Schoology step**, in `loop2-daily` on Sonnet after the cloud run (about 8:30 AM; she starts it, since her extension shows no clock): import, readback, Posted, zeros, due dates; copying the staged Biology follow-ups into the private Lesson Host follow-ups sheet, which the cloud cannot write; and reading Notifications to score on screen any turn-in with no Drive copy. The December 9 rule that every run reads Notifications now applies to this run. If five school days in a row find no turn-in without a Drive copy, the overnight review proposes removing that scoring part.
4. **Unchanged:** the 2:15 PM `loop2-notes` run (I-Tracker needs her Chrome), the Lesson Host timer, and all scoring rules.
5. **Retired:** the `loop2-feedback` shortcut and the `loop 2 feedback` routine. Saved shortcuts and routines change only when Katherine switches them.

Where it lives: [duet.md, Loop 2: cloud run](../schedule/executors/duet.md#loop-2-cloud-run) and [What a cloud routine reaches](../schedule/executors/duet.md#what-a-cloud-routine-reaches-checked-2026-12-10), [school-claude.md](../schedule/executors/school-claude.md), `runtime_policy.run_order` and the four jobs in [school-schedule.json](../schedule/school-schedule.json), the [operating map](../OPERATING_MAP.md#loop-2-take-in-work-give-feedback-revise-grade), and in kvond/school-skills: scheduled-school-work, schoology-interface §6, student-feedback and grading-manager.

## December 10, 2026: Loop 2 uses browser Claude, not the desktop app

Katherine, December 10, 2026, in her chat: "and its better to use browser claude then desktop app claude to have access on both computers". She said it after a test showed the cloud routine `loop 2 grading` had no Claude in Chrome tools and could not reach her Chrome, after she said "there is no desktop app on my work computer", and after she found no clock icon in her extension for scheduling shortcuts ("there is no clock icon on ext").

What it means:

1. Loop 2 runs in browser Claude: the Claude in Chrome extension in her Chrome, on either computer. It does not run through the Claude desktop app.
2. No Loop 2 step depends on the desktop app.
3. How a run starts on a schedule is still open. Her extension shows no clock icon (December 10), and the three cloud routines cannot reach Chrome as set up. Until a schedule that works is found, a run starts when Katherine starts it in the extension.

Where it lives: [schedule/executors/school-claude.md](../schedule/executors/school-claude.md).

## December 10, 2026: Loop 2 may run in UD Chrome on either computer; the API is UD Claude's

Katherine, December 10, 2026, as recorded in the "loop 2 grading" routine prompt: "it could and should be either computer". The same day, in her main chat: "also school claude idn't have an api but ud claude does".

What it means:

1. **Either computer.** UD Chrome may run Loop 2 on her work Windows computer or on her home Mac. Either one is fine. This widens "on her work computer" in the December 10 entry "Loop 2 moves to UD Chrome on her work computer"; that entry is not edited.
2. **How the 7:30 routine picks a computer.** The "loop 2 grading" routine checks which browsers are connected to Claude in Chrome. If none is, it stops and notifies her. If two are, it uses the work Windows one. It writes in each Runs row's Executor which computer it ran on.
3. **Only one routine says this so far.** The rule is only in the "loop 2 grading" routine prompt. The 8:30 "loop 2 feedback" and 2:15 "loop2 notes" routine prompts still say "work computer". A routine's prompt can be changed only from the channel it posts into. The operating map and the System Map also still say "work computer".
4. **The API is UD Claude's, not School Claude's.** From her December 4 message, the dispatcher notes said School Claude has "$20 a month" in API credits. School Claude has no API. The $20 figure stays as history, now unconfirmed for which account. She gave no amount or budget for UD Claude's API. The dispatcher stays design only, off, not funded or verified.

Where it lives: [school-claude.md](../schedule/executors/school-claude.md) (the opening, "The computer must be awake", "Name the computer" and "Saved routines (December 10, 2026)"), the UD Chrome row in [NAMES.md](NAMES.md), [dispatcher.md](../schedule/executors/dispatcher.md), the Dispatcher line in the [executors README](../schedule/executors/README.md#how-the-next-ai-is-started) and [budget.md](cost-routing/budget.md).

## December 10, 2026: every working session keeps a handoff issue

Katherine, December 10, 2026, in this session's chat: "If I run out of usuage on this account I'm going to switch to kvond12 Claude so keep working from a ledger or hand off or update of this mornings work so I can put that iin new claude when the switch is needed. This seems like a fundamental thing to do as part of operating procedures - what do you suggest?" Offered one rule, she answered: "approve the handoff rule".

What it means:

1. Every working session opens or updates one System Hub issue for its work when it starts. One issue is one item, so a session's subagents write in its issue. Before this, an issue was opened only when an item outlasted a run.
2. Every ledger line names the open branches and pull requests and ends with "Next:" and the next step.
3. A Claude on another account, such as kvond12 Claude, or any other AI, takes over from the newest ledger line of the issue she names.
4. Scheduled school runs are unchanged: they keep the usage-limit handoff in the Runs tab.

The December 4 entry below removed a second Claude account from merge review and the system. This entry names kvond12 Claude only as the account Katherine may switch to when this one runs out of usage.

Where it lives: [docs/system-hub.md, Keep a handoff](../docs/system-hub.md#keep-a-handoff-so-any-account-can-take-over), with pointers in [AGENTS.md](../AGENTS.md#keep-a-handoff-so-any-account-can-take-over) and the [Project Manager skill](../skills/project-manager/SKILL.md#her-issues-live-in-the-system-hub). First issue kept this way: [#100](https://github.com/kvond/ai-operations/issues/100).

## December 10, 2026: Loop 2 moves to UD Chrome on her work computer

Katherine, December 10, 2026, in her main chat, after School Claude in her district-managed Red Clay Chrome made her press Allow about 100 times in 20 minutes: "I paised all tasks on school claude" and "I can access the ud claude and browser from my work computer - so it can automatically start from that computer which I will have open". She approved updating the directions ("Approve").

What it means:

1. **The Loop 2 worker is UD Chrome.** It is the Claude in Chrome extension in her UD Chrome profile on her work computer, signed in there to her Red Clay Schoology and Drive. Its shortcut prompts call it UD Claude. It replaces School Claude everywhere Loop 2 is written, including her December 8 rule "any ai loop 2 will be school claude".
2. **Same jobs, times and models.** The three shortcuts keep their names: `loop2-daily` at 7:30 a.m. on Sonnet, `loop2-feedback` at 8:30 a.m. on Opus, `loop2-notes` at 2:15 p.m. on Sonnet. Only the first line of each prompt changes. All three stay gray on the map until she says each one is set in UD Chrome.
3. **Same entry file.** `schedule/executors/school-claude.md` keeps its name, so the saved shortcuts that point to it still find it. Its setup steps and prompts now name UD Chrome.
4. **The School Claude tasks stay paused**, so only one Chrome runs Loop 2.
5. **Unchecked:** nobody has confirmed that the district allows Red Clay sign-ins in a personal Chrome profile. If a page refuses or warns, the run stops that step and offers one decision: recommended, she asks the district; the next option, she runs that step by hand in her Red Clay Chrome.

Where it lives: [school-claude.md](../schedule/executors/school-claude.md), [NAMES.md](NAMES.md), the [operating map](../OPERATING_MAP.md#loop-2-take-in-work-give-feedback-revise-grade), `schedule/school-schedule.json` and the generated map.

## December 10, 2026 (night): Biology revision questions live on the Lesson Host site; papers only at the end of each cycle

Katherine, December 10, 2026, in her main chat: "what I want is for biology kids to get revision questions on the site - then they only need thebgrowth and writing scans and only at the end of each cycle. I also think it would be assume to treat the slides turned in in a similar fashion - is it possible?" She approved the plan ("Approve"). It replaces the open question about printing every slide's revision question. Later that night she added: "but now whatever revisions they do for all wuestions are a completion score for _S then the only papers that need to be printed is the conceptual growth and writing growth ones", and approved that the end-of-cycle growth papers score as extra credit, the way growth papers score now.

What it means:

1. **Biology revision questions are the follow-ups on the site.** In the 8:30 a.m. feedback run, School Claude writes the follow-up for each Biology answer waiting on it in the private Lesson Host follow-ups sheet (School Claude mode, lesson-host PR 12). The site posts it, and students revise in the box under it.
2. **Site revisions score in `_S`.** Every typed revision a student makes on the site, for all questions, counts toward one completion score per student and cycle in that cycle's existing `_S` revision assignment, not a new column (Katherine: "I already tag these with _S"). It is staged in the same end-of-cycle run, in its own batch, and replaces the December 3 per-day typed-revision columns for Biology. Only readable revisions count, so a cycle whose revisions are typed inline under a follow-up (Cycle 09) is held until the Lesson Host saves them as readable rows.
3. **No per-lesson Biology paper.** The only printed Biology paper is one conceptual growth and writing growth paper per student at the end of each cycle. It takes one of that cycle's follow-ups further, its returned scan goes through the scan growth check, and it scores as extra credit by completion in the cycle's own Revision Paper column, never in `_S`, so a student who skips it loses nothing.
4. **Her defaults (approved, December 10).** The paper comes in the first feedback run after the cycle's last taught day on the Agenda; every student with at least one answer in the cycle gets one; it takes further a follow-up the student revised, or else one of their other follow-ups.
5. **Slides courses are not changed yet.** Her ask for Forensics and A&P is a comment with the revision question on each answered slide of the turned-in copy. Whether her school account can comment there, and whether the student can still open that copy, is unchecked. Until it is, Slides keep the per-lesson Revision Paper.

Where it lives: [student-feedback, Biology on the site (2026-12-10)](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md#biology-on-site-2026-12-10), [biology revision path, December 10 decision](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/biology-revision-path.md#katherines-decision-december-10-2026), scheduled-school-work step 3, and `revision_papers_biology` in [`schedule/school-schedule.json`](../schedule/school-schedule.json).

## December 9, 2026 (night): one decision at a time, with one recommendation

Katherine, December 9, 2026, in her main chat: "I feel overwhelmed give me one decision at a time with your recommended option which I approve or dismissed. if dismissed offer me another option", then "remember from now on jist offer me one decion at a time with your first recommendation."

What it means: every decision for her, from any channel, comes one per message with a single recommended option, which she approves or dismisses. On Dismiss, the next option comes the same way. No lists of options. This replaces the multiple-choice wording of the December 3 decision queue. The rule lives in [Agreement 11](../skills/project-manager/working-agreements.md) and step 3 of the [Project Manager skill](../skills/project-manager/SKILL.md).

She added, the same night: "also be careful everthing that ends like - could not be verified or some other dead end is followed by decision questions so I dont panic". So no report ends on a dead end: a line that says something could not be verified, could not be read, was held or hit another dead end is followed right away by one such decision with the recommended next step. This covers every report, School Claude's run reports and the morning brief included. It lives in [Agreement 8](../skills/project-manager/working-agreements.md), [Report back in her order](../skills/project-manager/SKILL.md#report-back-in-her-order), [executor rule 9](../schedule/executors/README.md#rules-for-every-executor) and the last two steps of every generated job prompt.

Then: "and also let me know if you then fixed the issue - I guess that would be a pull request". Once the recommended step is taken, the next report says whether it fixed the issue: a pull request waiting for her merge, a change that is live, or what is still left. Same homes.

## December 10, 2026 (evening): Loop 3 is one overnight review, led by the project manager

Katherine, December 10, 2026, in her main chat: "I want loop 3 to run on ud claude so in the cloud. dont you think maintenance taks could be turned into one overnight work? maybe given to a project manager?", then "so something I would check whenbi first get to school innthe morning? where would I find this?", then "Yes, build it".

What it means:

1. **One run a night.** The new job `overnight_review` runs at 11 PM Eastern on a UD Claude cloud routine, led by the [Project Manager skill](../skills/project-manager/SKILL.md#run-through). Every night it does the Loop 2 check (with the live map compare, ended December 15, 2026) and the project manager run-through. Saturdays add the weekly review and its batch of fixes; the 1st of each month adds the skill prune.
2. **Four routines become one.** `nightly_maintenance` and `weekly_review` are folded into `overnight_review`: their pages stay, and a run started for one writes "not run: folded into overnight_review" and stops. The run-through routine and the monthly prune routine are replaced by the same run. The monthly prune routine was already switched off.
3. **She sees it in the morning brief.** The run writes one LAST NIGHT row in the Runs tab: what School Claude finished, what's stuck, any batch PR waiting for her merge, or one line that nothing needs her. The 4:27 AM morning school brief shows it as a Last night part right after To do. The run asks nothing during the night; decisions wait in the Waiting on you tab.
4. **Fix cadence is unchanged.** Loop 2 fixes still go in on Saturday; her corrections still go into the day's batch PR the same night (agreement 26). One batch PR per repo per day, which she merges.
5. **Changeover.** The coordinator saves the new routine in the same sitting as this merge and pauses the old ones once she has seen one good run. Until then an old routine that wakes writes one "not run" Runs row and posts nothing.

Where it lives: `overnight_review` in [`schedule/school-schedule.json`](../schedule/school-schedule.json), [duet.md, Loop 3: overnight review](../schedule/executors/duet.md#loop-3-overnight-review), the Project Manager skill's Run-through, and [improve-system, Monthly skill prune](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md#8-monthly-skill-prune).

## December 10, 2026: Loop 2 runs in the morning, on three scheduled shortcuts

- **Loop 2 moves to the morning** (Katherine, December 9: "one issue - students often finish work over the weekend - late Sunday night or do homework late at night I wonder if these should really run at 6:15 and 7:15 in the morning then I could have feedback ready for them", then "1 split"). Intake and the Schoology import run first in the morning on Sonnet (`loop2-daily`), the two Revision Paper jobs and the scan growth check run after it on Opus (`loop2-feedback`), and the Mon/Wed notes and the Friday letter run after school on Sonnet (`loop2-notes`), because they describe that day's class.
- **Scheduled at 7:30 a.m., 8:30 a.m. and 2:15 p.m., with Run now for earlier** (Katherine, December 9: "school claude has to run on a schedule so I set them for 7:30 and 7:45 am but I can choose run now for earlier", then "I still need a scheduled task for bio parent letters and 7:45 seems to soon - 8:30?"). Earlier that evening she had chosen to start each run by hand ("yes for now it seems better to run manually - that helps me feel like I know what is happening"); School Claude needs a schedule, so Run now keeps her in charge of timing. The shortcuts run daily and each prompt checks the school day itself. A second run the same day writes "nothing new since <cutoff>" instead of redoing work, and the feedback run waits up to 45 minutes for the grade run, then hands off. Every run reads back to the last verified cutoff. The computer with her Red Clay Chrome must be awake at each time. The 7:30 and 8:30 triggers are on; the 2:15 one stays gray until she says she has set it.
- **Lesson Host day zeros:** the morning sweep counts the lesson day taught on the previous school day as ended, so students have until the next morning's run to save a first answer. This follows from the morning time; Katherine can change it.
- **Where it lives:** [school-claude.md, Run order and Scheduled shortcuts](../schedule/executors/school-claude.md#scheduled-shortcuts), `runtime_policy.run_order` in [school-schedule.json](../schedule/school-schedule.json), the [System Map](../SYSTEM_MAP.md#loop-2-run-order), and in kvond/school-skills: scheduled-school-work, lesson-host-to-schoology, schoology-interface §6, student-feedback and grading-manager.

## December 10, 2026: all of Loop 2 on School Claude, and the live map kept current

- **Loop 2 shows only School Claude** (Katherine, December 9: "the system map says 2:30 revisionnpapers are made but thats 3:15 now and all of loop 2 is on school claide"). No Loop 2 job has a cloud role or a routine on the map, papers show at 3:15, and School Claude also drafts the Friday letters. Five older Loop 2 routines are still saved; [duet.md](../schedule/executors/duet.md#saved-routines) lists them and tells a run of one to stop. Switching them off is her choice.
- **The live map is republished** (Katherine, December 10: "Yes, do both"). After a batch that changes `schedule/` merges, its helper renders and republishes the live School System Map and reads it back. Each night, `nightly_maintenance` compares the live map with `schedule/phone-map.html` on main and republishes from main when they differ; that is the one write the read-only check makes. (Replaced on December 15, 2026: the live map is a section of her School dashboard and is not republished; see that entry above.)
- **Where it lives:** [schedule README, Keep the map current](../schedule/README.md#keep-the-map-current), [Project Manager skill](../skills/project-manager/SKILL.md) step 5, [duet.md overnight review, Part A step 6](../schedule/executors/duet.md#part-a-every-night-the-loop-2-check) (step removed when the School dashboard was deleted), `nightly_maintenance` in [school-schedule.json](../schedule/school-schedule.json).

## December 9, 2026 (night): Notifications every run, papers as Google Docs, after-school brief off

- **Every run reads Schoology Notifications.** A turn-in from 9 a.m. on December 9 was never graded, because the catch-up run and the 3:15 run that evening did not read Notifications. Any run that does intake or the afternoon Chrome run's work, whether started by Katherine, a rerun, a catch-up or a resumed HANDOFF, reads Notifications back to the last verified cutoff (the Source cutoff of the latest Runs row that finished that read) before it scores or enters zeros. The next run logs and scores the missed turn-in first.
- **Revision Papers are Google Docs** (Katherine, choosing "Google Docs": "1 easy"). School Claude writes each paper as a Google Doc in the student's Red Clay folder and the day's all-class packet as one Google Doc in FILES, linked in Printables and on the Grading Checklist. No `render.py` or PDF step in its Chrome.
- **The after-school brief is off** (Katherine: "can we drop the 2:20 after school brief? ive added too many parts to the map wothout ensuring they are working"). Its routine is switched off; the job stays on the map marked off, with its page, and no AI runs it.
- **Where it lives:** [schoology-interface §6](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) step 2 and its one-time catch-up, [scheduled-school-work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging) Revision Paper sub-steps, [student-feedback](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md), the job entries in `schedule/school-schedule.json` and [school-claude.md](../schedule/executors/school-claude.md).

## December 9, 2026 (evening): Biology IDs, changed revisions, rounding and approximate scores

Katherine answered four Loop 2 questions from School Claude's first check run, each by picking an option in her Claude Duet main chat.

1. **Biology Schoology IDs.** "Yes, copy them", then she uploaded her Biology gradebook export ("I found it"). The CSV Upload's `Biology IDS` tab now holds each student's Schoology ID in `unique_user_id`; her Infinite Campus student numbers are kept in a column headed `student_number (not an assignment; never import)`, which never goes in an import file.
2. **A changed revision is scored, and the higher score stays.** Option "Score the revision, keep the higher score": "1". A `_S` turn-in that differs from the student's `_F` is scored in its own `_S` column with the same Notes rule as the `_F`, and never lowers a score already there. A `_S` that is the same file as its `_F` is still held.
3. **Scores are rounded to the nearest tenth, never cut off.** Option "Round them": "1". A 14.29 is 14.3. Completion scores stay whole numbers. Day scores cut off before December 9 are recomputed and imported where higher.
4. **No approximate scores.** Option "Rescore it": "2" for a case study School Claude had posted as an approximate estimate. The estimated score is counted again with the answer key in hand, and from now on a score whose share done can't be counted for sure is held and listed for her, never posted as an estimate.

Where it lives: [schoology-interface §6](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#6-the-afternoon-chrome-run) step 3 and its one-time December 9 catch-up; intake and completion rules in [scheduled-school-work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging); the day score in [Lesson Host grades into Schoology](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/lesson-host-to-schoology.md); the `notes.staged` and `completion.staged` stages in Grading Manager; [Grading Manager open work](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/OPEN-WORK.md).

## December 9, 2026: Loop 2 runs on two triggers, and returned paper scans get a growth check at 3:15

Katherine, December 9, 2026, 8:02 AM: "Loop 2 should have 2 triggers a 2:15 sweep followed by csv import to schoology, a 3:15 feedback run on a higher model that provides revision notes to slides but then also provides paper feedback as culminating growth and writing growth. one paper feedback on just one of their revision questions take them further. Additionally once students have added feedback - during this sweep ai judges how much growth occurred between first and second answer and offers the growth and writing feedback options ... what I don't know yet is if that set of directions can run off 1 trigger or it needs more." At 8:20 AM: "judge growth looks like a wrong step. Sonnet is the model for this trigger and it shouldn't be judging here. The final card should be submission to schoology. If I scan a bunch of student papers - those scans need to be evaluated for growth then stored in individual student folders and the final step - revision completions get graded. Papers on growth and writing get turned in for extra credit - th elast step still at schoology". At 8:30 AM: "Write both files".

What it means:

1. **Two triggers, because one Claude in Chrome chat keeps one model.** `loop2-daily` at 2:15 p.m. on Sonnet: intake, the Schoology run, Mon/Wed notes, the Friday letter. It ends at Schoology and judges no growth. `loop2-feedback` at 3:15 p.m. on Opus (renamed from `loop2-papers`): the two Revision Paper jobs, then the new scan growth check.
2. **Opus for the 3:15 run.** Judging growth between a first and a second answer, and writing the paper that takes one revision question further, is the judgment step (her December 8 rule: "shift to opus at the revisions step"). Fable stays for building and very complicated work; Sonnet stays for the rule-based 2:15 run.
3. **The feedback run** writes one revision question per answered slide and, once a student's second answer is in, one growth-and-writing paper on just one of those questions, for extra credit. Where students see the questions for the other slides is still her open choice on the Waiting on you tab; until then the paper prints its one question as now.
4. **The scan growth check** (new job `scan_growth_check`) takes each returned Revision Paper scan in order: growth evaluated, filed in the student's folder, revision completion graded in the lesson's extra credit Revision Paper column, then imported into Schoology. Scans of other completion work stay with the 2:15 sweep.
5. **The 3:15 trigger stays off** until she says it is on.

Where it lives: [student-feedback, 2026-12-09](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md#feedback-run-2026-12-09) and the Grading Manager paper stages in school-skills; the `revision_papers_biology`, `revision_papers_slides` and `scan_growth_check` jobs and `runtime_policy.run_order` in [`schedule/school-schedule.json`](../schedule/school-schedule.json); [school-claude.md, Scheduled shortcut](../schedule/executors/school-claude.md#scheduled-shortcuts).

## December 9, 2026: Loop 3 starts as one read-only nightly Loop 2 check

Katherine, December 9, 2026, in her project chat, about the plan for a nightly Loop 3 check: "I like your plan ... can you put those plans into github, update the map and write me a scheduled prompt for claude?" (She called it Loop 1; the plan she meant is the Loop 3 nightly check, read that way and said so in the thread.)

What it means:

1. **While Loop 2 stabilizes, Loop 3 is one read-only check a night.** The existing `nightly_maintenance` job (10:53 PM, cloud routine "School: nightly maintenance") becomes the Nightly Loop 2 check: it compares that day's Loop 2 Runs rows with Ready batches, the Posted log and the Posted tab, and lists every break. It changes nothing.
2. **Fixes go in once a week,** on Saturday, as one batch from that week's lists, through `weekly_review` (one PR per repo, independent review). Breaks that need Schoology go to School Claude's next HANDOFF.
3. **Nightly fixes start only after a few clean weeks,** when Katherine says so by pull request.
4. **The Loop 3 slot is now on for this one job.** Other Loop 3 jobs keep their tracks. The 10:53 PM time stays: after the Loop 2 chain and well before the 4:27 AM Morning School Brief.

Where it lives: the `nightly_maintenance` and `weekly_review` jobs in [`schedule/school-schedule.json`](../schedule/school-schedule.json) and [duet.md, Loop 3: overnight review](../schedule/executors/duet.md#loop-3-overnight-review) (folded into `overnight_review` on December 10).

## December 9, 2026: the Teaching Hub is out of the loops

Katherine, December 9, 2026, in her main chat, after hearing that no Loop 2 step needs the Hub: "it sounds like the hub is not really needed for any of these loops. Its real job is to just make the agenda attractive for me to display" and then "I think you should take the hub out of it".

What it means:

1. **No loop step reads from, writes to or depends on the Teaching Hub.** Its job is to display her agenda. The records stay the Grading Checklist (with its Runs tab) and the CSV Upload sheet.
2. **Taken out on December 9:** take-the-higher-score no longer checks or updates the Hub; run receipts list their statuses in the skill instead of reading the Hub repository's `RUN_HISTORY.md`; Revision Paper packets no longer update a Hub link; the due-date check, the Lesson Host import path, improve-system's pipeline and the deck renewal checklist no longer name the Hub. The Hub's Weekly Lesson Preflight code owns no Loop 1 step.
3. **Withdrawn:** Decision 4 of December 5 (the receipt check runs on the Hub). The check has no home yet and runs nowhere, as before.
4. **The student standing rules move to the Grading Checklist** (Katherine, December 9, 2026, 9:50 PM, approving the pick of a new tab there). They are now the **Student standing rules** tab, read by grading-manager and parent-notes in place of `records/student-standing-rules.md` in the Hub repository. The old file stays in the Hub repository until she says to delete it.
5. **Not changed:** the Hub repository's own code, and her own use of the Hub, such as saving Agenda changes on Hub Lessons.
6. **The morning brief writes no Hub row** (Katherine, December 9, 2026, 9:42 PM: "no hub row needed in morning brief"). The Hub morning brief sheet step, its columns and its Haiku model note are gone from the Morning School Brief, and the December 5 plan for the briefs to move to the Hub when the Claude Duet account closes ("6 hub") no longer applies to the morning brief. Where the morning brief posts after that account closes is not decided. The after-school brief is already off.

Where it lives: [Operating map, rules for every step](../OPERATING_MAP.md#rules-for-every-step), the Teaching Hub part of the [System Map](../SYSTEM_MAP.md), [`NAMES.md`](NAMES.md), and in `kvond/school-skills` the README, scheduled-school-work, student-feedback, schoology-interface, improve-system, vt-lesson-site and vt-skill.

## December 8, 2026: one batch PR per repository, merged by Katherine once a day

Katherine, December 8, 2026, in her main chat. Asked whether helpers should put the evening's fixes into one combined change per repo that she merges once from one link, instead of a PR each, she said: "Yes, batch them".

What it means:

1. **No PR per fix.** Each reviewed fix joins the one open batch PR for its repository (branch `claude/batch-YYYY-MM-DD`).
2. **Katherine merges the batch,** usually at the end of the evening or the next morning. Neither the author nor the reviewer merges it, and nothing is switched to auto-merge.
3. **Unchanged:** every fix still gets an independent review and passing checks; her yes is still needed first for deletions, access changes, `.github/` changes and student data in a public repo.
4. **Urgent fixes:** a fix a run needs on `main` right away (School Claude reads `main`) may go as its own PR, flagged urgent in the report.

This replaces the December 3 and 4 rule that the reviewer merges each PR with auto-merge. Where it lives: [review and merge](review-and-merge.md#the-daily-batch), [Project Manager skill](../skills/project-manager/SKILL.md) item 5 and agreement 22.

## December 8, 2026: School Claude writes the 2:15 intake sweep during the Loop 2 test

Katherine, December 8, 2026, in her main chat, after School Claude held its intake sweep because a cloud 2:15 sweep had left partial writes with no Runs claim, asked whether School Claude should do the sweep: "School Claude does it".

What it means:

1. **For her 24-hour Loop 2 test, `intake_sweep`'s writer is School Claude** in her school (Red Clay) Chrome. Any cloud 2:15 sweep only reads and writes nothing.
2. **School Claude reads every intake source in that Chrome:** Schoology Notifications, SCANS, School Drive FILES, the CSV Upload sheet and the Biology answers.
3. **The rule that a cloud AI cannot open Schoology** lives in the cloud executor files (duet.md, chatgpt.md, other-ai.md), not in the job prompt that any AI reads.
4. **Writes a cloud sweep already made** today, with no Runs claim, are not an active owner. School Claude checks each against its source, keeps what is verified, adds no duplicate row or batch, and carries on as the writer. No run edits the saved 2:15 cloud routine; that is scheduler setup owned by another channel.

Where it lives: the `intake_sweep` job in [`schedule/school-schedule.json`](../schedule/school-schedule.json), [school-claude.md](../schedule/executors/school-claude.md) and the [intake skill](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging).

## December 8, 2026: no attendance step for Mon/Wed lesson notes

Katherine, December 8, 2026, in her main chat, after School Claude stopped to ask her about attendance: "no it shouldn't ask me but the note should add (if you child was not in attendance today please note they have up to 2 weeks to make up this work)", then "then no attendance step is needed".

What it means:

1. **No attendance step.** The Monday and Wednesday Biology lesson notes start on their own at 2:15 p.m. No AI asks her who was absent or checks attendance.
2. **Every Mon/Wed note ends with her make-up line:** "If your child was not in attendance today, please note they have up to 2 weeks to make up this work." Because attendance isn't known, a note never says a student was present or absent; it says what was and wasn't done.
3. **Unchanged:** the notes go in without her approval and she checks them afterward; the Friday letter is grades only, with no attendance, and stops at drafts for her approval.

This replaces item 5 of the December 5 morning entry ("The Monday and Wednesday notes still start from her reply, which gives attendance"). Where it lives: the [parent-notes skill](https://github.com/kvond/school-skills/blob/main/skills/parent-notes/SKILL.md) and the `biology_lesson_notes` job in [`schedule/school-schedule.json`](../schedule/school-schedule.json).

## December 7, 2026: each Claude Duet routine only points to GitHub

Katherine, December 7, 2026, in the cleanup session. The question was "Your routines don't follow GitHub yet", with three choices: A, pilot one routine first; B, swap all 11 now; C, keep the long prompts and patch the stale lines. She answered: "b". Then: "make the pointer-only changes on a branch, add the dated ai-ops/DECISIONS.md entry, and open the pull request. Do not merge it."

What it means:

1. **A routine's prompt holds no rules.** Each of her 11 Claude Duet routines gets a short wake-up. It names the job and points to that job's page in `schedule/jobs/`. That page's "Claude Duet (UD Claude)" prompt and its linked skills on `main` are the instructions. The project manager run-through points to the Project Manager skill.
2. **If GitHub can't be read, the run says so and stops.** It never runs from memory, an older prompt or the claude.ai map page.
3. **Times and on/off don't change.** Two time questions stay open: the after-school brief (2:15 in the routine, 2:20 on the map) and nightly maintenance (Sunday to Thursday in the routine, daily on the map).
4. **Each swap is made from the routine's own channel.** Claude can change a routine's prompt only from the conversation it posts into. The session that drafted this entry could not change any routine, so none has changed yet.

[Challenge: the December 4 evening entry below and `schedule/START_HERE.md` say each AI holds one standing wake-up and no AI holds a job-specific trigger. These 11 routines stay job-specific, each at its own time. Only their prompts change.]

Where it lives: the wake-up text and the routine-to-job table are in [`schedule/executors/duet.md`](../schedule/executors/duet.md#saved-routines). This carries out item 3 of the December 4 evening entry ("one standing wake-up whose prompt only says to read the GitHub map") for Claude Duet's routines.

## December 5, 2026 (morning): her answers to the morning report

The morning report at 7:02 a.m. Eastern gave twelve items, each with a pick. Katherine answered in her main chat:

- 7:52 a.m.: "yes to all, 3 ill sign in soon, no letter til next friday. 6 hub."
- 7:54 a.m.: "7 confirm both for now 8 ok9 ok 10 ok 11 strike both? 12 later"
- 8:13 a.m.: "continue and dots advice", with Dot's advice on item 11 quoted in her message: "I'd strike the nightly wake-up check, not the run claim. The claim keeps two AIs from running the same job when one hits its usage limit. Drop it only if there's another reliable way to guarantee one runner."

What it means:

1. **Her two ChatGPT accounts may take student-record jobs, for now.** Item 7 asked about two quotes another AI had recorded in her name on December 4. She confirmed "Full executors, I override the rule." Once an account's self-check passes, AIHS ChatGPT and personal school ChatGPT may take jobs that read or write student records. This ends the hold in the December 4 entry "Each AI has its own entry file" below. [Challenge: these are free personal accounts. A school district usually needs a signed data agreement before a tool holds student records; whether Red Clay's agreements cover ChatGPT is not verified.]
2. **Student records still stay out of GitHub.** *(Superseded 2026-12-19: Katherine said directly, "overturn agreement 19 student records can be in a private repo". Her instruction that day is narrower than the December 4 quote recorded below: it permits a **private** repository, not a public one. Both repos are still public, so nothing changes in practice yet.)* She also confirmed the second quote, "don't gate student data in public repos - I'll close them soon." It is recorded but not applied: anyone can read a public repository, so applying it would publish students' records. The coordinating AI told her so and offered to make a repository private instead. Working Agreement 19 and the merge gate in [`review-and-merge.md`](review-and-merge.md) stand.
3. **The claim step stays; the nightly wake-up check is struck.** Her "strike both?" was followed by "continue and dots advice". An AI still writes a claim in the Runs tab and rereads it before it runs, so two AIs never run the same job. Nightly maintenance no longer checks each wake-up's times against the map. This answers item 3 of the December 4 evening entry below.
4. **The Friday letter starts on its own and stops at drafts.** Item 5's pick read: "it starts on its own and stops at a draft, because it goes out in your name." No reply from her starts it and no attendance is needed. Nothing is entered in I-Tracker until she approves the drafts. This answers the question in item 5 of the December 4 evening entry below, and changes that entry's rule for the Friday letter only: the Monday and Wednesday notes still go in without her approval. "no letter til next friday": no letter this week. Friday, December 11 is a closed day, so the first letter's date is open.
5. **The briefs post to the Hub.** [Superseded December 9, 2026: the morning brief writes no Hub row and the after-school brief is off; see point 6 of the December 9 entry above.] Item 6's pick read: after this Claude account closes, the morning and after-school briefs post "the Hub, because any AI can write there." The morning brief already writes the Hub morning brief sheet that the Hub reads. The Hub has no place for the after-school brief yet, so that part needs a Hub change.
6. **Cycle 10 Lesson Host day columns are worth 10 points each** (item 10). The rule lives in the Grading Manager skill in `kvond/school-skills`.
7. **Still hers, or later.** Item 8: turning on the required check for this repository stays her step in GitHub (Settings, then Rules), because GitHub refused the AI. Item 12 waits ("12 later"). Items 1 to 4 and 9 were one-time steps handled elsewhere.

Where the rules now live: [`schedule/executors/chatgpt.md`](../schedule/executors/chatgpt.md), the [operating map](../OPERATING_MAP.md), and the `handoff`, `friday_grade_letter`, `morning_brief` and `after_school_brief` entries of [`schedule/school-schedule.json`](../schedule/school-schedule.json), shown on [`SYSTEM_MAP.md`](../SYSTEM_MAP.md).

## December 5, 2026: the school AI system design, and her answers to its nine decisions

Katherine, December 5, 2026, 3:22 a.m. Eastern, in the thread for the task "Design the self-managing school AI system", answering the nine decisions in [`docs/system-architecture.md`](../docs/system-architecture.md): "1 y 2 y 3 y 4 5 6 7 all y 8 no 9 y and complete the run and merge PRs." Earlier that night she also said: "it has to be an estimate. but as a system refines itself cost will be a factor." and "I have both of those plans and two in open ai don't forget."

1. **Receipts:** claims and receipts go in one Runs tab in the Grading Checklist, not in the School Workflow Checklist.
2. **Escalations:** items that need her go in a Waiting on you tab in the Grading Checklist.
3. **Who asks her:** whichever AI she is talking to reads that tab and asks the oldest open item first, one at a time, with a menu.
4. **Where the check runs:** on the Hub, computed each time it is read, with the Viewer access the Hub already has. Withdrawn December 9, 2026: the Hub is out of the loops (see that entry above).
5. **Script and AI:** a script compares receipts with the schedule and labels each run; an AI explains and fixes only what the script flags.
6. **Intake:** no second route for now. When her Chrome cannot read the Schoology Notifications page, the brief says so and the work waits. Revisit if Chrome misses more than two school days in a month.
7. **Required check:** every `ai-operations` pull request runs `schedule.py validate` and the receipt tests before merge. This is her yes for that `.github/` change.
8. **Which plan takes school work first:** no to free teacher plans first. The order PR 32 drafts stands: School Claude, then AIHS ChatGPT, then personal school ChatGPT, then Claude Duet.
9. **Revision Papers:** after one verified real run of the repaired papers, rendering and the packet move to a script, and the AI keeps only wording that needs judgment.

Costs: every price in the design is an estimate with the date it was read, and each change to a part weighs its estimated cost together with whether the part works; working comes first.

What it means: the design's order of work is built one step per pull request, each reviewed by a separate AI session before merge. No step is in effect until its pull request merges and the next real run it affects is read back. The design lives in [`docs/system-architecture.md`](../docs/system-architecture.md).

## December 4, 2026 (evening): the GitHub map is the one map; no AI holds a schedule; every job says AI; no Go tap; parent notes go in without her approval

Katherine's words in Executive, her Claude Duet main chat, on the evening of December 4, 2026 (Eastern time; some files date the later ones December 5, which is the UTC date):

- 6:07 p.m.: "yea just make the map in github"
- 6:10 p.m.: "my goal is not to have anything scheduled by any ai that way any ai can read the gihub map"
- 7:11 p.m.: "make a student folder for the biology student without one - that seems obvious then put their paper there. lesson host 0 if student didnt do the class work. enter parent notes without my approval - I will check on them after. go run imports zeros bu". The message was cut off after "bu". Asked what came after it, her next message (7:12 p.m., below) began "but there should be…", which reads as the rest of it.
- 7:12 p.m.: "but there should be no need for a GO if school claude is handling it"
- 7:14 p.m.: "school claude does come back but not as school claude on the map - it should be AI. Suppose school claude is maxxed out for the day?you would move to the next available ai with usuage"
- 8:49 p.m.: "Each AI checks", her pick between two options. The option read: every AI on the list has one standing wake-up that only says "read the GitHub map". At 2:30 each one reads it and sees whether the run's receipt is already in the Grading Checklist. The first AI with usage does the job, and the others see the receipt and stop. The timetable stays only in GitHub, and each AI holds a pointer to it, not a schedule. The option she did not pick was a Windows timer on her computer, tested first. An earlier version of the question offered a timer outside any AI (GitHub Actions or Apps Script) instead.

What it means:

1. **One map, in GitHub.** `SYSTEM_MAP.md` in this repository, generated by `schedule/render_map.py` from `schedule/school-schedule.json` and `schedule/map-pieces.json`, is the one School System Map. She merged it in pull request 31 at about 6 p.m. The claude.ai School System Map pages are views of it, not the record. This updates answer 6 of the earlier December 4 entry below, which recorded that no copy of the map would be made.
2. **No AI holds the timetable.** Every job on the map names "AI", not a particular AI or account. School Claude is one of the AIs that can run a job. When one AI is out of usage, the next AI with usage takes the job.
3. **Each AI checks.** Each AI holds one standing wake-up whose prompt only says to read the GitHub map; at a job's time the first AI with usage and access runs it and writes the receipt in the Grading Checklist, and the others see the receipt and stop. The map's handoff text adds two steps her words did not describe: an AI writes a claim and rereads it before it runs, and nightly maintenance checks each wake-up's times against the map. Both are for her to keep or strike. (December 5 morning: she kept the claim and struck the nightly check; see that entry above.)
4. **No Go tap.** The 2:30 p.m. Schoology run in her UD Chrome starts with no Go tap from her. Her direct request can still start it.
5. **Parent notes without her approval.** Biology parent notes are entered without her approval, and she checks them afterward. The Monday and Wednesday notes still start from her reply, which gives attendance, as the parent-notes skill says. Whether the Friday letter, which needs no attendance, should still wait for her reply is a question for her. (December 5 morning: it starts on its own and stops at drafts for her approval; see that entry above.)
6. **Lesson Host scores 0 for undone class work.** A Lesson Host day a student did not do scores 0, which the map already said. This is the first-answer day score; an extra credit typed revision not yet made stays blank, as the December 3 entry below says.
7. **A Biology student with no student folder** got one on December 4, with their paper in it. Whether Biology Student Folders stays open to anyone with its link is a separate question for her.

Where it lives: `SYSTEM_MAP.md` and the `schedule/` files (pull requests 31 and 33 here); in `kvond/school-skills`, pull requests 53, 57 and 58 (the Schoology, scheduled school work, Lesson Host grades, parent-notes and Grading Manager skills); and row 2.6 of the [operating map](../OPERATING_MAP.md).

## December 4, 2026: seven answers to the open decisions from the closing Claude Duet account

The Claude Duet account in which these decisions were waiting closes about December 5, 2026. On December 4 the seven decisions still waiting on Katherine there were listed for her, numbered, each with its options and a recommendation. She answered all seven in one message: "fix #2 option 1,  1 is 1, 3 is 1, make a collapsible record 4 choose 2, 5 is 3, 6 is 2 7 in 6". Asked whether to record them here through a draft pull request, she said: "yes draft". Each answer below is read against the numbered question she was answering.

1. **The Cycle 09 osmosis lab runs with potatoes only.** Her answer: "1 is 1". The Biology osmosis lab on Monday, December 7 and Wednesday, December 9 uses potato strips only; raw eggs, white vinegar and corn syrup come off the buy list. This matches the November 30 Cycle 09 Cell Transport Activity Guide, which already runs Day 3 on potato strips. No skill changes.

2. **Claude builds and stages the Biology Cycle 10 rebuild.** Her answer: "fix #2 option 1". Claude in the closing Claude Duet account builds, checks and stages the merged Cycle 10 Enzymes rebuild on December 4, and Codex imports it to the Lesson Host before Cycle 10 starts on Monday, December 14. Adding the Cycle 10 Lesson Host link in Schoology still waits on Katherine. Staged on December 4: draft pull request 221 in `kvond/optimized-system` holds the import request, and the import zip is in her Red Clay folder `biology-final-release`. Nothing is live; Codex runs the import only when she asks. The option she did not pick was Claude in Chrome, in her Chrome signed in to Red Clay, following the rebuild's own release notes.

3. **The Teaching Hub's School Work page reads the Grading Checklist itself.** Her answer: "3 is 1". The Hub reads the Grading Checklist, the one shared record, instead of each worker adding a step that sends its results to the Hub. Built on December 4 in `kvond/school-workflow-hub` pull request 477. The School Work page came off the Hub on December 1, so the record is on the Lessons page instead: one closed Grading record that reads four count-only tabs of the Grading Checklist (Sweep receipts, Last run date, Ready batches, Posted log). That pull request also settled the two follow-up questions without a new question to her: the teacher guide tab rule stays as it is, and the Evidence source formats wait because the Evidence page came off the Hub on December 1.

4. **School Work shows the Ready count in an audit row column, as a collapsible record.** Her answer: "make a collapsible record 4 choose 2". The sweep writes the count of batches Ready for Schoology import in one fixed column of the Submission audit, a Hub setting points to that column, and School Work shows it as a collapsible record. "Make a collapsible record" is read as part of answer 4 because it sits beside it and matches her December 1 words, "I should see a collapsed audit row column". Built on December 4 in the same Hub pull request 477, with one difference from this answer: the Hub counts the batches whose Status is exactly `Ready` on the Ready batches tab, so no Submission audit column or Hub setting was added. If she wants the audit row column itself, that is a new change.

5. **School Gemini may generate images for Variation Theory decks.** Her answer: "5 is 3". School Gemini may use Wikimedia Commons pictures and may also make any image. Katherine merged `kvond/school-skills` pull request 46 herself on December 4. It changes the vt-skill images rule and the deck images prompt, `prompts/school-ai-workflow/16-gemini-deck-images.md`, to allow a generated image when Biology Corner and Commons have none that shows the case clearly. That limit is narrower than her "any image" and was Claude's addition, as are three conditions, all for her to keep or strike: no text labels on a generated image, an accuracy check against the lesson's source before it goes in a deck, and a record line saying "Generated with Gemini", the date and who checked it.

6. **The School System Map is left as it is.** Her answer: "6 is 2". No copy of the map is made in the closing account, because a copy there would close with it. Changes she asked for on the map, such as the December 3 comment box, are made only where the map itself lives.

7. **The zone of proximal development stays in Chapter 6.** Her answer: "7 in 6". In the manuscript "Answerable Teaching 11.12", the zone of proximal development (Vygotsky's term for the range of tasks a learner can do with guidance but not yet alone) stays where it now opens Chapter 6 and is not restored to Chapter 2, "Pacing for Whom?". This is a decision, not a manuscript edit; the November 2 hold on automated manuscript writes still stands.

Each answer was passed to the Claude Duet task that acts on it. By the afternoon of December 4, answers 3, 4 and 5 were built as noted under each, and answer 2 was staged for the Codex import. This entry records the answers and does none of that work.

Checked on December 4 and not waiting on Katherine. Do not ask her about these again without new evidence:

- **Typed revisions and Revision Papers:** answered December 3 ("lets grade per day for lesson host", "then paper extra credits as discussed", "revisions would be a day later") and built into `skills/grading-manager` in `kvond/school-skills`. Its own entry in this file is still owed, as the Grading Manager's `OPEN-WORK.md` says. (Recorded December 5, 2026, in the December 3 entry below.)
- **Who creates the new Schoology revision columns:** not hers. The Grading Manager's `OPEN-WORK.md` makes the next AI that edits the Lesson Host grades page the owner.
- **optimized-system visibility:** answered December 3, "leave alone", recorded in the December 2 entry below.
- **Biology lesson script lock fix, November 19:** she said to apply it. The open question was the route: sign her Red Clay Chrome extension in to the closing account, or hand the fix to School Claude, which PR 15 in `kvond/school-skills` took out of the school skills on December 3. Check whether the fix is still needed before asking her.
- **Missing work before parent conferences:** the conferences have passed.
- **Files in `~delete` and the two Muscles decks:** answered December 1 in the Claude Duet chat, "Leave them" for the files, and "they have the right wk 11 muscles deck already" for the decks.

## December 4, 2026: No second Claude account; a separate review session reviews

Katherine: "theres no more second claude account so remove it from merge review and system and anywhere its pointed to".

What it means: the reviewer in the December 3 rule below is a separate review session (a subagent) under her one Claude account that did not write the pull request, not a second account. Once its review and the checks pass, it merges; her yes is still needed for deletions, access changes, student data in a public repo and `.github/` changes. No GitHub setting depended on a second account: the four repositories' rulesets require only passing checks. The rule lives in [`ai-ops/review-and-merge.md`](review-and-merge.md), Agreement 22 of the [Working Agreements](../skills/project-manager/working-agreements.md), step 5 of the [Project Manager skill](../skills/project-manager/SKILL.md) and the [operating map](../OPERATING_MAP.md).

## December 4, 2026: Each AI has its own entry file; the chain runs without Go or replies

Katherine, December 4: School Claude, Claude Duet and Dot each get their own directions in the schedule, so that whichever one she sends finds its own. She then added her two free ChatGPT accounts as full executors and overrode the rule keeping school records out of personal AI accounts for them: "Full executors, I override the rule." Her own message with these words was not found on December 5 (the project timeline, its threads and the session search were read); they reached this record through another AI's relay. Until she confirms them in her own message, the two ChatGPT accounts take no job that reads or writes student records, and the rule keeping school records out of personal AI accounts stands for them. (December 5 morning: she confirmed the override "for now"; see that entry above.) Her ask was one start that picks up AIs in turn until the night's work is done, then starts over the next day.

1. **Order:** School Claude, then AIHS ChatGPT, then personal school ChatGPT, then Claude Duet. UD Claude and Claude Duet are the same AI. An AI that cannot be started is skipped and the next one tried. Dot is active again once its access is verified and is not a step in the order.
2. **No separate Go, no reply gate:** "if school claude is running it it shouldn't need a go" and "I don't need to reply to anything I check after." When an AI is running the schedule she started, the Schoology Chrome run and the parent-note work just run, and she checks the results afterward. Attendance is read from the school source; notes for students whose attendance cannot be confirmed are held and reported. Recorded later that evening, the entry above keeps the Monday and Wednesday notes starting from her reply, which gives attendance, and her 8:49 p.m. pick, Each AI checks, replaced the chain start with a wake-up for each AI. The schedule follows that later entry until she says otherwise.
3. **Still hers to approve:** Biology page releases ("I would rather approve biology pages on the site"). Pull requests that delete files or change who has access still need her yes.
4. **Student data in public repositories:** *(Superseded 2026-12-19. The unverified December 4 quote below was recorded but never applied. On 2026-12-19 Katherine gave the instruction directly, and it is narrower: student records may go in a repository GitHub reports private, never a public one. Agreement 19 is updated; the merge gate in agreement 22 stands.)* "don't gate student data in public repos - I'll close them soon." Her own message with these words was not found on December 5 either, so the merge gate in [`review-and-merge.md`](review-and-merge.md) stays until she confirms them. The rule that student records stay out of GitHub is unchanged. (December 5 morning: she confirmed it, and it is not applied; the gate and the rule stand. See that entry above.)
5. **School days:** every school-day job is checked against the Building Calendar and the section Agenda first. A closed or unreadable day is recorded as not run.
6. **Agenda:** any assigned executor may write it, one at a time. This replaces the December 1 lines that only School Claude writes it and Dot only reads it. Replaced for agenda notes on December 30, 2026 (entry above): only Claude Duet writes them.
7. **Ledger:** changed December 5, 2026: the Runs tab of the Grading Checklist is the run ledger (Decision 1 in the December 5 entry). The map shows the handoff order and links to it.

What it means: [schedule/executors/](../schedule/executors/README.md) holds one file per executor, the ledger rules and the relay map. Every route for starting the next AI is unverified until it has worked once and been read back. SYSTEM_MAP's retired line for Dot changes only after Dot's self-check is recorded. The linked skills in `school-skills` still describe the Go and reply steps and need a matching change in that repository. This changes no saved task.

## December 4, 2026: Rules about individual students go in the skills

Katherine: "You should keep rules about individual students, because even though the repos are public now, I'm going to close them." Then "They're private now" and "School-skills is closed" (all three repositories checked private on 2026-12-04).

What it means: a standing rule she gives about one student goes in the one skill that acts on it, with the student's first name, her words and the date. Only in a private repository, and nothing else about the student goes with it. The rule lives in [`ai-ops/privacy-rules/storage.md`](privacy-rules/storage.md); the first rules are in the parent-notes and grading-manager skills in kvond/school-skills.

## December 3, 2026: typed revisions score per lesson day, a day later; Revision Papers are extra credit

For Biology, the per-day typed-revision columns are replaced by the December 10 (night) entry above: typed revisions now score once per cycle in its `_S` assignment.

Katherine, in Executive, her Claude Duet main chat, answering the typed-revision and Revision Paper questions in three messages:

- "lets grade per day for lesson host"
- "then paper extra credits as discussed"
- "revisions would be a day later"

What it means:

1. **Typed revisions score per lesson day.** Each Lesson Host day gets its own extra credit typed-revision column beside its first-answer column. A day with no typed revision yet stays blank, never 0.
2. **A day later.** A day's typed-revision score is staged on the next school day's sweep after that day's first-answer scores, as its own batch, and never changes the first-answer score.
3. **Revision Papers are extra credit.** A returned Revision Paper scores in the lesson's own extra credit column by completion, not correctness, following the Biology writing report's existing label, "10 pts summative extra credit".

Defaults chosen where her words did not say, each of which she can change: the column titles, 10 points for a new revision column, and holding a batch whose column does not exist yet. On December 4 the owner of the new columns was named as the daily check in the afternoon Chrome run (`kvond/school-skills` pull request 49); the points for Cycle 10 and later day columns wait on her.

Where it lives: [Katherine's decision, December 3, 2026](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/biology-revision-path.md#katherines-decision-december-3-2026) in the Grading Manager skill, and vt-lesson-site 4.19 in `kvond/school-skills`.

## December 3, 2026: A second Claude reviews, then merges

Executive asked: "Pick one: 1. Merge once checks pass: the Claude that made the PR merges it... 2. Second Claude reviews, then merges: a little slower, but someone checks the work first... 3. Keep it as it is: you merge each one. Deleting files, changing who has access, and putting student data in a public repo stay yours either way." Katherine: "2".

What it means: every pull request is reviewed by a second Claude that did not write it. Once that review and the checks pass, the reviewer merges, not the author. Katherine is not asked; Executive tells her afterwards. Pull requests that delete files, change who has access, or put student data in a public repo still need her yes. No GitHub setting changed. The rule lives in [`ai-ops/review-and-merge.md`](review-and-merge.md), Agreement 22 of the [Working Agreements](../skills/project-manager/working-agreements.md) and step 5 of the [Project Manager skill](../skills/project-manager/SKILL.md).

## December 3, 2026: One decision queue in Executive

Katherine, approving "one decision queue in your main chat, each question with its lesson link": "It looks like one decision at a time with its question. You can add some multiple choice options, and then it's lesson link. Yes, thank you."

What it means: channels and workers do not ask Katherine directly. They send each decision to Executive, which asks her one at a time; each question names the exact item, links to it and offers multiple-choice options, and her answer goes back to the channel that needs it in her words. The rule is [Agreement 11](../skills/project-manager/working-agreements.md), which replaces "Put decision material in the chat", and step 3 of the [Project Manager skill](../skills/project-manager/SKILL.md) now queues decisions instead of bundling them.

## December 3, 2026: Executive leads; Working Agreements live in the Project Manager skill

Katherine, answering four proposed fixes: "Yes to all four". Then: "can you jist incorporate working agreements into project manager?"

What it means: Executive, her Claude Duet main chat, is her one point of contact and the lead that runs workers. The router sends technical work to Executive and its workers instead of home Codex. Contracts that still bind home Codex keep that binding until each is re-bound through a reviewed pull request; the routing rules allow both until then. Agreement 25 names Executive as the lead and drops "Dot does the bulk of the work; conserve Claude's smaller subscription." The Working Agreements live only in [`skills/project-manager/working-agreements.md`](../skills/project-manager/working-agreements.md); the ChatGPT Space page is no longer a source, and `ai-ops/working-agreements.md` is a pointer. Still-current rules found only on the Space page (read 2026-12-03) were added in her wording. Superseded Space text (direct IC saving and green IC cells, leaving merges to Katherine, the one-night Slack check) and its October 28 dated approvals were not carried over.

## December 3, 2026: One project lead, one decision conversation

Katherine: “ask me any decisions ahead thwn do it” and “you should tell me and provide a link to see it.”

For coordinated work, one lead assigns independent work to parallel agents where useful, brings only real owner decisions to Katherine together up front, and reports verified outcomes with direct links. Each remaining problem has an owned next action. Use authorized cloud execution when possible. Routine PR review and merge stay with the agents under each repository's review policy; Katherine reviews outcomes, not every merge. This does not grant new live access, release permission or schedule authority. The procedure lives in the [Project Manager skill](../skills/project-manager/SKILL.md).
## December 3, 2026: the November 17 HTML cancellation is out of date

Katherine, December 3 at 9:02 a.m. Eastern, asked whether her November 17 note canceling the HTML lesson project is out of date now that Biology runs on the Lesson Host from Cycle 09: "Yes, out of date".

What it means: Biology lessons from Cycle 09 on are built and released as Lesson Host web pages, as the Biology HTML path in the [system architecture](architecture/overview.md) already says. The November 17 line in Dot's saved Thursday prompt ("do not make, assign, revise, share, or release HTML previews or send a handoff to HTML Claude") no longer applies. It was never copied into a GitHub skill; this entry and the skill line below say it is withdrawn, so a run that still carries the old prompt follows GitHub.

The rule lives in [`scheduled-school-work`](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md) (Biology continuation), [`vt-lesson-site`](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md) and [`lesson-site-release`](https://github.com/kvond/school-skills/blob/main/skills/lesson-site-release/SKILL.md).

## December 3, 2026: returned scans go to the school Drive SCANS folder

Katherine, December 3 at 6:40 a.m. Eastern, asked whether returned scans go to the school Drive SCANS folder or to a folder on the home Mac: "school drive".

What it means: Katherine uploads returned paper scans to the school Drive SCANS folder, and Dot's next intake sweep reads them there. There is no home Mac scan folder. This settles a disagreement the December 1 rules review found between the School System Map, which already said SCANS, and the Operating Map, which said the home Mac.

The rule lives in steps 2.4 and 2.5 and the Coordinator row of the [Operating map](../OPERATING_MAP.md), the `returned_scan_intake` handoff in [`architecture/overview.md`](architecture/overview.md), and intake step 1 of [`scheduled-school-work`](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md).

## December 2, 2026: optimized-system splits into new repositories; school skills are edited only in school-skills

Katherine, December 2 (her words as recorded in this project's channel): split `kvond/optimized-system` into new repositories, then archive it (kept private) once everything is verified and nothing points at it. On where school skills are edited: "Yes, school-skills only." On book skills: "you don't have to keep other skills." On the Lesson Host: "Yes, build lesson-host." On December 3, on whether to change `optimized-system`'s visibility: "leave alone." On December 3: "Optimize system. Move the PRs. Final yes on 218. Get started."

What it means:

1. `kvond/school-skills` (public) is the only place school skills and their prompts are edited. It is not a copy of `optimized-system`; a change made only in `optimized-system` is not current.
2. `kvond/ai-operations` (private, this repository) keeps decisions, names, handoffs, architecture, the [Operating map](../OPERATING_MAP.md), the [system index](../SYSTEM_INDEX.md), the dated backup prompts in `prompts/`, the deck ID list and baseline in `docs/`, and the Page snapshots in `reference/pages/`.
3. `kvond/personal-skills` (private) keeps book skills, book docs and the Sunday book-ops job. `kvond/lesson-host` (private) keeps the Lesson Host backups, tools and the weekly fake-student test. `kvond/photo-album-skills` (private) keeps the photo album skill. The Teaching Hub stays in `kvond/school-workflow-hub`.
4. `optimized-system` is archived only on Katherine's final yes, after nothing points at it. Its monthly maintenance job moves here and is switched on that day.

The December 1 to 3 entries above and below that were first recorded in `optimized-system` (its PRs 205, 206, 215, 216, 217 and 218) were carried here on December 3. Later on December 3, school-skills PR 15 took School Claude out of every school skill. Where one of those entries names School Claude as a worker, read the current skill in `kvond/school-skills`.

## December 2, 2026: School Claude or AI runs the school jobs, not Dot

Katherine, December 2: "the school schedule still lists dot as running things just put AI or school claude." On December 1 she said collecting grades is "AI, not Dot" and named School Claude.

1. In the school schedule, School Claude owns every job that needs Schoology or the school Chrome, including the four daily intake sweeps and the 3 p.m. due-date check. AI (Claude Duet) owns the rest.
2. Each saved trigger still has to be moved to its new owner before the change is real.
3. Later that evening, from the School System Map, Katherine asked for one schedule in GitHub that any AI can draw from. It is [schedule/weekly-schedule.md](https://github.com/kvond/optimized-system/blob/main/schedule/weekly-schedule.md); `SCHEDULE.md` only points to it.
4. Katherine, later that evening, when asked whether the school computer stays on overnight so School Claude can do the whole sweep alone: "Yes, it stays on." School Claude reads, scores, writes feedback, stages the CSV Upload and marks Ready in all four sweeps.
5. Katherine then agreed to keep Agenda notes (School Claude) and Mon, Wed and Thu maintenance (Claude Duet), and to drop the school-day texts and the separate Biology feedback check, which the sweeps now cover. School Claude's overnight sweeps run on her home computer, which she keeps awake; the school computer can't stay awake.
6. Katherine, later that night, asked whether the schedule belongs on GitHub or on the School System Map, since every map change would have to be copied: "Yes, map only." The [School System Map](https://claude.ai/artifact/JxsHfPA93D62cpexuFXEwt) is the one schedule, with each job's time, owner and a link to its GitHub skill. GitHub keeps the skills only; `schedule/weekly-schedule.md` and `SCHEDULE.md` each point to the map. This replaces item 3 above and item 3 of the December 1 (evening) entry below.

## December 2, 2026: School Claude stays open on both computers; the home computer stays awake

Katherine, December 1 at 8:56 p.m. Eastern: "So I could just leave it open to School Claude, both on the school computer, which I can't caffeinate, but on the home computer, which I can. And I'm going to assume that if I leave School Claude open, I have to leave Schoology open."

What it means:

1. **Both computers.** School Claude stays open in the signed-in Red Clay Chrome profile on the home computer and on the school computer, with Schoology open beside it.
2. **The home computer is the dependable one.** Katherine keeps it awake, so a scheduled or overnight School Claude run uses the home computer. The school computer can't be kept awake, so a run there happens only while it is awake; don't rely on it for an overnight or early-morning job.
3. **Still one writer at a time.** Both copies are the same Schoology writer. A run checks the Grading Checklist before it starts and never repeats a batch or step the other computer already claimed or posted.
4. **Testing usage.** Katherine is testing whether School Claude's daily usage is enough for this ("let's test it. If it runs out of usage, it renews every day"). A run that stops for usage leaves its batch Ready with that reason; the next run picks it up.

This answers the "which computer" question raised by the December 1 rules review. It does not change who starts each job; that is in the school schedule. The rule lives in `ai-ops/NAMES.md` (School Claude) and the Schoology writer row of the [Operating map](../OPERATING_MAP.md).

## December 2, 2026: one grading record

Katherine, December 1, 2026: "now we have the schoology posting reconcillation file grading checklist hub and csv to schoology - files are proliferating, and my feeling is that all of that can easily go on one thing. So the verified postings can have a main page. The title can be re-updated every day, and then you can divide the postings by class. So I can see what went through."

The one record is the Grading Checklist. Its first tab, **Posted**, shows verified Schoology postings by class, with the date of the newest posting in its top line, and counts of scores Ready and Held by class. The sweep lists each staged batch in **Ready batches**, with Status `Ready` or `Held:` and the reason. After School Claude reads a batch back in Schoology, it sets that Status to `Posted` (or `Held:` and the reason, if any row is held) and adds one row to the **Posted log**: Batch ID, Posted at, Posted by, Rows posted, Notes. Postings are recorded only there. No daily "Schoology posting reconciliation" file and no dated tab is made again.

The workbook was rebuilt from Katherine's UDel account on the evening of December 1 to five tabs: Last run date, Posted, Ready batches, Posted log and Sweep receipts. Its earlier tabs, including the Submission audit and the five December 1 postings, are in the file's version history, and the December 1 reconciliation file still holds those postings.

Two choices in her words. On keeping the workbook's file name fixed with the date at the top: "Keep the file name." On the Schoology CSV Upload, which agents open and she does not: "Keep it separate." The CSV Upload stays the only place scores are prepared for import.

Not changed here: the Teaching Hub, the import prompt's step 0 (it still reads the Submission audit; the Schoology notifications decision rewrites it), the matching lines in `kvond/school-skills` (where school skills are edited; school-skills PR 6 carried this decision there), and the December 1 reconciliation file, which stays in her Red Clay My Drive until a Drive tidy moves it.

## December 1, 2026: new Schoology submissions are found on the Notifications page

Katherine, December 1 at 7:39 p.m. Eastern: "https://redclayschools.schoology.com/home/notifications?from_popup& this tells you who submitted what today and everyday. When school hub looks for assignments - it only needs to go here"

What it means: the intake sweep finds new Schoology submissions on the [Schoology Notifications page](https://redclayschools.schoology.com/home/notifications?from_popup) and nowhere else. It no longer goes through each assignment's submissions list, the course pages or the Drive turn-in folders looking for new work. This replaces the part of the earlier December 1 change (pull request 180) that also required every in-scope assignment's submissions list. The sweep still opens the named work in the Drive FILES course folders to read it. Work that never passes through Schoology keeps its own source: Biology Lesson Host answers, returned paper scans and Concord. The assignment lists are opened only as a recorded fallback, when the page will not load or does not reach back to the last verified cutoff.

The rule lives in [`scheduled-school-work`](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md), intake step 1.

## December 1, 2026 (evening): 2:15 p.m. import is for grades; Claude Duet builds the decks; one schedule file

> **Superseded.** The "Schoology: Import CSV" routine named here was retired on December 3, 2026 and is off; the upload is the 2:30 `schoology_chrome_run`, for now School Claude in the school (Red Clay) Chrome (December 7, 2026). Kept as history. No AI edits or reconciles the old routine.

Katherine, 6:28 p.m.: "2:15 import is for grades. Thursday 3 p.m. prep is 2 lessons ahead in all the classes." At 6:35 p.m., on the workflow map: "You build the decks, you upgrade the decks. I teach and confirm changes. And then School Claude takes an agenda update and confirms new dates and transfers to Schoology." Earlier she asked for "a schedule file in github."

1. **Grades at 2:15 p.m.** The weekday 2:15 p.m. slot is the grade import, [Schoology: Import CSV](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/schoology-import-csv.md), run by School Claude after the 2:00 p.m. sweep. This replaces the morning timing in the Desktop Commander entry below and in the automatic-posting entry. The saved School Claude prompt still has to be checked before cutover.
2. **Thursday 3 p.m. prep** is two lessons ahead in every class. Claude Duet builds and upgrades the decks; Katherine teaches and confirms changes.
3. **[The weekly schedule](https://github.com/kvond/optimized-system/blob/main/schedule/weekly-schedule.md)** is the one place each scheduled job's time and owner are written.

## December 1, 2026: School Claude writes the Agenda; the 2:15 p.m. task imports grades

Katherine, 3:11 p.m. Eastern: "the most sensible place to add agenda notes is on School Claude. So let's make it be that. And then everything else reads off of the agenda."

Katherine, 6:28 p.m. Eastern: "2:15 import is for grades. Thursday 3 p.m. prep is 2 lessons ahead in all the classes."

What it means: School Claude writes the Agenda notes, and every other agent reads the Agenda. School Claude's weekday 2:15 p.m. task is the grade import; this replaces point 3 of the entry below. Thursday 3 p.m. prep covers the next two lessons in every class. Times and owners live in the [School System Map](https://claude.ai/artifact/JxsHfPA93D62cpexuFXEwt) (see the December 2 entry above).

## December 1, 2026: Desktop Commander opens School Claude; School Claude writes the Agenda; redundant checks removed

> **Superseded.** The "Schoology: Import CSV" routine named here was retired on December 3, 2026 and is off; the upload is the 2:30 `schoology_chrome_run`, for now School Claude in the school (Red Clay) Chrome (December 7, 2026). Kept as history. No AI edits or reconciles the old routine.

Katherine, later on December 1: "should be able to run desktop commander on this one and open up the school Claude ... It's always going to be with desktop commander if it's on the home computer. I can do it from the school computer, but I have to upload it to Claude extension, which is okay as an alternative." And: "School Claude might be the best agenda writer because I can connect it right to the agenda." And: "take out redundant checks that don't need to happen."

Earlier the same day she asked "school claude has a scheduled weekdays at 2:15 pm - do you want that?", and her audit request asked that "Desktop Commander initiates the handoff from my home laptop to School Claude" and that the system "does not require me to coordinate routine AI handoffs."

What it means:

1. **Grades.** After its morning sweep marks a batch Ready in the Grading Checklist, Dot uses Desktop Commander on the home laptop to open School Claude in the Red Clay Chrome profile and give it the [Schoology: Import CSV](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/schoology-import-csv.md) prompt. School Claude imports, reads the gradebook back and marks the batch Posted, or leaves it Ready with the reason. Desktop Commander only opens School Claude; it never enters grades. At the school computer, Katherine can give the same prompt to the extension herself. There is no School Claude schedule and no second queue. On December 1, Desktop Commander opened the Red Clay Chrome profile on the home laptop at signed-in Schoology, opened the School Claude panel, and School Claude carried out a typed test prompt. A grade import through this route is not yet tested.
2. **Agenda.** School Claude is the only AI that writes the Agenda; Dot reads it. Katherine's own Save on the Hub Lessons page stays hers. The daily Agenda-to-Schoology check runs in the session Dot opens, so it needs no separate nightly schedule.
3. **The weekday 2:15 p.m. School Claude task** imports grades (replaced by the entry above). When the Lesson Host's own Cycle 09 dismissal timer is switched on, turn off that task's feedback drafting.
4. **Redundant checks removed.** The architecture map's 24-hour freshness rule is gone: the map check now passes whenever the map matches its data, and a test runs it in CI. The Sunday 4 a.m. status-only parent-notes run is gone, because the 9 a.m. run repeats its check first. Ownership guide rows for ended or duplicate jobs are marked to retire.

The rules live in the [architecture](architecture/overview.md#operational-handoffs), the [ownership guide](worker-registry/roles-and-schedules.md#current-recurring-ownership), `skills/schoology-interface/SKILL.md`, `skills/sunday-biology-parent-notes/SKILL.md` and `ai-ops/NAMES.md`.

## December 1, 2026: School Claude posts Schoology grades automatically

> **Superseded.** The "Schoology: Import CSV" routine named here was retired on December 3, 2026 and is off; the upload is the 2:30 `schoology_chrome_run`, for now School Claude in the school (Red Clay) Chrome (December 7, 2026). Kept as history. No AI edits or reconciles the old routine.

Katherine: "do this", her answer to a note that said "You chose automatic posting" and suggested recording that decision here. Her original wording when she chose automatic posting is not in this repository; pull request 190 (merged December 1) put her authorization into the handoff.

School Claude's daily grade-posting run, [Schoology: Import CSV](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/schoology-import-csv.md), posts grades to Schoology without waiting for Katherine's approval once the access, batch, grade and import preview checks in steps 0–3 pass. It runs once each school morning after Dot's 4:00 a.m. Eastern FILES sweep. After posting, it reloads the gradebook and reads back every changed score, and it marks a batch Posted only when every intended row is verified. Anything that fails a check is held, not posted, and reported with its reason in the Grading Checklist handoff. The handoff's other limits stay as they were: it only fills empty grades or raises lower ones, never lowers a score or replaces one with a zero, never creates an assignment, and does not touch Infinite Campus. This replaces the optional pre-approval line in the first version of the handoff (pull request 187), which would have had School Claude stop at the import preview each morning and wait for her.

The handoff in GitHub is reference text. The task that actually runs is the copy saved in School Claude's own account, in Katherine's Red Clay Chrome profile. As of December 1 that saved copy has not been read back. Until it is checked there and matches this decision, it may still stop at the import preview and wait.

## December 1, 2026: generic architecture and two-device handoff

Katherine: "the desktop handoff has to happen on my home laptop, the other side at school. the updated map includes specific assignments - it should be generic - biology has one path via html, forensics an anatomy via slides".

The permanent [system architecture](architecture/overview.md) separates Biology's HTML route from the shared Forensics/Anatomy slide route. Specific assignments and dated outcomes remain in existing work records or the separate dated audit observations. Grade handoffs follow the entry above, which replaces this entry's first reading that School Claude had to run on the school computer. Do not transfer grade-writing authority or add schedules.

## December 1, 2026: seven decisions from the repository review

Katherine answered seven questions from the read-only review of `kvond/optimized-system` and `kvond/school-workflow-hub` (Claude Doc "Repo review: optimized-system and school-workflow-hub"). Each choice below is quoted as she gave it.

1. **Parent notes post automatically.** Her choice: "2 Automatic". The Sunday Biology parent notes post without a preview or approval step. Before posting, the agent checks that each note's guardian matches the guardian on the current roster, and holds any note that does not match or cannot be checked. The rule lives in `skills/sunday-biology-parent-notes/SKILL.md`. The Hub's `docs/prompts/SUNDAY_ITRACKER_NOTES.md` points to the skill and does not restate it. Hub issue 398 comments are no longer the authority.

2. **Student data in the Hub: merge and expire.** Her choice: "2 Merge and expire". The Teaching Hub exception in `ai-ops/privacy-rules/storage.md` (pull request 144) is merged. The Hub's `AGENTS.md` says where student data lives: the `records/` folder in `kvond/school-workflow-hub`, and the Hub's Firestore collection `hub_state_v1`. Hub workflow records that can identify a student expire on July 1 after the school year in which they were made.

3. **Drive tidies: one named agent.** Her choice: "2 One named agent". Dot may tidy Drive on its own, but only by following the Drive tidy skill. That skill first builds a list of live files from Agenda 26-27 CLEAN, the Lesson Host and Schoology, refuses to move any file on that list, and logs every move. Only Katherine empties `~delete`. Pull request 158, which defines a current lesson deck, is part of this decision.

4. **Agents merge all pull requests.** Her choice: "3 Agents merge all". Any pull request, including documentation and skill changes, may be merged by an agent after a second agent reviews it independently and the checks pass. Working agreement 22 now agrees with `ai-ops/review-and-merge.md`.

5. **Retention: newest backup only.** Her choice: "1 Newest only". The repository keeps only the newest live Lesson Host backup. Older Lesson Host backups, `archive/` and `handover/` move to a folder in Katherine's Red Clay Drive, checked against the repository copy before they are removed here.

6. **Decisions are recorded in GitHub only.** Her choice: "1 GitHub only". This file is the decisions record. References that send agents to Slack `#decisions` are removed.

7. **Roam is an archive.** Her choice: "1 Roam is archive". The canonical manuscript is the Google Doc "Answerable Teaching 11.12". Roam is an archive and a reference, not the canonical source. The book skills (`book-ops`, `block-update`, `task-distill`, `chapter-bank`) say so.

Scope of the follow-up work, her choice: "2 All but Mac setting". Apply these decisions and the review's smaller fixes in both repositories, but leave both `.claude/settings.json` permission files unchanged. One of those smaller fixes marks which Lesson Host `Code.gs` is the live source.
