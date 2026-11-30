# ADR-0011 · Coordinated session storage

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 343–347, 356–357. **Related decisions.** HLD-05, LLD-D10–D12.

## Context

One turn can resolve a question, advance a task and establish its next instruction.

## Problem

Avoid partial success and coordinating multiple independently written repositories.

## Decision drivers

Atomic commits, logical ownership, explicit concurrency and simple MVP storage.

## Alternatives considered

Independent conversation, task and preference repositories or a coordinated session snapshot.

## Decision

Store one coordinated snapshot for temporary state. Serialize per session and validate identity and expected version.

## Rationale

A consistent write boundary preserves the relationship between task, current instructions and expected responses.

## Positive consequences

Stronger invariant preservation with independent sessions able to progress concurrently.

## Negative consequences and trade-offs

Snapshot design needs bounded retention and care with concurrency and metadata. Initial state is process-local.

## Implementation implications

Return recorded results for exact retries, reject conflicts and stale versions, and commit successful proposals together.

## Current implementation status

Work Item 10 implements the process-local snapshot, repository port and in-memory adapter. Expiry, session and replay capacity, and state-changing request semantics are described in the [approved Item 10 plan](../../development/iteration-1/work-item-plans/10-session-and-rest-api-integration.md) and [session API](../../api/session-endpoints.md).

## Future evolution

Rework physical storage into appropriate transaction boundaries when adding PostgreSQL or shared state.

## Related requirements and decisions

FR-08.08, FR-16.01–04, NFR-02, NFR-15. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
