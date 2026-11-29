# ADR-0009 · Module-first codebase

**Status.** Accepted architectural baseline. **Source.** Vazhi conversation export pp. 128–132, 319–334, 356. **Related decisions.** HLD-02, LLD-D01–D05.

## Context

Frontend, backend, docs and system tests need a shared development lifecycle.

## Problem

Make file ownership follow capabilities and leave room for selective layering.

## Decision drivers

Findability, cohesion, independent installation and manageable changes.

## Alternatives considered

Separate repos, a global layer-first layout, and a single modular repository with independent apps.

## Decision

Use a monorepo with React under frontend/src and Python under backend/src/vazhi. Create files when consumed.

## Rationale

A change to one capability should touch a coherent set of files. Independent package tooling fits the two languages.

## Positive consequences

Clear ownership, focused test location and lightweight scaffolding.

## Negative consequences and trade-offs

Public/internal boundaries still require review and some cross-module changes touch multiple packages.

## Implementation implications

Preserve the actual and target trees and add module files only during approved work.

## Current implementation status

Foundation paths and meaningful modules exist.

## Future evolution

Add code and tests as module designs are approved.

## Related requirements and decisions

NFR-07.01/02/08/11. See [decision register](../../decisions/decision-register.md), [requirements traceability](../../requirements/requirements-traceability.md) and [Iteration 0 report](../../development/iteration-0-report.md).
