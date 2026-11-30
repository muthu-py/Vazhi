# M07 · Navigation Intelligence — Module Plan

## Metadata

| Field | Value |
|---|---|
| Work item | 04 · Iteration 1 Phase I1-B |
| Module | M07 · Navigation Intelligence |
| Revision | Draft 0.1 |
| Plan status | Approved Draft 0.1 |
| Objective | Make deterministic, validated navigation proposals from an M06 workflow and caller-supplied task/report context. |
| Predecessors | M06 and M05 accepted (items 01–02). M14 remains in validation; owner explicitly authorized M07 to proceed before M14 acceptance on 2026-11-30. |
| Implementation authorization | Granted by the project owner's explicit instruction “great, implement it” after review of Draft 0.1. |

## Requirements and scope

| Requirement | Priority | Planned behavior | Verification |
|---|---:|---|---|
| FR-07.01 | P0 | Propose the next valid action from the supplied workflow and current step/context. | Normal next step, recovery, clarification, and terminal-step cases. |
| FR-07.02 | P0 | Use deterministic rules only. | Same valid input always produces the same decision. |
| FR-07.03 | P0 | Propose clarification when the supplied report/context cannot safely select an action. | Missing, uncertain, and unrecognized signals do not advance. |
| FR-07.04 | P0 | Select only a declared recovery path matching the current step and reported trigger. | Matching recovery and unknown/wrong-source trigger cases. |
| FR-07.06 | P0 | Reject invalid workflow/task context and never invent a step or recovery target. | Unknown current step, mismatched workflow context, invalid trigger/action cases. |
| FR-07.05 | P1 | Step skipping is excluded from this P0 implementation; revisit only after P0 is stable and evidence/priority rules are approved. | No skip proposal can be emitted by P0 behavior. |
| FR-07.07–07.08 | P2 | Screen-aware and hybrid AI navigation remain deferred. | Not applicable to this work item. |

The module is a pure backend decision policy. It reads the accepted M06 public workflow model and explicit input values; it performs no I/O, session lookup, task mutation, external-app control, screen observation, or evidence sufficiency evaluation. M08 alone authorizes and commits task progression. M09 owns evaluation of reported evidence.

## Proposed low-level design

### Input contract decision for owner review

The approved documents do not define the exact task snapshot or M09 result fields yet. To keep M07 independently implementable and avoid coupling it to future private internals, this plan proposes an M07-owned immutable input model:

- `NavigationContext`: an M06 `WorkflowDefinition`, a `current_step_id`, and a typed caller signal.
- `NavigationSignal`: `ADVANCE_CONFIRMED`, `CLARIFICATION_REQUIRED`, or `RECOVERY_REPORTED` with an optional `trigger_id` for the recovery case.
- The caller supplies `ADVANCE_CONFIRMED` only after its verification policy accepts the current outcome; M07 does not assess user text or evidence provenance.
- On `RECOVERY_REPORTED`, M07 matches `trigger_id` only against a recovery path whose `from_step_id` is the current step. Missing or unknown matches produce clarification; they never yield an invented target.

This keeps the M07 policy independent from M08/M09 Python imports. M08 can later map its approved task snapshot and M09 result through M07's public contract. **This input shape and the exact clarification/rejection errors are owner-review decisions in Draft 0.1.** If the owner wants M07 to consume an M09-owned result directly instead, that contract must be agreed with M09 before implementation.

### Decisions and public contract

Expose M07-owned models and a pure `decide_navigation(context: NavigationContext) -> NavigationDecision` operation only through `backend/src/vazhi/modules/navigation/public.py`.

`NavigationDecision` proposes one of:

- `ADVANCE` with the next step ID in the declared M06 order;
- `RECOVER` with a declared recovery target;
- `CLARIFY` when the signal is incomplete, uncertain, or unmatched;
- `NO_ACTION` at a confirmed completion step, leaving completion authorization to M08.

Invalid structural context (including an unknown current step) raises a typed M07 domain error. No decision mutates the workflow or task. M07 imports M06 models only through `workflow_definition.public`; it has no FastAPI, persistence, logging, M08, or M09 dependency.

### Proposed file placement

```text
backend/src/vazhi/modules/navigation/
  __init__.py
  public.py
  models.py
  navigation_engine.py
backend/tests/unit/modules/navigation/
  test_navigation_engine.py
docs/design/modules/m07-navigation-intelligence.md
```

Use immutable dataclasses/enums and a small policy function; no new dependency or application/service layer is needed for this pure decision capability.

## Implementation and quality plan

After explicit approval of Draft 0.1:

1. Add focused unit tests for ordered advance, confirmed final step, clarification signals, valid recovery, unknown/wrong-source recovery trigger, and invalid current-step context; establish failures before implementation.
2. Implement the minimal M07-owned immutable contract and deterministic policy. Export the consumed surface through `public.py`.
3. Add module design documentation and update the module catalogue/traceability only to reflect actual M07 implementation status; do not change M08 authority or claim integration that does not exist.
4. Run applicable backend quality gates from `docs/testing/quality-gates.md` (Ruff, mypy, pytest with coverage, and existing backend regression checks) after final edits. Record exact commands/results in an implementation report.
5. Obtain independent review, resolve blocking findings, prepare a validation report, and request explicit owner acceptance. M08 and later consumers remain gated on M07 acceptance.

Acceptance requires FR-07 P0 behavior covered, deterministic decisions, no invalid/unlisted target, no task mutation, public-boundary compliance, passing applicable checks, independent validation, and explicit owner acceptance. P1/P2 behavior is not part of P0 acceptance.

## Risks and open decisions

1. **Input signal contract:** Draft 0.1 proposes an M07-owned signal adapter so M07 can precede M09/M08. Approve this contract or specify the preferred M09-to-M07 contract before implementation.
2. **Out-of-sequence work:** M14 remains in validation. The owner authorized M07 to proceed before M14 acceptance; this does not change M14's status or authorize dependent phase progression.
3. **Completion semantics:** M07 returns `NO_ACTION` at a confirmed final step. M08 remains solely responsible for authorizing completion. Confirm this distinction in plan approval.

## Human approval and revision history

| Version | Changes | Discussed with | Explicit owner approval and evidence | Date |
|---|---|---|---|---|
| Draft 0.1 | Initial M07 scope, proposed input/output contract, tests, and acceptance criteria. | Owner requested M07 before M14 acceptance; M05 is accepted in the tracker. | APPROVED · Owner instructed “great, implement it” after Draft 0.1 was presented for review. Out-of-sequence work was explicitly requested after its impact was explained. | 2026-11-30 |
