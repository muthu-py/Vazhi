# ADR-0010 · Module-owned public contracts

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 334–343, 356. **Related decisions.** HLD-04, LLD-D06–D09/13.

## Context

Modules share goals, decisions and evidence but own different meanings and obligations.

## Problem

Prevent internal coupling and cyclic dependencies between independently designed modules.

## Decision drivers

Ownership, stable API semantics, type safety and acyclic imports.

## Alternatives considered

Universal shared domain model package, deep imports, or lightweight public module surfaces.

## Decision

Use public.py and index.ts where required. Keep module-owned types local and genuinely shared types minimal. Use OpenAPI for cross-language transport.

## Rationale

Contracts evolve with the module that defines their invariants while consumers rely on explicit boundaries.

## Positive consequences

Independent testing, clearer ownership and easier adapter replacement.

## Negative consequences and trade-offs

Python and TypeScript conventions do not enforce all boundaries by themselves. DTO placement needs design review.

## Implementation implications

Composition roots wire concrete implementations. Test compatibility of API schemas across languages.

## Current implementation status

Technical DTOs and presentation export are real. Business contract catalogue is documentation.

## Future evolution

Consider generation from OpenAPI and automated import checks when contract surface grows.

## Related requirements and decisions

NFR-07.03/06, NFR-08.07, NFR-15.02. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
