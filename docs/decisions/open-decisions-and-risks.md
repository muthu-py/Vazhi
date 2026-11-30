# Open decisions and risks

| Item | Risk or decision | Evidence needed |
| --- | --- | --- |
| License | No repository license has been selected | Explicit owner decision before publication/distribution under a license |
| Wispr host setup | Accuracy for Tamil, Hindi, Indian English, Tanglish and Hinglish varies by speaker and environment | Real Windows hardware, account/access prerequisites and representative utterances |
| Browser voice | On-device recognition varies by language pack. Tamil and Hindi bundled guidance passed browser playback tests. Real-device clarity and recognition remain open. | Device/browser test and speaker review in the [WI16 checklist](../development/iteration-1/wi16-windows-checklist.md) |
| Real external layouts | Gmail and Maps can change labels, routing and controls | Real-app tests with representative locales, zoom and window sizes |
| Workflow evidence | User confirmation can be mistaken; ambiguity can affect the wrong step | Evidence provenance, contextual validation and negative scenarios |
| Business API and module fields | Session schema and frontend consumption are independently verified. | Keep stale requests, expiry and older optional projections in regression coverage. [CR-07 results](../development/iteration-1/reports/cr-07-validation.md) |
| Session and retention | Item 10 verified expiry, bounded replay, consistent commits and process-local restart behavior. M14 and Item 10 are accepted. Session handles remain in memory. | [Independent validation](../development/iteration-1/reports/10-session-and-rest-api-validation.md) |
| Durable storage | PostgreSQL is required eventually, with data model, migration/backup and deletion policy to design | Explicit retention decisions, schema review and recovery verification |
| Provider selection | Optional speech/AI/OCR providers have privacy, cost and accuracy trade-offs | Evidence-based benchmarks and information-flow review |
| Public hosting | Hosting, TLS, session protection, rate limits, abuse controls and scanning need a separate release decision | Production security design and hosting evaluation |
| Performance | Source targets are engineering objectives | Defined hardware/workload and timed statistical measurement |
| Accessibility conformance | Smoke coverage does not establish product conformance | Manual keyboard/zoom, screen reader, device and representative-user testing |
| Screen observation | Browser restrictions, window selection and private contents can limit reliable evidence | Consent and revocation design, supported device tests and uncertainty handling |
| PDF widgets | Some interactive content is absent from the export | Original widget or a new export if an omitted item becomes material |
| Container rebuild | Item 10 passed a clean local rebuild and a key-free Compose/Nginx smoke test. Remote CI remains open. | [Implementation report](../development/iteration-1/reports/10-session-and-rest-api-implementation.md#actual-verification) |

## Iteration 1 prerequisite findings

| Finding | Severity | Status and verification gate |
| --- | --- | --- |
| Web Design Guidelines redistribution | High | The pinned manifest records no explicit upstream license. The local copy has no license file. The owner reports the repository was pushed. Flag before further redistribution of that material. Record verified permission and attribution or an owner-approved remedy. |
| Vazhi repository license | Medium | No root license selected. Requires a separate owner decision. |
| Live Codex workspace discovery and activation | Medium | The current session exposes skill metadata and files can be read. A clean-workspace discovery and automatic activation check is NOT TESTED. Verify in a fresh Codex session and record observed behavior. |
| Live Antigravity workspace discovery and activation | Medium | NOT TESTED. Verify project instructions and skill discovery/activation in Antigravity with the same workspace. |
| React skill name compatibility | Low | Directory `react-best-practices` differs from frontmatter `vercel-react-best-practices`. Test both IDEs. Use the existing mapped file path when automatic activation is unavailable. |
| Remote GitHub Actions | Medium | Owner-confirmed push does not supply Actions evidence. Review a real run before deployment acceptance. |
| Fresh Docker build and startup | Medium | Owner and prior validation evidence cover Docker operation. Run a clean build, health checks and E2E through Nginx before deployment acceptance. |
| Current online dependency and image scans | Medium | CR-07 found zero known vulnerabilities in current npm and Python package audits. The container image scan remains part of deployment acceptance. |
| Stale Iteration 0 Docker/Git status | Low | Reconciled in the [Iteration 0 report](../development/iteration-0-report.md). The original environment limitation and later owner/independent evidence are recorded separately. |

See the [decision register](decision-register.md), [manual test strategy](../testing/manual-testing-strategy.md) and [Iteration 0 report](../development/iteration-0-report.md).
