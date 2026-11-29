# ADR-0007 · Two-container Compose deployment

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 213–234, 282–291. **Related decisions.** HLD-07, TS-07.

## Context

The app needs an evaluator-friendly local startup on a Windows host.

## Problem

Choose runtime packaging and a single browser entry point.

## Decision drivers

Reproducibility, private backend and minimum local operational overhead.

## Alternatives considered

Native desktop packages, distributed orchestration/Kubernetes and local multi-container Compose.

## Decision

Build static frontend with Node and serve via Nginx. Run FastAPI under Uvicorn on a private network with readiness gating.

## Rationale

Compose gives documented, key-free startup and real host interaction with external apps.

## Positive consequences

One host URL and controllable dev/prod routing.

## Negative consequences and trade-offs

Local single-process runtime has limited capacity/failure isolation. Real startup depends on a Docker Engine.

## Implementation implications

Use locked dependencies, restricted users where practical and separate image builds.

## Current implementation status

Compose and Dockerfiles are present. See validation report for runtime coverage.

## Future evolution

Add public HTTPS hosting, registry publishing and orchestration only when needed.

## Related requirements and decisions

NFR-05.04, NFR-12.10, NFR-13, SC-10/11. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
