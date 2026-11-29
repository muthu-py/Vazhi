# ADR-0005 · Backend-authoritative business state

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 171–185, 343–347. **Related decisions.** HLD-05, LLD-D10/12.

## Context

The same confirmation can have different meanings depending on the currently expected response.

## Problem

Prevent stale, duplicated or out-of-order interactions from changing the wrong task.

## Decision drivers

Single writer, explicit lifecycle, privacy-aware transient state and recoverable projections.

## Alternatives considered

Frontend-owned state, exclusively backend-held UI state and hybrid ownership.

## Decision

Backend owns business state and task progression. Frontend owns transient interaction/audio state and a read projection.

## Rationale

Frontend responsiveness does not require a second authority for task transitions.

## Positive consequences

Centralized guards and reconciliation simplify correctness.

## Negative consequences and trade-offs

Initial in-memory state is lost on restart and constrains scaling. Client must reconcile after errors.

## Implementation implications

Carry interaction IDs and expected versions and process writes consistently per session.

## Current implementation status

Ownership is documented. No sessions or task logic are implemented.

## Future evolution

Move durable preferences and history to approved storage while preserving module ownership.

## Related requirements and decisions

FR-08.02/03/08, FR-16, NFR-02. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
