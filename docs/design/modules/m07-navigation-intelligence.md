# M07 · Navigation Intelligence

## Responsibility

M07 is a pure deterministic policy that proposes the next declared workflow step, a declared recovery target, clarification, or no action at a confirmed final step. It does not evaluate user evidence, read session state, mutate tasks, or authorize task progression. M08 remains the authority for progression and completion.

## Public contract

`vazhi.modules.navigation.public` exposes:

- `NavigationContext`: accepted M06 `WorkflowDefinition`, current step ID, caller-normalized `NavigationSignal`, and an optional recovery trigger ID.
- `NavigationSignal`: advance confirmed, clarification required, or recovery reported. The caller may send advance confirmed only after its verification policy accepts the report; M07 does not inspect report text or evidence.
- `NavigationDecision`: action (`ADVANCE`, `RECOVER`, `CLARIFY`, or `NO_ACTION`), optional declared target step, and optional recovery path ID.
- `decide_navigation(...)` and `NavigationContextError`.

An advance follows M06's ordered steps. Recovery requires exactly one path matching both the current step and trigger. Missing/unmatched recovery information requests clarification. Unknown or ambiguous current steps and ambiguous recovery definitions raise `NavigationContextError`. A confirmed final step yields `NO_ACTION`; M08 decides whether the task is complete.

## Scope and verification

P0 FR-07.01–07.04 and FR-07.06 are implemented and accepted after independent validation. P1 step skipping and P2 screen-aware/AI navigation are excluded. Unit tests cover advancement, clarification, final-step behavior, valid and unmatched recovery, invalid current-step/signal context, malformed signal/trigger combinations, and ambiguous recovery definitions. See the [approved M07 plan](../../development/iteration-1/module-plans/04-m07-navigation-intelligence.md), [implementation report](../../development/iteration-1/reports/04-m07-implementation.md), and [validation report](../../development/iteration-1/reports/04-m07-validation.md).
