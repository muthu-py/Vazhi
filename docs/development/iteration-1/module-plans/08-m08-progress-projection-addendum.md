# M08 · Read-only workflow progress projection

**Addendum Draft 0.2 · 2026-11-30 · I1-DEV-07**

The owner approved a backward task transition under [PiP step navigation Draft 0.1](../work-item-plans/pip-step-navigation.md) on 2026-11-30; that decision supersedes the original exclusion below.

## Scope

Add an M08-owned read-only operation that derives the one-based current step number and total step count from the task's pinned M06 workflow. Project the result through the existing Session API as `task.progress`. The API value is derived for display only; it does not authorize transitions, mutate task state, or persist duplicate workflow data.

The browser UI uses this value for “Step X of Y” and a progress bar. M08 remains the sole owner of task progression. The session/API layer continues to own transport projection and validation.

## Requirements and verification

- FR-01.05, FR-08.03, FR-08.06, FR-08.09 and FR-16.04.
- Unit coverage: first, middle, final, recovery, paused, completed and cancelled task states. Index/count must come from the pinned workflow and remain read-only.
- API contract coverage: progress is present for every task projection, including reads, and is absent when there is no task.
- Frontend contract coverage: reject malformed progress values and render the backend-provided value without workflow duplication.

## Boundaries

No back-step task transition, workflow edits, persistence, new endpoint, or new dependency. “Back to Vazhi” is a presentation control that closes PiP and leaves the authoritative task unchanged.

## Approval

Owner explicitly selected “Add backend/API progress value (Recommended)” on 2026-11-30 after the missing step-number/total contract was explained. The owner later directed implementation of the PiP feature and its progress display in the message beginning “Proceed with the approved PiP implementation.” This addendum is approved under I1-DEV-07.
