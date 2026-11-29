---
name: vazhi-development-workflow
description: >-
  Enforces Vazhi's incremental, approval-gated development lifecycle from
  requirements and module-specific LLD through user approval, test-driven
  implementation, unit/integration verification, and documentation updates. Use
  before starting any design, implementation, testing, or module-acceptance task.
---

# Vazhi Development Workflow

## Purpose

Ensure every Vazhi capability progresses cleanly through the approved engineering lifecycle without skipping design approval, expanding authorized iteration scope, or claiming unverified completion.

## When to Use

- Starting any new module, feature, endpoint, UI flow, or refactoring task.
- Drafting a module-specific LLD for user review.
- Moving from an approved LLD to implementation, testing, and module acceptance.
- Checking whether a requested change falls within the currently authorized iteration.

## Required Project References

- [Iteration strategy](../../../docs/development/iteration-strategy.md) and [Project status](../../../docs/development/project-status.md)
- [Module development process](../../../docs/design/module-development-process.md) and [Development workflow](../../../docs/development/development-workflow.md)
- [Requirements traceability](../../../docs/requirements/requirements-traceability.md) and [Acceptance criteria](../../../docs/requirements/acceptance-criteria.md)
- [Quality gates](../../../docs/testing/quality-gates.md) and [Test strategy](../../../docs/testing/test-strategy.md)
- [Open decisions and risks](../../../docs/decisions/open-decisions-and-risks.md)

## Mandatory Constraints

1. **Lifecycle gate:** Follow `Requirements -> Module-specific LLD -> Explicit User Approval -> Implementation -> Unit Testing -> Integration Testing -> Verification -> Module Acceptance`. Never bypass the user approval gate.
2. **Strict iteration scope:** Work only within the currently authorized iteration and module scope. Never start Iteration 1, Iteration 2, or deferred modules (M12, M13, M15, PostgreSQL, generalized AI) without explicit user authorization.
3. **Requirements before LLD:** Map every module design to specific FR/NFR/SC IDs in [requirements-traceability.md](../../../docs/requirements/requirements-traceability.md). Do not invent requirements or contracts where documentation is incomplete—report missing references explicitly.
4. **Incremental, dependency-driven order:** Follow actual consumer dependencies rather than historical PDF ordering; implement and verify one coherent module slice at a time.
5. **No progression without acceptance:** Do not begin the next module until the current module passes its unit, integration, and acceptance checks and documentation updates are complete.
6. **Git discipline:** Inspect `git status` before edits, preserve unrelated user changes, and never commit or push without explicit user authorization.
7. **Honest verification:** Never claim tests, builds, or compatibility checks passed unless actually executed after the final edit; report skipped or blocked checks explicitly.

## Recommended Practices

- Use TDD (`tdd-workflow` / `python-testing`) for domain state machines, goal matching, verification policies, and interaction coordination.
- Keep module LLD documents concise under `docs/design/modules/` with explicit responsibilities, data models, public signatures, error cases, dependencies, and test plans.
- Run all relevant commands from [quality-gates.md](../../../docs/testing/quality-gates.md) after edits.

## Execution Procedure

1. Read `AGENTS.md`, [project-status.md](../../../docs/development/project-status.md), and `git status` to confirm authorized scope.
2. Identify the relevant requirements (FR/NFR/SC IDs) and check [open-decisions-and-risks.md](../../../docs/decisions/open-decisions-and-risks.md) for unresolved prerequisites.
3. For unapproved module work: draft the module-specific LLD, list open decisions, and stop for explicit user approval before writing production code.
4. After explicit approval: write/update tests (unit and integration), implement minimal clean code, and verify all quality gates pass.
5. Update module docs, [requirements-traceability.md](../../../docs/requirements/requirements-traceability.md), and [project-status.md](../../../docs/development/project-status.md) with observed verification evidence.
6. Run `vazhi-code-review` and `verification-loop` before declaring module acceptance.

## Validation Checklist

- [ ] Task is explicitly authorized under the active iteration.
- [ ] Mapped FR/NFR/SC requirements exist and match [requirements-traceability.md](../../../docs/requirements/requirements-traceability.md).
- [ ] Module LLD was reviewed and explicitly approved prior to implementation.
- [ ] Unit tests and integration tests cover normal, boundary, stale/duplicate, and error paths.
- [ ] All applicable [quality-gates.md](../../../docs/testing/quality-gates.md) commands ran and passed after final edits.
- [ ] Documentation and traceability reflect actual implemented vs. planned vs. deferred status.

## Completion Criteria

- Explicit user approval recorded for the design, all unit/integration/quality gates executed and passing, documentation updated accurately, and all limitations reported honestly.

## Prohibited Changes

- Implementing modules or features before obtaining explicit LLD approval.
- Expanding scope into later iterations or deferred capabilities unprompted.
- Marking tasks complete based solely on code inspection or partial/mocked checks without stating limitations.
- Committing or pushing changes without explicit authorization.
