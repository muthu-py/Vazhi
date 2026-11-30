# CR-05 seven Framer-based product pages

Draft 0.1 · 2026-11-30 · I1-DEV-07. Implement the [accepted visual analysis and architecture](cr-04-framer-architecture.md) within the existing React application. Render the Vazhi wordmark, navigation and consistent forest/mint colors and responsive layout. Use distinct headings, genuine states and one primary action per view. Keep native controls, visible keyboard focus and text alternatives.

Approved by the separate presentation reviewer. Verify missing optional projections, settings preservation and cancellation of late microphone events after route exit.

## Route state

- `/` renders Home. Get started opens Assistant. Email and directions send supported goals through the session coordinator. If a session is needed, open it first. If a task is active, navigate to the current task. A Maps goal lacking a destination asks the real conversation question.
- `/assistant` displays the editable native request path and shortcuts. An active task offers a return to its eligible route. A completed or cancelled task does not prevent a new request.
- `/settings` renders four M14 preference cards and holds current task state. A direct start can open a session to use preferences. Updating a preference retains the existing versioned mutation and retry controls. Back to Assistant or the current task uses local navigation.
- `/recording` renders an editable Wispr/typed request and an explicit on-device command control when the current task exposes eligible aliases. An inline message reflects actual microphone events, errors and a supported captured phrase during processing. Leaving the route aborts capture promptly. Stop discards an unfinished short command. General Wispr text can be reviewed and explicitly sent.
- `/guidance` requires an active or paused task. `/completion` represents the final verification step and uses the currently projected instruction and expected evidence. Earlier steps route to Guidance. Completion stays below 100% until the backend advances to complete. Both pages show the task progress bar, user report actions, voice, repeat, simplify, help, pause/resume and cancellation wherever applicable.
- `/success` requires completed state and sufficient user-reported evidence. Render the completion instruction, 100% progress, Listen, Home, and a new task link. An incomplete task returns to its current guarded route. Missing tasks and cancelled tasks return to Assistant. Direct loads and refreshes can lose the in-memory session and show the Assistant start state. No browser persistence.
- `/technical` retains the existing technical page. Unknown routes return to Home. Guards never advance workflow state. Stable shared runtime survives navigation among product pages. Browser history and preference writes must preserve current task projection.

Implement and exercise route flow with real API behind a Vite proxy. Record phone and desktop screenshots from authentic backend states and compare against the published visuals. Verify lower-width reflow, keyboard focus, live regions and target sizes. Maintain the existing traceability for manual host voice, genuine external actions and accessibility checks. Record intentional prototype differences in the route inventory.
