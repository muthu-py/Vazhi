# M09 · Step Verification

## Responsibility

M09 evaluates a structured user report against one M06 workflow step. It returns `SUFFICIENT`, `INSUFFICIENT`, `UNCERTAIN`, or `FAILED` with `USER_REPORTED` provenance. It does not parse raw user utterances, inspect screens, mutate task state, persist evidence, select recovery paths, or authorize task progression/completion. M08 retains required results and remains the progression authority.

## Public contract

`vazhi.modules.step_verification.public` exposes:

- `EvidenceReport(kind, identifier)`, where kind is `OUTCOME_REPORTED`, `RECOVERY_TRIGGER_REPORTED`, or `UNCERTAIN`.
- `VerificationResult(status, provenance, matched_trigger_id)`.
- `evaluate_evidence(workflow, step_id, report)` and typed report/context errors.

An outcome identifier is sufficient only when it matches the current step's expected outcome. A declared recovery trigger matching the current step returns failed evidence plus that trigger ID; the caller may pass it to M07. Unknown/mismatched outcome or trigger IDs are insufficient. An uncertain report returns uncertain. Invalid report shape, unknown/ambiguous step, or ambiguous recovery definition is rejected. A final-step outcome uses the same evaluation; M08 alone decides completion.

The caller supplies canonical IDs after understanding the user report. M09 receives no raw utterance, email body, destination, or other external-app content. Only user-reported provenance is supported in this P0 scope; system-observed and hybrid evidence remain deferred.

## Scope and verification

P0 FR-09.01–09.05 are implemented and accepted after independent validation. P2 screen-based and hybrid verification are excluded. Unit tests cover sufficient, insufficient, uncertain, failed, final-step, provenance, invalid shape, wrong-step and ambiguous-context behavior. See the [approved M09 plan](../../development/iteration-1/module-plans/05-m09-step-verification.md), [implementation report](../../development/iteration-1/reports/05-m09-implementation.md), and [validation report](../../development/iteration-1/reports/05-m09-validation.md).
