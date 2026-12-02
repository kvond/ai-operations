# School system architecture

Permanent, provider-neutral routes. This map is not a live health check or a work list. Specific lessons, assignments, students and run outcomes belong in existing private work records or dated audit observations, not the architecture.

## System map

```mermaid
flowchart TB
  github["GitHub main: procedures, skills and this map"]
  plan["Plan and prepare lessons from the Agenda"]
  biology["Biology: HTML Lesson Host"]
  slide_courses["Forensics and Anatomy: slide decks"]
  dates["School Claude: Agenda updates and Agenda-to-Schoology"]
  html_intake["Biology intake: saved Lesson Host answers"]
  slide_intake["Forensics and Anatomy intake: Schoology turn-ins"]
  process["Shared feedback, completion scores and filing"]
  print["Print, hand back and collect"]
  scans["Upload returned work to school Drive SCANS"]
  home["Home laptop: Dot marks the batch Ready and opens School Claude"]
  school["School Claude imports Ready batches"]
  school_alt["School computer: Katherine gives School Claude the prompt (alternative)"]
  schoology["Schoology: grades, assignments and due dates"]
  ic_sync["Infinite Campus: filled by the Schoology sync"]
  parent["Sunday Biology Parent Notes"]
  receipts["Receipts: Grading Checklist record and Hub School Work view"]
  improve["Maintain and improve through reviewed GitHub changes"]
  github -->|"current procedures"| plan
  dates -->|"current Agenda"| plan
  plan -->|"Biology lessons"| biology
  plan -->|"Forensics and Anatomy lessons"| slide_courses
  biology -->|"saved answers"| html_intake
  slide_courses -->|"Schoology turn-ins"| slide_intake
  html_intake -->|"verified grade-ready work"| process
  slide_intake -->|"verified work"| process
  process -->|"new print packet"| print
  print -->|"returned work"| scans
  scans -->|"matched to the original"| process
  process -->|"eligible scores"| home
  home -->|"opens through Desktop Commander"| school
  home -->|"only if the home route is blocked"| school_alt
  school -->|"import, then reopen"| schoology
  school_alt -->|"same import steps"| schoology
  dates -->|"apply and read back"| schoology
  schoology -->|"district sync"| ic_sync
  schoology -->|"current grades"| parent
  school -->|"Posted or held"| receipts
  process -->|"sweep and feedback receipts"| receipts
  parent -->|"posted or held notes"| receipts
  receipts -->|"actual results"| improve
  improve -->|"reviewed changes"| github
  classDef home_device fill:#e0e7ff,stroke:#4338ca,color:#312e81;
  classDef school_device fill:#d1fae5,stroke:#047857,color:#064e3b;
  class plan,dates,html_intake,slide_intake,process,home,school,parent home_device;
  class school_alt school_device;
```

Blue: the home laptop, where Dot works and opens School Claude through Desktop Commander. Green: the school computer, the alternative.

## My actions

None newly required for routine work\. Print and hand back verified new packets, collect returned work and upload the scans to the restricted school Drive SCANS folder\. Tell School Claude your Agenda changes\. Review posted grades in Schoology when you choose\. Agents own every routine handoff; you are asked only about a genuine identity, access, authorization or teaching decision\. If the home laptop is off, you can give School Claude the Import CSV prompt at the school computer\.

## Who does each step

Each step’s writer, timing, access, governing skill and completion check is in the [Operating map](https://github.com/kvond/optimized-system/blob/main/OPERATING_MAP.md), the one step list. This page draws how the work moves and defines the two handoffs below.

## Operational handoffs

Read these routes before coordinating across accounts. They are procedure references, not dated live observations, a dispatch API, or permission to change a saved task. Verify the actual owner, source, authorization and receipt at runtime; do not claim unverified handoffs ran.

### Home laptop: Dot opens School Claude through Desktop Commander

Route ID: `school_claude_handoff` · Runtime: **unverified**

| Boundary | Contract |
| --- | --- |
| Trigger | After its morning intake sweep, Dot checks the CSV and marks the batch Ready in the private Grading Checklist, then uses Desktop Commander on Katherine’s home laptop to open School Claude and give it the Schoology: Import CSV prompt\. This runs on Dot’s schedule; there is no separate import schedule\. No Ready batch means School Claude is not opened for grades\. |
| Source | The Ready row in the Grading Checklist and the matching tab of the canonical Schoology CSV Upload\. |
| Sender | Dot on the HOME LAPTOP, using Desktop Commander to open Chrome in the Red Clay profile and start School Claude\. |
| Receiver | School Claude in that signed\-in Red Clay Chrome profile, the only Schoology writer\. Desktop Commander only opens it; it never enters grades\. |
| Pickup | One route: Dot opens School Claude right after marking the batch Ready\. The Ready row stays the record: School Claude marks it Posted or leaves it Ready with the reason, and it imports only fills and increases, so a repeat run never posts twice\. Alternative when the home laptop is off or the route is blocked: Katherine, at the school computer, gives the same prompt to the Claude extension\. No scheduled School Claude pickup and no second queue\. |
| Receipt | School Claude writes the result in the same Checklist row: section, assignment, batch version, posting time \(Eastern\), rows posted and held, and each hold reason\. Posted only after reopening the gradebook and reading back every change\. A Ready batch, a pasted prompt or an open tab is not a posting\. |
| Hold / recovery | A failed check or an uncertain save leaves the batch Ready with the reason; the next run reads the gradebook before any retry\. If Dot cannot open School Claude \(laptop asleep, Red Clay profile signed out, extension not answering\), the batch stays Ready and the Morning School Brief names it, so Katherine can use the school\-computer alternative\. |
| Teacher action | None\. Katherine reviews posted grades in Schoology afterward\. The school\-computer alternative is only for a blocked home route\. |
| Verified working when | Dot has opened School Claude through Desktop Commander and handed it the prompt with no teacher step, and that run has posted a Ready batch, read it back and marked it Posted\. |

Steps:

1. Dot’s intake sweep stages verified scores in Schoology CSV Upload, generates the section CSV and checks it against the verified rows\.
2. Dot marks the batch Ready in the Grading Checklist with one section, one existing assignment, the batch version or cutoff and the CSV link\.
3. Dot uses Desktop Commander on the home laptop to open Chrome in the Red Clay profile, opens School Claude and gives it the Schoology: Import CSV prompt\.
4. School Claude compares each score with the saved grade, imports only fills and increases, checks the preview, confirms a routine batch that passes every check, and reopens the gradebook\.
5. School Claude marks the batch Posted with time and counts, or leaves it Ready with the exact hold reason\. Infinite Campus fills from the Schoology sync\.

- [Intake, CSV staging and import procedure](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)
- [Schoology: Import CSV prompt](https://github.com/kvond/school-skills/blob/main/prompts/school-ai-workflow/schoology-import-csv.md)
- [Ownership guide: School Claude session opened by Dot](https://github.com/kvond/ai-operations/blob/main/ai-ops/worker-registry/roles-and-schedules.md#current-recurring-ownership)
- [Hub writer boundary](https://github.com/kvond/school-workflow-hub/blob/main/AGENTS.md)

### Uploaded returned student work to processing

Route ID: `returned_scan_intake` · Runtime: **unverified**

| Boundary | Contract |
| --- | --- |
| Trigger | Katherine uploads returned paper scans to the restricted school Drive SCANS folder\. Dot’s next weekday intake sweep finds new files and versions since its last verified cutoff\. The upload is the only teacher step; nobody sends a message\. A folder listing or changed timestamp alone is not eligible work\. |
| Source | Existing school Drive SCANS, enrolled roster, original submitted work, issued Revision Paper and actual assignment; private source bindings resolved in the authorized school workspace\. |
| Sender | Katherine: print, hand back, collect, scan and upload\. |
| Receiver | Dot registers, matches, applies the approved revision or extra\-credit rule, files and updates growth evidence\. Score changes continue through school\_claude\_handoff\. |
| Pickup | Dot’s existing weekday intake sweep reads SCANS as its own source\. There is no upload\-time trigger, so processing starts at the next sweep\. No second watcher or schedule\. |
| Receipt | Existing Checklist and Submission audit: scan receipt/file version, received date, matched identity and lesson, processing and filing readback, separate grade target and credit basis, supported growth outputs, and linked Ready/posted receipt where applicable\. The Hub receives only its approved projection; uploaded is not processed or posted\. |
| Hold / recovery | Unknown or unreadable identity, missing original, unverified scoring target, inaccessible SCANS or uncertain save must be recorded with exact next check\. Continue independently verified scans\. No invented zero, duplicate credit, new student\-data store or repeated processing\. |
| Teacher action | Upload the scans\. Katherine is asked only about a page that cannot be matched to a student\. |
| Verified working when | One real uploaded scan has been registered by the next sweep, filed and read back, and any score change has posted through school\_claude\_handoff\. |

Steps:

1. Register each new file/version and received date in the existing private Checklist\. Match student, section, lesson/cycle, original response and allowed returned page type; preserve originals and hold only ambiguous or unreadable pages\.
2. Reconcile duplicate pages and prior credit\. Apply the already\-approved assignment\-specific revision, extra\-credit or writing rule and exact grade target\. Do not invent a generic score or count a scan twice\.
3. File once in the existing approved student location and reopen; compare the original with the returned work to produce supported Growth of Concepts / Growth of Writing and update class evidence, Checklist links and any new print\-ready packet\.
4. For eligible score changes, stage and check the actual CSV and the exact separate Schoology target, then mark the batch Ready; Dot opens School Claude to post it \(school\_claude\_handoff\)\. Record verified and held outputs in the sweep receipt\.

Next route: `school_claude_handoff`.

- [Returned\-paper workflow and growth](https://github.com/kvond/ai-operations/blob/main/ai-ops/workflow-contracts/school-operations-runbook.md)
- [Intake and CSV staging](https://github.com/kvond/school-skills/blob/main/skills/scheduled-school-work/SKILL.md#schoology-submission-intake-and-csv-staging)
- [Student feedback skill](https://github.com/kvond/school-skills/blob/main/skills/student-feedback/SKILL.md)
- [Whole\-class evidence](https://github.com/kvond/school-skills/blob/main/skills/whole-class-records-and-teaching-notes/SKILL.md)
- [Hub returned work map](https://github.com/kvond/school-workflow-hub/blob/main/docs/SCHOOL_SYSTEM_MAP.md#returned-scan-revision-or-extra-credit-filing-and-growth)

Lookup from the repository root: `python3 ai-ops/runtime/architecture_map.py --handoff school_claude_handoff` or `--handoff returned_scan_intake`. Any AI with GitHub read access can read the same `handoffs` array in [system-state.json](system-state.json). This lookup does not execute anything.

## Documented and verified

Everything above is documented procedure. A route counts as working automation only after its own run receipts meet the check below; a merged change, a saved task or a passing test does not.

| Route | Working automation verified? | Verified working when |
| --- | --- | --- |
| `school_claude_handoff` | No: runtime unverified | Dot has opened School Claude through Desktop Commander and handed it the prompt with no teacher step, and that run has posted a Ready batch, read it back and marked it Posted\. |
| `returned_scan_intake` | No: runtime unverified | One real uploaded scan has been registered by the next sweep, filed and read back, and any score change has posted through school\_claude\_handoff\. |

Actual work, readiness and results stay in the private Grading Checklist and Hub School Work.

Historical audit observations are retained unchanged in [system-state.json](system-state.json) under nodes and dependencies. Read them separately with `python3 ai-ops/runtime/architecture_map.py --observations`. Their timestamp is not the date of this architecture and does not certify live execution.

## Update the same architecture

The machine-readable topology and handoffs are in [system-state.json](system-state.json). The [renderer](../runtime/architecture_map.py) and [tests](../runtime/tests/test_architecture_map.py) generate and check this view. Use the reviewed PR process; do not change individual assignments here.

CI uses `--check-render` to compare the document to validated data without consulting the clock. Use `--check` before relying on operational evidence: it rejects snapshots more than 24 hours old or dated in the future. Do not refresh timestamps without evidence.

Read [current decisions](../DECISIONS.md), [current skills](https://github.com/kvond/optimized-system/blob/main/SKILLS.md), [ownership guide](../worker-registry/roles-and-schedules.md) and [review/merge policy](../review-and-merge.md). GitHub is the procedure source, not a second posting log or runtime dispatcher. Existing source privacy, authorization, sole writer, schedule and native readback requirements remain unchanged.
