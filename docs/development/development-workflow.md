# Development workflow

1. Inspect Git status, `AGENTS.md`, the [approved design](../decisions/decision-register.md), and load the task-specific skills mapped in [agent skills](agent-skills.md). Choose a focused change that fits the approved iteration.
2. Prepare module design or a change ADR if the scope requires it. Record consumer contracts, boundaries, tests and the affected requirement IDs.
3. After approval, implement and verify at the smallest relevant integration level. Run the [quality gates](../testing/quality-gates.md) and inspect functional behavior through its normal entry points.
4. Update the module docs, traceability and project status. Record setup changes, verification evidence and limits in the review. Commit or push according to the current authorization.

Use a focused dependency update when necessary and regenerate only the affected genuine lockfile with npm or uv. Avoid introducing future libraries early. See [contributing](../../CONTRIBUTING.md) and [module process](../design/module-development-process.md).
