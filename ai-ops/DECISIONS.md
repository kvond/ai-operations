# Decisions

This file is the one record of Katherine's decisions about how the system works. Read it before you change a rule, a skill or a workflow. Add each new decision here through a pull request, newest first, with the date, Katherine's choice in her words, what it means, and where the rule now lives.

Slack is not a record of decisions. Older decisions are in `ai-ops/decision-log/` (history only) and in the dated sections of `ai-ops/HANDOFF.md`; where they disagree with an entry here, this file wins.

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

## December 1, 2026: Desktop Commander opens School Claude; School Claude writes the Agenda; redundant checks removed

Katherine, later on December 1: "should be able to run desktop commander on this one and open up the school Claude ... It's always going to be with desktop commander if it's on the home computer. I can do it from the school computer, but I have to upload it to Claude extension, which is okay as an alternative." And: "School Claude might be the best agenda writer because I can connect it right to the agenda." And: "take out redundant checks that don't need to happen."

Earlier the same day she asked "school claude has a scheduled weekdays at 2:15 pm - do you want that?", and her audit request asked that "Desktop Commander initiates the handoff from my home laptop to School Claude" and that the system "does not require me to coordinate routine AI handoffs."

What it means:

1. **Grades.** After its morning sweep marks a batch Ready in the Grading Checklist, Dot uses Desktop Commander on the home laptop to open School Claude in the Red Clay Chrome profile and give it the [Schoology: Import CSV](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/schoology-import-csv.md) prompt. School Claude imports, reads the gradebook back and marks the batch Posted, or leaves it Ready with the reason. Desktop Commander only opens School Claude; it never enters grades. At the school computer, Katherine can give the same prompt to the extension herself. There is no School Claude schedule and no second queue. On December 1, Desktop Commander opened the Red Clay Chrome profile on the home laptop at signed-in Schoology, opened the School Claude panel, and School Claude carried out a typed test prompt. A grade import through this route is not yet tested.
2. **Agenda.** School Claude is the only AI that writes the Agenda; Dot reads it. Katherine's own Save on the Hub Lessons page stays hers. The daily Agenda-to-Schoology check runs in the session Dot opens, so it needs no separate nightly schedule.
3. **The weekday 2:15 p.m. School Claude task** is not a grade pickup. When the Lesson Host's own Cycle 09 dismissal timer is switched on, turn off that task's feedback drafting.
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
