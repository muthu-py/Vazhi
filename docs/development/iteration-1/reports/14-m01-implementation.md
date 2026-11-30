# Work Item 14 · M01 Presentation

The assistant occupies the normal app route and the health probe remains at `/technical`. Presentation consumes the approved interaction, voice and speech contracts. It shows one highlighted action, current guidance and task state, ephemeral user responses, current preferences, recovery, and cancellation confirmation. Localized UI copy covers English, Tamil and Hindi. [Approved plan](../module-plans/14-m01-presentation.md)

`npm test -- tests/integration/assistant.test.tsx` initially failed because the main route still displayed the foundation view. The completed suite passed all 20 frontend tests with the loopback backend, with 87.78% overall line coverage. ESLint, Prettier, strict TypeScript, and Vite build passed. The Chromium Playwright suite passed 2/2 against Vite and the real FastAPI backend. Its 320 CSS px reflow, reduced-motion setting, keyboard focus, primary action, language and both axe contrast checks passed. Real Windows assistive technology, pronunciation and live external apps remain downstream.

Skills applied include UI UX Pro Max, Web Design Guidelines, Vazhi Accessible UI, Architecture, Workflow, Voice Interaction, Safety and Privacy, React Best Practices, TDD Workflow, E2E Testing and Code Review.
