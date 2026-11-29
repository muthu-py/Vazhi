# Open decisions and risks

| Item | Risk or decision | Evidence needed |
| --- | --- | --- |
| License | No repository license has been selected | Explicit owner decision before publication/distribution under a license |
| Wispr host setup | Accuracy for Tamil, Hindi, Indian English, Tanglish and Hinglish varies by speaker and environment | Real Windows hardware, account/access prerequisites and representative utterances |
| Browser TTS | Tamil/Hindi voice availability and clarity vary by machine | Device/browser voice inventories and speaker review |
| Real external layouts | Gmail and Maps can change labels, routing and controls | Real-app tests with representative locales, zoom and window sizes |
| Workflow evidence | User confirmation can be mistaken; ambiguity can affect the wrong step | Evidence provenance, contextual validation and negative scenarios |
| Business API and module fields | Exact schemas, signatures, request error semantics and DTO ownership remain open | Module-specific and API LLD with acyclic imports and traceability |
| Session/retention design | Expiry, deduplication bounds and failure transaction semantics affect privacy and consistency | Approved session LLD and concurrency/restart tests |
| Durable storage | PostgreSQL is required eventually, with data model, migration/backup and deletion policy to design | Explicit retention decisions, schema review and recovery verification |
| Provider selection | Optional speech/AI/OCR providers have privacy, cost and accuracy trade-offs | Evidence-based benchmarks and information-flow review |
| Public hosting | Hosting, TLS, session protection, rate limits, abuse controls and scanning need a separate release decision | Production security design and hosting evaluation |
| Performance | Source targets are engineering objectives | Defined hardware/workload and timed statistical measurement |
| Accessibility conformance | Smoke coverage does not establish product conformance | Manual keyboard/zoom, screen reader, device and representative-user testing |
| Screen observation | Browser restrictions, window selection and private contents can limit reliable evidence | Consent and revocation design, supported device tests and uncertainty handling |
| PDF widgets | Some interactive content is absent from the export | Original widget or a new export if an omitted item becomes material |
| Container startup | Compose runtime depends on a Docker Engine and registry access | Run Compose build/start and E2E on a Docker-enabled environment or CI |

See the [decision register](decision-register.md), [manual test strategy](../testing/manual-testing-strategy.md) and [Iteration 0 report](../development/iteration-0-report.md).
