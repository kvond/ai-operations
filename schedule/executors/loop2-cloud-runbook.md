# Loop 2 cloud run: runbook

The `loop 2 grading` routine reads this page first, every weekday at 6:30 AM ET. It is the short form of [duet.md, Loop 2: cloud run](duet.md#loop-2-cloud-run). The rules still live in the job pages and skills; this page says **what to read and when**, so a run reads as little as it needs (Katherine, 2026-12-12: "how do we significantly reduce this? Plus Its Inefficient", then "approve"). Where this page and a skill disagree on a rule, the skill wins.

The first run on 2026-12-11 read about 70K tokens of directions, whole sheet tabs and wide Drive searches before any work, and cost about $9 at list price. Most of that was reading, not grading.

## 1. Gate: is there anything to do? (always, first)

Use only these reads. Never read a whole tab or search all of Drive here.

1. **Runs tab** of the Grading Checklist (`1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI`): read the last 40 rows only. Find the newest finished row for each of `intake_sweep`, `revision_papers_biology`, `revision_papers_slides` and `scan_growth_check`, and take its cutoff (column K, Source cutoff). If a row for today is still open, another run is working: stop.
2. **Drive turn-ins:** two searches, each with `excludeContentSnippets: true` and `modifiedTime >` the intake cutoff:
   - `'1dRlC4lB0upbNeW4kZ2SYCIMXsFYpkHkU' in ancestors` (Schoology Google Drive Assignments)
   - `'1l-L12GODM-g_YMyz6ZRN87gk5CUTL8Hh' in ancestors` (FILES; this also covers SCANS)
   Drop files whose last modifier is Katherine and that were saved within seconds of being created (untouched copies), and files a run made (papers, packets).
3. **Biology answers** (`1C-787MdIEtbb4CJ5r8ybnmEVoIK5Mwwuo6Kwo1wguvs`): tab `answers`: read only column L (Saved at) of the last 50 rows and compare the newest with the cutoff.
4. **Submission audit:** read only the last 30 rows; look for rows newer than the cutoff.
5. **Ready batches:** read only the last 15 rows; note any scored batch since the last `revision_papers_slides` cutoff (a paper may be owed).

**If nothing is newer than its cutoff and no paper is owed:** write one Runs row, `loop2 cloud run: nothing new since <cutoff>` (Executor: loop 2 grading cloud run), and stop. Do not open job pages, skills, the Agenda or the CSV Upload.

## 2. Work: only the jobs that have something

Run in this order, and skip a job with nothing new (one Runs row "nothing new since <cutoff>" for it):

| Job | Has work when | Read then |
|---|---|---|
| `intake_sweep` | a new Drive turn-in, a new Biology answer or a new Submission audit row | [intake_sweep.md](../jobs/intake_sweep.md) and the intake section of scheduled-school-work it links |
| `revision_papers_biology` | new Biology answers, or the end of an open cycle | [revision_papers_biology.md](../jobs/revision_papers_biology.md) |
| `revision_papers_slides` | a scored Slides turn-in with no paper yet | [revision_papers_slides.md](../jobs/revision_papers_slides.md) |
| `scan_growth_check` | a new file in SCANS | [scan_growth_check.md](../jobs/scan_growth_check.md) |

Read each page and skill **once**, and only the section the job needs. Do not re-read them, and do not read pages for jobs with no work.

The school-day check (Master Agenda `1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY`) is needed only for zeros and for the packet date, so read it only when a job needs one of those, and read only that day's row.

## 3. How to read and write

- **Sheets:** name exact ranges (the header row plus the rows you need), never `A1:Z1000`. Read a tab once per run and reuse it.
- **Drive search:** always `excludeContentSnippets: true`, always limited by folder (`in ancestors`) and `modifiedTime`.
- **Load tools once:** one ToolSearch for the Drive, Sheets and Docs tools you need.
- **Papers and the packet:** build each as a .docx with real page breaks, upload it once, export one PDF to check its page count, and fix only what fails. Do not build an HTML Doc first.
- **Claims and receipts** are as before: claim in the Runs tab before writing, finish each job's row with what was done and what is left, write the HANDOFF if you stop early, stage scores in the CSV Upload and mark batches Ready last. Never open Schoology or I-Tracker; never import.
