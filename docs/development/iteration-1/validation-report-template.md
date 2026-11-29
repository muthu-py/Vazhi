# Independent validation report template

## Review context

Record work-item ID, reviewer, date, reviewed revision/diff, approved plan link and exact version, and approval evidence. Identify the implementer or any limits on review independence. Link the implementation report, actual skills loaded and the approved acceptance criteria.

## Scope and evidence

Describe observed implementation scope and FR/NFR/SC traceability. Review files added, modified or removed, implementation decisions, architecture/state ownership, public boundaries, security/privacy, accessibility, test adequacy and compliance with the approved plan. Record authorized and unauthorized deviations and their evidence.

| Check | Exact command or procedure | Actual evidence and environment | Verdict |
| --- | --- | --- | --- |
| Unit, contract and coverage | Include counts and line/branch scope | Record observed output | NOT TESTED |
| Integration and regression | Include failed paths as applicable | Record observed output | NOT TESTED |
| System and manual verification | Include runtime or device limits | Record observed output | NOT TESTED |
| Architecture, security and scope | Cite reviewed paths and constraints | Record observed findings | NOT TESTED |

Use `PASS`, `FAIL`, `NOT TESTED` or `NOT APPLICABLE`. Give a rationale for `NOT APPLICABLE`. Preserve resulting evidence, limitations and blockers. Record concurrency/performance environments and methodology when applicable.

## Findings and verdict

Include Critical, High, Medium or Low severity, location, impact, corrective action and status. Check reported fixes and record residual limits. State whether evidence supports readiness for owner acceptance or changes are required. Link the [tracker](iteration-1-progress.md). Keep the separate explicit owner acceptance record unset until received.
