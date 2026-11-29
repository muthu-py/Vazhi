# ADR-0001 · Microservice-ready modular monolith

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 96–116, 231–234. **Related decisions.** HLD-01, HLD-07.

## Context

Vazhi has a browser-facing surface and multiple business capabilities with one closely coordinated guidance loop.

## Problem

Choose an operational boundary for early delivery while leaving room for independent scaling.

## Decision drivers

One-command startup, clear ownership, easy debugging and future service extraction.

## Alternatives considered

Immediate microservices with broker/orchestration, a tightly coupled monolith, and modular separation within a single backend were considered.

## Decision

Run a browser client and one modular backend. Separate modules by capability and coordinate them through explicit contracts.

## Rationale

In-process calls and atomic session updates fit the first workload. Tooling and deployment stay small.

## Positive consequences

Simpler local startup, integration tests and failure analysis.

## Negative consequences and trade-offs

A process failure can affect all backend capabilities. Scale and deployments initially apply to the whole backend.

## Implementation implications

Keep provider and repository boundaries explicit. Avoid implicit dependencies on module internals.

## Current implementation status

Technical two-service topology and startup functions exist. Business modules are planned.

## Future evolution

Extract resource-intensive screen/AI work or analytics if compute profile and operational evidence warrant it.

## Related requirements and decisions

NFR-07.01, NFR-08.07, SC-10. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
