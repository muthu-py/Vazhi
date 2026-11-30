# CR-02 · User-initiated voice commands

Draft 0.1 · 2026-11-30 · Codex. CR-01 is technically accepted. Owner authorization I1-DEV-07 covers this change. [Decision register](../../../decisions/decision-register.md)

Approved by separate reviewer `/root/correction_review`. Bind session, version and step, fail closed on timeout or obsolete callbacks, and submit only after recognition ends.

## Scope and design

Address FR-02.01–02.08, FR-04.05–04.07, FR-08.06 and FR-16.04. M04 extends its exact contextual aliases for English, Tamil, Hindi, Tanglish and Hinglish. Negation, uncertainty, questions and quoted phrases cannot report successful completion. Bare “next step” requests help. “Stop” pauses. A reported mistake without a known trigger requests help and keeps the current step. M08 and M09 continue to control progression and evidence.

M04 projects normalized commands for the current active or paused task. Add a read-only `voice_commands` field to the Session task projection. The frontend recognizes only a match to this backend-supplied list before sending the original text through the existing interaction API. It rejects quotes, question endings, partial, unsupported and low-confidence speech. Require the exact session and revision captured when recognition begins. Queue each accepted utterance once through the existing mutation pipeline. Wispr general dictation and typing still require explicit submission and review. Keep the report button.

Use a one-shot browser SpeechRecognition adapter with on-device processing where available. Abort on navigation, loss of focus, hiding, timeout or a competing interaction. Start only by explicit action and show listening only on the browser start event. Stop assistant speech before capture and submit after capture ends. Never retain audio. Browser refusal or absent on-device support uses the visible fallbacks. The MVP makes no background recognition claim.

## Verification and approval

Test RED then GREEN across safe and unsafe REST phrases, active and paused availability, provider events, confidence, captured revision, duplicate finals, teardown, typed/button fallbacks and coordination. Independent review under I1-DEV-07 precedes implementation and technical acceptance. Actual microphone and voice behavior remains manual verification.
