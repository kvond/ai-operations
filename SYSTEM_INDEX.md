# System reference index

> Moved here from `kvond/optimized-system` on 2026-12-03 (see the December 2 repo-split entry in [ai-ops/DECISIONS.md](ai-ops/DECISIONS.md)). School skills are edited only in [kvond/school-skills](https://github.com/kvond/school-skills). On December 3, school-skills PR 15 took School Claude out of the school skills; where a step here names School Claude, the current skill wins. Times come only from the [School System Map](https://claude.ai/artifact/JxsHfPA93D62cpexuFXEwt).

**Consolidation is partial, not a complete backup.** The reference inventory below began on November 13, 2026.

This private repository is the common system home. The separate book repository is [kvond/Answerable-Teaching](https://github.com/kvond/Answerable-Teaching); its manuscript and active Claude work were not changed. Dated snapshots preserve earlier Pages and diagrams. They are not current instructions.

## Start here

- Read the current Working Agreements first. The [repo summary](ai-ops/working-agreements.md) records which source wins if instructions differ.
- [Operating map](OPERATING_MAP.md): the whole school system in one file, with every step in order, who may do it and the access it needs. Its [architecture diagram](ai-ops/architecture/overview.md) shows how work moves between the home laptop, School Claude and the school computer.
- Choose a school task below or use [Skills: names and links](https://github.com/kvond/school-skills#skills), generated from [the skill folders](https://github.com/kvond/school-skills/tree/main/skills/).
- **Live private Pages:** [School Workflow Map](https://chatgpt.com/space/page_63b12904305c8191b7c2efa976c193a2) for the three loops, [School Day Schedule](https://chatgpt.com/space/page_b1351517036881919c84b475bfbeefcb) for teacher actions, [School Handoff Prompts](https://chatgpt.com/space/page_6f09160e94c48191993ac9158bbce383) for copy-ready prompts, and [School Operations Schedule](https://chatgpt.com/space/page_a0a180c651788191ba0ba4419a914d5a) for timing. The School AI Roles and Handoff Map, School System Whiteboard, and their earlier print copies are historical.
- For every skill and saved task, read current skill procedures only from `skills/` on GitHub `main`. The [November 22 account-first receipt](ai-ops/worker-registry/scheduled-task-skill-source-2026-11-22.md#boundary-at-the-time) is historical.
- For scheduled work, check the private School Operations Schedule and the actual saved task. The saved task supplies the owner, cadence, approved scope, and private bindings. The [dated Page snapshots](reference/pages/2026-11-13/manifest.json) preserve history. Resolve live bindings in the authorized private workspace.
- [Writing voice](ai-ops/knowledge/writing-voice.md), [book revision](https://github.com/kvond/personal-skills/blob/main/skills/book-revision/SKILL.md), and [manuscript operations](https://github.com/kvond/personal-skills/blob/main/skills/manuscript-ops/SKILL.md).
- [Worksheets and teacher materials](https://github.com/kvond/school-skills/blob/main/skills/simplify-teaching-materials/SKILL.md): concise language, Calibri 12, 1.15 line spacing, two blank lines after paragraphs, and ample writing space. This does not override slide typography or book voice.

## School work by loop

| Loop | Start here and finish with |
| --- | --- |
| **1. Plan, teach, reflect, and update** | Thursday 3 p.m. Eastern: [Two Week Lesson Preparation](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#two-week-lesson-preparation). Start with the current Agenda and the exact deck from the reviewed [Teacher Guide](https://github.com/kvond/school-skills/blob/main/skills/teacher-guide/SKILL.md) or existing VT Questions Teaching Notes for a legacy lesson; use the [VT job table](https://github.com/kvond/school-skills/blob/main/skills/vt-skill/SKILL.md#1-pick-the-job) and [materials skill](https://github.com/kvond/school-skills/blob/main/skills/simplify-teaching-materials/SKILL.md). For Biology, [build and check the HTML](https://github.com/kvond/school-skills/blob/main/skills/vt-lesson-site/SKILL.md); distinguish a built preview from an approved, accessible student release. School Claude, the only AI that writes the Agenda, applies only Katherine's confirmed [Agenda changes](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#1-update-the-agenda-from-katherines-end-of-day-changes) and, in its daily check, the [Schoology due dates/times](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#4-due-dates) for the exact section and assignment; reopen to verify. [Assignment creation](https://github.com/kvond/school-skills/blob/main/skills/schoology-interface/SKILL.md#3-create-a-lessons-assignment) is separate and needs existing authorization. Hold unclear dates, sources, or mappings. The [Morning School Brief](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#morning-school-brief) points to verified readiness. |
| **2. Take in work, give feedback, revise, and grade** | Start with verified Schoology turn-ins, school Drive FILES and returned SCANS: [intake and CSV staging](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging). For Biology Lesson Host starting at Cycle 09, distinguish a real authorized student save that can be read back in the teacher's Sheet from readiness to grade the finished lesson; deployment and fictional tests prove neither. Keep scored, staged in the exact restricted CSV, and posted distinct. After the morning sweep marks a batch Ready, Dot opens School Claude through Desktop Commander on the home laptop to import it ([handoff](ai-ops/architecture/overview.md#operational-handoffs)): match exact section/student/assignment and compare saved scores, preview, confirm, then reopen and verify. No teacher trigger; Katherine reviews the result afterward, and can give School Claude the prompt at the school computer if the home laptop is off. That unattended run is documented, not yet verified. [Student feedback](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md) covers printable Revision Papers, returned scans, filing and individual growth; [Whole-class records and teaching notes](https://github.com/kvond/school-skills/blob/main/skills/whole-class-records-and-teaching-notes/SKILL.md) cover verified cumulative evidence. [Sunday Biology Parent Notes](https://github.com/kvond/school-skills/blob/main/skills/sunday-biology-parent-notes/SKILL.md) post automatically, without a preview, after each note's guardian is checked against the current roster; a note whose guardian cannot be verified is held. Say “no qualifying work” only for the authority actually checked through a stated cutoff; partial or unavailable evidence stays unknown. |
| **3. Maintain and improve** | Route by approved authority with [AI operations router](skills/ai-operations-router/SKILL.md). Use [Improve System](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md) for an on-demand review and [assigned maintenance](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#related-scheduled-tasks) for the saved Mon./Wed./Thu. 11 p.m. Eastern work. Compare expected and actual receipts, make one bounded fix, test with fictional evidence and get [independent review](ai-ops/review-and-merge.md). Check the next actual run before calling it improved. [GitHub maintenance](https://github.com/kvond/school-skills/blob/main/skills/github-maintenance/SKILL.md) is separate repo care; [Block Update](https://github.com/kvond/optimized-system/blob/main/skills/block-update/SKILL.md) is a manual status helper. [Drive tidy](https://github.com/kvond/school-skills/blob/main/skills/drive-tidy/SKILL.md) is the only way a file in the school Drive moves to `~delete` or an archive folder: Dot alone runs it, it refuses live files and logs every move, and only Katherine empties `~delete`. Record each new decision in [the decisions file](ai-ops/DECISIONS.md). GitHub main is the procedure source; Slack is optional communication, not procedure or completion evidence. |

Use the [School Operations Schedule](https://chatgpt.com/space/page_a0a180c651788191ba0ba4419a914d5a) and the actual saved task for current ownership, timing, and private sources. A saved schedule is not evidence of execution.

[GitHub Skills Map by Loop](https://github.com/kvond/optimized-system/blob/main/SKILLS_MAP_BY_LOOP.md) is the December 1 copy of Katherine's printable Google Doc of this map, with its historical November 23 work orders.

### Handoffs

| Route | Carry forward in the existing records |
| --- | --- |
| **1 → 2** | The reviewed assignment, verified student links and due date for the exact lesson and section. |
| **2 → 1** | Verified completion, revision, and writing-growth evidence for reflection and the next lesson. |
| **1 and 2 → 3** | Missing links, filing or scoring gaps, and recurring problems with expected and observed outcomes. Keep student details in the approved private record. |
| **3 → 1 and 2** | The approved skill revision and any separately verified schedule changes for the next applicable run. Record test evidence separately from live verification, and use the actual result to keep, revise, or reverse the improvement. |

The [November 20 workflow note](https://github.com/kvond/optimized-system/blob/main/reference/workflow/2026-11-20-school-workflow-update.md#handoffs-between-the-loops) records these handoffs. Use the current sources above for operational decisions.

## Skills appendix: book and personal

| Work | Start here |
| --- | --- |
| **Book: revise and integrate** | Start with [Book revision](https://github.com/kvond/personal-skills/blob/main/skills/book-revision/SKILL.md). Review through [argument arc](https://github.com/kvond/optimized-system/blob/main/skills/book-lane-arc/SKILL.md), [claims](https://github.com/kvond/optimized-system/blob/main/skills/book-lane-claims/SKILL.md), [continuity](https://github.com/kvond/optimized-system/blob/main/skills/book-lane-continuity/SKILL.md), [endnotes](https://github.com/kvond/personal-skills/blob/main/skills/book-lane-notes/SKILL.md), [editorial residue](https://github.com/kvond/optimized-system/blob/main/skills/book-lane-residue/SKILL.md), and [terms](https://github.com/kvond/optimized-system/blob/main/skills/book-lane-terms/SKILL.md). Then use [Book integrate](https://github.com/kvond/optimized-system/blob/main/skills/book-integrate/SKILL.md), [Fusion pass](https://github.com/kvond/optimized-system/blob/main/skills/fusion-pass/SKILL.md), or [HEP scout](https://github.com/kvond/optimized-system/blob/main/skills/hep-scout/SKILL.md) for the corresponding job. |
| **Book: plan, capture, and produce** | [Writing block](https://github.com/kvond/optimized-system/blob/main/skills/writing-block/SKILL.md) plans a writing session; [Manuscript operations](https://github.com/kvond/personal-skills/blob/main/skills/manuscript-ops/SKILL.md) checks sources and prepares derived copies. [Chapter bank](https://github.com/kvond/personal-skills/blob/main/skills/chapter-bank/SKILL.md) and [Book ops](https://github.com/kvond/personal-skills/blob/main/skills/book-ops/SKILL.md) are for the existing Roam notes graph, not the manuscript or authority to run a legacy schedule. |
| **Personal: briefs and activities** | [Daily brief](https://github.com/kvond/optimized-system/blob/main/skills/daily-brief/SKILL.md), [Task distill](https://github.com/kvond/optimized-system/blob/main/skills/task-distill/SKILL.md) for its existing Roam task source, [Learning block](https://github.com/kvond/optimized-system/blob/main/skills/learning-block/SKILL.md) for a practice session, and [Activity scout](https://github.com/kvond/optimized-system/blob/main/skills/activity-scout/SKILL.md). [Daily Agenda](https://github.com/kvond/optimized-system/blob/main/skills/daily-agenda/SKILL.md) is retired; use Daily Brief instead. Do not reactivate old Roam launchers or schedules from these links. |
| **Personal: specific jobs** | [Wegmans grocery order](https://github.com/kvond/optimized-system/blob/main/skills/wegmans-grocery-order/SKILL.md), [Panama grocery order](https://github.com/kvond/optimized-system/blob/main/skills/panama-grocery-order/SKILL.md), [Photo album reconcile](https://github.com/kvond/optimized-system/blob/main/skills/photo-album-reconcile/SKILL.md), and [Simplified Technical English](https://github.com/kvond/school-skills/blob/main/skills/ste/SKILL.md) only when explicitly requested. |

## Archived Page snapshots

- [Current Working Agreements](reference/pages/2026-11-13/current-working-agreements.md)
- [School Operations Schedule](reference/pages/2026-11-13/school-operations-schedule.md)
- [Retired Skills Index](reference/pages/2026-11-13/skills-index.md) → [Current skills index](https://github.com/kvond/school-skills#skills)
- [Grading and Roster snapshot](reference/pages/2026-11-23/grading-and-roster.md) → [Scheduled school work](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md) and [Student feedback](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md)
- [VT Decks snapshot](reference/pages/2026-11-13/vt-decks.md) → [VT skill](https://github.com/kvond/school-skills/blob/main/skills/vt-skill/SKILL.md)
- [Two Week Lesson Preparation snapshot](reference/pages/2026-11-13/two-week-lesson-preparation.md) → [Current preparation skill](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#two-week-lesson-preparation)
- [Friday Parent Notes](reference/pages/2026-11-13/friday-parent-notes.md): superseded; run from [Sunday Biology Parent Notes](https://github.com/kvond/school-skills/blob/main/skills/sunday-biology-parent-notes/SKILL.md)
- [School Operations Weekly Review snapshot](reference/pages/2026-11-13/school-operations-weekly-review.md) → [Improve system](https://github.com/kvond/school-skills/blob/main/skills/improve-system/SKILL.md)
- [Reference](reference/pages/2026-11-13/reference.md)
- [Tools we use and what they are for](reference/pages/2026-11-13/tools-we-use.md)
- [Builds for during classes](reference/pages/2026-11-13/builds-for-during-classes.md)

These nineteen exports preserve procedural content and dated history with privacy redactions. The manifest records source versions and counts. They are not byte-for-byte full backups.

## Additional archived Page snapshots

- [Dot Projects](reference/pages/2026-11-13/dot-projects.md)
- [My Projects](reference/pages/2026-11-13/my-projects.md)
- [Project History](reference/pages/2026-11-13/project-history.md)
- [School Daily Brief](reference/pages/2026-11-13/school-daily-brief.md)
- [After School Brief](reference/pages/2026-11-13/after-school-brief.md)
- [Home To Do](reference/pages/2026-11-13/home-to-do.md)
- [School day routine](reference/pages/2026-11-13/school-day-routine.md)
- [November 13 conversation notes](reference/pages/2026-11-13/november-13-conversation-notes.md)

These snapshots omit named student-grade records, individualized receipts, family/billing history and health-related routine details as recorded in the manifest. Historical statuses remain history; no task was reopened or marked done by exporting it.

## Pages not copied

The complete accessible inventory contained22 Pages (continuation was empty). Nineteen now have sanitized content snapshots; three remain outside this bundle:

- Teaching Journal and Book Reflections contains raw preserved conversations and manuscript development. Keep the complete source in Pages; do not replace it with a compressed export or interfere with active book work.
- Pseudonym ledger — Answerable Teaching contains identity mapping and is excluded from this repository.
- Book Skills Entry Guide: existing complete writing-voice and book skills are linked above. This pass does not assert exact parity for its entire Page or copy private manuscript bindings.

## Schedules and source precedence

The [School Operations Schedule snapshot](reference/pages/2026-11-13/school-operations-schedule.md) records its source's timetable. It is not a fresh scheduler execution receipt. [Selected enabled definitions](https://github.com/kvond/optimized-system/blob/main/reference/schedules/2026-11-13/selected-enabled-definitions.json) preserve eleven sanitized prompts and saved schedules from51 observed scheduler entries, with timezone and enabled state. The other40 entries, including private medical/financial/family prompts and inactive history, remain in the scheduler and are not claimed backed up. No run-result bodies, private task IDs or computer bindings were copied. No schedule was changed or tested.

Katherine deleted the separate `kvond/scheduled-runs` repository on November 13, 2026, on purpose. Before deletion its README stated that all thirteen jobs were retired September 17, 2026. Older claims in this repository that those jobs are running are historical; nothing was revived or rescheduled. The retired definitions and an earlier 25-task metadata snapshot were not copied here. The one item preserved from it is a [proposed Claude role](https://github.com/kvond/optimized-system/blob/main/reference/external/scheduled-runs/claude-professional-orchestrator-role-2026-11-13.md); links inside that copy to the deleted repository no longer resolve.

## Known source conflicts retained as history

- November 12 project consolidation makes Dot Projects the active record and Project History historical. Ready for tomorrow belongs only on School Daily Brief, not another project tracker. Older Project List references in the snapshots do not reverse that change.
- Current VT daily opening is day title (1), numbered question index (2), bell-ringer fiddle sim (3), roots (4), concept map (5), What-if (6). Older VT and Two Week sections retaining roots3/map4/What-if5 are superseded by the November 12 VT correction.
- Grading history saying a Feedback instruction supplies no numeric Writing mapping does not revoke the later approved separate returned-Writing 10-point CER mapping. Exact eligible evidence and existing scoring rules still govern; this is not new grading authority.
- Historical completed/blocked statuses are not today's pending work. Keep Katherine-confirmed work closed.
- Biology parent notes: [Sunday Biology Parent Notes](https://github.com/kvond/school-skills/blob/main/skills/sunday-biology-parent-notes/SKILL.md) (November 22 workflow, moved to `skills/` November 25) governs. The November 13 Friday Parent Notes snapshot (Friday timing, Infinite Campus grade check, no teacher review), the Sunday afternoon row in the November 21 School Operations Schedule snapshot, and the older Friday iTracker missed-lesson notices contract do not override it. The skill's §0 says which parts still apply.
- The Tools Page contains dated Slack, Roam and manuscript-location statements. Read current private bindings before acting; do not treat a snapshot as current account state.

## Privacy and verification

Repository privacy was changed from public to private November 13 after explicit approval of GitHub's Advanced Security/Dependabot warning. GitHub settings and connector metadata both verified private visibility. Claude's installed GitHub app was verified configured for all current and future repositories, with code read/write; no new app access was granted by this task. That configuration is not a claim that a fresh Claude task successfully read these new files.

Student records, identifiable feedback, identity mappings, raw chats, health/financial history, credentials and private runtime records remain outside this bundle, even though the repository is private. Originals are preserved. No manuscript edits, school release, grades, printouts, scheduler changes or deletions occurred.
