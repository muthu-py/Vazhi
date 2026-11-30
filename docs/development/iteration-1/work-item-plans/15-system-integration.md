# Work Item 15 · System Integration

Draft 0.1 · Phase I1-E · Codex · 2026-11-30. WI10–14 and earlier backend dependencies are accepted. I1-DEV-05 delegates this plan review. The owner explicitly approved additive I1-DEV-06 for M11 runtime integration. [Tracker](../iteration-1-progress.md) · [Decision register](../../../decisions/decision-register.md)

Separate reviewer `/root/presentation_review` approved Draft 0.1 under I1-DEV-05. Verify valid projections from before the additive field, unchanged versions during cue navigation, and context and locale resets. Preference changes take effect on the next guidance-producing response, consistent with WI10.

## Scope and approach

Verify UC-01–03 and FR-01–16 applicable to the integrated runtime. M11 is otherwise only a standalone policy. Add M10's public field-step rendering operation to consume the existing M11 resolver using the M06 workflow and step. M08 exposes a read-only projection operation for its active snapshot, with validated workflow context and current language. M10 renders existing ordered action keys and keeps ordinary task instructions. Session freezes the result on the coordinated snapshot and exposes an additive task `dictation_cues` field. Paused and terminal tasks expose no cues. Replay remains versioned, private and immutable. The frontend maintains only a temporary cue index. It displays one cue on request and can play it through M03. Navigating cues submits no interaction and leaves task and session versions alone.

Preserve existing REST endpoints, backend authority, M06 definitions and M09 provenance. Task verification continues through explicit user reports and existing rules. The user operates actual apps and host Wispr. No frontend mocks ship with the product.

## Verification and approval

Write failing backend API tests for cue presence, order, locale, provenance boundary, inappropriate steps, and terminal/paused states. Add browser tests through real FastAPI, including both workflows, cue display and navigation, settings, lifecycle controls, recovery and completion. Check locked backend and frontend gates. Independent plan approval and implementation review under I1-DEV-05 are required. WI16 still requires actual user-operated Gmail/Maps and real voice evidence.
