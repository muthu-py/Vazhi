# Work Item 16 · Real Application Workflow Validation

Draft 0.1 · Phase I1-E · Codex · 2026-11-30. WI15 has technical acceptance. Separate plan review applies under I1-DEV-05. [Tracker](../iteration-1-progress.md)

Separate reviewer `/root/presentation_review` approved Draft 0.1 on 2026-11-30 under I1-DEV-05. They confirmed the real-app, host voice, typed fallback and minimization requirements. Operator evidence remains required for acceptance.

## Scope and procedure

Validate UC-01–03, NFR-12.04/09 and SC-01–05 on Windows with a supported browser, host Wispr and the real Gmail and Maps sites. Use a production-mode local build and a loopback origin. The human operator performs every action and reports the results. Use a consented test Gmail account or recipient and a public Maps destination. Keep credentials, recipient, email contents, private addresses, raw audio and screenshots of private apps out of the chat and evidence.

1. Open Vazhi, start a session, use host Wispr to dictate a goal into the Vazhi field, correct the draft and explicitly submit. Verify visible guidance. Listen to the instruction where a supported browser voice is available and note any unavailable voice honestly.
2. Ask for Gmail guidance. In actual Gmail, open Compose, enter the test recipient, subject and message, use the corresponding dictation help where available, review the details and send the test email yourself. Confirm each outcome in Vazhi after the real action and check Gmail's sent confirmation. Exercise a reported correction before sending.
3. Ask for Maps public transport. Use a request without a destination to exercise clarification. In actual Google Maps, enter a public origin and destination and choose public transport. Verify real route options before reporting success in Vazhi. Exercise an incorrect selection recovery where practical.
4. Across the two workflows, exercise repeat, simplify, pause, resume, and cancellation. Rerun a short task with typed input and visible guidance to verify fallbacks. Verify locale/prefs and note the actual voice availability.
5. Record browser and Windows versions, and PASS, FAIL or NOT TESTED for each group. Describe deviations without private data. Distinguish operator-reported outcomes from DevTools/API observations. No automatic external-app observation is in scope.

## Approval and stopping condition

Use real manual evidence for technical acceptance. Browser automation already tested Vazhi's reporting and integrated state. It cannot substitute for the real Gmail, Maps, Wispr, and audible browser checks. When the operator is unavailable, keep WI16 open and I1-F gated. Apply E2E Testing, Verification Loop, Vazhi Accessible UI, Voice Interaction, Safety and Privacy, Development Workflow and Code Review.

## Execution checkpoint

**Current build.** The corrected [local Vazhi walkthrough](http://127.0.0.1:23012/) runs in the separate `vazhi-corrective-validation` Compose project. Both services passed health checks, and the browser suite passed all 14 cases against its Nginx origin. Use the [corrected Windows checklist](../wi16-windows-checklist.md) for the operator results. This remains **BLOCKED** on actual operator evidence.

The original pre-correction smoke used `vazhi-manual-validation` at port 23011. Its infrastructure check passed. Real Gmail, Maps, host Wispr, and audible speech results remain **NOT TESTED**.
