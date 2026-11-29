# Acceptance criteria

## Iteration 0

- Existing Git work is preserved. The monorepo includes independently installable frontend and backend projects and real lockfiles.
- FastAPI starts with defaults and serves coherent health, readiness and development OpenAPI responses. Lifecycle events are structured.
- The startup screen shows the real backend status and handles connection failure, with usable status text and manual recheck.
- Compose defines separate images, one published local port, an internal backend network and service health checks. Validate clean build and startup where Docker is available.
- Frontend and backend formatting, lint, typing and tests are runnable. Browser smoke and CI check the technical flow. The [Iteration 0 report](../development/iteration-0-report.md) records actual evidence and limitations.

## Functional MVP

The [approved Iteration 1 definition of done](../development/iteration-1/iteration-1-plan.md#acceptance-and-definition-of-done) applies these product criteria to work-item and final acceptance. It requires observed evidence and explicit human acceptance.

- The user completes both real external-app workflows under deterministic guidance. The user performs every consequential action and reports final completion. Validate supported recovery, cancellation, repeat, pause and resume.
- Host Wispr works for goal entry and external dictation on representative Windows/browser setups. Verify text fallback, spoken guidance, visible text, language choices, regional pronunciation and code-mixed examples.
- Confirm that ambiguity, invalid transitions, stale requests and duplicates protect authoritative progress. Test isolated sessions and restart behaviour.
- Measure performance and accessibility against [NFR targets](non-functional-requirements.md). Verify clean Docker startup, one published port, private backend and key-free operation.
- Record limits and real outcomes honestly. HLD also discussed hackathon deliverables. Submission materials are outside Iteration 0.

The PDF print export omitted the interactive checklist body on p. 312. These product criteria are consolidated from the explicit HLD checklist on pp. 229–230, use cases and the enumerated FR/NFR baseline on pp. 292–311. See [source index](../decisions/source-reference-index.md) and [traceability](requirements-traceability.md).
