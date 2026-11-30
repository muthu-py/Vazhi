# Work Item 07 · M10 Implementation Report

## Context and approved scope

- **Date:** 2026-11-30
- **Implementer:** Codex
- **Plan:** [Approved Draft 0.2](../module-plans/07-m10-guidance.md)
- **Approval evidence:** Owner instructed “great implement it” after the sequence deviation and pending upstream validations were explained; deviation I1-DEV-01 is recorded.
- **Scope:** P0 FR-10.01–10.06 deterministic static guidance, English/Tamil/Hindi resources, clarification/recovery/completion, simplified variant, repeat by re-render, and one M11 dictation cue. FR-10.07 and FR-10.08 remain deferred.
- **Skills applied:** `vazhi-development-workflow`, `vazhi-architecture`, `vazhi-voice-interaction`, `vazhi-safety-privacy`, `python-patterns`, `tdd-workflow`, `python-testing`, and `vazhi-code-review`.

## Changes

- Added immutable request/result models, constrained action and instruction enums, typed errors, and a public `render_guidance` boundary.
- Added static UTF-8 templates for all declared M06 actions, M11 field/action cues, and control guidance in `en-IN`, `ta-IN`, and `hi-IN`.
- Added requested-language lookup with per-key English fallback and resolved-language reporting. Requests interpolate only fixed localized field labels; no private field contents or task state are retained.
- Added M10 renderer tests for every supported action and dictation key in all three locales, fallback/error behavior, request validation, response identifier pass-through, simplification/repeat and user-reported completion wording.
- Updated the module catalogue, design index and note, requirement traceability, approved plan implementation guidance, tracker, and project status.
- No endpoint, provider, dependency, persistence, external-app automation, user-content interpolation, or task progression was added.

## Verification

All commands below ran from `backend/` using `UV_CACHE_DIR=/tmp/vazhi-uv-cache` because the default uv cache path was not writable.

| Check | Exact command | Result |
|---|---|---|
| TDD red step | `UV_CACHE_DIR=/tmp/vazhi-uv-cache uv run --locked pytest tests/unit/modules/guidance/test_guidance_renderer.py -q` | Expected collection failure before implementation: M10 public module did not yet exist. |
| Focused M10 tests | `UV_CACHE_DIR=/tmp/vazhi-uv-cache uv run --locked pytest tests/unit/modules/guidance/test_guidance_renderer.py -q` | 286 passed. |
| Ruff lint | `UV_CACHE_DIR=/tmp/vazhi-uv-cache uv run --locked ruff check .` | All checks passed. |
| Ruff format | `UV_CACHE_DIR=/tmp/vazhi-uv-cache uv run --locked ruff format --check .` | 47 files already formatted. |
| Mypy | `UV_CACHE_DIR=/tmp/vazhi-uv-cache uv run --locked mypy` | No issues in 39 source files. |
| Backend tests and coverage | `UV_CACHE_DIR=/tmp/vazhi-uv-cache uv run --locked pytest --cov` | 385 passed; 68% total coverage; M10 renderer 93% coverage. Total coverage includes M08 `task_orchestration` code at 0%; this is outside M10 and needs M08's own tests. |

## Remaining system-level validation

- The owner supplied revised Tamil/Hindi wording after offering to conduct native-speaker review. This is recorded as owner-reported review; independent review checked structure and placeholders, not linguistic quality.
- M11 and M14 independent validation/acceptance remains pending. Their current public contracts were consumed; M08/session caller integration is **NOT TESTED** and is downstream work, not an M10 acceptance prerequisite.
- The owner explicitly accepted M10 with “accept it”. The independent code/contract review found no Critical or High findings, and the owner supplied the reviewed locale copy; both are recorded in [the validation report](07-m10-validation.md).
- Spoken pronunciation and representative-user validation remain open system-level work. Upstream M07/M11/M14 validation may require later caller mapping reconciliation.
- FR-10.07 needs an approved verbosity preference; this implementation does not infer verbosity from other preferences. FR-10.08 remains deferred.

## Deviations and limits

I1-DEV-01 is the only sequence deviation and was approved by the owner before implementation. No runtime dependency was added. The owner-provided conversational simplified variants are retained as approved copy even where they are longer by word count than the standard version; clarity was not independently assessed.

**Post-acceptance public contract note:** For M08, `guidance/public.py` re-exports the existing M14-owned `LanguageCode` used by `GuidanceRequest`. The enum owner and runtime behavior are unchanged; this keeps M08's import within its approved M10 dependency boundary.
