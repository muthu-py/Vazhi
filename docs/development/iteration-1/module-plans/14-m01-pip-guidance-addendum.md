# M01 · Floating guidance in Document Picture-in-Picture

**Addendum Draft 0.2 · 2026-11-30 · I1-DEV-07**

Port note: the later corrective-sprint baseline replaces `AssistantPage` with product routes and already exposes backend-owned `current_step`, `completed_steps`, and `total_steps`. The PiP presentation uses that existing projection and remains mounted across route changes; it does not replace the newer backend contract.

The owner approved [PiP step navigation Draft 0.1](../work-item-plans/pip-step-navigation.md), including the backward-transition deviation, on 2026-11-30. The original exclusion of Back below is superseded by that approved plan.

## Scope and requirements

Add a Chrome-targeted Document Picture-in-Picture presentation to the accepted M01 guidance UI. A user-activated external navigation control opens real Gmail or Google Maps in a new tab and opens the PiP window from the same click. The user performs every action in the real external site. PiP never inspects or automates the destination.

The compact window is initially about 340 × 220 CSS px and uses browser-controlled resizing and position. It shows Vazhi branding and task status, “Step X of Y” with a progress bar, large readable current guidance, repeat speech, a user-reported “Done” control, and “Back to Vazhi”. The latter closes PiP without changing task state. It is optional; users can complete the workflow in PiP.

Use the current M01 presentation, M03 speech controller, interaction methods, accessibility preferences, and backend session projection. Render into the separate PiP document from the same React tree. Do not create a second task store or workflow copy. The backend-derived read-only progress projection is specified in the M08 addendum.

## States and behavior

- **Main guidance:** existing full interface and user input before the supported task starts.
- **Opening destination:** in one trusted click handler, call `documentPictureInPicture.requestWindow()` and `window.open()` synchronously, with no `await` between them. If either fails, keep a usable main-interface fallback and clearly report which capability is unavailable.
- **PiP active:** both views subscribe to the same interaction snapshot. Buttons invoke existing APIs. “Done” submits existing user-reported evidence; a browser/site event never advances a step.
- **Processing/error:** show the existing busy/error state and available retry/recovery action in PiP.
- **Paused:** show paused status and the existing resume action.
- **Completed:** show a textual success message and green check, animate briefly unless reduced motion is requested, and close PiP after 600 ms.
- **Back to Vazhi:** close PiP; preserve the session and step.
- **PiP closed or unsupported:** return to the existing full interface without cancelling or advancing the task.

Instructions fade and progress changes animate over about 200 ms, honoring `prefers-reduced-motion`. Keep focus visible, text at the selected size (22 px minimum default), semantic status announcements and controls at least 56 × 56 CSS px. Since the requested 340 × 220 window is smaller than the normal control target budget, the layout may scroll and the browser may resize it; never shrink control targets to force fit.

## Verified browser behavior

Playwright 1.65.1 with headed Chrome for Testing 159.0.8154.6, secure localhost origin: a single real button click called `requestWindow({width: 340, height: 220})` and `window.open('https://example.com', '_blank')` synchronously. Both returned success. Chrome provided a 1280 × 720 window in this environment despite the requested dimensions; the application fills the returned viewport and does not force a resize. Headless Chromium did not expose Document PiP and is not evidence for this behavior.

Retain capability/error handling because browser policy, settings, or a different Chrome build can still deny PiP or tab creation. A two-interaction fallback is not needed for the verified target path: if PiP fails, open the site and leave the main guidance visible; if tab creation fails, keep PiP/main guidance available and expose a normal user-activated link. When Vazhi becomes visible again after being backgrounded, close PiP; the next external action opens a new PiP window.

## Verification

Keep the single-gesture browser proof. Browser coverage verifies the one-click activation, controlled visibility-change close/reopen behavior, full eight-step completion through PiP and 600 ms dismissal. Unit/API coverage verifies derived progress and contract validation. Paused/error/reduced-motion visual states were not separately browser-tested. Use semantic locators and wait for state, not timers, except the specified 600 ms completion dismissal.

## Approval

Owner approved the revised PiP plan and directed implementation on 2026-11-30, specifying the compact interface, shared session state, backend-derived progress, same-click Chrome activation, guide-only external-site behavior, and explicit exclusions. This addendum is authorized by I1-DEV-07. Browser proof evidence is in `tests/e2e/pip-activation-poc.spec.ts`.
