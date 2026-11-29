# Development workflow

1. Inspect Git and [AGENTS.md](../../AGENTS.md). Verify eligibility and accepted prerequisites against the [approved plan](iteration-1/iteration-1-plan.md) and [tracker](iteration-1/iteration-1-progress.md). Load task-specific [agent skills](agent-skills.md).
2. Discuss the design, alternatives and relevant requirements. Create a dedicated [module plan](iteration-1/module-plan-template.md) or [supporting work-item plan](iteration-1/work-item-plan-template.md) and obtain explicit human approval of its version. Use the [informed deviation procedure](iteration-1/iteration-1-plan.md#deviation-detection-and-informed-approval) for material changes.
3. Implement the approved scope, use TDD where practical, integrate incrementally through existing public contracts and run the [quality gates](../testing/quality-gates.md). Validate through normal entry points and record actual evidence.
4. Complete independent verification, resolve blocking findings and record human acceptance before dependent work. Link plans and [reports](iteration-1/reports/README.md) in the tracker. Synchronize module docs, traceability, decisions and project status. Commit or push only when authorized.

Use a focused dependency update when necessary and regenerate only the affected genuine lockfile with npm or uv. Avoid introducing future libraries early. See [contributing](../../CONTRIBUTING.md) and [module process](../design/module-development-process.md).
