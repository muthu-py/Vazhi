# CR-07 regression testing and independent verification

Draft 0.1 · 2026-11-30 · I1-DEV-07. CR-06 is technically accepted. The original live-session failure was traced to an unreachable stale loopback origin. The corrected app already passed live isolated integration. Add a reproducible Python harness that binds an ephemeral Windows/Linux loopback FastAPI server, supplies its actual origin to Vitest, starts a same-origin Vite frontend, and runs Playwright. The caller may supply a browser cache and screenshots directory. Preserve failure exit codes and close both services. The existing individual gates remain available.

Approved by a separate reviewer. Prove health before running client tests, check failure-code and cleanup behavior, and ensure each captured command can submit at most once and only after teardown.

Add focused tests for M11 cue order, bounds, language, size and speech lifecycle. Cover browser recognition low confidence, rejected permissions, event races, staged confirmation ambiguity and stale projections. Harden capture only where a test reveals a real risk, keeping transcription local and submitted once after teardown. Exercise representative UI paths and already captured desktop/mobile comparison evidence.

Run all applicable static and regression gates and cover a local built Docker smoke without marking WI17–19 accepted. Record real command results, performance and concurrency probes where eligible, frontend and backend coverage, OpenAPI/filter checks, comparisons, review findings and residual human-controlled windows. Separate technical review is required before technical acceptance and the manual preparation checkpoint.
