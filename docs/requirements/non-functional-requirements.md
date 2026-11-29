# Non-functional requirements

The engineering baseline contains 134 entries in 15 groups. Numerical targets are proposed acceptance targets. Measure p95 backend latency separately from Wispr transcription, external app loading and unrelated network latency. The 20-session workload is an initial test target. Evaluation must document the hardware, browser and test conditions.

No capacity, usability, coverage threshold or WCAG conformance claim follows from the Iteration 0 smoke tests. See [traceability](requirements-traceability.md) and the [source index](../decisions/source-reference-index.md).

## NFR-01 · Performance

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-01.01 | Deterministic backend response latency | p95 ≤ 500 ms | p. 302 |
| NFR-01.02 | Initial application load after containers are ready | ≤ 3 seconds locally | p. 302 |
| NFR-01.03 | Visual response to user interaction | ≤ 100 ms for local controls | p. 302 |
| NFR-01.04 | Assistant speech initiation after response | ≤ 1 second, when voice is available | p. 302 |
| NFR-01.05 | Warm application startup | ≤ 30 seconds with images available | p. 303 |
| NFR-01.06 | Avoid blocking the interface during requests | Mandatory | p. 303 |

## NFR-02 · Reliability and consistency

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-02.01 | Duplicate interaction submissions must not cause duplicate task progression. | — | p. 303 |
| NFR-02.02 | Invalid state transitions must be rejected. | — | p. 303 |
| NFR-02.03 | Cancelled or completed tasks must not advance. | — | p. 303 |
| NFR-02.04 | Failed requests must not silently corrupt session state. | — | p. 303 |
| NFR-02.05 | Concurrent state-changing requests within a session must be controlled. | — | p. 303 |
| NFR-02.06 | The frontend must recover authoritative state after reconnection when the session still exists. | — | p. 303 |
| NFR-02.07 | Backend restarts must communicate temporary session loss clearly. | — | p. 303 |
| NFR-02.08 | Optional provider failures must not prevent core application startup. | — | p. 303 |

## NFR-03 · Accessibility

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-03.01 | Accessibility standard | WCAG 2.2 AA applicable criteria | p. 304 |
| NFR-03.02 | Primary interaction target size | At least 56 × 56 CSS px | p. 304 |
| NFR-03.03 | Primary microphone interaction target | 80 × 80 CSS px | p. 304 |
| NFR-03.04 | Main guidance text | At least 22 CSS px by default | p. 304 |
| NFR-03.05 | Normal text contrast | At least 4.5:1 | p. 304 |
| NFR-03.06 | Keyboard accessibility | All essential controls | p. 304 |
| NFR-03.07 | Browser zoom support | Up to 200% without loss of essential functionality | p. 304 |
| NFR-03.08 | Screen reader labels | All meaningful controls | p. 304 |
| NFR-03.09 | Adjustable speech speed | Proposed 0.7×–1.2× | p. 304 |
| NFR-03.10 | Visual alternative to speech | Always available | p. 304 |
| NFR-03.11 | Reduced-motion support | Required | p. 304 |
| NFR-03.12 | Information conveyed by colour alone | Not permitted | p. 304 |

## NFR-04 · Usability

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-04.01 | Guide one action at a time. | Mandatory | p. 304 |
| NFR-04.02 | Prefer short, simple spoken instructions. | Approximately 12 words or fewer where practical | p. 304 |
| NFR-04.03 | Avoid unnecessary technical terminology. | Mandatory | p. 304 |
| NFR-04.04 | Allow instruction repetition without losing progress. | Mandatory | p. 304 |
| NFR-04.05 | Avoid unnecessary typing. | Voice-first interaction | p. 305 |
| NFR-04.06 | Provide understandable error messages. | Mandatory | p. 305 |
| NFR-04.07 | Avoid unnecessary time pressure. | No forced rapid confirmations | p. 305 |
| NFR-04.08 | Require confirmation for consequential steps. | Mandatory | p. 305 |
| NFR-04.09 | Measure usability with representative users. | When participants are available | p. 305 |

## NFR-05 · Security

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-05.01 | Validate all incoming backend request data. | — | p. 305 |
| NFR-05.02 | Use unpredictable session identifiers. | — | p. 305 |
| NFR-05.03 | Prevent unauthorized access to another user’s session. | — | p. 305 |
| NFR-05.04 | Keep the backend on a private container network. | — | p. 305 |
| NFR-05.05 | Never expose provider secrets in frontend builds. | — | p. 305 |
| NFR-05.06 | Never commit credentials to the repository. | — | p. 305 |
| NFR-05.07 | Use HTTPS for public deployments. | — | p. 305 |
| NFR-05.08 | Restrict input sizes and apply appropriate rate limits before public exposure. | — | p. 305 |
| NFR-05.09 | Scan dependencies and container images for security vulnerabilities. | — | p. 305 |
| NFR-05.10 | Run containers with restricted permissions wherever practical. | — | p. 305 |

## NFR-06 · Privacy and safety

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-06.01 | Collect only information necessary for the current task. | — | p. 305 |
| NFR-06.02 | Do not persist raw voice recordings by default. | — | p. 306 |
| NFR-06.03 | Do not intentionally collect or retain passwords or OTPs. | — | p. 306 |
| NFR-06.04 | Avoid storing private email content. | — | p. 306 |
| NFR-06.05 | Exclude sensitive user input from operational logs. | — | p. 306 |
| NFR-06.06 | Require explicit consent before future screen observation. | — | p. 306 |
| NFR-06.07 | Allow users to terminate assistance at any time. | — | p. 306 |
| NFR-06.08 | Never autonomously perform external application actions. | — | p. 306 |
| NFR-06.09 | Clearly communicate uncertainty and unsupported capabilities. | — | p. 306 |
| NFR-06.10 | Apply retention and deletion policies to future persistent storage. | — | p. 306 |
| NFR-06.11 | Distinguish user-confirmed outcomes from system-observed outcomes. | — | p. 306 |

## NFR-07 · Maintainability

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-07.01 | Follow the approved module-first Clean Architecture. | — | p. 306 |
| NFR-07.02 | Maintain Single Responsibility Principle and Separation of Concerns. | — | p. 306 |
| NFR-07.03 | Prevent circular module dependencies. | — | p. 306 |
| NFR-07.04 | Keep business logic independent of frameworks and providers. | — | p. 306 |
| NFR-07.05 | Centralize application configuration. | — | p. 306 |
| NFR-07.06 | Maintain type-safe module contracts. | — | p. 306 |
| NFR-07.07 | Enforce consistent linting and formatting. | — | p. 306 |
| NFR-07.08 | Maintain version-controlled architectural documentation. | — | p. 306 |
| NFR-07.09 | Avoid duplicated workflow logic. | — | p. 306 |
| NFR-07.10 | Keep dependencies reproducible using lockfiles. | — | p. 306 |
| NFR-07.11 | Apply KISS and YAGNI to implementation decisions. | — | p. 306 |

## NFR-08 · Extensibility

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-08.01 | Allow new workflows to be introduced through reusable workflow definitions. | — | p. 307 |
| NFR-08.02 | Allow deterministic goal understanding to evolve into AI-assisted understanding. | — | p. 307 |
| NFR-08.03 | Allow alternative navigation reasoning implementations. | — | p. 307 |
| NFR-08.04 | Allow manual verification to evolve into screen-based verification. | — | p. 307 |
| NFR-08.05 | Allow speech provider replacement without restructuring the UI. | — | p. 307 |
| NFR-08.06 | Allow in-memory storage to evolve into persistent storage. | — | p. 307 |
| NFR-08.07 | Allow selected modules to become independently deployed services. | — | p. 307 |
| NFR-08.08 | Support additional languages through localization resources. | — | p. 307 |

## NFR-09 · Scalability

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-09.01 | Support multiple isolated user sessions. | MVP | p. 307 |
| NFR-09.02 | Validate concurrent active sessions. | Initial test target: 20 sessions | p. 307 |
| NFR-09.03 | Prevent unbounded session-memory growth. | MVP | p. 307 |
| NFR-09.04 | Avoid unnecessary computational dependencies. | MVP | p. 307 |
| NFR-09.05 | Support horizontal backend scaling using shared state. | Future | p. 307 |
| NFR-09.06 | Support independent scaling of AI and screen intelligence services. | Future | p. 307 |
| NFR-09.07 | Support Kubernetes deployment. | Future, when justified | p. 307 |

## NFR-10 · Availability and resilience

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-10.01 | The application must start without optional API credentials. | — | p. 308 |
| NFR-10.02 | Missing Wispr installation must not prevent application usage. | — | p. 308 |
| NFR-10.03 | Missing speech synthesis voices must not prevent text guidance. | — | p. 308 |
| NFR-10.04 | Network failures must produce recoverable error states. | — | p. 308 |
| NFR-10.05 | External application unavailability must be communicated clearly. | — | p. 308 |
| NFR-10.06 | Failed guidance generation must not silently advance task progress. | — | p. 308 |
| NFR-10.07 | Future persistent storage must support backup and recovery. | — | p. 308 |
| NFR-10.08 | Future external providers must support timeouts and appropriate fallback behaviour. | — | p. 308 |

## NFR-11 · Localization

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-11.01 | Support UTF-8 text throughout the system. | — | p. 308 |
| NFR-11.02 | Maintain English, Tamil and Hindi localization resources. | — | p. 308 |
| NFR-11.03 | Support configured Tanglish and Hinglish input aliases. | — | p. 308 |
| NFR-11.04 | Separate language resources from business logic. | — | p. 308 |
| NFR-11.05 | Maintain consistent internal language identifiers. | — | p. 308 |
| NFR-11.06 | Handle unavailable translations gracefully. | — | p. 308 |
| NFR-11.07 | Validate regional pronunciation and instruction clarity. | — | p. 308 |
| NFR-11.08 | Avoid claiming unrestricted multilingual comprehension in the deterministic MVP. | — | p. 308 |

## NFR-12 · Testability and code quality

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-12.01 | Unit test critical business rules. | Mandatory | p. 308 |
| NFR-12.02 | Test defined state machine transitions and guards. | All defined transitions | p. 309 |
| NFR-12.03 | Validate backend API integration. | All critical endpoints | p. 309 |
| NFR-12.04 | Validate both end-to-end workflows. | Gmail and Maps | p. 309 |
| NFR-12.05 | Core backend application/domain test coverage. | ≥ 80% line coverage | p. 309 |
| NFR-12.06 | Frontend application/core logic test coverage. | ≥ 70% line coverage | p. 309 |
| NFR-12.07 | Static typing and lint checks. | No unresolved blocking errors | p. 309 |
| NFR-12.08 | Accessibility testing. | Automated and manual | p. 309 |
| NFR-12.09 | Wispr and TTS host-level testing. | Real Windows environment | p. 309 |
| NFR-12.10 | Docker clean-start testing. | Mandatory | p. 309 |

## NFR-13 · Deployability and portability

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-13.01 | Support startup using docker compose up --build. | — | p. 309 |
| NFR-13.02 | Maintain separate frontend and backend container images. | — | p. 309 |
| NFR-13.03 | Expose a single documented application port. | — | p. 309 |
| NFR-13.04 | Start without requiring an actual .env file. | — | p. 309 |
| NFR-13.05 | Start without mandatory external API keys. | — | p. 309 |
| NFR-13.06 | Provide container readiness and health checks. | — | p. 309 |
| NFR-13.07 | Support Windows host usage through Docker and a supported browser. | — | p. 309 |
| NFR-13.08 | Maintain a public GitHub repository and reproducible setup instructions. | — | p. 309 |
| NFR-13.09 | Support automated builds and testing through CI. | — | p. 309 |
| NFR-13.10 | Support future database-backed and Kubernetes deployments. | — | p. 309 |

## NFR-14 · Observability

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-14.01 | Produce structured application logs. | — | p. 310 |
| NFR-14.02 | Correlate requests using interaction and request identifiers. | — | p. 310 |
| NFR-14.03 | Record task lifecycle events without private content. | — | p. 310 |
| NFR-14.04 | Report application health and readiness. | — | p. 310 |
| NFR-14.05 | Distinguish domain errors from infrastructure failures. | — | p. 310 |
| NFR-14.06 | Support configurable logging levels. | — | p. 310 |
| NFR-14.07 | Support future distributed tracing and monitoring. | — | p. 310 |

## NFR-15 · Data management and persistence

| ID | Requirement | Source target or scope | Source |
| --- | --- | --- | --- |
| NFR-15.01 | Maintain explicit authoritative ownership for each state category. | — | p. 310 |
| NFR-15.02 | Access state through controlled storage contracts. | — | p. 310 |
| NFR-15.03 | Separate temporary session state from durable product data. | — | p. 310 |
| NFR-15.04 | Expire inactive sessions using configurable retention settings. | — | p. 310 |
| NFR-15.05 | Introduce PostgreSQL as the persistent database in the evolved product. | — | p. 310 |
| NFR-15.06 | Maintain version-controlled database migrations. | — | p. 310 |
| NFR-15.07 | Protect persistent data through access controls and appropriate encryption. | — | p. 310 |
| NFR-15.08 | Support backup and restoration of durable data. | — | p. 310 |
| NFR-15.09 | Support controlled deletion of retained personal data. | — | p. 310 |
