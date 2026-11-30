# CR-02 implementation

The [voice commands plan](../work-item-plans/cr-02-voice-commands.md) and [workflow completion bar plan](../work-item-plans/cr-02-progress-display.md) were independently approved under I1-DEV-07. M02, M04, M08, the Session API, the frontend coordinator and M01 received scoped changes.

- A foreground, user-initiated, local browser recognizer is available for exact, high-confidence short commands. It waits for recognition to end, ignores duplicate finals, rejects conflicting finals and checks that the captured session revision is still current. The command uses the versioned interaction path. General Wispr and typed input retain explicit review and submission.
- M04 supplies available commands in the task projection and interprets supported English, Tamil, Hindi and code-mixed confirmations. M09 evaluates the user report and M08 applies the transition. Questions, quoted text and uncertain or negative confirmations do not advance the step.
- M08 projects completed, current and total steps. The accessible native bar displays a localized percentage rounded down. Recovery can reduce the count. Pausing or cancelling holds it. Only the completed state reaches 100%.

## Verification on 2026-11-30

- Backend `uv run --locked --offline pytest --cov=vazhi --cov-report=term` passed **503 tests**, **95% total coverage**. The two amended API cases first failed with the progress field missing and passed after implementation. `ruff check .`, `ruff format --check .` and `mypy src` passed.
- Frontend `npm run lint`, `npm run format:check` and `npm run build` passed. The production build includes `tsc --noEmit`.
- Frontend `node node_modules/vitest/vitest.mjs run --coverage` passed **23 tests**, **77.64% global line coverage**, with `VAZHI_SESSION_TEST_URL` pointing to an isolated Windows Uvicorn listener. The live Session API case executed.
- Browser `node node_modules/@playwright/test/cli.js test` passed **5 cases** through Vite and that test run's own real FastAPI instance. A synthetic recognizer produced duplicate finalized events, and exactly one API mutation advanced the workflow. The native bar showed 0% before the report and 12% after it. The existing axe browser assertion also passed.
- `git diff --check` passed before these reports were added. Actual Windows mic, language pack recognition, Wispr, audible output and external action evidence remain **NOT TESTED** by these commands.
