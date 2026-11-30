# CR-01 · Corrective assessment

Draft 0.1 · 2026-11-30 · Codex. The owner authorized the corrective sprint and independent technical approvals. [Decision register](../../../decisions/decision-register.md)

Independent reviewer `/root/correction_review` approved the assessment and verified its source, REST, native voice inventory and live test findings. CR-01 is technically accepted. The implementer inspected the visual references.

## Evidence and findings

- Git was clean at `7f926d3`. The current frontend uses the native M02 input and user submission. There is no browser recognition provider. The confirmation button uses the real structured outcome and correct task/step metadata. M04 recognizes contextual “yes”, but the earlier alias set rejects the reported whole phrases “Done”, “I did it”, “முடிச்சிட்டேன்”, “Mudichiten”, “हो गया”, and “Ho gaya”. The separate reviewer verified these cases over the API. A negated statement and a question about the next step preserved the current step.
- Native Windows speech registry enumeration found English voice tokens and no Tamil or Hindi tokens. The separate reviewer observed no voices exposed by headless Chromium in the current harness. M03 accepts matching locales and has a visible fallback, but no bundled audio. The inventory and missing fallback explain why there is no available localized playback in these probes. They do not establish audible results in the operator's browser.
- The live session frontend test passed independently and for the implementer against an explicitly started Uvicorn process on an ephemeral port using `VAZHI_SESSION_TEST_URL` and `node node_modules/vitest/vitest.mjs run tests/integration/session-live.test.ts`. The prior failure was not reproduced. The old loopback endpoint timed out in the current sandbox. Make live integration startup reproducible before CR-07.
- The published Framer reference loaded in the in-app browser. Screenshots for all seven supplied paths showed the common green and white palette, wide welcome/assistant/settings layouts, centered microphone and listening mockup, narrower guidance and task check panels, and a green success surface. Several prototype controls lack functional backend bindings. CR-04 will map them to approved capabilities.

## Verification and progression

Independently compare these findings against the source, REST probe, browser inventory and test output. CR-02 adds a bounded, foreground command path without changing general Wispr input. CR-03 handles provider failure and missing localized voices. CR-04 onward is separately planned. Host microphone behavior, genuine pronunciation and actual external workflows remain manual validation.
