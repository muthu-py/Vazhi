# PiP port to the corrective-sprint baseline

**Status:** Implemented; independent verification and owner acceptance pending.
**Plan:** [M01 PiP addendum Draft 0.2](../module-plans/14-m01-pip-guidance-addendum.md).

The owner requested retaining the latest pulled branch and porting only the earlier picture-in-picture feature. The port keeps the current M08 `current_step`, `completed_steps`, and `total_steps` projection. A shared React runtime hosts the floating view across product route changes. External pages remain user-operated; progression uses existing user-reported evidence.

## Checks on the port

From `frontend/`, `npm run build`, `npm run lint`, `npm run format:check`, `npm run typecheck`, and `npm run test:coverage` passed. The coverage run reported 35 passed and one skipped test; the interaction coordinator had 84.87% line coverage. The initial targeted PiP unit run failed before implementation because the module did not exist; `npm test -- picture-in-picture.test.ts` then passed two tests.

With local FastAPI and Vite servers and headed Chrome for Testing from `/tmp/vazhi-playwright`, these commands passed from `tests/e2e/` with `VAZHI_BASE_URL=http://127.0.0.1:15173` and `PLAYWRIGHT_BROWSERS_PATH=/tmp/vazhi-playwright`:

- `npm test -- pip-session.spec.ts --headed`: one passed, exercising all eight steps in PiP and completion dismissal.
- `npm test -- product-routes.spec.ts pip-activation-poc.spec.ts --headed`: six passed, including the existing success-page axe check and one-gesture activation proof.
- `npm test -- pip-session.spec.ts --browser firefox --headed`: one passed with Playwright Firefox 159.0 on Linux. This exercised the existing feature-detected Document PiP path, external Gmail tab request, all eight steps, controlled visibility changes and completion dismissal.

`git diff --check` passed. The PiP visibility test dispatches controlled visibility events; it does not prove real tab switching. PiP-specific axe, reduced-motion, error and paused-state browser checks, Windows, Wispr, audible speech and real Gmail/Maps use were not tested. Independent review and owner acceptance of this port are pending. The previous implementation and review reports are historical and do not certify this port.
