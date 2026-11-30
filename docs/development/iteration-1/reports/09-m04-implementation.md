# Work Item 09 · M04 Implementation Report

## Context and approved scope

- **Date:** 2026-11-30
- **Implementer:** Codex
- **Plan:** [Approved Draft 0.1](../module-plans/09-m04-conversation-management.md)
- **Approval evidence:** Owner explicitly replied “approved” to Draft 0.1 before implementation.
- **Scope:** M04 deterministic turn classification and routing for FR-04.01–FR-04.07. FR-04.08 stays deferred. Session/API wiring and end-to-end parameter clarification remain item 10.
- **Skills applied:** `vazhi-architecture`, `vazhi-development-workflow`, `python-patterns`, `python-testing`, `tdd-workflow`, and `vazhi-safety-privacy`. `vazhi-code-review` was applied through the linked independent review. `fastapi-patterns` and `api-design` were loaded; no endpoint or transport schema was in scope.

## Changes and design decisions

- Added M04 immutable conversation state, typed pending questions, interaction/result/route contracts, contextual confirmation answers, and `ConversationService` behind `public.py`.
- Added deterministic whole-alias matching for curated English, Tamil, Hindi, Tanglish, and Hinglish commands. Contextual yes/no produces typed affirmative/negative results only when a confirmation is pending.
- M04 calls injected M05 goal understanding and M08 task control collaborators. A matched goal is returned to Session for M08 initialization; task responses go to Session for M09/M08; M04 never authorizes evidence progression. The existing M14-owned `LanguageCode` is re-exported through M08 public so M04 stays on its approved M08 dependency edge.
- Raw submitted text is not copied into M04 state/results or logs. Pending-question identifiers are constrained to canonical lowercase identifiers. Clarification replies remain transient inputs for the caller; M04 clears a pending question only after an exact typed resolution.
- Added an additive `LanguageCode` re-export from M08 `public.py` so M04 can consume the M08 control contract without importing M10/M14 directly; M14 remains the type owner and M08's existing M10 dependency is unchanged.
- Added 39 focused tests for aliases, contextual confirmation, M05 statuses, pending clarification, active/paused tasks, M08 control delegation/errors, immutability, and privacy boundaries.
- Added the M04 design note and updated the approved plan status, module catalogue, FR-04 traceability, tracker, and project status.

## Actual verification

Commands ran from `backend/`:

| Check | Exact command or procedure | Environment and evidence | Result |
|---|---|---|---|
| TDD focused tests | `uv run --locked pytest tests/unit/modules/conversation/test_conversation_service.py -q` | Local backend; 39 tests | PASS · 39 passed |
| Focused coverage | `uv run --locked pytest tests/unit/modules/conversation/test_conversation_service.py --cov=vazhi.modules.conversation --cov-branch --cov-report=term-missing -q` | Local backend; M04 module | PASS · 93% total M04 coverage; service file 98% |
| Ruff lint | `uv run --locked ruff check .` | All backend source/tests | PASS · All checks passed |
| Ruff format | `uv run --locked ruff format --check .` | All backend source/tests | PASS · 53 files already formatted |
| Mypy | `uv run --locked mypy` | Configured `src` scope | PASS · No issues in 43 source files |
| Backend regression | `uv run --locked pytest --cov` | Full backend suite | PASS · 454 tests passed; 95% total coverage |
| Whitespace | `git diff --check` | Repository worktree | PASS |
| Session/API integration | Not run | Session coordination and API wiring are item 10 | NOT TESTED · Outside M04 standalone scope |
| Independent review | Separate read-only reviewer | See [M04 validation report](09-m04-validation.md) | PASS · No Critical or High findings; one Low test-completeness finding |

## Findings and verdict

- **Medium · Integration remains open.** Clarification replies are classified and routed but parameter continuation and Session/API commit behavior require item 10's approved contract and integration.
- **Low · Alias coverage is curated.** Unlisted phrasings are not fuzzy-matched and may be classified as task responses when a task is active; Session/M09/M08 remain responsible for preventing invalid evidence from progressing.

**Verdict:** M04 standalone implementation, backend quality gates, and independent validation pass. The owner subsequently accepted M04 with “accept it”; the tracker records the acceptance. Session/API integration remains item 10.
