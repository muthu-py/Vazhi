# M08 · Task Orchestration

The P0 implementation was accepted under Draft 0.1 and I1-DEV-03. Item 10 verifies Session integration through the REST API. [Item 10 validation](../../development/iteration-1/reports/10-session-and-rest-api-validation.md)

## Responsibility and boundary

M08 owns task lifecycle and is the only module that authorizes task progression or completion. It consumes M05 goal results, M06 workflow definitions, M07 navigation proposals, M09 user-reported evidence assessments, and M10 guidance through their `public.py` contracts. The language code travels with M10's public request contract; M08 does not import M14 directly.

`TaskOrchestrator` is a deterministic domain/application policy. It returns immutable candidate `TaskSnapshot` values; it does not store or commit them. Session coordination remains responsible for selecting the session's current task, enforcing session-level serialization, interaction replay, state-version checks, atomic snapshot commits, and expiry. M08 checks task revisions and transition invariants before returning a candidate.

Task snapshots retain canonical task/workflow/step identifiers, lifecycle state, revision, and the last static M10 guidance request for repeat. They do not retain goal parameter values, free-form user input, dictated content, screenshots, or credentials. Completion acknowledges only user-reported evidence.

## Lifecycle and progression

States are `ACTIVE`, `PAUSED`, `COMPLETED`, and `CANCELLED`. Active and paused tasks are non-terminal; completed and cancelled tasks are terminal. A start is rejected when the supplied current session task is active or paused. Session coordination must supply the actual task snapshot; the module does not own the session repository.

For evidence turns, M08 evaluates the current M06 step with M09, maps the result to M07's typed signal, validates the proposed transition against the workflow, renders the next action/clarification/recovery/completion with M10, and returns the new task snapshot. Insufficient or uncertain evidence preserves the current step. Recovery requires a matching declared trigger and path. Completion requires sufficient evidence for the final step and M07 `NO_ACTION`. Collaborator errors produce no candidate state mutation.

Pause, resume, and cancel are typed controls. Repeat and resume can render the last actionable M10 request in the current language. Help renders its simplified variant. Insufficient or uncertain feedback preserves that last actionable request. These controls keep the current step. M08 rejects stale task revisions and invalid lifecycle operations. Session owns interaction replay and concurrent request control.

## Public module surface

- `TaskOrchestrator.start_task(goal, active_task, language)` resolves the supported workflow and returns the first instruction plus a new active snapshot.
- `TaskOrchestrator.handle_evidence(task, expected_state_version, evidence, language)` returns a validated candidate snapshot and its guidance/assessment.
- `TaskOrchestrator.handle_control(task, expected_state_version, control, language)` applies pause/resume/cancel or repeats/simplifies current guidance.
- `TaskOrchestrator.recovery_trigger_ids(task)` returns declared recovery options for the active step. Reports still need M09 evaluation and M08 authorization.
- `TaskSnapshot`, `TaskResult`, `TaskState`, controls, `LanguageCode` (re-exported from M10's contract for callers), and typed domain errors are exposed from `public.py`.

No REST endpoint, persistence, session repository, new dependency, restart restoration (FR-08.11), step skipping, or screen observation is included.

## Verification status

Ruff lint, Ruff formatting, mypy, the focused M08 suite, and the full backend regression suite passed. Independent review verified the Session integration, including stale and duplicate handling, recovery reports, and atomic commits. [M08 implementation report](../../development/iteration-1/reports/08-m08-implementation.md) · [Item 10 validation](../../development/iteration-1/reports/10-session-and-rest-api-validation.md)
