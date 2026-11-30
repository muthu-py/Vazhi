# Work Item 13 · Frontend Interaction Coordination

Draft 0.1 · Phase I1-D · Codex · 2026-11-30. I1-DEV-05 applies. Work Items 10, 11 and 12 have technical acceptance. [Tracker](../iteration-1-progress.md)

## Scope and requirements

Connect M02 and M03 to the published Session REST API. Map FR-02/03/14/16 and NFR-02/06/10 to current session and preference projections, temporary input, explicit reports, dropped response recovery, and browser-controlled speech. Use the actual backend IDs, languages, errors and available controls. M01 owns the final experience. [Session API](../../../api/session-endpoints.md)

## Design

Use a same-origin Fetch transport under `frontend/src/infrastructure/api/` and a public interaction module under `frontend/src/modules/interaction/`. Type the current requests and projections against the published contract. Bound waits and convert network/HTTP failures into fixed typed states. Expose open, refresh, terminate, submit, retry, preferences, control and audio actions. Keep the session ID and bearer together in an in-memory handle. Put only safe server-originated projections in TanStack Query. Keep lifecycle and retry status separate from authoritative state.

Serialize mutations in the coordinator, including preference replacement. Generate one UUID per new mutation. Preserve the exact body for explicit retry after uncertain delivery. A stale or invalid context response refreshes current state and waits for a new decision. A replay may return an old version, so keep the newer projection. Tag async operations to the current session generation and discard obsolete outcomes after restart. An expired session clears credentials, retry payload and audio. Inputs and confirmations bind to the backend task ID and current step. Only backend responses change authoritative projections.

Use M03 for controlled speech and stop it on browser input activity, session changes or task pause/cancel. Speech forwards current guidance and resolved locale and M14 speed. The visible guidance remains in the projection regardless of speech availability. Browser activity has no Wispr recording-state implication.

## Verification

Test transport and coordinator with synthetic responses for replay, old responses, competing operations, network failure, reconnect, expiry, preferences and audio coordination. Exercise the frontend client against the live backend before technical acceptance. Use the locked frontend quality gates and a separate reviewer. Real-host playback and UI usability remain downstream.

## Approval

Draft 0.1 was approved by `/root/frontend_review` under I1-DEV-05 on 2026-11-30. Preserve an unresolved mutation against new submissions and validate malformed transport data safely.
