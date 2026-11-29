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
- [Iteration 1 master plan](../../../docs/development/iteration-1/iteration-1-plan.md) and [Progress tracker](../../../docs/development/iteration-1/iteration-1-progress.md)
- [Module development process](../../../docs/design/module-development-process.md) and [Development workflow](../../../docs/development/development-workflow.md)
- [Requirements traceability](../../../docs/requirements/requirements-traceability.md) and [Acceptance criteria](../../../docs/requirements/acceptance-criteria.md)
- [Quality gates](../../../docs/testing/quality-gates.md) and [Test strategy](../../../docs/testing/test-strategy.md)
- [Open decisions and risks](../../../docs/decisions/open-decisions-and-risks.md)

## Mandatory Constraints

1. **Lifecycle gate:** Discuss → Document → Approve → Implement → Test → Integrate → Independently Verify → Accept. Record explicit human approval of a dedicated Markdown plan before implementing any module or supporting work item. Master roadmap approval does not approve an individual plan.
2. **Strict scope:** Confirm the current authorization and eligibility in the tracker. M06 planning is the first Iteration 1 item when requested. Stay within the approved item and leave subsequent iterations and deferred capabilities to separately approved scope decisions.
3. **Requirements before LLD:** Map every module design to specific FR/NFR/SC IDs in [requirements-traceability.md](../../../docs/requirements/requirements-traceability.md). Do not invent requirements or contracts where documentation is incomplete—report missing references explicitly.
4. **Dependency-driven order:** Follow the approved roadmap. Confirm required predecessor acceptance and available contracts. Independent eligible work may proceed in parallel with its own approved plan.
5. **Human acceptance:** Pass applicable tests and independent verification, resolve blockers, and record human acceptance in the tracker before dependent work. Keep plan approval, implementation status and acceptance distinct.
6. **Git discipline:** Inspect `git status` before edits, preserve unrelated user changes, and never commit or push without explicit user authorization.
7. **Honest verification:** Never claim tests, builds, or compatibility checks passed unless actually executed after the final edit; report skipped or blocked checks explicitly.
8. **Deviation handling:** Apply the [master plan procedure](../../../docs/development/iteration-1/iteration-1-plan.md#deviation-detection-and-informed-approval). Cite conflicts and implications, offer a compliant option and record explicit informed approval of material changes. Verify useful internal improvements within delegated scope without unnecessary approval.

## Recommended Practices

- Use TDD (`tdd-workflow` / `python-testing`) for domain state machines, goal matching, verification policies, and interaction coordination.
- Use the [module plan template](../../../docs/development/iteration-1/module-plan-template.md) and [supporting work-item template](../../../docs/development/iteration-1/work-item-plan-template.md). Store Iteration 1 plans in their designated directories and link them in the tracker only when the item is eligible.
- Run all relevant commands from [quality-gates.md](../../../docs/testing/quality-gates.md) after edits.

## Execution Procedure

1. Read `AGENTS.md`, [project-status.md](../../../docs/development/project-status.md), and `git status` to confirm authorized scope.
2. Identify the relevant requirements (FR/NFR/SC IDs) and check [open-decisions-and-risks.md](../../../docs/decisions/open-decisions-and-risks.md) for unresolved prerequisites.
3. When eligible planning is requested, load applicable skills, discuss design and alternatives with the developer, draft a versioned plan and present it for explicit approval before writing production code.
4. After explicit approval: write/update tests (unit and integration), implement minimal clean code, and verify all quality gates pass.
5. Link actual reports and approval evidence in the tracker. Update module docs, [requirements traceability](../../../docs/requirements/requirements-traceability.md), and [project status](../../../docs/development/project-status.md).
6. Apply `vazhi-code-review` and `verification-loop` for independent verification, using a different reviewer where practical. Obtain explicit human acceptance before recording the item as accepted.

## Validation Checklist

- [ ] Task is explicitly authorized under the active iteration.
- [ ] Mapped FR/NFR/SC requirements exist and match [requirements-traceability.md](../../../docs/requirements/requirements-traceability.md).
- [ ] The discussed Markdown plan version and explicit human approval are recorded prior to implementation.
- [ ] Unit tests and integration tests cover normal, boundary, stale/duplicate, and error paths.
- [ ] All applicable [quality-gates.md](../../../docs/testing/quality-gates.md) commands ran and passed after final edits.
- [ ] Documentation and traceability reflect actual implemented vs. planned vs. deferred status.

## Completion Criteria

- Documented plan approval, applicable quality gates, independent verification and human acceptance are recorded separately. Synchronize the tracker and report unresolved limitations accurately.

## Prohibited Changes

- Implementing modules or features before obtaining explicit LLD approval.
- Expanding scope into later iterations or deferred capabilities unprompted.
- Marking tasks complete based solely on code inspection or partial/mocked checks without stating limitations.
- Committing or pushing changes without explicit authorization.
