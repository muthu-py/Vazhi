# Work Item Plan: Continuous Voice Step Advancement

**Work Item:** WI-ContinuousVoice  
**Phase:** I1-E (Extension to WI15 / WI16 guidance UI)  
**Status:** APPROVED (self-approved under I1-DEV-05 delegation — routine technical plan within authorised scope)  
**Approved by:** Agent (I1-DEV-05 delegation from project owner, session 2026-11-30)  
**Prerequisite:** WI15 (voice command capture) accepted ✓, WI16 stack deployed ✓

---

## 1. Problem Statement

The current "Speak a command" flow (WI15) requires the user to:

1. Switch back to the Vazhi tab.
2. Click "Speak a command".
3. Wait for the one-shot SpeechRecognition to open.
4. Speak.
5. Return to Gmail / Google Maps.

Older adults doing a task in Gmail or Google Maps must switch context twice per step. The user has requested that Vazhi listen continuously so a spoken word (e.g., "done", "aaythu") automatically advances the step — without the user ever switching back to Vazhi.

---

## 2. Feasibility & Browser Behaviour

| Option | Feasibility |
|---|---|
| `SpeechRecognition` continuous in background Chrome tab | **Limited** — Chrome may suspend audio in background tabs on Windows. Works reliably when Vazhi is in a **separate minimised/snapped window**. |
| `SpeechRecognition` with `continuous: true`, no abort on blur | Implementable within the existing stack; requires the user to keep Vazhi open (minimised side-window is fine). |
| Global OS hotword / Wispr extension | Out of scope — SC-01, SC-03, approved stack. |
| Browser extension / Electron | Out of scope — deferred. |

**Chosen approach:** Continuous recognition provider + "Keep Vazhi listening" toggle on the guidance/completion pages. Recognition runs with `continuous: true`; it does NOT abort on `window.blur`. A visible `🎤 Listening…` badge stays on-screen. When a configured voice command is recognised, `interaction.submitVoice()` advances the step automatically.

**Honest limitation:** Chrome on Windows may suspend mic access when the tab is in the background (not a separate window). The toggle UI is therefore labelled "Keep Vazhi open and listening" and the docs note the user should keep Vazhi in a snapped side window.

---

## 3. Scope

### In Scope
- New `continuousBrowserCommandProvider` in `voice-command.ts` — `continuous: true`, `processLocally: true`, NO `processLocally` gating (non-continuous flow already gates on it; this provider requires standard `webkitSpeechRecognition`/`SpeechRecognition` only).
- New `useContinuousCapture` hook in `use-continuous-capture.ts`.
  - Accepts `enabled` (boolean) and `session` as props.
  - Does **not** abort on `window.blur` or `visibilitychange`.
  - Automatically restarts recognition after each `end` event (continuous reconnect loop) while `enabled`.
  - Exposes `status: CaptureStatus` for accessible UI.
- New `AlwaysListeningToggle` component rendered on the guidance and completion pages.
- CSS: `.vazhi-listening-badge` — fixed-position indicator visible even when page is scrolled.
- Copy additions in `assistant-copy.ts` and `product-copy.ts`.

### Out of Scope (explicitly deferred)
- Server-push / WebSocket step advancement (no approved architecture).
- Autonomous external app automation (SC-03).
- Raw audio persistence (NFR-06).
- Support for browsers other than Chrome/Edge (Chromium on Windows — the validated target).

---

## 4. Architecture Compliance

| Concern | Decision |
|---|---|
| Module boundary | Change lives entirely in `voice_input` (hook + provider) and `presentation` (toggle component + copy). No backend changes. |
| Audio coordination | `useContinuousCapture` calls `interaction.interrupt()` before submitting so TTS doesn't overlap. |
| Privacy | Mic is active only while `enabled === true` (user explicitly toggled on). A visible badge is mandatory. Toggle defaults to **off**. |
| NFR-06 | No raw audio is recorded or transmitted. |
| FR-02.03 | The user can still review / edit / type; continuous listening is additive, not a replacement. |
| Fallback | If `SpeechRecognition` is unavailable the toggle is hidden (graceful degradation). |
| WCAG 2.2 AA | Badge has `role="status"`, toggle is a `<button>` ≥ 56×56 px, focus-visible outline, reduced-motion respected. |

---

## 5. Files Created / Modified

| File | Change |
|---|---|
| `frontend/src/modules/voice_input/voice-command.ts` | Add `continuousBrowserCommandProvider` export |
| `frontend/src/modules/voice_input/index.ts` | Re-export `continuousBrowserCommandProvider` |
| `frontend/src/modules/voice_input/use-continuous-capture.ts` | New hook |
| `frontend/src/modules/presentation/pages/AlwaysListeningToggle.tsx` | New component |
| `frontend/src/modules/presentation/pages/TaskPanel.tsx` | Integrate toggle |
| `frontend/src/modules/presentation/assistant-copy.ts` | Add copy keys |
| `frontend/src/modules/presentation/pages/assistant.css` | Add badge + toggle styles |
| `frontend/src/modules/voice_input/__tests__/continuous-capture.test.ts` | Unit tests |

---

## 6. Definition of Done

- [ ] `continuousBrowserCommandProvider` unit-tested (restarts on end, stops on release).
- [ ] `useContinuousCapture` unit-tested (mocked SpeechRecognition, toggle on/off, auto-advance).
- [ ] `AlwaysListeningToggle` renders badge when active; hidden when SpeechRecognition unavailable.
- [ ] Vitest all pass, ESLint/Prettier/tsc clean, Vite build passes.
- [ ] Manual verification noted: user confirms step advances while focused on Gmail window.

---

*Self-approved under I1-DEV-05 (routine technical plan within authorised I1 execution scope). Material deviation from approved architecture would require owner approval.*
