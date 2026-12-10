# System Hub

Katherine, December 5, 2026: "provide outcomes all related info and ledger under each issue for where it stands now. my own crm. I dont want to weigh down the school hub". She took Dot's advice, option 1: GitHub Issues is the one place her issues live, and a separate read-only page shows where each one stands. It replaces the task list and channels in Claude Duet as the place where issues are kept. It does not sit beside them.

## Where it lives

- **The issues** are the issues of this public repository (checked 2026-12-10), `kvond/ai-operations`. One issue is one item with an outcome to reach: a project, a fix, a setup step, a question she has to settle.
- **The page** is the open issue labelled `system hub page`. Its body is rebuilt from the issues by `tools/system-hub/render.py`. It is read only: anything typed into it is replaced at the next rebuild.
- **Pull requests** stay pull requests. An issue links to the PRs that move it; a PR is not an issue.

The page costs nothing to host. It is public because the repository is public (checked 2026-12-10), and Katherine opens it in GitHub on her phone or computer. The Teaching Hub does not read GitHub, so the System Hub is not built into it, and the School Hub stays as it is.

## What does not go here

- **Student names, emails, scores, work or anything that identifies a student.** Write "2 Ready batches, 3 rows", never who. Link to the private record instead of copying it.
- **A school run's escalation for today.** A run that stops and needs her goes in the Waiting on you tab of the Grading Checklist (Decision 2 in `docs/system-architecture.md`). Open an issue only when the problem outlasts the run, and link the tab row rather than copying it.
- **Passwords, tokens, codes, account numbers.**
- **Manuscript text.** Link the Doc.

## Writing an issue

Every AI writes an issue the same way, so the page can read it.

**Title:** the item in Katherine's plain words, as she would say it. No codes, no parentheses.

**Body:**

```markdown
### Outcome
What done looks like, in her words where she gave them, with the date she said it.

### Related
- Links: pull requests, skills, Docs, Sheets tabs, threads. No student data.

### Owner
Who moves it next: Katherine, an AI by its canonical name in ai-ops/NAMES.md, or someone else by name.

### Source
Where it came from: her message and its date, a run, a review.
```

**Labels:** one status label and one area label.

| Status label | Means |
| --- | --- |
| `status: waiting on Katherine` | It cannot move until she acts or decides. The ledger line says exactly what, where and by when. |
| `status: in progress` | An AI or person is working on it now. |
| `status: waiting on someone else` | It waits on a person or service outside her and her AIs. The ledger line names who and for what. |
| `status: not started` | Agreed, but nobody has started it. |

| Area label | Means |
| --- | --- |
| `loop 1: plan and teach` | Loop 1 of the System Map. |
| `loop 2: turn-ins and grades` | Loop 2. |
| `loop 3: maintain and improve` | Loop 3, including the AI system itself. |
| `outside school` | The book, WilmU, home and personal items. |

Done is not a label. Close the issue.

## Writing the ledger

Every change gets one comment, and the comment is one line:

```
2026-12-05 · Claude Duet · What changed, in a sentence. Now: where it stands and who moves it next.
```

- The date is the Eastern date of the change. The name is the AI's canonical name, or Katherine.
- Write a ledger line whenever the status label changes, a PR opens or merges, she answers, or a step is checked where it lands.
- Change the status label first, then write the ledger line. The ledger line is what rebuilds the page.
- Write what you saw, not what you expect. A merge is not proof that something runs (working agreement 16).
- Do not edit or delete earlier ledger lines. A correction is a new line.

## Keep a handoff, so any account can take over

Katherine, 2026-12-10: "If I run out of usuage on this account I'm going to switch to kvond12 Claude so keep working from a ledger or hand off or update of this mornings work so I can put that iin new claude when the switch is needed. This seems like a fundamental thing to do as part of operating procedures - what do you suggest?", then "approve the handoff rule".

1. **Open or update one issue when you start.** Every working session opens or updates one issue for its work when it starts, in the format above. One issue is one item: if the work already has an issue, update it, and a session's subagents write in its issue rather than opening their own.
2. **Every ledger line hands off.** Besides what changed and where it stands, the line names the open branches and pull requests and ends with "Next:" and the next step. Write lines when [Writing the ledger](#writing-the-ledger) says to.
3. **Taking over.** A Claude on another account (kvond12 Claude, for example) or any other AI starts from the newest ledger line of the issue Katherine names. Check the branches and pull requests it names on GitHub before redoing anything: write what you saw, not what you expect. Katherine pastes: "Read github.com/kvond/ai-operations AGENTS.md and follow it. Then open <issue link>, read the newest ledger line, and continue the work it names."

A scheduled school run keeps its [usage-limit handoff](../schedule/executors/README.md#usage-limit-handoff) in the Runs tab instead.

## Closing an issue

- **Completed:** close it when the outcome is seen where it lands, or when Katherine says it is done. The last ledger line says what was seen and where.
- **Not planned:** close it when she drops it, with her words and the date.
- She can reopen any issue. Reopening needs a ledger line saying why.

## Rebuilding the page

The `system-hub` GitHub Action rebuilds the page each time a ledger line is written or an issue is opened, closed or reopened. Look at the page after your change; if it does not show your ledger line within a few minutes, rebuild it yourself and check it read back:

```
python3 tools/system-hub/render.py --repo kvond/ai-operations --publish
```

Without `--publish` the script prints the page and changes nothing. It needs only the GitHub access you already have through `gh`.

Issues opened from GitHub's New issue button start from the template in `.github/ISSUE_TEMPLATE/system-hub-issue.md`.

## Moved from Claude Duet

On December 5, 2026 the open items in Claude Duet's Tasks list and channels (main chat, optimized-system, trackers), and the open items in Executive's memory, were moved here, one issue each, with the first ledger line saying where each stood. Items that Duet showed as finished were opened and closed with a ledger line, so the record survives the Claude Duet account closing; reopen any that are not done.
