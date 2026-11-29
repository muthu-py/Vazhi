# ADR-0002 · Pragmatic Clean Architecture

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 117–132, 145–156, 319. **Related decisions.** HLD-02, LLD-D04/05.

## Context

Verification, speech and persistence can evolve independently of task policy.

## Problem

Keep business and client core logic independent of frameworks without overbuilding simple modules.

## Decision drivers

Stable policy, testability, legible dependencies and low overhead.

## Alternatives considered

Conventional layered service organization, uniform four-layer structure and full Ports and Adapters everywhere.

## Decision

Organize modules first and apply inward dependency and selective ports around unstable edges.

## Rationale

A pure verification rule needs fewer files than coordination, validation, HTTP or persistence.

## Positive consequences

Business rules can run in isolated tests and tolerate infrastructure changes.

## Negative consequences and trade-offs

Boundaries depend on review and additional checks when the graph grows. Some early decisions are deferred.

## Implementation implications

Use explicit composition roots and define useful ports only where a caller or provider boundary exists.

## Current implementation status

Bootstrap and infrastructure paths exist and presentation takes route-provided props.

## Future evolution

Add ports where the approved speech, storage or provider design requires replacement.

## Related requirements and decisions

NFR-07.01–07.06, NFR-08.03–08.06. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
