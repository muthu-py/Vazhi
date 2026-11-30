# M08 · Task Orchestration — Module Plan

## Metadata

| Field | Value |
|---|---|
| Work item | 08 · Iteration 1 Phase I1-C |
| Module | M08 · Task Orchestration |
| Revision | Draft 0.1 |
| Plan status | Approved Draft 0.1 · Implementation authorized under I1-DEV-03 |
| Objective | Own task lifecycle and authorize safe, deterministic progression through an M06 workflow using M07 navigation proposals, M09 evidence assessments, and M10 guidance. |
| Roadmap predecessors | 01 / M06, 04 / M07, 05 / M09, and 07 / M10 accepted. |
| Planning authorization | Planning-only sequence deviation I1-DEV-02 recorded after the owner requested “draft m08” with pending predecessor status explained. |
| Implementation authorization | Owner instructed “great implement it now” on 2026-11-30 while M07/M09/M10 validation was pending. Scoped implementation sequence deviation I1-DEV-03 was recorded. M07, M09, and M10 have since been accepted; see tracker and validation reports. |

## Requirements, scope and ownership

| Requirement | Priority | Planned behavior | Verification |
|---|---:|---|---|
| FR-08.01 | P0 | Initialize a task from a supported M05 goal and the corresponding M06 workflow. | Known goal/workflow creates a task at its first step; unsupported or mismatched input is rejected. |
| FR-08.02 | P0 | Enforce at most one non-terminal task per session. | A second start is rejected while a task is active or paused; a new task is allowed after completion or cancellation. |
| FR-08.03 | P0 | Keep task state authoritative on the backend. | Only M08 transition operations produce task snapshots; invalid operations leave the supplied snapshot unchanged. |
| FR-08.04 | P0 | Enforce the task lifecycle with explicit valid states and transitions. | Every lifecycle transition and invalid state/command combination is covered. |
| FR-08.05 | P0 | Coordinate M06 workflow data, M07 navigation, M09 verification, and M10 guidance. | Public-contract tests cover advance, clarification, recovery, completion, pause/resume/cancel, and collaborator failures. |
| FR-08.06 | P0 | Advance only when M09 returns sufficient user-reported evidence and the proposed target is permitted by M06/M07. | Insufficient, uncertain, failed, mismatched, or invalid results never advance. |
| FR-08.07 | P0 | Support pause, resume, and cancellation. | Valid controls update lifecycle; invalid controls and terminal-task controls do not mutate state. |
| FR-08.08 | P0 | Reject stale task revisions and ensure retry/duplicate requests cannot cause duplicate progression. | Stale revisions and conflicting requests are rejected; identical retry semantics are enforced by session coordination. |
| FR-08.09 | P0 | Mark completion only after the final expected outcome is sufficient and M07 reports no further step. | Final success completes; all other final-step signals leave the task incomplete. |
| FR-08.10 | P0 | Permit another task after the current task completes or is cancelled. | Terminal task permits a new task; active/paused task does not. |
| FR-08.11 | P2 | Restore progress after application restarts. | Deferred; no persistence or restoration behavior in this plan. |
| NFR-02.01–02.05 | Baseline | Protect against duplicate, stale, invalid, partial, or concurrent progression. | M08 policy tests plus later session integration tests for idempotency, locking, atomic commit, and concurrency. |

### In scope

- M08-owned task and task snapshot models, lifecycle states, task commands, transition results, typed domain errors, and orchestration operations behind `public.py`.
- Deterministic coordination of M06, M07, M09, and M10 using their published contracts.
- One active-or-paused (non-terminal) task per session, with task state supplied and retained by the backend session coordination layer.
- Task revision checks at the M08 boundary. Session coordination remains responsible for interaction IDs, duplicate request records, per-session locks, atomic coordinated session commits, and expiry.
- User-reported evidence provenance and task completion acknowledgement that does not claim screen observation.

### Exclusions and ownership boundaries

- M08 alone authorizes task progression, pause/resume/cancel, and completion. M07 proposes navigation; M09 evaluates evidence; M10 renders wording. Their results do not mutate task state by themselves.
- M08 does not parse user language, classify conversational input, maintain pending clarification context, or decide which control a raw utterance means; M04 owns that routing. M08 receives typed commands and canonical evidence/report signals.
- M08 does not implement physical session storage, REST endpoints/schemas, per-session locking, interaction replay storage, session expiry, or atomic session commits; work item 10 owns those supporting behaviors. M08 returns a proposed task outcome for that integration layer to commit as part of one consistent snapshot.
- No browser state authority, external-app automation, screen inspection, raw transcript/email/message/destination retention, database, persistence, or restart restoration.
- No P1 step skipping, P2 screen-aware behavior, generalized AI, or new dependency.

## Proposed low-level design

### Task lifecycle and invariants

Proposed M08 `TaskState` values are `ACTIVE`, `PAUSED`, `COMPLETED`, and `CANCELLED`. A task is non-terminal in `ACTIVE` or `PAUSED`; a session may have no more than one non-terminal task. `COMPLETED` and `CANCELLED` are terminal and cannot advance or resume. A task starts `ACTIVE` at the first step in its pinned M06 workflow version. Pausing preserves the current step; resuming restores `ACTIVE`; cancellation terminates without claiming completion.

Proposed immutable `Task`/`TaskSnapshot` fields:

- `task_id`, `workflow_id`, and pinned `workflow_version`;
- `state`, `current_step_id`, and monotonically increasing `state_version`;
- optional `last_guidance_request` (the M10 request key, without rendered private/user content) so repeat can re-render deterministically;
- optional last assessment/decision identifiers only when needed to explain the current projection; never raw user text or external-app values.

The session snapshot owns the collection of tasks and session metadata. M08 receives the current session task projection and returns a new task/session-facing result; the session layer validates the session-level active-task invariant and commits the coordinated result atomically. M08's domain remains independent of FastAPI and storage.

### Public operations and collaboration

Proposed public operations (signatures are design-level and may be refined during approval):

```text
start_task(goal: GoalUnderstanding, workflow: WorkflowDefinition, current_tasks: ...) -> TaskResult
handle_evidence(task: TaskSnapshot, expected_state_version: int, evidence: EvidenceReport) -> TaskResult
handle_control(task: TaskSnapshot, expected_state_version: int, control: TaskControl) -> TaskResult
repeat_guidance(task: TaskSnapshot) -> GuidanceInstruction
```

The `GoalUnderstanding` input must have `MATCHED` status and a workflow ID matching the supplied/resolved M06 definition. Parameter names are checked against M06's supported list; parameter values are transient inputs and are not copied into task state or logs. The exact session input shape remains an open contract question: item 10 owns the coordinated session snapshot, while CT-04/CT-05 are M08-owned. M08 must not import session or API internals. A small M08-owned input containing the existing non-terminal task, if any, is preferred over moving session types into `shared/` without another real consumer.

For a task evidence turn:

1. Validate task/workflow identity, current step, lifecycle, and expected task revision. Resolve the task's pinned workflow via M06's public contract.
2. Ask M09 to evaluate the structured report for the current step. Only `USER_REPORTED` provenance is accepted in this MVP.
3. Map M09 result to M07's current public input contract: `SUFFICIENT` → advance-confirmed; a known failed recovery trigger → recovery-reported with the trigger; insufficient/uncertain → clarification-required. Revisit this mapping if independent upstream validation changes either contract.
4. Ask M07 for a proposal. Reject any target that is not a step or declared recovery target permitted by the pinned M06 workflow. M07 does not authorize mutation.
5. For an advance proposal, require M09 `SUFFICIENT`; for recovery, require the matching declared failed trigger; for clarification/no-action, preserve the step. A confirmed final step completes only when M09 is sufficient and M07 returns `NO_ACTION`.
6. Map the chosen action, recovery, clarification, or completion to an M10 `GuidanceRequest`, render it through M10's public function, and return the candidate task snapshot plus guidance. If any collaborator fails, return a typed failure and do not mutate/commit the input snapshot.

Pause/resume/cancel are typed controls. Repeat re-renders the stored M10 request without calling M07/M09 and without incrementing task progression. Help/simplification is passed as a typed guidance variant when the M04/session contract supports it; it never changes task state. Cancellation is a user control, not an M06 workflow recovery edge.

### Stale, duplicate and commit responsibilities

M08 compares the caller's expected task `state_version` to the supplied snapshot and rejects stale task operations before invoking collaborators. A successful task mutation increments that task revision once. Session coordination (item 10) serializes writes by session, stores interaction IDs and request fingerprints, replays an identical interaction result, rejects an interaction ID reused with different contents, checks the expected session version, and commits task/conversation/preferences/interaction metadata atomically. M08 does not implement a second idempotency cache or lock. A collaborator or commit failure preserves the last committed snapshot.

The division between M08's task revision and the session-wide state version must be finalized with item 10 before integration. Both checks may be needed because unrelated preference/conversation writes can change the session revision without changing the task revision.

### Error behavior and privacy

Expose typed M08 errors through `public.py` for unsupported goal/workflow, active-task conflict, unknown task/step, invalid lifecycle control, stale task revision, invalid collaborator decision, and collaborator contract failures. Do not leak stack traces or internal details through eventual REST mapping. A failed request returns no partially advanced task. The task keeps canonical IDs and workflow data only; raw utterances, dictated email content, destination values, credentials, OTPs, and screenshots are excluded from task state and logs. Completion wording remains an acknowledgement of the user's report.

### Proposed file placement

```text
backend/src/vazhi/modules/task_orchestration/
  __init__.py
  public.py
  models.py
  task_orchestrator.py
backend/tests/unit/modules/task_orchestration/
  test_task_orchestrator.py
backend/tests/integration/modules/
  test_task_orchestration_collaboration.py
docs/design/modules/m08-task-orchestration.md
```

Keep the business policy small and deterministic. Add an application service only if the real collaboration flow needs it; no repository, API router, persistence adapter, generic state-machine framework, or new dependency is proposed.

## Implementation and quality plan

Implementation was authorized after this plan version was approved and I1-DEV-03 recorded. The implementation and verification are complete; the steps below record the executed plan:

1. Use the accepted M07/M09 contracts during implementation; reconcile any integration incompatibility through the approved change process.
2. Write focused unit tests first for task initialization, active-task conflict, every lifecycle transition, invalid controls, normal advance, clarification, recovery, final completion, incomplete final outcome, stale task revision, collaborator failure, repeat, immutable snapshots, and prohibited raw-content retention.
3. Implement the smallest M08-owned immutable models and deterministic orchestration behind `public.py`; consume other modules only through their `public.py` contracts.
4. Add public-contract/integration tests for M06/M07/M09/M10 collaboration, including invalid or inconsistent decisions and failure without partial task mutation. Use fakes only for dependencies not yet accepted/integrated and label their evidence; test the later session commit behavior in work item 10.
5. Update M08 design notes, module catalogue, FR-08 traceability, and tracker to distinguish M08 policy from session coordination. Run backend Ruff lint/format, mypy, pytest with coverage, and applicable regression checks; record exact commands and outcomes.
6. Obtain independent review, resolve blocking findings, write implementation and validation reports, and request explicit owner acceptance before dependent work.

Acceptance requires FR-08.01–08.10 P0 behavior, all defined task-state transitions and guards covered, one non-terminal task per session, no progression without sufficient user-reported evidence and a permitted M07/M06 route, correct pause/resume/cancel/terminal behavior, safe duplicate/stale handling across M08 and session boundaries, no partial commits, no raw private content retained/logged, public-boundary compliance, applicable backend quality gates, independent validation, and explicit owner acceptance. FR-08.11 and all screen-observation behavior remain deferred.

## Risks and open decisions

1. **Predecessor validation is complete.** M07, M09, and M10 are accepted. Reconcile any issues found during M08 integration through the approved change process.
2. **Task revision versus session revision.** Decide whether M08 owns an independent task version, whether it aligns with the session state version, or whether both are needed. Item 10 must own interaction replay and coordinated commits.
3. **Session active-task input.** Choose the smallest call contract that lets M08 enforce one non-terminal task while Session owns the physical snapshot; avoid a shared contract unless an actual second consumer requires it.
4. **M04 handoff.** M04 is a later item. This plan assumes it sends typed goal/control/evidence information to M08 and does not import M08 internals. Confirm the exact request/result types during M04 planning.
5. **M10 language input.** M10 requires a language value supplied by the future session coordinator. M08 consumes its `LanguageCode` through M10's public boundary and does not read M14 storage or add a direct M08→M14 dependency.
6. **Guidance failure versus state update.** The session coordinator should commit task progression and guidance projection together. If M10 fails, no candidate progression is committed; confirm the item 10 transaction boundary before implementation.

## Human approval and revision history

| Version | Changes | Discussed with | Explicit owner approval and evidence | Date |
|---|---|---|---|---|
| Draft 0.1 | Initial M08 scope, candidate task model/lifecycle, collaborator flow, session boundary, tests, and acceptance criteria. | Owner asked to draft M08 after the pending M07/M09/M10 validation state and plan-ahead issue were explained. | Plan approved and implementation sequence deviation I1-DEV-03 authorized by owner instruction “great implement it now”. M07/M09/M10 were subsequently accepted and their validation reports are linked in the tracker. | 2026-11-30 |
