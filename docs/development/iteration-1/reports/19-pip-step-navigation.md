# PiP step navigation implementation

**Status:** Implemented; independent verification and owner acceptance pending.
**Plan:** [PiP step navigation Draft 0.1](../work-item-plans/pip-step-navigation.md), owner approved 2026-11-30.

M08 now accepts a Back control for an active task beyond the first step, increments the task version and derives the prior instruction from the pinned workflow. Session projection clears evidence from the later step. PiP shows Back, Next and final Done; Next and Done submit existing user-reported evidence. Main-page controls remain unchanged. PiP closes for completed or cancelled tasks and ended sessions. Returning to Vazhi retains the earlier close behavior.

## Verification

- Backend `uv run --locked ruff check .`, `uv run --locked ruff format --check .`, `uv run --locked mypy`, and `uv run --locked pytest --cov`: passed; 506 tests, 95% coverage. The focused Back tests first failed before implementation and passed afterward. Session API coverage verifies backward progress, cleared prior evidence, replay idempotency and stale-version rejection.
- Frontend `npm run lint`, `npm run format:check`, `npm run build`, and `npm run test:coverage`: passed; 35 tests passed, one skipped; 70.81% overall line coverage. Build includes TypeScript checking.
- Against local FastAPI and Vite, `npm test -- pip-session.spec.ts --browser chromium --headed` and the same command with `--browser firefox` passed. The test checks Next, Back, all eight Gmail steps and completion. The initial parallel Firefox run failed due to concurrent Playwright artifact cleanup; a separate rerun passed.
- `npm test -- product-routes.spec.ts --headed`: five passed, including the existing success-page axe check.

## Limitations

The browser's Document PiP API requests an always-on-top window, but this run did not independently verify stacking over a separate native application. The reported hiding remains unresolved and needs reproduction on the user's browser and desktop; a website cannot force a window manager to maintain stacking. The browser test uses controlled visibility events and does not establish real tab-switch behavior. Maps backward navigation, PiP-specific axe, keyboard, 200% zoom and reduced-motion checks, real Gmail/Maps use, Windows and independent review are not tested. Browser reload still ends the in-memory frontend session; it was not part of the clarified request.

## Follow-up: window interaction and padding

The original return handler treated any hidden-to-visible transition as an intentional return. A subsequent test with two real browser windows also found that focusing Vazhi could leave PiP open when the document never became hidden. The handler now closes PiP on an actual pointer or keyboard interaction in the Vazhi document, rather than on visibility changes; 8px border-box padding is applied to the floating panel.

With local FastAPI and Vite and Playwright's headed browsers on Linux/KDE Wayland, `npm test -- pip-window-focus.spec.ts pip-session.spec.ts --browser chromium --headed --workers 1` and the corresponding Firefox command each passed two tests. The focus test clicks a separate browser window, verifies PiP remains open, checks 8px padding and horizontal overflow, and clicks Vazhi to close it. The workflow test exercises the eight-step guidance. `npm run lint`, `npm run format:check`, `npm run build`, and `npm run test:coverage` passed in `frontend/` (35 passed, one skipped).

These tests establish that the application did not close PiP during the tested browser-window switch; they do not inspect the compositor's stacking order or prove that a separate native application cannot cover PiP. The original reported hiding could not be reproduced in this environment, so its root cause remains unconfirmed. Manual native-app and Windows stacking checks remain open. Independent verification and owner acceptance are still pending.

## Follow-up: production stylesheet

The running Docker image already contained the current PiP code and 8px CSS, but a headed Chromium test against port 3000 found that the stylesheet link cloned into PiP did not load: computed padding stayed at 0px. The frontend now copies accessible rules from the already-loaded stylesheet into the PiP document, with the original link retained as a fallback if those rules are inaccessible. The exact browser reason for the link load failure was not determined.

`docker compose up -d --build --no-deps frontend` rebuilt and restarted only the frontend. Against the rebuilt Compose application, `npm test -- pip-window-focus.spec.ts pip-session.spec.ts --browser chromium --headed --workers 1` and the same command with `--browser firefox` each passed two tests. The focus test verifies computed 8px padding, no horizontal overflow, that PiP remains open while interacting with another browser window, and closure upon interaction with Vazhi. Frontend `npm run lint`, `npm run format:check`, `npm run build` and `npm run test:coverage` passed (35 tests passed, one skipped). Desktop compositor stacking over unrelated native applications remains unverified.
