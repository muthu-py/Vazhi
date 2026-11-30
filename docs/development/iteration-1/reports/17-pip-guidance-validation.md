# I1-DEV-07 · Independent validation

> Historical review of the earlier implementation, not independent validation of the later port. See [PiP port verification](18-pip-port-verification.md) for the current status.

**Reviewer:** `/root/pip_review`
**Date:** 2026-11-30
**Scope:** M08 progress projection, M01 Document PiP experience, activation flow, privacy boundaries, accessibility and test adequacy.

## Verdict

No blocking findings. No Critical or High issues were identified. The implementation derives display progress from the pinned workflow, retains M08 as the only task progression authority, shares the existing session and interaction methods between the main interface and PiP, and keeps external-site operation user-controlled without inspecting or automating the destination.

## Verification evidence

The reviewer confirmed the reported backend, frontend and headed Chrome checks passed. The full PiP E2E covers all eight workflow steps, controlled return-to-Vazhi visibility behavior and completion dismissal. The single-click proof confirms PiP and external-tab activation in headed Chrome.

## Limitations

- The return-to-Vazhi E2E dispatches controlled `visibilitychange` events instead of performing a physical tab switch. Manual target-Chrome switching remains useful before acceptance.
- Chrome returned a 1280 × 720 PiP window despite the requested 340 × 220 dimensions.
- Paused, error and reduced-motion visuals were not separately browser-tested.
- Real Gmail/Maps use, Windows voice input and audible speech remain outside this validation and in WI16.

Owner acceptance remains pending.
