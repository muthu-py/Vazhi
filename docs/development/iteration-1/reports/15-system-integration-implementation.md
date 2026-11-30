# Work Item 15 · System Integration

The complete Vazhi UI now drives both real backend workflows. Under owner-approved I1-DEV-06, M10 renders M11's existing static field cues against the authoritative M06 step. M08 validates the active context. Session stores and replays the immutable projection. The UI shows one optional cue at a time and does not mutate the session when moving between cues. A preference-only change retains the existing cue language until a task guidance render, such as repeat or resume. [Plan](../work-item-plans/15-system-integration.md) · [Decision register](../../../decisions/decision-register.md)

- Two new focused API cases failed on the missing field before implementation and then passed. Locked Ruff lint, Ruff formatting, strict mypy and pytest with coverage passed. The full backend suite passed 491 tests with 95% combined statement and branch coverage.
- ESLint, Prettier, strict TypeScript and Vite build passed. The full frontend Vitest command with a loopback Uvicorn backend and `VAZHI_SESSION_TEST_URL` passed 20 tests with 84.46% frontend line coverage.
- Playwright against Vite and the real FastAPI backend passed all four tests, including both complete browser workflows, recovery, pause/resume and unchanged version during local cue navigation. The test operator evidence was synthetic. Real external application use remains WI16.

Applied API Design, FastAPI Patterns, Python Patterns, Python Testing, TDD Workflow, Verification Loop, E2E Testing, React Best Practices, Vazhi Architecture, Development Workflow, Code Review, Voice Interaction, Safety and Privacy and Accessible UI. [Independent validation](15-system-integration-validation.md)
