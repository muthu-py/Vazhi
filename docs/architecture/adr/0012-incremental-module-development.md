# ADR-0012 · Incremental module development

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 315–319, 351–357. **Related decisions.** LLD-D15/16/18, ITER-00.

## Context

The project spans several modules and detailed contracts depend on future requirements and integration evidence.

## Problem

Sequence work without premature interfaces or inactive modules.

## Decision drivers

User approval, dependency-aware delivery, testability and traceability.

## Alternatives considered

Writing all detailed LLD upfront, implementing by numeric module order and incremental module-specific LLD.

## Decision

Start with a small running foundation. Design, approve, implement, test and integrate each future module with its consumers.

## Rationale

Small, bounded design and implementation loops make unresolved decisions visible and preserve architecture intent.

## Positive consequences

Fewer placeholders, earlier verification and clearer evidence.

## Negative consequences and trade-offs

Some module signatures and roadmap decisions intentionally remain open until the relevant work is approved.

## Implementation implications

Maintain requirements links, ADRs and tests with every implemented capability.

## Current implementation status

Iteration 0 provides setup and docs. Further iterations require explicit direction.

## Future evolution

Confirm ordering and scope against requirements and risks before each iteration.

## Related requirements and decisions

NFR-07.08/11, NFR-12, SC-13. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
