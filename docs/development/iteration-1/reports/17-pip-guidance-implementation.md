# I1-DEV-07 · PiP guidance implementation

> Historical report for the implementation before the corrective-sprint branch was pulled. The subsequent port and its current verification are recorded in [PiP port verification](18-pip-port-verification.md); the earlier results below do not establish validation of the port.

**Status:** Implementation complete; independent validation passed; owner acceptance pending
**Date:** 2026-11-30
**Plans:** [M08 progress projection](../module-plans/08-m08-progress-projection-addendum.md) and [M01 floating guidance](../module-plans/14-m01-pip-guidance-addendum.md), Draft 0.2, owner approved

## Implemented

- M08 derives the current one-based step and workflow step count from the task's pinned workflow. Session reads and interaction responses include this read-only projection; task progression remains backend-authoritative.
- M01's existing external-site action synchronously requests Document PiP and opens Gmail or Maps in the same click handler. The floating view is a React portal sharing the existing session snapshot, interaction methods, speech controller and design tokens.
- PiP provides Vazhi/status, progress, localized instruction, Done, repeat speech, pause/resume, retry/recovery and Back to Vazhi. Returning to the foreground Vazhi tab closes PiP. Closing/back does not mutate workflow state. Backend-confirmed completion shows success and dismisses after 600 ms.
- PiP denial and blocked external navigation leave recovery in the main interface. No external-site DOM is observed or controlled.

## Changed files and responsibilities

- Backend API, session application and M08 orchestration: add and validate the derived progress projection.
- Backend API/orchestration tests: cover progress derivation and response projection.
- Frontend API contract and unit test: validate progress fields.
- `AssistantPage.tsx`, `assistant.css`, `assistant-copy.ts`: launch flow, shared PiP portal, localized controls, animations, fallback and accessibility behavior.
- `tests/e2e/pip-activation-poc.spec.ts`, `tests/e2e/pip-session.spec.ts`: headed Chrome activation proof and complete PiP session flow.
- This report, the two approved addenda, decision register, tracker and project status: record scope and evidence.

## Verification

Commands run from `frontend/`:

- `npm run lint` — passed.
- `npm run typecheck` — passed.
- `npm test -- --run` — 20 passed, 1 skipped (the existing browser-only test).
- `npm run build` — passed.

Commands run from `backend/`:

- `uv run --locked ruff check src tests` — passed.
- `uv run --locked ruff format --check src tests` — passed; 68 files already formatted.
- `uv run --locked mypy src` — passed.
- `uv run --locked pytest --cov` — 494 passed; 95% total coverage.

Commands run from `tests/e2e/` using headed Chrome for Testing 159.0.8154.6, Playwright 1.65.1, and `PLAYWRIGHT_BROWSERS_PATH=/tmp/vazhi-playwright`:

- `npm test -- pip-activation-poc.spec.ts --headed` — passed. One click synchronously opened Document PiP and requested a cross-origin external tab. The browser returned a 1280 × 720 PiP window despite the requested 340 × 220; Chromium controls the actual window size.
- `VAZHI_BASE_URL=http://127.0.0.1:5173 npm test -- pip-session.spec.ts --headed` — passed. The test advanced all eight steps using the PiP Done control, verified the foreground return close/reopen behavior with controlled `visibilitychange` events, and verified completion dismissal.

## Limitations and follow-up

The return-to-Vazhi test dispatches controlled visibility events because Playwright's opened external page does not reliably change focus in this environment. The code path is covered, but a manual tab-switch check in the target Chrome desktop remains useful. PiP's requested dimensions are advisory and were ignored by this Chrome test environment. Paused/error/reduced-motion visual states were not separately browser-tested. This implementation does not validate real Gmail/Maps usability, speech output or host voice input; those remain in WI16. The independent review found no blocking findings; owner acceptance remains pending. See the [validation report](17-pip-guidance-validation.md).

## Skills applied

`ponytail`, `vazhi-architecture`, `vazhi-accessible-ui`, `ui-ux-pro-max`, `web-design-guidelines`, `vazhi-development-workflow`, `vercel-react-best-practices`, `vazhi-safety-privacy`, `vazhi-voice-interaction`, `e2e-testing`, `tdd-workflow`, `vazhi-code-review`, `python-patterns`, `fastapi-patterns`, `api-design`, and `python-testing`.
