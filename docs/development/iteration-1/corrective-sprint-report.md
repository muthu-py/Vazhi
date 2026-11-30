# Vazhi Iteration 1 corrective sprint

The corrected build is ready for the Windows walkthrough. Eight corrective items cover assessment, implemented changes, technical verification and operator preparation. WI16 still requires operator evidence. Original Iteration 1 progress is **15/19 work items accepted (79%)**, **12/12 modules accepted** and **4/6 phases accepted**. Corrective items are tracked separately.

## Root causes and corrections

- **Voice progression.** The old screen accepted host Wispr text only as an editable draft. REST tests showed that conversational confirmations such as Tamil, Hindi and code-mixed “Done” variants were not recognized consistently. The correction adds one-shot, user-initiated on-device command capture when the browser supports it. Exact contextual aliases, revision checks, confidence, duplicate filtering and teardown protect progression. M04 interprets the turn, M09 classifies the user's report and M08 decides progression. General Wispr and typed drafts retain edit and explicit submission. [Assessment](work-item-plans/cr-01-assessment.md) · [Voice findings and verification](reports/cr-02-validation.md)
- **Tamil and Hindi output.** The inspected Windows voice registry lacked those two locales, and headless Chromium returned no voices. M03 now prefers a same-language browser voice and plays an exact bundled clip before declaring audio unavailable. Offline Debian eSpeak NG generated 338 clips from fixed Vazhi narration. The app keeps translated visual text, repeat, speed and interruption. Actual Windows audibility and pronunciation remain open. [Speech plan](work-item-plans/cr-03-multilingual-speech.md) · [Provenance](speech-audio-provenance.md)
- **Framer and progress.** The seven published routes were inspected at desktop and phone widths, then implemented as one React frontend with shared runtime. M08 projects current, completed and total steps. The percentage rounds down, recovery may reduce it, and only sufficient reported completion reaches 100%. Guidance, Completion and Success are guarded by real state. Native preference controls, truthful recording states, visible fallback and responsive targets replaced prototype-only behavior. [Visual comparison](reports/cr-05-implementation.md) · [UI inventory](ui-interaction-inventory.md)
- **Existing verification gaps.** The prior live frontend test pointed at an unreachable origin. The new isolated harness supplies its own actual endpoint. Targeted M11 tests cover one-at-a-time rendering, cue bounds and audio behavior. Capture treats a weak or conflicting final as unclear and releases the provider before any submission. [Regression results](reports/cr-07-implementation.md)

## Plans, decisions and review

The [tracker](iteration-1-progress.md#corrective-sprint-under-i1-dev-07) links each approved corrective plan and its implementation or validation. I1-DEV-07 records the scoped permission to reopen work, submit qualified voice commands automatically, add localized audio and implement the Framer design. I1-DEV-08 records the separate percentage-bar request. A separate reviewer approved each plan and verified its scoped deliverable under the owner's delegation. [Decision register](../../decisions/decision-register.md)

The initial progress projection and later UI retain M08 as the sole workflow authority. Session handles and replies stay in memory. Recording shows the actual recognized phrase during processing and only a localized acknowledgment after route exit. A hard refresh can discard the client session handle. The Framer editor and public site served as design references for local code.

Independent findings were resolved before acceptance. They included incorrect audio playback rate after source assignment, temporary route follow data in browser history, a late Home-navigation race and loss of the recent-response display. Regression tests verify resolved behavior, uncertain audio/voice failures and guarded completion.

The updated areas are the backend M04, M08 and Session pipeline and their HTTP regression tests. The frontend changes cover composition-root routes, M01 pages and styles, M02 command capture, M03 audio, the interaction coordinator, Session transport, Docker public asset copy and corresponding unit, RTL and browser suites. The offline audio generator, local-vs-live verification harness, 338 clips, manifest, plans and reports are in the workspace. `git status --short` lists exact working-tree paths.

Vazhi workflow, architecture and code review guidance governed plan eligibility and public boundaries. Voice interaction, safety/privacy and accessible UI guidance shaped capture, evidence and controls. UI design and React guidance informed the visual and component choices. TDD, Playwright and the verification loop were used for regressions, build, type, lint, coverage, dependency checks and diff review. The project coverage gates were applied.

## Verified results

- **PASS.** 503 backend tests with 95% combined coverage and 34 frontend tests with 76.43% line coverage. The live frontend Session test executed. Type, format and lint gates passed.
- **PASS.** 14 Playwright cases passed against both the isolated native stack and the built Compose stack, including browser playback in all three languages, axe, session expiry and both Vazhi workflows. The desktop and mobile visual results used actual application states. [Guidance capture](../../../.vazhi-tools/product-screenshots/guidance-390.png) · [Success capture](../../../.vazhi-tools/product-screenshots/success-1280.png)
- **PASS.** 20 concurrent sessions, 240 measured native HTTP turns, 15.36 ms p95, zero errors. Both local containers healthy and private backend inspected. Dependency scans returned zero known findings for the audited lockfiles. [Commands, measurements and limitations](reports/cr-07-implementation.md)
- **NOT TESTED.** Physical microphone and Wispr on the target setup, audible clarity in English/Tamil/Hindi, actual Gmail/Maps actions, Windows screen reader, manual zoom and remote CI of this working tree. A clean cache-free deployment run remains part of WI19.

## Run and complete the Windows walkthrough

The corrected local build listens on port 23012. To restart it from the repo root in PowerShell, set `$env:VAZHI_HOST_PORT = "23012"` and run `docker compose -p vazhi-corrective-validation up --build --detach --wait --wait-timeout 100`. The [operator checklist](wi16-windows-checklist.md) records the exact evidence needed. [Open corrected Vazhi](http://127.0.0.1:23012/)

WI16 is blocked until an operator returns those results. WI17 system testing, WI18 accessibility and voice validation, WI19 deployment validation, and final MVP acceptance remain pending their roadmap prerequisites. Local corrective tests provide early evidence for those items.
