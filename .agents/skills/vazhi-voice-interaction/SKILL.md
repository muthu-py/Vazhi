---
name: vazhi-voice-interaction
description: >-
  Enforces Vazhi's voice-first architecture: user-operated host Wispr Flow
  dictation via standard browser input, explicit submission, mandatory typed
  fallback, browser SpeechSynthesis output, audio coordination, and
  multilingual/code-mixed handling within approved scope. Use when designing,
  building, or reviewing voice input, TTS, audio coordination, or conversation
  turn handling.
---

# Vazhi Voice Interaction

## Purpose

Preserve the clean boundary between host-operated Wispr Flow dictation, browser speech synthesis, audio coordination, typed fallback, and backend conversation management.

## When to Use

- Designing or implementing M02 (`voice_input`), M03 (`speech_synthesis`), `audioCoordinator`, `interactionCoordinator`, or M04 (`conversation`).
- Implementing multilingual/code-mixed aliases (English, Tamil, Hindi, Tanglish, Hinglish) or guidance speech output.
- Reviewing voice UX, speech playback lifecycle, or Wispr Flow integration boundaries.

## Required Project References

- [ADR-0003 · Wispr-first voice input](../../../docs/architecture/adr/0003-wispr-first-input.md)
- [System constraints SC-01 & SC-08](../../../docs/requirements/system-constraints.md)
- [Functional requirements FR-02, FR-03 & FR-04](../../../docs/requirements/functional-requirements.md)
- [Module catalogue M02, M03, M04, M10, M11](../../../docs/architecture/module-catalogue.md)
- [System data flow DF-02, DF-04, DF-06, DF-09](../../../docs/architecture/system-data-flow.md)
- [Approved technology stack TS-03](../../../docs/architecture/technology-stack.md) and [Open decisions](../../../docs/decisions/open-decisions-and-risks.md)

## Mandatory Constraints

1. **Wispr Flow is host-operated (SC-01, SC-08):** Wispr inserts text into whichever input field the user has focused using standard OS/browser text events. Never assume, import, or invent an undocumented Wispr SDK, API, or IPC bridge.
2. **Explicit user submission & review (FR-02.03, FR-02.04):** Users must be able to review and edit dictated text in Vazhi's input field before explicit submission. Never auto-submit on dictation pause or raw input events.
3. **Mandatory typed fallback (FR-02.05, NFR-10.02):** Manual keyboard typing must always work identically to Wispr-inserted text. Missing Wispr installation must never block application startup or usage.
4. **Browser `SpeechSynthesis` primary TTS & visible text fallback (FR-03, NFR-10.03):** Use Web `SpeechSynthesis` behind a replaceable provider boundary (`speechProvider`). Always display equivalent visible guidance text even when speech voices fail or are unavailable; never claim voice clarity without Windows device verification.
5. **Optional browser `SpeechRecognition` (FR-02.08):** Keep Web SpeechRecognition strictly optional/secondary behind an availability check; never make it mandatory.
6. **Separation of concerns & audio coordination (FR-03.07):** Keep M02 (Voice Input), M03 (Speech Synthesis), and M04 (Conversation Management) decoupled. Sequence speech and listening via the frontend `audioCoordinator` so assistant TTS does not overlap itself or collide with active dictation/listening.
7. **Approved control commands & short guidance:** Support explicit clarification, `repeat`, `pause`, `resume`, `help`, and `cancel` across turns (FR-01.06, FR-04, DF-09). Keep spoken instructions short (~12 words or fewer where practical, NFR-04.02).
8. **Bounded multilingual & code-mixed scope (NFR-11):** Support configured `en-IN`, `ta-IN`, `hi-IN`, Tanglish, and Hinglish aliases deterministically; handle empty, unsupported, or ambiguous input by asking for clarification without advancing task state, and never claim unrestricted multilingual comprehension.

## Recommended Practices

- Keep M02 (`voice_input`) and M03 (`speech_synthesis`) focused on local browser events/playback; emit typed intents/events to `interactionCoordinator` rather than calling backend HTTP endpoints directly from UI components.
- Cancel in-flight `SpeechSynthesis` utterances cleanly on `cancel`, `pause`, or user-initiated new input, and support `0.7x-1.2x` playback speed preferences (NFR-03.09).
- Handle IME/composition and standard React `onChange`/input events cleanly so Wispr-injected text and manual edits behave predictably.

## Execution Procedure

1. Verify which module (M02, M03, audio coordinator, M04, M10, M11) owns the change and confirm its LLD is approved.
2. Check input paths: Wispr standard text insertion, manual typing, review/edit, explicit submit, and empty/invalid input handling.
3. Check output paths: voice selection by BCP 47 tag, `0.7x-1.2x` speed, cancel/repeat/non-overlap, and graceful fallback to text-only when `speechSynthesis` or regional voices are absent.
4. Test state/audio lifecycle in Vitest (mocking browser speech APIs cleanly) and verify real Windows Wispr/TTS limitations are noted for manual host testing.

## Validation Checklist

- [ ] Zero references to any assumed Wispr SDK/API; relies solely on standard browser input events.
- [ ] Users can inspect/edit dictated text before explicit submission; manual typing works identically.
- [ ] Audio coordinator prevents overlapping TTS playback and cancels cleanly on user action.
- [ ] Unavailable `SpeechSynthesis`, missing Tamil/Hindi voices, or unavailable `SpeechRecognition` degrade gracefully to visible text without errors.
- [ ] Empty, ambiguous, or unsupported voice/text inputs never advance task progress.
- [ ] Spoken guidance templates stay concise and support repeat, pause, resume, help, and cancel.

## Completion Criteria

- Voice input, speech synthesis, and coordination logic pass unit/integration tests with mocked browser speech APIs, cleanly handle missing voice/Wispr environments, and document Windows hardware/voice verification requirements accurately.

## Prohibited Changes

- Auto-submitting dictated input without explicit user confirmation/submission.
- Inventing Wispr APIs or attempting to inject/control text inside external Gmail/Maps windows.
- Persisting raw voice recordings by default or logging sensitive user utterances.
- Coupling M03 speech synthesis to React presentation components or backend domain rules.
