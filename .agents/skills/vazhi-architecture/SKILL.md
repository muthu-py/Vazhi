---
name: vazhi-architecture
description: >-
  Enforces Vazhi's approved HLD and LLD-01 architecture, module-first Clean
  Architecture, SOLID, SRP, KISS, YAGNI, inward dependencies, public module
  contracts, and backend-authoritative business state. Use when designing
  modules, planning cross-layer changes, adding dependencies, or reviewing
  frontend and backend structure.
---

# Vazhi Architecture

## Purpose

Keep Vazhi's codebase aligned with its approved microservice-ready modular monolith, pragmatic Clean Architecture, and strict state-ownership boundaries as capabilities grow across iterations.

## When to Use

- Designing or modifying any backend or frontend module, directory, or dependency.
- Proposing a new API endpoint, shared contract, or repository/adapter port.
- Reviewing module boundaries, import directions, or state placement.
- Evaluating whether a proposed abstraction, package, or service split is justified.

## Required Project References

- [Architecture overview](../../../docs/architecture/overview.md) and [ADR index](../../../docs/architecture/adr/README.md) (ADR-0001 through ADR-0012)
- [Architectural layers](../../../docs/architecture/architectural-layers.md) and [Module catalogue](../../../docs/architecture/module-catalogue.md)
- [Module dependencies](../../../docs/architecture/module-dependencies.md) and [Integration boundaries](../../../docs/design/integration-boundaries.md)
- [State ownership](../../../docs/architecture/state-ownership.md) and [Shared contracts](../../../docs/design/shared-contracts.md)
- [Codebase structure](../../../docs/design/codebase-structure.md) and [Coding conventions](../../../docs/design/coding-conventions.md)
- [Approved technology stack](../../../docs/architecture/technology-stack.md) and [Decision register](../../../docs/decisions/decision-register.md)
- [Iteration 1 roadmap](../../../docs/development/iteration-1/iteration-1-plan.md) and [Progress tracker](../../../docs/development/iteration-1/iteration-1-progress.md)

## Mandatory Constraints

1. **Module-first modular monolith:** Organize capabilities by business module (`backend/src/vazhi/modules/<module>/`, `frontend/src/modules/<module>/`), not horizontal technical buckets. Do not extract microservices without an explicit architectural decision.
2. **Pragmatic Clean Architecture & inward dependencies:**
   - Backend: `api` (Interface) -> `application` -> `domain`; `infrastructure` implements inward-facing `application`/`domain` ports. Domain policies must not import FastAPI, Pydantic HTTP schemas, database drivers, or external SDKs.
   - Frontend: `modules/presentation` renders view projections and emits callbacks; `interaction`/`application` coordinates local lifecycle; `infrastructure` handles Fetch and browser APIs. Presentation must not perform HTTP transport or own business progression.
3. **Public module boundaries:** Expose consumed module surfaces only through `public.py` (backend) and `index.ts` (frontend). Prohibit deep imports into another module's internal submodules.
4. **Backend-authoritative state:** Backend owns session lifecycle, conversation context (M04), workflow catalogue (M06), task progression and authorization (M08 alone), verification evaluation (M09), and preferences (M14). Frontend owns only UI state, temporary draft input (M02), audio playback lifecycle (M03/coordinator), and TanStack Query projections.
5. **Minimal shared contracts & YAGNI:** Keep module-owned types with their contract owner (CT-01–CT-12). Move types to `shared/` only when multiple modules genuinely consume them. Do not create placeholder directories, unused abstractions, or speculative dependencies.
6. **Repository & adapter selectivity:** Introduce repository ports, DI wiring, or adapter interfaces only where real consumers or approved persistence/provider boundaries justify them.
7. **Deferred capabilities stay documented:** M12 (`screen_observation`), M13 (`screen_understanding`), M15 (`learning_performance`), PostgreSQL persistence, and generalized AI remain documentation-only until explicitly authorized.
8. **Baseline and material changes:** Check the approved plan, dependency readiness, public contracts and ownership. A module plan does not amend higher-level design. Trigger [informed approval](../../../docs/development/iteration-1/iteration-1-plan.md#deviation-detection-and-informed-approval) for material changes to architecture, public contracts, state ownership, dependencies or scope.

## Recommended Practices

- Keep domain models and state-transition rules as pure, testable Python dataclasses/enums and functions.
- Pass validated workflow/task context explicitly to pure policy modules (M07 Navigation, M09 Step Verification) rather than letting them query repositories or mutate M08 state.
- Follow the contract pipeline: Python domain models -> Pydantic API schemas -> OpenAPI -> TypeScript API representations.
- Present proposed material deviations with impacts and a compliant alternative. Record explicit approval and update the affected plan, ADR and [decision register](../../../docs/decisions/decision-register.md) before coding. Reassess dependencies, tests and acceptance.

## Execution Procedure

1. Read the relevant module entry in [module-catalogue.md](../../../docs/architecture/module-catalogue.md), [module-dependencies.md](../../../docs/architecture/module-dependencies.md), and [codebase-structure.md](../../../docs/design/codebase-structure.md).
2. Confirm which layer and module owns each proposed type, rule, and state mutation.
3. Verify import direction: no circular imports, no reverse dependencies, no cross-module private imports bypassing `public.py` / `index.ts`.
4. Confirm whether any new dependency, port, or directory has an immediate real consumer.
5. Document unresolved DTO fields or schema choices as open LLD items rather than inventing unapproved contracts.

## Validation Checklist

- [ ] Target paths match [codebase-structure.md](../../../docs/design/codebase-structure.md) and [coding-conventions.md](../../../docs/design/coding-conventions.md).
- [ ] Backend domain/application code has zero imports from `fastapi`, database ORMs, or browser/external SDKs.
- [ ] Frontend `presentation/` has zero Fetch/HTTP calls and zero authoritative task state logic.
- [ ] Cross-module imports go exclusively through `public.py` or `index.ts`.
- [ ] Dependencies are acyclic and single-responsibility (SRP/SOLID/KISS/YAGNI).
- [ ] No premature microservices, deferred module stubs, or unapproved runtime dependencies added.

## Completion Criteria

- Design or implementation preserves all approved HLD/LLD-01 boundaries, passes static type/lint checks (`mypy`, `ruff`, `tsc --noEmit`, `eslint`), and has zero unresolved architectural violations.

## Prohibited Changes

- Moving task progression authority out of M08 or duplicating authoritative business state in frontend state.
- Bypassing `public.py` / `index.ts` boundaries or introducing circular module dependencies.
- Adding unapproved runtime packages, databases, message brokers, or microservices prematurely.
- Modifying approved architecture documents or ADRs without explicit user approval.
