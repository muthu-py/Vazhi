# Work Item 14 · M01 Presentation

Draft 0.1 · Phase I1-E · Codex · 2026-11-30. WI11–13 and the I1-D technical exit are accepted under I1-DEV-05. [Tracker](../iteration-1-progress.md)

Separate reviewer `/root/presentation_review` approved this plan under I1-DEV-05. The reviewer requested evidence of reflow, keyboard and live regions, visible primary actions, contrast and privacy.

## Requirements and design discussion

FR-01.01–01.07 and NFR-03/04 require an accessible, responsive assistant with current instruction, task status, a reviewed user reply, controls, language and accessibility preferences, and visible processing, speech and recovery feedback. Preserve the plain, light foundation aesthetic, using a single guidance column with a distinct current instruction, restrained blue accent, system fonts for offline language coverage, white surface, visible outline focus and a high-contrast white/black option. Keep settings in a native disclosure with explicit labeled controls. Use 22 CSS px default guidance and adjustable size, minimum 56 CSS px action targets, and an 80 CSS px user-activated focus affordance for dictation or typing. Maintain reflow and use icon-free text controls. Use bundled local strings for Indian English, Tamil and Hindi. Retain the accepted React and Tailwind architecture. The existing foundation probe remains available at a technical route.

The UX search returned an accessible high-contrast style with a marketing-oriented pattern. Adopt its clarity, large text and keyboard guidance. The assistant needs a task workspace and checkable steps, without marketing content or unrelated navigation. Explicit inline help covers the basic first-use need. Optional broader onboarding and unrestricted multilingual recognition remain outside this work.

## Low-level design

The composition root mounts the assistant at `/`, forwarding public M02, M03 and WI13 contracts. M01 presentation receives a controller and reads projections through React subscriptions. Startup has one Start action. In a current task, show a current instruction, current task and lifecycle, contextual report confirmation or reported mistake actions, and secondary repeat/help/pause/resume/cancel controls from the server. Render a short ephemeral last user reply or report in memory and clear it as the session changes. Show guidance text even without speech. A dictation focus button directs the user to the native field and never claims to control host Wispr. Never call Gmail, Maps or an external provider.

Show session errors, refresh or exact retry, and explicit stop. Ask the user to confirm cancellation or session ending in an inline confirmation region. Use labeled preferences whose values come from M14 via the coordinator. Use the backend task projection as the source for lifecycle and progress. Use a skip link, visible focus, semantic live feedback, localized document language, and narrow screen reflow. M01 does not interpret task evidence or map pending text to business actions.

## Quality and acceptance

Apply UI UX Pro Max, Vazhi Accessible UI, Web Design Guidelines, React Best Practices, Architecture, Development Workflow, Voice Interaction, Safety and Privacy, Code Review and TDD Workflow. Test error, wait, input, display, confirmation, preference and keyboard behaviors with RTL. Run ESLint, Prettier, types, Vitest, Vite build and real-browser layout and axe checks. Browser evidence is distinct from Windows assistive technology and real-app evidence. Obtain a separate plan verdict and independent technical acceptance under I1-DEV-05.
