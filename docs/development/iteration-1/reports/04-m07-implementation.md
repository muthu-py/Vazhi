# Work Item 04 · M07 Implementation Report

## Context and approved scope

- **Date:** 2026-11-30
- **Implementer:** Codex
- **Plan:** [Approved Draft 0.1](../module-plans/04-m07-navigation-intelligence.md)
- **Approval evidence:** Owner instructed “great, implement it” after review of Draft 0.1 and had explicitly authorized M07 before M14 acceptance.
- **Scope:** P0 FR-07.01–07.04 and FR-07.06 deterministic navigation policy. P1 skipping and P2 screen-aware/AI navigation remain excluded.
- **Skills applied:** `vazhi-development-workflow`, `vazhi-architecture`, `python-patterns`, `tdd-workflow`, `python-testing`, `vazhi-code-review`, and `vazhi-safety-privacy`.

## Changes and design decisions

- Added immutable M07 signal/context/action/decision models and a typed context error.
- Added the pure `decide_navigation` policy and exported it through M07 `public.py`.
- Advance proposals use only the next ordered M06 step. Recovery proposals require a single declared source/trigger match. Unmatched recovery requests clarification. Final-step confirmation returns `NO_ACTION`; M08 still authorizes completion.
- Added unit cases for advance, clarification, final step, recovery, unmatched/missing/wrong-source trigger, unknown step, malformed signal, incompatible trigger, and ambiguous recovery definitions.
- Added M07 design documentation and synchronized the catalogue, FR-07 traceability, project status, and tracker.
- No dependencies, APIs, persistence, evidence evaluation, session access, task mutation, or external-app control were added.

## Actual verification

| Check | Exact command or procedure | Environment and evidence | Result |
|---|---|---|---|
| TDD red step | `uv run --locked pytest tests/unit/modules/navigation/test_navigation_engine.py -q` | Backend, Python 3.12.14; initially failed collection because M07 module was absent. | PASS · Expected failing test before implementation |
| M07 unit tests | `uv run --locked pytest tests/unit/modules/navigation/test_navigation_engine.py -q` | Backend; 11 passed. | PASS |
| Ruff lint | `uv run --locked ruff check .` | Backend; all checks passed. | PASS |
| Ruff format | `uv run --locked ruff format --check .` | Backend; 28 files already formatted. | PASS |
| Mypy | `uv run --locked mypy` | Backend; no issues in 23 source files. | PASS |
| Backend regression and coverage | `uv run --locked pytest --cov` | Backend; 76 passed; 95% total statement coverage; M07 navigation engine 100% statement and branch coverage. | PASS |
| Independent validation | Separate reviewer completed review; see [validation report](04-m07-validation.md). | No Critical or High findings; accepted after owner request. | PASS |
| Runtime integration with M08/M09 | Those modules/contracts are not implemented. | M07 is a pure independently callable policy as approved. | NOT TESTED |

## Findings and verdict

- No implementation deviations from approved Draft 0.1 were required.
- **Open integration dependency:** A future M08/M09 consumer must map its approved task/evidence result to the M07 caller-normalized `NavigationSignal`; M07 intentionally does not evaluate evidence.
- Independent validation and explicit owner acceptance are recorded in the linked validation report and tracker. M08/M09 runtime integration remains later work and is not an acceptance prerequisite.
