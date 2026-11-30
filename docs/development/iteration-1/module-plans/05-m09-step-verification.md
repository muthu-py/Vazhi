# M09 · Step Verification — Module Plan

## Metadata

| Field | Value |
|---|---|
| Work item | 05 · Iteration 1 Phase I1-B |
| Module | M09 · Step Verification |
| Revision | Draft 0.1 |
| Plan status | Approved Draft 0.1 |
| Objective | Evaluate minimal, structured user-reported evidence against an M06 expected outcome and return a provenance-aware verification result. |
| Predecessors | M06 accepted (item 01), which publishes expected-outcome and recovery-trigger identifiers. M07 is in validation but is not an M09 input dependency in the approved roadmap. |
| Implementation authorization | Granted by the project owner's explicit instruction “great implement it” after review of Draft 0.1. |

## Requirements and scope

| Requirement | Priority | Planned behavior | Verification |
|---|---:|---|---|
| FR-09.01 | P0 | Accept canonical user-reported evidence for a step. | A report naming the current step's expected outcome returns sufficient evidence. |
| FR-09.02 | P0 | Compare the report with the current M06 expected outcome. | Matching, mismatched, unsupported, and missing identifiers are covered. |
| FR-09.03 | P0 | Reject invalid or insufficient confirmation without implying progression. | Mismatched/unknown outcomes and invalid report shapes never produce sufficient evidence. |
| FR-09.04 | P0 | Explicitly identify evidence as user-reported. | Every result carries `USER_REPORTED`; no system-observed result is possible in this scope. |
| FR-09.05 | P0 | Evaluate a final workflow outcome using the same expected-outcome policy. | The final step's outcome is evaluated; M09 does not authorize task completion. |
| FR-09.06–09.07 | P2 | Automatic screen verification and hybrid verification remain deferred. | Not applicable to this work item. |

M09 is a pure backend evaluation policy. It does not mutate task state, choose a navigation route, persist evidence, inspect screens, or claim independent observation. M08 retains verification results as appropriate and alone authorizes progression or completion. M07 may later consume a validated failure trigger to propose a declared recovery route.

## Proposed low-level design

### Evidence and result contract

The approved documents define CT-08 `VerificationEvidence` and CT-09 `VerificationResult` as M09-owned, but do not define fields. Draft 0.1 proposes an M09-owned immutable contract:

- `EvidenceReport`: `kind` (`OUTCOME_REPORTED`, `RECOVERY_TRIGGER_REPORTED`, or `UNCERTAIN`) plus an optional canonical identifier. The identifier is required for the first two kinds and absent for `UNCERTAIN`.
- `evaluate_evidence(workflow: WorkflowDefinition, step_id: str, report: EvidenceReport) -> VerificationResult`.
- `VerificationStatus`: `SUFFICIENT`, `INSUFFICIENT`, `UNCERTAIN`, or `FAILED`.
- `EvidenceProvenance`: `USER_REPORTED` only for this P0 MVP.
- `VerificationResult`: status and provenance, with a matched recovery trigger ID only when a known trigger is reported for the current step.

The caller supplies a canonical M06 outcome/trigger identifier after understanding the user's report. M09 does not receive or store raw utterances, email bodies, destinations, or other external-app content. `OUTCOME_REPORTED` matching the current step's expected outcome yields `SUFFICIENT`; a different or unknown outcome yields `INSUFFICIENT`. A declared recovery trigger from the current step yields `FAILED` and returns that trigger ID; an unknown or wrong-step trigger yields `INSUFFICIENT`. `UNCERTAIN` yields `UNCERTAIN`. Invalid report shape or an invalid current step raises a typed M09 error.

This separates language/conversation interpretation (M04) and navigation (M07) from evidence evaluation. An alternative is to parse free-form user text inside M09, but that duplicates M04's responsibility, increases language ambiguity, and needlessly retains sensitive content. The structured identifier handoff is the proposed contract for owner approval; M04/M08 integration will map their approved inputs into it later.

### Completion and state boundaries

Final-step reports use the same expected-outcome comparison as any other step. M09 may return `SUFFICIENT` for the final expected outcome, but it does not mark a task complete. M08 owns that authorization. M09 returns a result and stores nothing; any session retention belongs to M08/session coordination.

### Public boundary and file placement

Expose only consumed types and `evaluate_evidence` through `backend/src/vazhi/modules/step_verification/public.py`.

```text
backend/src/vazhi/modules/step_verification/
  __init__.py
  public.py
  models.py
  verification_engine.py
backend/tests/unit/modules/step_verification/
  test_verification_engine.py
docs/design/modules/m09-step-verification.md
```

M09 imports M06 workflow models only through `workflow_definition.public`. No FastAPI, persistence, logging, M08/M07 internals, screen provider, or new dependency is needed.

## Implementation and quality plan

After explicit approval of Draft 0.1:

1. Add unit tests first for sufficient, insufficient, uncertain and failed outcomes; known, unknown and wrong-step identifiers; invalid report shapes; invalid steps; final-step evaluation; provenance; and immutability.
2. Implement the minimal immutable M09 contract and pure evaluator, with all consumed values exported through `public.py`.
3. Add module design notes and update module catalogue/traceability only to reflect actual implementation status. Do not add session/API integration or change task authority.
4. Run applicable backend quality gates from `docs/testing/quality-gates.md` (Ruff lint/format, mypy, pytest with coverage, and backend regression checks) after final edits. Record exact commands and outcomes in an implementation report.
5. Request independent validation, resolve blocking findings, record its report and obtain explicit owner acceptance before dependent work.

Acceptance requires P0 FR-09.01–09.05 coverage, correct evidence status/provenance, unknown or insufficient reports never treated as sufficient, no screen-observation claims, no task mutation, public-boundary compliance, applicable gates passing, independent validation, and explicit owner acceptance.

## Risks and open decisions

1. **Canonical report handoff:** Draft 0.1 assumes a future caller supplies canonical outcome/trigger identifiers. M04 owns natural-language/conversation interpretation; M09 deliberately does not parse user utterances. Confirm this contract or specify another owner for mapping before approval.
2. **Failure versus insufficient:** A declared recovery trigger for the current step is `FAILED`; unknown or wrong-step triggers are `INSUFFICIENT`. Confirm this distinction in plan approval.
3. **M07 validation:** M09 can be designed and implemented independently against accepted M06 workflow definitions. Runtime collaboration with M07/M08 remains a later integration activity and is not claimed here.

## Human approval and revision history

| Version | Changes | Discussed with | Explicit owner approval and evidence | Date |
|---|---|---|---|---|
| Draft 0.1 | Initial M09 scope, evidence/result contract, decision rules, tests, and acceptance criteria. | Owner requested M09 planning; M06 is accepted. M07 remains in validation but is not a listed M09 dependency. | APPROVED · Owner instructed “great implement it” after reviewing Draft 0.1. | 2026-11-30 |
