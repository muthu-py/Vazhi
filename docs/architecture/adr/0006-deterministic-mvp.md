# ADR-0006 · Deterministic first functional MVP

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 71–81, 185–212, 257–270. **Related decisions.** MVP-01/02, HLD-06, TS-04.

## Context

The product vision includes context-aware guidance, but initial tasks can be bounded and use real applications.

## Problem

Deliver trustworthy navigation without depending on cameras, screen inference, generalized AI or keys.

## Decision drivers

Repeatable steps, one action at a time, explainable progress and honest verification.

## Alternatives considered

Immediate hybrid AI, generic instructions, hardcoded coordinates and declarative workflows with user reports.

## Decision

Plan two predefined workflows for real Gmail and Google Maps. Use deterministic rule decisions and explicit evidence reports.

## Rationale

Static workflow knowledge plus reports can support a usable early product alongside independent verification boundaries.

## Positive consequences

Key-free, testable operation and well-identified failure cases.

## Negative consequences and trade-offs

Changing UI, user reporting error and limited recovery surface remain important limits.

## Implementation implications

Keep external actions user-controlled and select wording that records report provenance.

## Current implementation status

Functional assistant behaviours are planned. Only infrastructure runs.

## Future evolution

Add validated screen evidence and hybrid providers without transferring transition authority.

## Related requirements and decisions

FR-05–10, SC-02–05, NFR-06.11. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
