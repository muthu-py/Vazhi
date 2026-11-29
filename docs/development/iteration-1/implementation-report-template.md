# Implementation report template

## Context and approved scope

Record module or supporting work-item ID, implementer, date, approved plan link/revision and approval evidence. Describe completed scope, exclusions and FR/NFR/SC traceability. Identify skills actually loaded and how they were applied.

## Changes and design decisions

List files added, modified or removed. Explain relevant implementation choices, deviations and their approval records. Link changes to architecture, public contracts, requirements and documentation where applicable.

## Actual verification

| Check | Exact command or procedure | Environment and evidence | Result |
| --- | --- | --- | --- |
| Tests and coverage | Record unit/contract counts, line/branch scope and measured coverage | Attach relevant output | NOT TESTED |
| Integration and regression | Record checks and relevant dependencies | Attach relevant output | NOT TESTED |
| Architecture and security | Include scope, privacy, accessibility or dependency evidence as applicable | Attach relevant output | NOT TESTED |

Use `PASS`, `FAIL`, `NOT TESTED` or `NOT APPLICABLE`. Justify every `NOT APPLICABLE` result. Report actual evidence, limitations and blockers. Include measured outcomes and hardware/browser/workload for relevant performance testing.

## Findings and verdict

For each finding, assign Critical, High, Medium or Low, cite its location, and state impact, fix and status. End with an explicit verdict on readiness for independent verification. Link the companion [validation report](validation-report-template.md) and [tracker](iteration-1-progress.md). Human acceptance is a separate record.
