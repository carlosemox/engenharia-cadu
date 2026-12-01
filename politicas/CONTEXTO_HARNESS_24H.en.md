# Per-task context and continuous harness preparation

Version 3.2.0 · 2026-12-01 · [Português](CONTEXTO_HARNESS_24H.md) · [Español](CONTEXTO_HARNESS_24H.es.md)

Apply to every command. Reduce rediscovery, repetition and errors per accepted delivery. Every stage prepares the project for the next execution. An authorized 24-hour duration is a ceiling, not a requirement to stay busy or a guarantee of perfection. Preparing context does not start or demonstrate a persistent service.

## One workflow

`RECOVER → SELECT → CONTRACT → EXECUTE → VERIFY → RECORD DELTA → NEXT NODE`

1. Recover intent, existing authorization, index, state and queue. Confirm the observed host: native Windows, WSL, container or remote. Reuse valid decisions; ask only for missing information that changes the action. A new session does not require rediscovering the entire project.
2. Select an eligible task by dependencies and acceptance criteria. Pin the method SHA, relevant sources, writable resources and limits. An isolated request remains isolated. Analysis, interviews and research prepare the harness without starting code execution.
3. Give the executor a small packet: objective, requirement, acceptance, authority, state, relevant decisions and references. Libraries, full logs and history remain recoverable outside initial context.
4. Execute, observe and verify the smallest useful increment. Fix evidence-supported causes; label uncertain hypotheses. A model result is not acceptance. Apply review proportionate to risk.
5. Record only the delta, evidence, observed consumption and next task in the canonical queue. Update documents affected by the work. Continue eligible authorized work without another pasted command; blockers stop dependents. Completion of scope ends the mission.

## Documentation with one responsible source

| Role | Content and recovery |
| --- | --- |
| Short index / AGENTS | Locations of profile, requirements, architecture, tasks, decisions and evidence; working commands. |
| Product | Brief, PRD, journeys and acceptance IDs; retrieve task-specific requirements. |
| Architecture | Relevant TRD, contracts, boundaries and ADRs; inspect callers and shared effects. |
| State | Current outcome, HEAD, local changes, blockers and next action; no transcript. |
| Task and authority | Verifiable objective, files/resources, dependencies, allowed operations, owner, limits and review. |
| Checkpoint | Delta, evidence, resources, uncertain external effects and remaining limits. |
| Evidence / learning | Full private logs; summary with command, outcome, version and reference. Candidate lessons require evidence, scope and invalidation conditions. |

Map existing equivalent documents. One source can serve multiple roles; do not duplicate PRD, state, database or queue. [harness-stages.json](../orquestracao/harness-stages.json) specifies each P00–P30 handoff; it is not another queue or a requirement to run every stage sequentially.

## Context and efficiency

- Stable layer: method instructions/revision, read once while valid in the session. Project layer: index and current decisions. Dynamic layer: task and delta. Details: excerpts/files on demand. Every new worker receives sufficient instructions; shared memory/cache is not assumed.
- Search names, symbols and references before reading entire files. Inspect consumers/contracts as risk requires. Prefer canonical sources and current evidence; reconcile material conflicts.
- The preparer starts with an adjustable **24,000-byte** target. Bytes are not billed tokens; the cap covers the generated packet, not the entire model context. Overflow requires a smaller task, selected ranges or a justified larger cap. Never silently truncate requirements, errors or acceptance criteria.
- Reuse requires source hashes, HEAD, Git status and decision validity. Snapshots cover selected files and Git status, not the entire checkout, database or service. Changes to selected content invalidate a packet even without a commit.
- Concise reports link full logs. Scripts perform search, parsing, checks and waiting without LLM calls for polling. An empty queue waits for events or bounded backoff; no AI call just to announce idle state.
- Measure input/output/cache/cost using client semantics, including review, failures, preparation and recovery. Missing = null/NOT_OBSERVED. P24 compares baseline/candidate with the same acceptance criteria. Fewer bytes demonstrate a smaller packet, not monetary savings.

## Deterministic preparer

`scripts/prepare_harness.py` requires Python 3.10+ and Git. It does not execute project commands, call models, install hooks, schedule tasks or create a queue. Review the script at the pinned method revision. Adapt [HARNESS_CONTEXT.example.json](../templates/HARNESS_CONTEXT.example.json) to observed project paths; its placeholder SHA keeps the example inactive. Limits are proposed settings requiring mission validation.

Before querying Git status, the preparer rejects effective `filter.*.clean` and `filter.*.process` configuration because status can execute filters. Do not remove project configuration to bypass the block; use an isolated, reviewed copy. The host and checkout must remain stable during reading.

```text
python scripts/prepare_harness.py --project "ACTUAL_PROJECT_ROOT" --config "docs/harness-context.json" --check
python scripts/prepare_harness.py --project "ACTUAL_PROJECT_ROOT" --config "docs/harness-context.json" --out "NEW_PRIVATE_DIRECTORY_OUTSIDE_PROJECT"
python scripts/prepare_harness.py --project "ACTUAL_PROJECT_ROOT" --config "docs/harness-context.json" --verify "PRIVATE_PACKET_DIRECTORY"
```

Run from the method checkout. `--check` reads and prints metadata; `--out` writes a new directory outside the project; `--verify` compares packet/current sources without writing. Outputs: `context.md`, `snapshot.json`, `preflight.json`. Existing files are never overwritten. The private parent directory must exist. Protect Windows ACLs; Unix permissions do not replace ACLs or encryption.

Select explicit UTF-8 files with `roles`, `delivery: inline|reference` and optional `lines: [start,end]`. Index, state, task, authority and relevant decisions must be inline; one file may serve multiple roles. If no prior decision exists, record that in the document. References retain whole-file hashes. Absolute paths, traversal, symlinks, common credential files and known secret patterns are rejected. Filtering is partial: the coordinator must review the packet and keep private project data private. Never publish customer packets in this central repository.

Errors or changes during reading block generation. A hash is neither a signature nor a lock: use an isolated snapshot or a window without writers while building, verifying and delivering. The runner must enforce actual exclusion. Regenerate into a new directory after an authorized change. The consumer receives the validated packet and stage procedure at the pinned revision, not the whole library.

## 24-hour readiness

Reports always retain `runtime_status=NOT_VERIFIED` and `execution_status=NOT_STARTED`: this preparer neither queries nor starts external runners. Receipts can be `REFERENCED` or `MISSING`; a file's presence does not prove truthful or current content.

Before P17 activates a mission, its controller verifies current evidence for the same host, version, project and profile:

| Control | Required evidence |
| --- | --- |
| Host and adapter/auth | Persistence, authenticated client availability and noninteractive execution/recovery; already authorized access mode, no secret in the packet. |
| Isolation | Bounded workspace/permissions; separate shared resources, data and production. |
| Queue/ownership | One existing queue, atomic claims, lease/heartbeat and fencing or demonstrated termination of the prior writer. |
| Stop and recovery | Effective pause before new effects; crash/restart recovers state and deadline without duplicate work. |
| Budget | Absolute deadline and enforced task/attempt/consumption limits. Paid API requires an applicable financial ceiling; duration is not a cost cap. |
| Review | Acceptance and candidate evidence; risk-appropriate reviewer; executor cannot redefine approval. |
| External effects | Intent record, ID/idempotency and reconciliation of uncertain outcomes before retry. |
| Backup | Relevant coverage and restoration; a checkpoint is not a database/secrets backup. |

Proposed first-profile defaults: one writer, run up to 86,400 seconds, task up to 1,800 seconds, checkpoint within 300 seconds, at most three attempts and a block after two without progress. These conservative limits are adjustable within the contract; the preparer only checks consistency and the runner must enforce them. Recovery neither extends deadlines nor replenishes budgets. Repeated failure requires a new hypothesis or a blocker, not an infinite loop.

Reuse the observed MIKE supervisor/existing runner. Do not start a second scheduler, copy a LaunchAgent to Windows or create a parallel executor. Existing authorization remains valid within scope; do not request ritual approvals again. Missing credentials, payment or material decisions require specific intervention. Application/VPS adoption must happen in their own environment; a central-repository change does not demonstrate rollout.

## Checkpoint and acceptance

Use [HARNESS_CHECKPOINT.md](../templates/HARNESS_CHECKPOINT.md) as a field map, preserving an equivalent project format: identity/revision, objective/acceptance, delta, packet hash/sources, evidence, owners/resources, external effects, original deadline/remaining budgets, next action, stop state and observed consumption. Persist atomically at verified deliveries, before external effects and executor changes. The runner enforces the checkpoint interval. Preserve the previous valid checkpoint until replacement succeeds.

Preparation acceptance: sufficient traceable sources, intact bounded packet, defined next nodes/records, explicit runtime gaps and proportionate checks. Execution quality also depends on product acceptance and project tests/review. This policy does not guarantee perfect results or an observed 24-hour run.

[Common contract](CONTRATO_COMUM.md) · [Context](CONTEXTO_E_MEMORIA.md) · [Efficiency](ECONOMIA_ASTRA.md) · [P17](../p/P17.md) · [P18](../p/P18.md) · [P30](../i18n/P30.en.md)
