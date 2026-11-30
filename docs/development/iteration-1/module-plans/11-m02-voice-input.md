# Work Item 11 · M02 Voice Input

## Metadata

Draft 0.1 · Phase I1-D · Codex · 2026-11-30. Prerequisite backend exit verified by a separate reviewer. This draft awaits that reviewer's plan verdict under I1-DEV-05. [Tracker](../iteration-1-progress.md) · [Decision register](../../../decisions/decision-register.md)

## Requirements, scope and ownership

- FR-02.01–02.05 and SC-01/08 use a native browser textarea. The user focuses it and operates host Wispr, reviews or corrects the inserted text, and explicitly submits. The same field accepts typing and paste without Wispr.
- FR-02.06 accepts Unicode without language inference or script filtering. The backend retains goal and language interpretation. FR-02.07 rejects blank input and values over the REST limit of 1,000 Unicode code points.
- NFR-03/04 apply to a visible label, visible and announced validation, keyboard operation, visible focus and 56 CSS px action targets. The presentation owns placement and localization of supplied strings. A separate 80 CSS px voice affordance is part of M01 if used.
- FR-02.08 is optional P1. Keep browser recognition for a later separately scoped change. Real host testing remains WI16/WI18. M02 owns only the temporary draft, composition and local validity. M03 and WI13 own audio coordination and M01 owns page layout.

## Proposed low-level design

Use `frontend/src/modules/voice_input/VoiceInput.tsx` and its public `index.ts`. Expose a `VoiceInput` form with localized label, help, submit, clear, and error strings, a `busy` flag, an optional `onInputActivity` notification on focus or editing, and `onSubmit(text): boolean`. A true return means the coordinator took ownership of the submitted value and the input can clear. A false result keeps the draft. Async transport and retries belong to WI13. A form submit originates from explicit activation of the submit button, with Enter in the textarea preserved for editing. Suppress form submission during IME composition. The clear button resets local draft and validation. Busy state prevents duplicate activation and preserves a draft the coordinator has yet to accept.

Validation checks trimmed input against the backend character limit using code-point counting. The component sends only reviewed text to the consumer. It holds no recordings, account details, or persistent transcript. Native input avoids a new browser provider abstraction and supports standard input events. The module does not render a listening or recording state, switch application focus, or call Wispr. The Iteration 0 foundation route stays available until the presentation integration.

## Implementation and quality plan

Use Vazhi Architecture, Development Workflow, Voice Interaction, Accessible UI, Safety and Privacy, React Best Practices, TDD Workflow and Code Review. Write RTL tests before source for inserted text, editing, explicit submit, no automatic submit, typing, blank and oversized Unicode input, non-Latin and IME input, coordinator refusal, clear and busy controls. Use a semantic form error association and verify keyboard interaction in RTL. Run locked npm dependencies, ESLint, Prettier, strict TypeScript, Vitest and Vite build. Seek independent plan review and then independent implementation verification. Confirm real Wispr operation only in its owning Windows checks.

## Risks and open decisions

The browser cannot observe the external Wispr recording state. Focus/activity callbacks tell the coordinator only about browser interaction. Native text events establish compatibility at the browser boundary. Real dictation accuracy and installer availability require manual evidence.

## Approval and revision history

Draft 0.1 was approved by `/root/frontend_review` under I1-DEV-05 on 2026-11-30. The reviewer verified explicit submission, the composition guard, the receipt contract and the deferred host checks. Submit the same trimmed text used for validation.
