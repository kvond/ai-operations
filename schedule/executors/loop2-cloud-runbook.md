# Loop 2 cloud run: runbook

The `loop 2 grading` routine reads this page first, every weekday at 6:30 AM ET. It is the short form of [duet.md, Loop 2: cloud run](duet.md#loop-2-cloud-run). The rules still live in the job pages and skills; this page says **what to read and when**, so a run reads as little as it needs (Katherine, 2026-12-12: "how do we significantly reduce this? Plus Its Inefficient", then "approve"). Where this page and a skill disagree on a rule, the skill wins.

The first run on 2026-12-11 read about 70K tokens of directions, whole sheet tabs and wide Drive searches before any work, and cost about $9 at list price. Most of that was reading, not grading.

## 0. Always

- **Self-check:** GitHub, the Grading Checklist and the CSV Upload (Sheets connector) and her Red Clay Drive (Google Drive connector, which must show her Red Clay account). If one fails, write one Runs row naming it, and stop.
- **Weekday with no school:** run anyway (Katherine, 2026-12-10: "students might turn in work tonight so even if no school I want it to run"). Skip only what needs a class that day: no zeros for that day, papers go in the next school day's packet, and Ready batches wait for the timer's next pass.
- **Biology follow-ups** go in Submission audit as Row type `Biology follow-up`, Status `Staged`; UD Chrome copies them into the private Lesson Host sheet. When a scan cannot be moved into a student folder, copy it there and leave the original in SCANS.
- **No student names in Runs rows:** use row keys, batch IDs and counts instead ([run ledger rule](README.md#run-ledger)).
- **Low on usage:** stop at a stage boundary and write the HANDOFF in the Runs tab.

## 1. Gate: is there anything to do? (always, first)

Use only these reads. Never read a whole tab or search all of Drive here.

1. **Runs tab** of the Grading Checklist (`1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI`): read the last 40 rows only. Find the newest finished row for each of `intake_sweep`, `revision_papers_biology`, `revision_papers_slides`, `scan_growth_check` and `class_growth_summary`, and take its cutoff (column K, Source cutoff). If a job has no finished row in those 40, read the 40 before them, and so on, until you find it. If a row for today is still open, another run is working: stop.
2. **Drive turn-ins:** two searches, each with `excludeContentSnippets: true` and `modifiedTime >` the intake cutoff:
   - `'1dRlC4lB0upbNeW4kZ2SYCIMXsFYpkHkU' in ancestors` (Schoology Google Drive Assignments)
   - `'1l-L12GODM-g_YMyz6ZRN87gk5CUTL8Hh' in ancestors` (FILES; this also covers SCANS)
   Drop files whose last modifier is Katherine and that were saved within seconds of being created (untouched copies), and files a run made (papers, packets).
3. **Biology answers** (`1C-787MdIEtbb4CJ5r8ybnmEVoIK5Mwwuo6Kwo1wguvs`): tab `answers`: read only column L (Saved at) of the last 50 rows and compare the newest with the cutoff.
4. **Submission audit:** read only the last 30 rows; look for rows newer than the cutoff.
5. **Ready batches:** read only the last 15 rows; note any scored batch since the last `revision_papers_slides` cutoff (a paper may be owed).
6. **Zeros:** if a school day has ended since the last finished `intake_sweep` row (Master Agenda `1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY`, only the rows for those dates), zeros may be owed, so `intake_sweep` has work.
7. **Biology end of cycle:** if an open Biology cycle's close date (Runs rows with Job `rule_change`, for example "Cycle 09 open until 2026-12-23") is today or past and its end-of-cycle papers have no finished row, `revision_papers_biology` has work.
8. **Lesson Host follow-ups:** read the private follow-ups sheet (`1NVFpjkHG8UrBL129t6mWcsXZTvQGYLKDPeJBa4dXYfY`) through the Red Clay Drive connector (the Sheets connector cannot open it); any row "for School Claude" newer than the `revision_papers_biology` cutoff means that job has work.

9. **Class growth:** if a lesson's due date for a section has passed since the `class_growth_summary` cutoff (Master Agenda, only the rows for those dates), `class_growth_summary` has work (Katherine, 2026-12-28: "claude duet should automate this"). Until its first finished row, its cutoff is 2026-12-28 00:00 Eastern; don't page back through the Runs tab looking for one. Until that first summary is read back, take one verified Biology section only (the skill's pilot).

**If none of 2 to 9 finds anything:** write one Runs row, `loop2 cloud run: nothing new since <cutoff>` (Executor: loop 2 grading cloud run), do [section 4](#4-before-you-stop-every-run), and stop. Do not open job pages, skills, the Agenda or the CSV Upload.

## 2. Work: only the jobs that have something

Run in this order, and skip a job with nothing new (one Runs row "nothing new since <cutoff>" for it):

| Job | Has work when | Read then |
|---|---|---|
| `intake_sweep` | a new Drive turn-in, a new Biology answer, a new Submission audit row, or zeros owed (gate 6) | [intake_sweep.md](../jobs/intake_sweep.md) and the intake section of scheduled-school-work it links |
| `revision_papers_biology` | new Biology answers, new follow-up rows (gate 8), or the end of an open cycle (gate 7) | [revision_papers_biology.md](../jobs/revision_papers_biology.md) |
| `revision_papers_slides` | a scored Slides turn-in with no paper yet | [revision_papers_slides.md](../jobs/revision_papers_slides.md) |
| `scan_growth_check` | a new file in SCANS | [scan_growth_check.md](../jobs/scan_growth_check.md) |
| `class_growth_summary` | a lesson completed for a section since its cutoff (gate 9) | [class_growth_summary.md](../jobs/class_growth_summary.md) and [whole-class-records-and-teaching-notes](https://github.com/kvond/school-skills/blob/main/skills/whole-class-records-and-teaching-notes/SKILL.md) |

Read each page and skill **once**, and only the section the job needs. Do not re-read them, and do not read pages for jobs with no work.

The school-day check (Master Agenda `1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY`) is needed only for zeros, the packet date and gate 9's due dates, so read it only when a job needs one of those, and read only the rows for the dates it needs.

## 3. How to read and write

- **Sheets:** name exact ranges (the header row plus the rows you need), never `A1:Z1000`. Read a tab once per run and reuse it.
- **Drive search:** always `excludeContentSnippets: true`, always limited by folder (`in ancestors`) and `modifiedTime`.
- **Biology follow-up voice:** the run cannot reach the private `kvond/lesson-host` repo (a run cannot add repositories; checked 2026-12-12), so do not try to read `voice.md`. Write each follow-up from the student-feedback line "Revision questions live on the site", which gives voice.md's exact ask and copies its limits (the exact quote, nothing added to the ask, under 45 words, the blank answer case); read that whole line each run, not a summary of it (Katherine, 2026-12-12: "approve simple good repair").
- **Load tools once:** one ToolSearch for the Drive, Sheets and Docs tools you need.
- **Papers and the packet:** Google Docs, as the job page says (no render, no PDF check; Katherine, 2026-12-09). Build each one once.
- **Score turn-ins as they come in** (Katherine, 2026-12-19: "always score as things come in don't hold til the due date just don't score anything 2 weeks from due date"). Score and stage each new turn-in this run, even before its due date, and mark its batch Ready. Give no zero before the due date. Don't score work turned in more than 2 weeks after its due date, except Blood Spatter. The rule lives in school-skills [one assignment per lesson, When it posts](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/one-assignment-per-lesson.md#when-it-posts).
- **Claims and receipts** are as before: claim in the Runs tab before writing, finish each job's row with what was done and what is left, write the HANDOFF if you stop early, stage scores in the CSV Upload and mark batches Ready last. Never open Schoology or I-Tracker; never import.

## 4. Before you stop (every run)

Katherine, 2026-12-22: "grading checklist doesn't show a 12-222 run", then "its not the runs tab I check its the last run date tab and latest runs go at the TOP". Last run date is the tab she checks; the Runs tab is only the run ledger. That morning's run did its work but wrote no Last run date row. So every run, even one that found nothing new, does these three before it stops:

1. **Last run date, at the top** (Grading Checklist tab `Last run date`, newest day first, row 2 just under the header): read `'Last run date'!A1:B3`. If row 2's date is today (Eastern), add ` | <time> loop 2 grading cloud run: <counts>` to the end of its IC handoff cell (B2). If not, insert a new row at row 2 with the date as plain text (`'2026-12-22`) and the line in B2. Never add a day's row lower in the tab. Counts only, no student names, such as `1 batch Ready (1 score); 8 Biology follow-ups staged; 1 copy held`. Read it back.
2. **Sweep receipts:** when `intake_sweep` ran, write its one row, as [intake_sweep.md](../jobs/intake_sweep.md) says, and read it back.
3. **Runs rows (the ledger) go after the last filled row.** The Sheets append call stops at the first blank row, so it can drop a row into a gap mid-tab. Read column A of the Runs tab (`Runs!A1:A1200`, one column only) to find the last filled row, write your row to the row after it, and read back its row number. Do the same for Ready batches, Posted log and Submission audit rows.

The rule lives in school-skills [scheduled-school-work, Keep the Last run date tab current](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#run-receipts-for-every-scheduled-job).
