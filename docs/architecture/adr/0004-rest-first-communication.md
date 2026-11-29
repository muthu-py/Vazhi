# ADR-0004 · REST-first communication

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 162–171, 185, 337–340. **Related decisions.** HLD-04, LLD-D09.

## Context

The initial assistance loop consists of explicit user turns and short responses.

## Problem

Choose a stable cross-language contract and inexpensive collaboration model.

## Decision drivers

Same-origin access, inspectability, typed boundaries and low operational overhead.

## Alternatives considered

REST requests, real-time SSE/WebSocket, broader in-process events and distributed messaging.

## Decision

Use same-origin REST/JSON exposed through Nginx, OpenAPI as the contract, direct internal calls and selective local events.

## Rationale

Synchronous turn handling matches the interaction model and supports predictable validation.

## Positive consequences

Simple proxying, debugging and contract testing.

## Negative consequences and trade-offs

Streaming and background delivery require distinct designs when introduced.

## Implementation implications

Use Pydantic API models and keep domain models separate from transport schemas.

## Current implementation status

Health and readiness routes and development OpenAPI are implemented.

## Future evolution

Introduce SSE/WebSocket or selective asynchronous delivery after a concrete need appears.

## Related requirements and decisions

FR-16.04/07, NFR-12.03. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
