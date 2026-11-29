# Cross-cutting concerns

Concerns apply across boundaries and have explicit owners. They do not add to the 15-module catalogue.

| ID | Purpose and requirements | Owners and intended location | Iteration 0 | Next applicable work |
| --- | --- | --- | --- | --- |
| CC01 Security | Validate access and data, NFR-05 and SC-03/08/11 | API boundary, `core/security/`, deployment | Loopback ingress, internal backend network, restricted container users and safe defaults specified | Session isolation and input limits before external exposure; HTTPS, scanning and authorization as appropriate |
| CC02 Privacy and Safety | Preserve control and minimize data, NFR-06 and SC-02/03/05/12 | Domain policies, session retention, logging and provider boundaries | No private inputs or persistence; lifecycle logs omit request content | Explicit actions, reported evidence provenance, consent and data lifecycle |
| CC03 Error Handling | Keep failures actionable and state consistent, NFR-02/04/10/14 | Backend `core/errors/`, API translation and frontend API transport | Readiness can return 503, startup has retryable unavailable state | Design domain error taxonomy, safe responses, correlation and recoverable session errors |
| CC04 Localization | Support language variants, NFR-11 and FR-02/03/10/14 | Frontend localization and module-owned UTF-8 resources | English technical screen and UTF-8 config | BCP 47 resource/voice selection, code-mixed aliases, fallback and native review |
| CC05 Accessibility | Older-user and assistive-tech interaction, NFR-03/04/12 | Presentation, M03, M14 and shared UI | Semantic landmarks, live status, keyboard action, contrast and automated smoke | Validate zoom, speech, screen reader, reduced motion and usability on representative devices |
| CC06 Configuration | Stable defaults and reproducibility, NFR-07/13 and FR-16 | Backend `core/config/`, Compose and Vite host-only config | Typed env settings, documented overrides, no required secrets | Add provider config when consumed, with validation and secured secret injection |
| CC07 Logging and Observability | Explain operational behaviour, NFR-14 and FR-16 | Backend logging, probe API and future frontend diagnostics | JSON lifecycle events to stdout, configurable level, technical probes | Correlate request/interaction IDs and record sanitized lifecycle events |
| CC08 Resilience | Recover from failures without unwanted changes, NFR-02/10 | Application coordinators and infrastructure adapters | Abortable health request and manual recheck | Define provider timeouts/fallback, session reconnection and atomic error behaviour |
| CC09 Resource and Lifecycle Management | Release resources and bound retention, FR-16 and NFR-09/15 | Backend bootstrap/session and frontend audio coordination | FastAPI lifespan and request cancellation/timeout | Session expiry, playback cleanup, and future screen stream release |

Sources pp. 92–95 and 347–348. See [state ownership](state-ownership.md) and [traceability](../requirements/requirements-traceability.md).
