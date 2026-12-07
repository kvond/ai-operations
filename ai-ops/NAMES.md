# Canonical names

One name per thing. Agents write the canonical name; aliases are read, never written.
A new tool gets a row here before it is built. Decisions about names are recorded in `ai-ops/DECISIONS.md`.

## Systems
| Canonical | What it is | Read as, never write |
|---|---|---|
| Executive | Katherine's Claude Duet main chat: her one point of contact and the lead that sorts her requests and runs the workers (Katherine, 2026-12-03) | main chat |
| Dot | Katherine's ChatGPT agent (`AGENTS.md`: "ChatGPT (Dot)"), on the home laptop. Active again once its access is verified, and not a step in the relay order (Katherine, 2026-12-04; `schedule/executors/dot.md`). School jobs on the map name AI, not Dot (Katherine, 2026-12-02 and 2026-12-04). The drive-tidy skill names Dot as its only mover. Opens School Claude through Desktop Commander. Reads the Agenda; writes it only when assigned, one writer at a time (Katherine, 2026-12-04; was read-only on 2026-12-01) | |
| School Claude | The Claude in Chrome extension in Katherine's Red Clay Chrome profile. The only Schoology writer. Writes the Agenda when assigned, like any executor, one writer at a time (Katherine, 2026-12-04; was the only Agenda writer on 2026-12-01). Stays open with Schoology on both the home laptop, which Katherine keeps awake for scheduled and overnight runs, and the school computer, which sleeps (Katherine, 2026-12-01). On the home laptop, Dot opens it through Desktop Commander; at school, Katherine uses it directly. School skills no longer give it a job (school-skills PR 15, 2026-12-03) | Claude extension, school browser |
| AIHS ChatGPT | Katherine's label for one of her two free ChatGPT accounts. A full executor; may take student-record jobs once its self-check passes (Katherine, 2026-12-04; confirmed "for now" 2026-12-05). Second in the relay order. Entry file `schedule/executors/chatgpt.md`. Account identifiers stay in the private record | |
| personal school ChatGPT | Katherine's label for her second free ChatGPT account, separate from AIHS ChatGPT. Same rules and entry file; never holds a job the other account holds. Third in the relay order | |
| Claude Duet | Katherine's main Claude account, her University of Delaware account, with channels per subject (`about-katherine.md`). UD Claude is the same AI (Katherine, 2026-12-04). Last in the relay order. Entry file `schedule/executors/duet.md` | |
| Desktop Commander | Dot's local executor on the home laptop. Opens School Claude; never enters grades | DC |
| Teaching Hub | Cloud Run app that reads Turn-in Forms and scores Notes and Revision | schoolwork hub, the dashboard. `school-workflow-hub` is only its repo and service name |
| System Hub | Katherine's own list of her issues (her words, 2026-12-05: "my own crm"): GitHub Issues in the private `kvond/ai-operations`, one issue per item with its outcome, related links, a status label and a dated ledger, plus a read-only page, the open issue labelled `system hub page`, rebuilt by `tools/system-hub/render.py`. Replaces Claude Duet's Tasks list and channels as the home for her issues. Separate from the Teaching Hub. Format: `docs/system-hub.md` (Katherine, 2026-12-05) | issue board, Duet tasks, CRM |
| Teaching Hub operations | Daily roster, filing and completion preparation; `prompts/school-hub-operations.md` | |
| Spreadsheet feedback | Source-backed feedback/writing reports and independent printable packets; `prompts/school-spreadsheet-feedback.md` | |
| Feedback Pipeline | Workflows A, B, B1, B2 | grading scripts, feedback system |
| Workflow A | Extracts student answers from Slides answer boxes | the parser, the extractor |
| Workflow B1 | Personalized rewrite feedback docs and emails | feedback emails |
| Weekly Lesson Preflight | Audits next week's readiness across Drive, Master Agenda, Schoology | lesson audits, Lesson-Audits |
| Operating map | `OPERATING_MAP.md`: the whole school system on one page for any AI: each step in order, its writer, the access it needs and its skill (added 2026-12-01). Order and roles only; procedures stay in the skills | the whole map, operating order. The School Workflow Map is Katherine's private Page with live bindings, not this file |
| School system architecture | [Diagram and handoff contracts](architecture/overview.md) for the school system: the picture of how work moves between Dot, School Claude and Katherine, and the two handoffs (grades from Dot to School Claude, and returned scans) with what would verify each. Generated from `architecture/system-state.json`; each step's writer, timing, access and skill is in the Operating map, not here. The dated audit observations in that file are history, read with `--observations` (renamed 2026-12-01) | optimized-system audit, classroom system map |
| School Operations Weekly Review | Weekly review of the school and book systems. Katherine's private Weekly Review Page records the route and outcomes; the scheduled run is the Saturday morning automation "Review school and book systems"; `/improve-system` runs it on demand | weekly review, review routine |
| System Review (historical) | The earlier Claude Code weekly routine, prompt `prompts/system-review.md`, which stayed in the retired `kvond/optimized-system` and is not in this repository (checked 2026-12-07); superseded by School Operations Weekly Review. Read only to trace history | System Review |
| VT | Variation Theory | Visible Thinking (wrong) |
| VT deck / cycle deck | Lesson deck built to VT structure | lesson slides |
| vt-skill | Single deck skill for Biology, Forensics and A&P: authoring, finishing/renewal, partial completion, fusion diagnosis, repagination and bounded legacy-import repair, with dated update checkpoints; `skills/vt-skill/` (consolidated 2026-11-23) | vt-bio-skill, VT_Bio_skill; compatibility redirects: vt-deck-authoring, vt-deck-completion, renew-lesson-slides, vt-fusion-retrofit, repaginate-taught-lesson, vt-post-import |
| student-feedback | Feedback prompt (Prompt 2), rating scale, class report formats and renderer, `skills/student-feedback/` (added 2026-10-21). The Agenda `Feedback Prompts` tab is Katherine's quick reference | feedback skill |
| vt-teaching-notes (folded) | Folded into teacher-guide 2026-11-23; existing `VT Questions Teaching Notes` docs are read until a teacher guide replaces them. Pointer kept at `skills/vt-teaching-notes/` | teacher notes doc |
| teacher-guide | Standard for a teacher guide Katherine teaches from (own deck or outside curriculum); publisher teacher materials read first; for her own decks it replaces the VT Questions Teaching Notes, lists activity choices under each critical aspect, carries each deck's last-checked line, and lists stale files for the drive tidy. `skills/teacher-guide/` (added 2026-11-18; notes folded in 2026-11-23) | teaching guide, VT teaching notes |
| drive-tidy | The one way a school Drive file moves into `~delete` or an archive folder: live-file list first, refuse live files and current or unsure decks, log, move, report. Dot alone runs it; other agents only propose moves. `skills/drive-tidy/`, guard `scripts/drive_tidy_guard.py` (Katherine, 2026-12-01) | Drive cleanup, tidy pass |
| simplify-teaching-materials | How worksheets, lab sheets, handouts and teacher materials are written and laid out, `skills/simplify-teaching-materials/` (renamed 2026-11-23) | make-teaching-materials |
| schoology-interface | Step 1B: Agenda updates from Katherine's end-of-day changes, the daily Agenda-to-Schoology check that applies changes, Google Drive assignments with student copies, 14-day due dates. School Claude in the Red Clay Chrome profile. `skills/schoology-interface/` (added 2026-11-23) | Schoology setup, assignment setup |
| vt-lesson-site | Builds, checks and stages a VT cycle's class lesson web page (Apps Script `Lesson Host`, earlier `biology Lessons Class HTMLs`), `skills/vt-lesson-site/` (added 2026-11-20) | lesson HTML skill, class site skill |
| lesson-site-release | School Claude skill for go-lives of the class lesson web app (find the Schoology deployment, stop checks, import, rollback) and a daily read-only check, `skills/lesson-site-release/` (added 2026-11-22) | go-live skill, daily site check |
| improve-system | Runs the School Operations Weekly Review on demand (`/improve-system`); the private Weekly Review Page records this route, not its procedure. `skills/improve-system/` (added 2026-11-18) | system audit skill |
| Answerable Teaching | Katherine's method; the Answerable Teaching Manual | AT |
| IC | Infinite Campus gradebook. Fills from the Schoology sync; Schoology is the one grade destination and no AI writes grades to IC directly (Katherine, 2026-11-19) | eSchool, TAC |
| Grades–IC | Retired direct Infinite Campus posting workflow. The former Grades–IC job was repurposed as Schoology CSV import prep; its saved task was verified disabled November 28, 2026. `/grades-ic` and the November 13 schedule snapshot are historical only. | grades to IC |
| Chrome helper (retired) | Teaching Hub browser extension that used to enter IC grades. Retired 2026-11-19; its code is stale. Older text calling it the sole IC writer is history | IC helper, Hub helper, 07:00 helper |
| Filing readiness preview | Preview-only checker that matches incoming student-work files to the filing index on exact section, lesson and file keys and lists what needs a teacher decision; it moves, copies and deletes nothing. `tools/filing-readiness-preview/` (added 2026-11-17), which stayed in the retired `kvond/optimized-system` and is not in this repository (checked 2026-12-07) | filing checker |
| Class growth table preview | Preview-only rebuild of the DTGSS whole-class table from a fictional roster and saved evidence; keeps manual entries and paused charts untouched. `tools/class-growth-table-preview/` (added 2026-11-17, restored from PR #97 on 2026-11-22), which stayed in the retired `kvond/optimized-system` and is not in this repository (checked 2026-12-07) | DTGSS table repair |
| I-Tracker | I-Tracker Pro family contact notes | parent log |
| Grading Checklist | The private school workbook that is the shared grading, feedback and handoff record (renamed by Katherine, 2026-10-27). Older text that says Feedback Checklist means this same workbook | Feedback Checklist |
| Posted page | The first tab of the Grading Checklist: verified Schoology postings by class (A2 Forensics, A3 Forensics, A4 Biology, B3 A&P), with the date of the newest posting in its top line, and counts of scores Posted, Ready and Held by class. It is built by formula from Ready batches and the Posted log; nobody types on it. The sweep's course name Biology IDS counts as A4 Biology (Katherine, 2026-12-02) | posting reconciliation sheet, dated posting tab |
| Ready batches | The Grading Checklist tab where the sweep lists each staged batch: Batch ID, Created, Course, Assignment, Row count, its CSV Upload rows, Status (`Ready`, `Held:` and the reason, or `Posted`) and Checked by (2026-12-02) | Ready list |
| Posted log | The Grading Checklist tab with one row per batch posted and read back in Schoology: Batch ID, Posted at (Eastern), Posted by, Rows posted, Notes. The one place postings are recorded (Katherine, 2026-12-02) | Schoology posting reconciliation |
| Runs | The Grading Checklist tab that is the run ledger: claims, self-check results, handoffs and run receipts, one row each, no student names (Katherine, Decision 1, December 5, 2026). Its columns are listed once, in `runtime_policy.ledger.columns` of `schedule/school-schedule.json`; how to use it is in `schedule/executors/README.md`, Run ledger | |
| Waiting on you | Two uses. The last heading of every report to Katherine (`skills/project-manager/SKILL.md`, Report back in her order). And the Grading Checklist tab where school runs record what only Katherine can do (Decision 2, December 5, 2026; agreement 11) | |
| parent-notes | Biology parent notes in I-Tracker Pro: the Mon/Wed note after Biology, entered without per-note approval and checked by Katherine afterward, and the Friday letter, which stops at drafts until she approves them. `skills/parent-notes/` in `kvond/school-skills` (Katherine, 2026-12-02). `skills/sunday-biology-parent-notes/` is only a compatibility alias; the Sunday run and its automatic post are retired | Sunday Biology Parent Notes, Friday Parent Notes, Friday Biology parent notes, parent notes skill |
| School AI workflow prompts | The eight prompts from the School AI Workflow Plan 2026-27 Setup sheet: Pilots 1 to 3 and Biology Schoology assignments for School Claude, Dot's overnight runs as Dot reports them, and School Gemini's deck images, video notes and NotebookLM notebook. `prompts/school-ai-workflow/` (added 2026-11-28). Written only; none installed or scheduled | missing prompts, setup prompts |
| Friday iTracker missed-lesson notices | Older separate School Claude routine (2026-10-13), hand-triggered; `ai-ops/workflow-contracts/school-friday-itracker-notices.md`. Adds no rules to parent-notes, which governs for Biology students | Friday I-Tracker, Grade and assignment notification task |

## Files and folders (canonical = current Drive title, bound to ID)
| Canonical | ID | Notes |
|---|---|---|
| Master Agenda = `Agenda 26-27 CLEAN` | `1m4qhXb5M7y0nMNJHeuxu2J4eFXokIKYxiGVyOfpg-uY` | School account. Workflow contracts read this. |
| superseded: `Master_Agenda__2026-27_v9 — LIVE (app reads this)` | `1i6D-QT5nQWdVpltW14XB7OZ9lWFrMbMO8ZnZQvpUw-w` | [Answerable Teaching account], last edited 2026-09-03. Read only to trace old links; `skills/vt-skill/SKILL.md` repointed to Master Agenda 2026-10-19. |
| `📤 TurnIt in Folders` | `1KvWrI5EbYG_pzWxv3lQLzQ2tVkMFWaBq` | Submissions by course: 🌿 Biology, 🫀 A&P, 🔬 Forensics, 📥 UNSORTED submissions. Formerly noted as "00 ALL TURN IN" / "00 REAL ALL TURN IN". |
| `📤 Turn it in_Google Forms` | `1XempHqoETg-Pv0O0-7vACtABa7wIzABN` | Holds `Assignment Google Forms` (`176_HMDjg7fqacEal6giPsjuHqaVPs8vB`): preserve each actual lesson/assignment's exact Form and source binding, even when lessons share a week or folder. |
| Answerable Teaching Manual | `1kUWjxAnxK1qrTNlmI72ugYYOj85EGRA2gc5M0bwhYZA` | Feedback formats, §12 and Appendices B and F. |
| `QA ONLY - never distribute` | `1JVTHJxtoZTEZBFTF6k6HYccU7dlbIf30` | School account, top of My Drive (created 2026-11-29). Every QA or synthetic test copy goes here, never in a lesson folder. Save rule: `skills/vt-skill/reference/04-organization.md` §4c. A live Lesson Host file found here is not QA (§4c item 8). |
| `~delete` | `1LxvTW2hJJmEXkHUGvz8DVcsgiw2kYiDg` | School account, top of My Drive. The one holding folder for stale and superseded school files (Katherine, 2026-11-29), arranged by original course and week path; no week-level `~delete` folders. Only Katherine empties it. Current lesson decks never go here, whether or not their names say `LIVE` (vt-skill §4c item 7, 2026-11-30). Created 2026-11-29 after Katherine deleted the earlier one on purpose. Only Dot moves files in, by `skills/drive-tidy/SKILL.md` (2026-12-01). |
| `Drive tidy log` | not yet created | School account, top of My Drive, beside `~delete`. One Google Doc logging every drive-tidy run, newest first (`skills/drive-tidy/SKILL.md` step 4). The first run creates it and records its ID here. |
| `ChatGPT` | `1NCK3kUdzLyIqhiL1o26k7Kj7OWb37ntC` | School account, top of My Drive. Not a save location for lesson or QA files (2026-11-29, §4c); its lesson files were filed into the course folders that day. |

## Repositories
| Canonical | Formerly |
|---|---|
| `kvond/ai-operations` | `ai-ops/` in `kvond/optimized-system` (copied 2026-12-02, private) |
| `kvond/school-skills` | `skills/` and `prompts/school-ai-workflow/` in `kvond/optimized-system` (moved 2026-12-02; private, checked 2026-12-07). The only place school skills are edited, not a copy (Katherine, 2026-12-02: "Yes, school-skills only") |
| `kvond/personal-skills` | book skills in `kvond/optimized-system` (2026-12-02, private) |
| `kvond/optimized-system` | `kvond/answerable-skills`; old archives only after 2026-12-02 |
| `kvond/lesson-preflight` | `kvond/Lesson-Audits` (renamed 2026-10-15); retirement candidate, not the implementation home. See the conditional retirement gate in `ai-ops/worker-registry/roles-and-schedules.md`. |
| `kvond/school-workflow-hub` | Teaching Hub code, including Weekly Lesson Preflight / Week ahead. |

## Accounts
| Account | Use |
|---|---|
| [school account] | School. Pipeline outputs, Forms, course folders. Schoology is the one grade destination; no direct IC writing. District Claude browser limits are separate from home Mac capabilities. See `ai-ops/worker-registry/roles-and-schedules.md`. |
| [personal Gmail account] | Composio Drive/Gmail; all Gmail drafts; canonical scripts. |
| [Answerable Teaching account] | Answerable product; A&P "ANATOMY" resources. |
| answerableteaching.slack.com | Discussion only; not a record of decisions or skills. No student names, grades or feedback text. |

