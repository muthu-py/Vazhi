# PiP step navigation and window behavior

**Draft 0.1 · 2026-11-30 · owner approved**

## Objective and eligibility

Revise the owner-approved [M01 PiP addendum](../module-plans/14-m01-pip-guidance-addendum.md) on the corrective-sprint baseline. The owner requested PiP-only Back, Next and final Done, confirmed that Back changes the actual task step, and clarified that floating guidance should close when the task ends. M01 and M08 have accepted baselines; the PiP port itself remains pending independent verification and owner acceptance.

## Scope and proposed behavior

- Show Back and Next in the floating window; show Done instead of Next on the final step. Keep the existing main-page controls and layout as they are.
- Back requests the preceding workflow step from M08, disabled on the first step or while busy, paused or recovering from an error. It changes the authoritative session and therefore the main page reflects the same step. Progress decreases to match the revisited step. Back does not undo anything already done in Gmail or Maps; moving forward again requires another user report for that step.
- Next and final Done use the existing user-reported evidence path. Neither automatically observes the external app or assumes an action happened. Preserve accessible text, focus, target sizes, speech, localization, pause/resume and error recovery.
- Keep native Document PiP open while the user works in another application, close it when the task ends or the user returns to Vazhi, and test actual focus changes in supported browsers. Browser and operating-system window managers control stacking; investigate the reported hiding rather than promise a platform override.
- The user clarified that the intended end behavior is to close PiP when the task ends. This draft does not add persistence across browser reloads or reopen PiP automatically. The session handle currently exists only in memory; Document PiP is tied to its opener and requesting a new window requires user activation.

## Required decision and contract change

The current M08 and M01 PiP addenda expressly exclude backward task transitions. This request changes that scope and the task-control contract. If the owner approves this draft, record that informed deviation in the decision register and amend the relevant plans before implementation. Add an M08-authorized backward control via existing session interaction boundaries, including stale-version checks and updated guidance; do not duplicate progression logic in the frontend. Define the first-step, paused, terminal and replay behavior in tests. Existing recovery and verification semantics remain authoritative.

## Verification and acceptance

Use TDD for M08 and Session API behavior, including first step, normal backward transition, stale or repeated requests, confirmation after revisiting, paused and terminal states. Verify PiP-only labels and main-page regression in frontend tests. Run applicable frontend and backend quality gates and browser E2E tests for both workflows, completion, cross-window focus and PiP close/reopen. Check Chrome and Firefox where supported, 200% zoom, keyboard, contrast and reduced motion; record any unavailable browser, desktop or real-application checks honestly. Document implementation and independently verify before asking the owner to accept it.

## Approval

The owner approved Draft 0.1 on 2026-11-30 after requesting an actual previous task step and PiP closure when the task ends. This approval includes the backward-transition deviation described above. Independent verification and acceptance remain separate.
