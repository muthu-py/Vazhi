# Work Item 12 · M03 Speech Synthesis

## Metadata and scope

Draft 0.1 · Phase I1-D · Codex · 2026-11-30. M02 has delegated technical acceptance. Separate reviewer `/root/frontend_review` approved this plan under I1-DEV-05. Detach handlers and invalidate their generation before browser cancellation. FR-03.08 bundled audio is P1 and remains deferred. [Tracker](../iteration-1-progress.md)

FR-03.01–03.08 and NFR-10.03 call for browser speech, locale and speed configuration, replay, cancellation, non-overlap and text fallback. M10 supplies guidance wording. M03 accepts fixed guidance text and makes one browser speech request at a time. WI13 will coordinate playback with input and keep text visible. Device voices, audio output and pronunciation require real-host checks. This work adds no provider dependencies.

## Proposed design

Use `frontend/src/modules/speech_synthesis/` with a public `index.ts` and one controller implementation. Expose an injectable provider interface around voice inventory, voice-change subscription, utterance creation, speaking and cancellation. The browser adapter uses `speechSynthesis` and `SpeechSynthesisUtterance` when both exist. Prefer an exact language match, then an available same-language regional voice. Report unavailable if there is no suitable voice. Keep other-language audio silent and preserve visible text through the consumer. Each attempt rereads inventory so a later trial can use asynchronously loaded voices.

The controller accepts `{ text, language, rate }` from approved guidance and preferences. Return a status projection of `idle`, `starting`, `speaking`, `unavailable` or `error` and let a consumer subscribe to updates, including voice availability. Expose explicit speak, repeat, cancel and dispose operations. A generation counter invalidates stale callback events. Starting a request cancels the previous utterance, repeat uses the last requested instruction, and dispose releases listeners, handlers and the pending utterance. Reject blank speech and rates outside 0.7–1.2 safely. Tests use an injectable fake. Browser integration and M01 presentation come later.

## Implementation and verification

Test locale order, async inventory, speed, replay, provider absence, missing target voice, error/cancel/stale callback handling and cleanup with Vitest. Run the locked frontend quality commands. Ask the separate reviewer for plan approval and a technical acceptance verdict. Real audio and Windows voice availability remain separate WI16/WI18 checks. Apply Vazhi Voice Interaction, Architecture, Development Workflow, Code Review, Safety and Privacy, React Best Practices and TDD Workflow.
