# Decisions

This file is the one record of Katherine's decisions about how the system works. Read it before you change a rule, a skill or a workflow. Add each new decision here through a pull request, newest first, with the date, Katherine's choice in her words, what it means, and where the rule now lives.

Slack is not a record of decisions. Older decisions are in `ai-ops/decision-log/` (history only) and in the dated sections of `ai-ops/HANDOFF.md`; where they disagree with an entry here, this file wins.

## December 4, 2026: No second Claude account; a separate review session reviews

Katherine: "theres no more second claude account so remove it from merge review and system and anywhere its pointed to".

What it means: the reviewer in the December 3 rule below is a separate review session (a subagent) under her one Claude account that did not write the pull request, not a second account. Once its review and the checks pass, it merges; her yes is still needed for deletions, access changes, student data in a public repo and `.github/` changes. No GitHub setting depended on a second account: the four repositories' rulesets require only passing checks. The rule lives in [`ai-ops/review-and-merge.md`](review-and-merge.md), Agreement 22 of the [Working Agreements](../skills/project-manager/working-agreements.md), step 5 of the [Project Manager skill](../skills/project-manager/SKILL.md) and the [operating map](../OPERATING_MAP.md).

## December 4, 2026: Each AI has its own entry file; the chain runs without Go or replies

Katherine, December 4: School Claude, Claude Duet and Dot each get their own directions in the schedule, so that whichever one she sends finds its own. She then added her two free ChatGPT accounts as full executors and overrode the rule keeping school records out of personal AI accounts for them: "Full executors, I override the rule." Her ask was one start that picks up AIs in turn until the night's work is done, then starts over the next day.

1. **Order:** School Claude, then AIHS ChatGPT, then personal school ChatGPT, then Claude Duet. UD Claude and Claude Duet are the same AI. An AI that cannot be started is skipped and the next one tried. Dot is active again once its access is verified and is not a step in the order.
2. **No separate Go, no reply gate:** "if school claude is running it it shouldn't need a go" and "I don't need to reply to anything I check after." When an AI is running the schedule she started, the Schoology Chrome run and the parent-note work just run, and she checks the results afterward. Attendance is read from the school source; notes for students whose attendance cannot be confirmed are held and reported.
3. **Still hers to approve:** Biology page releases ("I would rather approve biology pages on the site"). Pull requests that delete files or change who has access still need her yes.
4. **Student data in public repositories is no longer a merge gate:** "don't gate student data in public repos - I'll close them soon." The rule that student records stay out of GitHub is unchanged.
5. **School days:** every school-day job is checked against the Building Calendar and the section Agenda first. A closed or unreadable day is recorded as not run.
6. **Agenda:** any assigned executor may write it, one at a time. This replaces the December 1 lines that only School Claude writes it and Dot only reads it.
7. **Ledger:** the Runs tab of the School Workflow Checklist is the run ledger. The map shows the handoff chain and links to it.

What it means: [schedule/executors/](../schedule/executors/README.md) holds one file per executor, the ledger rules and the relay map. Every route for starting the next AI is unverified until it has worked once and been read back. SYSTEM_MAP's retired line for Dot changes only after Dot's self-check is recorded. The linked skills in `school-skills` still describe the Go and reply steps and need a matching change in that repository. This changes no saved task.

## December 4, 2026: Rules about individual students go in the skills

Katherine: "You should keep rules about individual students, because even though the repos are public now, I'm going to close them." Then "They're private now" and "School-skills is closed" (all three repositories checked private on 2026-12-04).

What it means: a standing rule she gives about one student goes in the one skill that acts on it, with the student's first name, her words and the date. Only in a private repository, and nothing else about the student goes with it. The rule lives in [`ai-ops/privacy-rules/storage.md`](privacy-rules/storage.md); the first rules are in the parent-notes and grading-manager skills in kvond/school-skills.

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

Katherine, 6:28 p.m.: "2:15 import is for grades. Thursday 3 p.m. prep is 2 lessons ahead in all the classes." At 6:35 p.m., on the workflow map: "You build the decks, you upgrade the decks. I teach and confirm changes. And then School Claude takes an agenda update and confirms new dates and transfers to Schoology." Earlier she asked for "a schedule file in github."

1. **Grades at 2:15 p.m.** The weekday 2:15 p.m. slot is the grade import, [Schoology: Import CSV](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/schoology-import-csv.md), run by School Claude after the 2:00 p.m. sweep. This replaces the morning timing in the Desktop Commander entry below and in the automatic-posting entry. The saved School Claude prompt still has to be checked before cutover.
2. **Thursday 3 p.m. prep** is two lessons ahead in every class. Claude Duet builds and upgrades the decks; Katherine teaches and confirms changes.
3. **[The weekly schedule](https://github.com/kvond/optimized-system/blob/main/schedule/weekly-schedule.md)** is the one place each scheduled job's time and owner are written.

## December 1, 2026: School Claude writes the Agenda; the 2:15 p.m. task imports grades

Katherine, 3:11 p.m. Eastern: "the most sensible place to add agenda notes is on School Claude. So let's make it be that. And then everything else reads off of the agenda."

Katherine, 6:28 p.m. Eastern: "2:15 import is for grades. Thursday 3 p.m. prep is 2 lessons ahead in all the classes."

What it means: School Claude writes the Agenda notes, and every other agent reads the Agenda. School Claude's weekday 2:15 p.m. task is the grade import; this replaces point 3 of the entry below. Thursday 3 p.m. prep covers the next two lessons in every class. Times and owners live in the [School System Map](https://claude.ai/artifact/JxsHfPA93D62cpexuFXEwt) (see the December 2 entry above).

## December 1, 2026: Desktop Commander opens School Claude; School Claude writes the Agenda; redundant checks removed

Katherine, later on December 1: "should be able to run desktop commander on this one and open up the school Claude ... It's always going to be with desktop commander if it's on the home computer. I can do it from the school computer, but I have to upload it to Claude extension, which is okay as an alternative." And: "School Claude might be the best agenda writer because I can connect it right to the agenda." And: "take out redundant checks that don't need to happen."

Earlier the same day she asked "school claude has a scheduled weekdays at 2:15 pm - do you want that?", and her audit request asked that "Desktop Commander initiates the handoff from my home laptop to School Claude" and that the system "does not require me to coordinate routine AI handoffs."

What it means:

1. **Grades.** After its morning sweep marks a batch Ready in the Grading Checklist, Dot uses Desktop Commander on the home laptop to open School Claude in the Red Clay Chrome profile and give it the [Schoology: Import CSV](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/schoology-import-csv.md) prompt. School Claude imports, reads the gradebook back and marks the batch Posted, or leaves it Ready with the reason. Desktop Commander only opens School Claude; it never enters grades. At the school computer, Katherine can give the same prompt to the extension herself. There is no School Claude schedule and no second queue. On December 1, Desktop Commander opened the Red Clay Chrome profile on the home laptop at signed-in Schoology, opened the School Claude panel, and School Claude carried out a typed test prompt. A grade import through this route is not yet tested.
2. **Agenda.** School Claude is the only AI that writes the Agenda; Dot reads it. Katherine's own Save on the Hub Lessons page stays hers. The daily Agenda-to-Schoology check runs in the session Dot opens, so it needs no separate nightly schedule.
3. **The weekday 2:15 p.m. School Claude task** imports grades (replaced by the entry above). When the Lesson Host's own Cycle 09 dismissal timer is switched on, turn off that task's feedback drafting.
4. **Redundant checks removed.** The architecture map's 24-hour freshness rule is gone: the map check now passes whenever the map matches its data, and a test runs it in CI. The Sunday 4 a.m. status-only parent-notes run is gone, because the 9 a.m. run repeats its check first. Ownership guide rows for ended or duplicate jobs are marked to retire.

The rules live in the [architecture](architecture/overview.md#operational-handoffs), the [ownership guide](worker-registry/roles-and-schedules.md#current-recurring-ownership), `skills/schoology-interface/SKILL.md`, `skills/sunday-biology-parent-notes/SKILL.md` and `ai-ops/NAMES.md`.

## December 1, 2026: School Claude posts Schoology grades automatically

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
