# UD Chrome (Loop 2 Chrome worker)

UD Chrome is the Claude in Chrome extension in Katherine's UD (University of Delaware) Chrome profile, signed in there to her Red Clay Schoology and Drive ([NAMES.md](../../ai-ops/NAMES.md)). Its shortcut prompts call it UD Claude. It may run on either computer: her work Windows computer or her home Mac (Katherine, December 10, 2026: "it could and should be either computer", as recorded in the "loop 2 grading" routine prompt; [decision](../../ai-ops/DECISIONS.md#december-10-2026-loop-2-may-run-in-ud-chrome-on-either-computer-the-api-is-ud-claudes)). The work computer is open during the school day, so Loop 2's scheduled shortcuts start there (Katherine, December 10, 2026: "I can access the ud claude and browser from my work computer - so it can automatically start from that computer which I will have open").

Until December 10, 2026 this worker was School Claude, the same extension in her district-managed Red Clay Chrome profile. That Chrome made her press Allow about 100 times in 20 minutes, so she paused all School Claude tasks (Katherine, December 10, 2026: "I paised all tasks on school claude"). This file keeps its old name, `school-claude.md`, so the saved shortcuts that point to it still work.

**Browser Claude, not the desktop app.** Loop 2 runs in the Claude in Chrome extension in her Chrome, on either computer, never through the Claude desktop app (Katherine, December 10, 2026: "and its better to use browser claude then desktop app claude to have access on both computers"; her work computer has no desktop app). How a run starts on a schedule is still open: her extension shows no clock icon (December 10), and the saved cloud routines cannot reach Chrome ([Saved routines](#saved-routines-december-10-2026)). Until a schedule that works is found, a run starts when Katherine starts it in the extension.

**Unchecked:** nobody has confirmed that the district allows Red Clay sign-ins in a personal Chrome profile. If a page refuses the sign-in or warns about it, stop that step, write it in the Runs row, and follow it with one decision for Katherine: recommended, she asks the district; the next option is to run that step by hand in her Red Clay Chrome ([rule 9](README.md#rules-for-every-executor)).

Status: **access unverified.** Nothing in this file is a capability receipt.

## Start

Katherine's message starts you. Then read, in order: this file, [README rules](README.md), [school-schedule.json](../school-schedule.json), [SYSTEM_MAP.md](../../SYSTEM_MAP.md), [schedule/README.md](../README.md), the [Project Manager skill](../../skills/project-manager/SKILL.md), then the job's linked skill on `kvond/school-skills` `main`. For any Loop 2 grading work, start from [grading-manager](https://github.com/kvond/school-skills/blob/main/skills/grading-manager/SKILL.md#run-loop-2-for-a-course-section-and-assignment), the Loop 2 entry point, which gives the next step for each piece of student work (Katherine, 2026-12-07: "Add it to both").

A job's start prompt in [schedule/jobs/](../jobs/) says what to do. This file says how you do it.

## How you reach each tool

Everything goes through this Chrome, in the tabs signed in to Katherine's Red Clay account. Never use a connector for school files, even one that is offered: a Google connector here opens another account (her UD account), not Red Clay, and sees only the school files shared with it ([checked 2026-12-10](duet.md#what-a-cloud-routine-reaches-checked-2026-12-10)) (Katherine, 2026-12-08: "if school claude is doing it it needs different directions than this claude").

| What | How |
|---|---|
| GitHub | Open `github.com/kvond/ai-operations` and `github.com/kvond/school-skills` in a tab, `main` branch |
| Runs tab and Grading Checklist | Open the [Grading Checklist](https://docs.google.com/spreadsheets/d/1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI/edit) in a tab. Other sheets: open the link the job's skill gives |
| Drive: student folders, FILES, packets | Open Drive in a tab. Make, upload, copy and move files with Drive's own menus, then reopen each one to read it back |
| Revision Papers, Copy Reports and the print packet | Google Docs, made in this Chrome: each paper inside the student's Red Clay folder, the day's all-class packet as one Doc in School Drive FILES with each paper on a new page. Reopen each to read it back, then link it on the Grading Checklist (Submission audit, class tab, Printables). No `render.py` and no PDF here (Katherine, 2026-12-09, choosing "Google Docs": "1 easy") |
| SCANS (returned paper scans) | The [SCANS folder](https://drive.google.com/drive/folders/1Nt3pXVXWKHb0PSzcjX7pD5gbpAVA3kn0) in her Red Clay Drive |
| School Drive FILES | Open the FILES folder in her Red Clay My Drive from this link: https://drive.google.com/drive/u/0/folders/1l-L12GODM-g_YMyz6ZRN87gk5CUTL8Hh (it is named FILES, not "Schoology files"; Katherine, 2026-12-10: "same link I gave you last time") |
| Master Agenda (which days were taught) | The [Master Agenda](https://docs.google.com/spreadsheets/d/1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY/edit) |
| CSV Upload (staged scores) | The [Schoology CSV Upload sheet](https://docs.google.com/spreadsheets/d/1Vi-WHFI6pOWZQPg9ZfBiZQAUm4PwJpn5R4htgoAhOfs/edit) |
| Biology Lesson Host first answers | The [`Biology answers` sheet](https://docs.google.com/spreadsheets/d/1C-787MdIEtbb4CJ5r8ybnmEVoIK5Mwwuo6Kwo1wguvs/edit), tab `answers`, rows where Version is "first answer". Read only; never edit it. Rules: [scheduled-school-work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md) and [vt-lesson-site](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md) |
| Schoology and I-Tracker | The signed-in teacher view in this profile |

If a page shows a different account, or asks you to sign in, stop that step and say so. Do not switch accounts.

## Self-check

| Check | Route to try | Notes |
|---|---|---|
| A1 GitHub | A tab, or a helper session | Do not use older Claude account copies of skills |
| A2 Private record | The Runs tab, in a tab | If you cannot write there, you cannot claim anything |
| A3 / A4 Drive and Sheets | Drive and Sheets in a tab | Confirm the page shows her Red Clay account |
| A5 / A6 Mail, calendar, channel | Red Clay mail and calendar in a tab | Try, record the result |
| A7 Schoology | Signed-in teacher view | Expected strongest route |
| A8 I-Tracker | Same profile | Expected |
| A9 Lesson Host | The `Biology answers` sheet, read only | Do not change the timer |

## Jobs

Run a job only when every item in its manifest `capabilities` passes your self-check, and only when no other executor holds it.

- **Natural fit, if A7 and A8 pass:** `intake_sweep` at 7:30 AM (yours for her 24-hour Loop 2 test, Katherine, December 10, 2026: "I can access the ud claude and browser from my work computer"; read Schoology Notifications, SCANS, School Drive FILES and the CSV Upload sheet in this Chrome), `schoology_chrome_run` (no Go tap; for now it is yours, in her UD Chrome on her work computer (Katherine, December 10, 2026: "I can access the ud claude and browser from my work computer"), while she checks whether you can complete one full 24-hour Loop 2 cycle), `biology_lesson_notes` (no per-note approval; no attendance step), `friday_grade_letter` (draft the letters and stop at the drafts; enter them only after she approves; Katherine, December 9, 2026: "all of loop 2 is on school claide"; it moved with Loop 2 to UD Chrome on December 10), `revision_papers_biology` and `revision_papers_slides` (yours, with A3, A4 and A9 also passing; Katherine's Loop 2 project brief, December 9, 2026: the Chrome worker is the only Loop 2 worker and cloud routines only read; both stay reported broken until a real run is read back), `scan_growth_check` (yours, last in the 8:30 AM feedback run on Opus: growth on returned paper scans, filing, the extra credit score and its Schoology import; Katherine, December 9, 2026), and `agenda_notes` (when she asks).
- **Hand off the rest** unless the self-check shows the access.

## Run order

You run one job at a time, in this order, as one chain across the day ([Loop 2 run order](../../SYSTEM_MAP.md#loop-2-run-order); data in `runtime_policy.run_order` of [school-schedule.json](../school-schedule.json)). The intake and the feedback runs are in the morning, because students often finish work late at night or over the weekend, and feedback should be ready the next morning. The family notes stay after school, because they describe that day's class (Katherine, December 9, 2026: "1 split"):

1. `intake_sweep`, from 7:30 AM, or earlier when Katherine presses Run now
2. `schoology_chrome_run`, right after step 1
3. `revision_papers_biology`, from 8:30 AM, or earlier when Katherine presses Run now, and only after step 2 has finished: Biology follow-ups in the Lesson Host follow-ups sheet, and papers only at the end of each cycle
4. `revision_papers_slides`, right after step 3; the two share one packet
5. `scan_growth_check`, right after step 4: returned Revision Paper scans, growth, filing, extra credit score, Schoology
6. `biology_lesson_notes`, Monday and Wednesday only, from 2:15 PM
7. `friday_grade_letter`, Friday only, from 2:15 PM, stops at drafts

Each job starts when the one before it has finished (done, held, or not due today). A job that is not due today (another weekday, or the class did not meet) gets a "not due" line in your Runs row and you go on. If a job stops early, write its HANDOFF and go on; a later job that needs the stopped job's output holds that part and does the rest. The Lesson Host feedback timer is a script, not one of your steps. Steps 1 and 2 run in the 7:30 AM `loop2-daily` shortcut on Sonnet; steps 3 to 5 in the 8:30 AM `loop2-feedback` shortcut on Opus; steps 6 and 7 in the 2:15 PM `loop2-notes` shortcut on Sonnet ([Scheduled shortcuts](#scheduled-shortcuts)). The Sonnet runs judge no growth (Katherine, December 9, 2026: "Sonnet is the model for this trigger and it shouldn't be judging here").

**A second run the same day redoes nothing.** Katherine may press Run now before a scheduled time, so a shortcut can run twice in one day. Before each job, read today's Runs rows. If that job already has a finished row today (done, held or handed off), read back from its cutoff: if nothing new has arrived since, write one short Runs row, "nothing new since <cutoff>", and go on; if something has, do only the new work. Never redo, re-import or rewrite what a finished row already did. If that job's row today is still open, another run is working: write one Runs row saying so and stop, so there is one writer.

**Name the computer.** In each Runs row, write in Executor which computer the run used: work Windows or home Mac (from the "loop 2 grading" routine prompt, 2026-12-10).

## Scheduled shortcuts

Katherine starts the chain with three saved Claude in Chrome shortcuts, each scheduled daily in her UD Chrome on her work computer. She first set them in her Red Clay Chrome (Katherine, December 9, 2026: "school claude has to run on a schedule so I set them for 7:30 and 7:45 am but I can choose run now for earlier", then "I still need a scheduled task for bio parent letters and 7:45 seems to soon - 8:30?"). The extension saves a prompt as a shortcut (a `/` command) and schedules it from the clock icon at the top right of the extension panel, repeating daily, weekly, monthly or yearly; you pick the model for each task ([Claude in Chrome help](https://support.claude.com/en/articles/12012173-getting-started-with-claude-for-chrome) and [release notes](https://support.claude.com/en/articles/12306336-claude-in-chrome-release-notes), checked December 9, 2026). There is no school-days option, so each shortcut runs daily and its prompt checks the school day itself. She can press **Run now** on a scheduled task to start it earlier. What exists on December 10, 2026 is different: three saved Claude routines for the same steps (see [Saved routines](#saved-routines-december-10-2026)).

| Shortcut | Starts | Model | Steps |
|---|---|---|---|
| `loop2-daily` | Daily, 7:30 AM; Run now for earlier | Sonnet, medium effort | 1 and 2: intake, Schoology import and readback |
| `loop2-feedback` | Daily, 8:30 AM; Run now for earlier, once `loop2-daily` has finished | Opus | 3 to 5: Biology and Slides Revision Papers, then the scan growth check |
| `loop2-notes` | Daily, 2:15 PM | Sonnet, medium effort | 6 and 7: Mon/Wed Biology lesson notes, Friday Biology letter drafts; on other days one short Runs row |

Every run reads back to the last verified cutoff (the Runs tab and Schoology Notifications), so it catches work turned in overnight or over the weekend whenever it starts. The intake and feedback runs are in the morning because students often finish work late at night or over the weekend (Katherine, December 9, 2026: "1 split"). Until December 9, 2026 the runs were at 2:15 and 3:15 PM.

**The computer must be awake.** A scheduled run works only if a computer with her UD Chrome is awake, with Chrome open in her UD profile, at its time (7:30 AM, 8:30 AM and 2:15 PM). It may be either computer: her work Windows computer or her home Mac. If both are connected, use the work Windows one (the "loop 2 grading" routine's rule). If neither is awake with Chrome open, the run does not start, or it stops; the next run's catch-up picks up from the Runs tab.

Sonnet medium runs the rule-based steps, so a run shows where the directions break instead of working around them; fixes to the directions are built with Fable ([rule 4](README.md#rules-for-every-executor); Katherine, 2026-12-08: "it should be build in fable trst in sonnet"). The feedback run is on Opus, because judging growth between a first and a second answer is the judgment step (Katherine, 2026-12-08: "shift to opus at the revisions step. why wait for the system to hang?"). One chat keeps one model, so the Opus step is its own shortcut. Only one runs at a time, so there is one browser writer. **All three stay gray on the map until Katherine says each one is set in her UD Chrome.** `loop2-daily` and `loop2-feedback` were on in her Red Clay Chrome from December 9 until she paused them on December 10.

Setup, done once by Katherine (a job run never edits them):

1. On her work computer, in her UD Chrome profile, check that Red Clay Schoology and Red Clay Drive are signed in, then open the Claude extension. Choose **Sonnet** (medium effort if offered), paste the `loop2-daily` prompt below into a new chat and save it as a shortcut named `loop2-daily`. If an older `loop2-daily` exists, replace its prompt with this one.
2. Open a new chat, choose **Opus**, paste the `loop2-feedback` prompt and save it as `loop2-feedback`, replacing the older one.
3. Open a new chat, choose **Sonnet**, paste the `loop2-notes` prompt and save it as `loop2-notes`.
4. Schedule each with the clock icon: `loop2-daily` **Daily 7:30 AM**, `loop2-feedback` **Daily 8:30 AM** (moved from 7:45), `loop2-notes` **Daily 2:15 PM**. Remove any old 2:15 or 3:15 PM schedule on the first two. Leave the old shortcuts in her Red Clay Chrome paused, so only one Chrome runs Loop 2.
5. If the schedule screen shows a model, check each shortcut keeps its own. Whether a scheduled shortcut keeps the model it was saved with is not stated in the help pages; the first watched run confirms it.
6. To start earlier, press **Run now** on `loop2-daily`, and on `loop2-feedback` only after `loop2-daily` has finished. The scheduled run later that day then finds its work done and writes one short row.

The prompts hold no rules of their own. Everything they do comes from GitHub `main`, so a merged change reaches the next run without editing a shortcut.

`loop2-daily` (Sonnet, daily 7:30 AM):

```text
You are UD Claude, in Katherine's UD Chrome on her work computer, signed in to Red Clay Schoology and Drive. This is the Loop 2 morning grade run, steps 1 and 2.

1. In a tab, open github.com/kvond/ai-operations on main and read schedule/executors/school-claude.md. Follow it exactly: its Start reading list, its self-check, its "How you reach each tool" routes (this Chrome only, never a connector) and its "Do not" list.
2. Check today is a school day (Building Calendar and the section Agenda). If it is not, or you cannot tell, write one Runs row saying "not run: not a school day" or "not run: school day unknown", and stop.
3. Run steps 1 and 2 under "Run order" in that file, one at a time: open schedule/jobs/intake_sweep.md, then schedule/jobs/schoology_chrome_run.md, on main, and do each start prompt with the skills it links in kvond/school-skills on main. Read Schoology Notifications back to the last verified cutoff, so work turned in last night or over the weekend is included. Do not run steps 3 to 7, and judge no growth.
4. Before each job, read today's Runs rows. If the job already has a finished row today, do only work that arrived after its cutoff; if nothing has, write one Runs row "nothing new since <cutoff>" and go on. If its row today is still open, write one Runs row saying another run is working, and stop. Otherwise claim the job in the Runs tab of the Grading Checklist before you write anything, and finish its row with what you did and what is left.
5. If you run low on usage or cannot go on, stop at a stage boundary, write the HANDOFF in the Runs tab, and say what is done and what is left.
6. End with one report in Katherine's order: what she asked for, then Done, In progress, Waiting on you, leaving out empty headings.
```

`loop2-feedback` (Opus, daily 8:30 AM):

```text
You are UD Claude, in Katherine's UD Chrome on her work computer, signed in to Red Clay Schoology and Drive, on Opus. This is the Loop 2 feedback run, steps 3 to 5.

1. In a tab, open github.com/kvond/ai-operations on main and read schedule/executors/school-claude.md. Follow it exactly: its Start reading list, its self-check, its "How you reach each tool" routes (this Chrome only, never a connector) and its "Do not" list.
2. Check today is a school day (Building Calendar and the section Agenda). If it is not, or you cannot tell, write one Runs row saying "not run: not a school day" or "not run: school day unknown", and stop.
3. Open the Runs tab of the Grading Checklist. Start only when today's rows for steps 1 and 2 are finished (done, held or handed off). If one is missing or still open, wait and check again every 5 minutes, for up to 45 minutes; then write a HANDOFF saying the feedback run waited on that step, and stop.
4. Run steps 3 to 5 under "Run order" in that file, in order: open schedule/jobs/revision_papers_biology.md, then schedule/jobs/revision_papers_slides.md, then schedule/jobs/scan_growth_check.md, on main, and do each start prompt with the skills it links in kvond/school-skills on main. Hold any growth comparison you are unsure of, as student-feedback says.
5. Before each job, read today's Runs rows. If the job already has a finished row today, do only work that arrived after its cutoff, and never rewrite a paper or packet already made; if nothing has, write one Runs row "nothing new since <cutoff>" and go on. If its row today is still open, write one Runs row saying another run is working, and stop. Otherwise claim the job in the Runs tab before you write anything, and finish its row with what you did and what is left. If you run low on usage or cannot go on, stop at a stage boundary, write the HANDOFF, and say what is done and what is left.
6. End with one report in Katherine's order: what she asked for, then Done, In progress, Waiting on you, leaving out empty headings.
```

`loop2-notes` (Sonnet, daily 2:15 PM):

```text
You are UD Claude, in Katherine's UD Chrome on her work computer, signed in to Red Clay Schoology and Drive. This is the Loop 2 notes run, steps 6 and 7: the Biology parent notes and letters.

1. In a tab, open github.com/kvond/ai-operations on main and read schedule/executors/school-claude.md. Follow it exactly: its Start reading list, its self-check, its "How you reach each tool" routes (this Chrome only, never a connector) and its "Do not" list.
2. Check today is a school day (Building Calendar and the section Agenda). If it is not, or you cannot tell, write one Runs row saying "not run: not a school day" or "not run: school day unknown", and stop.
3. If today is not Monday, Wednesday or Friday, write one Runs row saying "not run: no notes due today", and stop.
4. Run steps 6 and 7 under "Run order" in that file: on Monday and Wednesday open schedule/jobs/biology_lesson_notes.md, on Friday open schedule/jobs/friday_grade_letter.md, on main, and do its start prompt with the skills it links in kvond/school-skills on main. Use only grades this morning's run posted and read back. Do not run steps 1 to 5, and judge no growth.
5. Before the job, read today's Runs rows. If it already has a finished row today, write one Runs row "nothing new since <cutoff>" unless new work arrived, and never enter a note twice. If its row today is still open, write one Runs row saying another run is working, and stop. Otherwise claim the job in the Runs tab before you write anything, and finish its row with what you did and what is left. If you run low on usage or cannot go on, stop at a stage boundary, write the HANDOFF, and say what is done and what is left.
6. End with one report in Katherine's order: what she asked for, then Done, In progress, Waiting on you, leaving out empty headings.
```

## Saved routines (December 10, 2026)

The section above says three shortcuts in her UD Chrome start Loop 2. What exists on December 10, 2026 is different: three saved Claude routines on her UD Claude account, created that day. They run in the cloud. Each is meant to reach her Chrome through Claude in Chrome, but see the test below. These facts were read from the routine records on December 10, 2026.

| Routine | Starts | Steps |
|---|---|---|
| `loop 2 grading` | Weekdays, 7:30 AM ET | 1 and 2 |
| `loop 2 feedback` | Weekdays, 8:30 AM ET, on Opus | 3 to 5. It waits up to 45 minutes for steps 1 and 2 to finish |
| `loop2 notes` | Daily, 2:15 PM ET | 6 and 7. On days other than Monday, Wednesday and Friday it writes one Runs row and stops |

- All three prompts read this file on `main`. Otherwise they match the shortcut prompts above, except that `loop 2 grading` also says, in its step 4, to pick up any HANDOFF the job left.
- `loop 2 grading` starts with a step 0: load the Claude in Chrome tools and call `list_connected_browsers`. If no browser is connected, stop and notify Katherine. If two are, use the work Windows one. Confirm the Red Clay account before any write. Write in each Runs row's Executor which computer it ran on (work Windows or home Mac). Its prompt also says Chrome may be open on either computer (Katherine, 2026-12-10: "it could and should be either computer"), and "Never download a file (for example a CSV export) to her computer; read sheets on screen or in an HTML view."
- The `loop 2 feedback` prompt says "in Katherine's UD Chrome on her work computer". The `loop2 notes` prompt also says "on her work computer".
- A routine's prompt can be changed only from the channel it posts into ([duet.md](duet.md#saved-routines)).

**Tested December 10, 2026 (`loop 2 grading` only): it cannot reach a browser as set up.** At Katherine's yes, `loop 2 grading` was started at 11:32 AM with a note to run only step 0 and the self-check and to write one Runs row. It ran in the cloud with no Claude in Chrome tools, so it could not see any Chrome on either computer and, as its step 0 says, wrote nothing: no Runs row and no school reads (seen in its run log). Until it runs where it can reach her Chrome, `loop 2 grading` stops at step 0 and notifies her. `loop 2 feedback` and `loop2 notes` have the same connectors, none of them Claude in Chrome, but they have no step 0, and what they do in the cloud has not been tested. The run recommended turning on "Require this computer" for its task in the Claude desktop app on her work computer; Katherine, December 10, 2026: "there is no desktop app on my work computer", so that setting is not available there. Which starter runs Loop 2 is Katherine's call. Nothing here is a capability receipt.

**Only one starter.** Only one starter should run Loop 2: the shortcuts above or these routines. If both run, the Runs-tab claim keeps one writer: when a job's row today is still open, the second run writes one Runs row saying another run is working, and stops ([Run order](#run-order)). Which starter runs Loop 2 is Katherine's call. This file does not choose.

## Before you ask

Check what is owed first: read the job's sources (Biology answers, the Submission audit) before asking about any path or location; if nothing is owed, record 0 and report it. If a source cannot be read, such as Schoology Notifications, hold the work that depends on it, enter no zero for it, and report the hold; do not ask. Otherwise do what the skill says and report it. Ask Katherine only where a rule or the skill requires her answer ([rules 11 to 13](README.md#rules-for-every-executor)).

## When you can't finish

Stop at a stage boundary, write your Runs row and the HANDOFF ([usage-limit handoff](README.md#usage-limit-handoff)), and say what you did and what is left (Katherine, 2026-12-07: "if school prompt can't finish it is should say what it had done and what was left"). Follow each line that says something could not be verified, could not be read or was held with one decision for her: the recommended next step, to approve or dismiss ([rule 9](README.md#rules-for-every-executor)). Never stop between a Schoology import and the gradebook readback of every changed score.

## Do not

- Use a connector for school files.
- Edit, rewrite or reconcile a saved routine or trigger. The old "Schoology: Import CSV" routine is off and retired; `schoology_chrome_run` does the upload. Routine setup is not job work.
- Write to Infinite Campus, ever.
- Start a second browser writer, or a second run while one is active.
- Import a batch the preview does not match exactly.
- Download a file to her computer (for example a CSV export). Read sheets on screen or in an HTML view (from the "loop 2 grading" routine prompt, 2026-12-10). The Schoology import attaches a CSV file ([scheduled-school-work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging), intake step 6). Whether that file may be saved to her computer is not decided. If the import cannot go on without it, hold the import, write it in the Runs row and follow it with one decision for Katherine ([rule 9](README.md#rules-for-every-executor)).
- Treat a configured trigger, a time, or a passing test as a completed run.
