# M08 · Task Orchestration

**Status:** P0 implementation accepted under approved Draft 0.1 and sequence deviation I1-DEV-03 after automated verification and independent validation. Session integration is work item 10.

## Responsibility and boundary

M08 owns task lifecycle and is the only module that authorizes task progression or completion. It consumes M05 goal results, M06 workflow definitions, M07 navigation proposals, M09 user-reported evidence assessments, and M10 guidance through their `public.py` contracts. The language code travels with M10's public request contract; M08 does not import M14 directly.

`TaskOrchestrator` is a deterministic domain/application policy. It returns immutable candidate `TaskSnapshot` values; it does not store or commit them. Session coordination remains responsible for selecting the session's current task, enforcing session-level serialization, interaction replay, state-version checks, atomic snapshot commits, and expiry. M08 checks task revisions and transition invariants before returning a candidate.

Task snapshots retain canonical task/workflow/step identifiers, lifecycle state, revision, and the last static M10 guidance request for repeat. They do not retain goal parameter values, free-form user input, dictated content, screenshots, or credentials. Completion acknowledges only user-reported evidence.

## Lifecycle and progression

States are `ACTIVE`, `PAUSED`, `COMPLETED`, and `CANCELLED`. Active and paused tasks are non-terminal; completed and cancelled tasks are terminal. A start is rejected when the supplied current session task is active or paused. Session coordination must supply the actual task snapshot; the module does not own the session repository.

For evidence turns, M08 evaluates the current M06 step with M09, maps the result to M07's typed signal, validates the proposed transition against the workflow, renders the next action/clarification/recovery/completion with M10, and returns the new task snapshot. Insufficient or uncertain evidence preserves the current step. Recovery requires a matching declared trigger and path. Completion requires sufficient evidence for the final step and M07 `NO_ACTION`. Collaborator errors produce no candidate state mutation.

Pause, resume, and cancel are typed controls. Repeat re-renders the last M10 request; help requests its simplified variant. They do not advance task progress. Stale task revisions and invalid lifecycle operations are rejected. Identical interaction replay and concurrent request control are session responsibilities.

## Public module surface

- `TaskOrchestrator.start_task(goal, active_task, language)` resolves the supported workflow and returns the first instruction plus a new active snapshot.
- `TaskOrchestrator.handle_evidence(task, expected_state_version, evidence, language)` returns a validated candidate snapshot and its guidance/assessment.
- `TaskOrchestrator.handle_control(task, expected_state_version, control, language)` applies pause/resume/cancel or repeats/simplifies current guidance.
- `TaskSnapshot`, `TaskResult`, `TaskState`, controls, `LanguageCode` (re-exported from M10's contract for callers), and typed domain errors are exposed from `public.py`.

No REST endpoint, persistence, session repository, new dependency, restart restoration (FR-08.11), step skipping, or screen observation is included.

## Verification status

Ruff lint, Ruff format check, mypy, the focused M08 suite, and the full backend regression suite pass. An independent review found no Critical or High findings, and the owner accepted M08. See the [implementation report](../../development/iteration-1/reports/08-m08-implementation.md) and [independent validation report](../../development/iteration-1/reports/08-m08-validation.md). Session-backed replay, concurrency, and commit integration remain work item 10.
