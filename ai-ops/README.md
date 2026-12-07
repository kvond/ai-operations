# Provider-neutral AI operations

Historical (October 14, 2026): first released in `kvond/optimized-system` (renamed from answerable-skills; now retired, see [AGENTS.md](../AGENTS.md)) and copied to this repository on 2026-12-02. Start current work from [AGENTS.md](../AGENTS.md). PR 9 is merged to canonical `main`; the stable checkout adopted it and the local router skill is installed from that source. Independent readback verified installation and the canonical catalog operation. Existing consumers of older checkouts stay intact.

Start with the [current handoff](HANDOFF.md), [account and executor map](account-map/current.md), [22 workflow definitions](workflow-contracts/INDEX.md) (the October 20 catalog; none is one of the 14 current school jobs in [schedule/school-schedule.json](../schedule/school-schedule.json)), and [dated acceptance/release note](reports/overnight-integration-2026-10-14.md). The canonical editable plan and role-map destination resolve privately through `private:canonical-overnight-plan-20261014`; this repository is the reusable source layer, not a second live checklist.

| Layer | Present source and acceptance limit |
| --- | --- |
| Contracts | Twenty-two definitions, all passing `ai-ops/runtime/workflow_contract.py` (checked 2026-12-07), preserve school, book, higher-ed, photo, personal, AI-operations and technical requirements. Definitions do not prove execution or native attachment availability. |
| Routing | [Router skill](../skills/ai-operations-router/SKILL.md), rules and runtime support evidence-gated selection, questions, resumption and reference-only handoffs. The local skill is installed and its canonical references were independently checked; it does not start a new worker. |
| Execution | The [local bridge](runbooks/workflow-executor.md) supports only catalog validation through the existing encrypted runtime and receipts. On October 14 the versioned canonical contract completed all 21 definitions then in the catalog with saved result/receipt readback and identical-request reuse; independent review confirmed the exact stored hashes. |
| School read package | [Bounded invocations](runbooks/school-repetitive-execution.md) and a real home-Codex connector read are available. School Claude and school-computer execution remain unverified. |
| Schedules | The [ownership guide](worker-registry/roles-and-schedules.md) references the single private 102-record inventory. Existing school owners remain in place; no migration follows from source publication. |

[Runtime instructions](runtime/README.md) cover the existing deterministic tools. Raw history, private bindings, account identifiers, student/manuscript content, databases and execution evidence remain outside Git. Canonical domain artifacts remain in their existing authorized systems. The October 14 decision against further export downloads supersedes older acquisition instructions; preserve already acquired material.
