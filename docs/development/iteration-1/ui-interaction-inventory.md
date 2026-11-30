# Vazhi UI interaction inventory

The [approved route plan](work-item-plans/cr-05-seven-pages.md) defines the Framer-derived pages. The browser evidence below exercises Vazhi with a real Session API. Recognition tests use injected events, and microphone, Wispr and real external actions are separate WI16 checks.

## Shared controls

- **Wordmark, Welcome, Assistant and Settings.** Router links keep the in-memory session and stop current speech on explicit navigation. The product route journey exercises navigation and Settings/Back while preserving task progress. Direct task routes and unknown paths are also covered. The common frame has a keyboard skip link to the focused main landmark. The narrow-screen keyboard and axe case exercises that link.
- **Retry request, Refresh guidance.** The interaction coordinator replays the same mutation ID and version on explicit retry, or reads the current authorized Session projection on refresh. RTL checks the retained retry affordance after an uncertain failure. API and coordinator tests cover replay, stale state, refresh and expiry. Retry takes primary emphasis while recovery is pending.
- **User response and activity indicators.** M01 displays recent text and manual report labels in session-scoped memory, and only a generic acknowledgment for a command off Recording. The UI clears them with the session. Working, speaking and unavailable states come from active work or the M03 provider. Browser and RTL cover the successful and error paths.

## Home and Assistant

- **Get started.** A React Router link opens Assistant. It submits no goal. The seven-page journey verifies the destination.
- **Get help with email, Get help with directions.** The controls open a session if needed and submit supported text through M04/M05. A current task is resumed through its route. A Maps request without a destination shows the real clarification. The browser journey exercises both shortcuts and a subsequent destination answer.
- **Start guidance and the Speak or type microphone.** Start guidance opens the real Session and focuses the native review field. The large microphone link opens Recording and can open the session. The browser handles microphone permission after a deliberate on-device capture action in the eligible context. RTL and the keyboard browser case verify the native field and navigation. Windows Wispr activation remains manual.
- **Native request editor, Send request, Clear.** M02 accepts typed, IME and agent-independent Wispr input. Submit uses the versioned Session interaction. Clear removes the draft locally and puts keyboard focus back in the field. RTL covers explicit submit, IME, blank and length rules and clear behavior. The journey exercises real typed resolution.
- **Return to your task; End session, Keep going, End session confirmation.** Returning reads the projected destination without an interaction. End confirms before using the Session DELETE contract; Keep going dismisses locally. RTL checks focus and the browser lifecycle case checks clearing through actual DELETE.

## Settings

- **Language.** Updates one of the three supported M14 language preferences through the versioned `PUT /preferences` request. It updates document language and localized screen text. Browser scenarios exercise English, Tamil and Hindi. Tanglish and Hinglish remain supported command variants.
- **Speech speed.** Versioned M14 preference passes to M03. Browser integration checks actual media events at 0.8×.
- **Guidance text size.** M14 updates rendered instruction and cue text. The browser journey verifies 30 px guidance after returning from Settings.
- **High contrast.** The M14 boolean maps to the high-contrast presentation tokens. The browser case toggles it and runs axe. Its usability with Windows assistive technology remains manual.
- **Return to your task or Back to Assistant.** This route link preserves the session and sends no task evidence. The browser lifecycle and Settings/Back cases verify state preservation.

## Recording

- **Speak a command, Stop listening.** M02 starts on-device capture only on explicit action when M04 projects contextual aliases. Stop aborts and drops unfinished capture. Provider start, uncertainty, permission refusal and unavailable states produce actual status text. The browser integration verifies one mutation for duplicate finalized events and zero mutations for a late result after navigation. Unit checks cover recognition result handling and cancellation. Real device recognition and permission behavior remain manual.
- **Request editor, Send request, Clear, Return to your task, Back to Assistant.** Reuses the native editor and versioned Session path. The field is read-only while capturing, and capture aborts on leaving. The browser checks typed submission and the guarded destination. These controls remain usable if recognition fails.

## Guidance and Completion

- **I did this.** M01 sends the projected expected outcome through the Session interaction. M09 evaluates the evidence and M08 determines progression. Both workflows pass live browser integration. The last step renders Completion below 100%. Success requires sufficient user-reported evidence. A completion check cannot observe or perform work in Gmail or Maps.
- **Speak a command and Speak or type.** Navigate to the same Recorder with current task context. Automated tests cover capture navigation, release, duplicate events and authorized advancement. On-device recognition and ordinary Wispr input stay separate.
- **Listen to guidance.** M03 replays the visible instruction or feedback at the current language and rate. The browser audio case exercises a real local clip in each supported language. Windows sound and pronunciation remain manual.
- **Repeat, Simplify, Pause, Resume, Cancel task.** Clicks are scoped to actions exposed by the current API projection. Repeat and Simplify keep the step ordinal. Pause and Resume preserve the task, with evidence unavailable while paused. Cancel prompts first, and only explicit confirmation requests cancellation. Browser lifecycle and workflow cases exercise these actions and the guarded route transitions.
- **Report a mistake, I’m not sure and named corrections.** Native disclosure reveals supported evidence actions. An uncertain report keeps the current step, and M08 can recover to an earlier step after a recognized issue. Browser Gmail/Maps cases exercise the reported corrections and API cases exercise insufficient and uncertain evidence.
- **Dictation help, Previous cue, Next cue, Listen to cue.** Displays one M11 prompt at a time. Navigation preserves the step and stops previous audio. Listen uses the visible cue and current speech speed. Browser tests exercise cue order and zero task mutations. Dedicated component coverage and cue boundaries are part of CR-07. Real host dictation into external fields is pending WI16.

## Success

- **Do another task.** Returns to Assistant with settings intact. The browser journey completes Gmail, starts Maps and resolves the destination in the same session.
- **Listen to guidance.** Replays the completion message through M03. The controller's repeat/rate contract is tested. This button uses the same replay action as Guidance.
- **Welcome.** Returns Home with the session in memory. Success and its 100% indicator remain subject to authoritative completion on every visit. Direct Success and refresh checks verify that old URLs cannot produce a false completed state.
