# Iteration 1 master development plan

**Approval.** IP-06 and the roadmap are approved by the project owner. Functional implementation is at 0/19 accepted work items. The first eligible activity is discussion and preparation of the M06 development plan when requested. This master plan provides project direction. Each work item requires its own explicit implementation approval.

| Planning decision | Disposition |
| --- | --- |
| IP-01 · Objectives and scope | APPROVED |
| IP-02 · Module selection, dependencies and order | APPROVED |
| IP-03 · Detailed roadmap | APPROVED |
| IP-04 · Testing and integration | APPROVED |
| IP-05 · Fixed developer and teammate responsibilities | INTENTIONALLY SKIPPED |
| IP-06 · Master plan and acceptance criteria | APPROVED |

The baseline combines validated Iteration 0, owner-confirmed Docker operation and GitHub push, and the installed 18-skill PS-01 configuration. Independent and local evidence have distinct scopes. See [prerequisite findings](../../decisions/open-decisions-and-risks.md#iteration-1-prerequisite-findings), [Iteration 0 evidence](../iteration-0-report.md) and [source history](../../decisions/source-reference-index.md#iteration-1-planning-references).

## Product objective and scope

Deliver the Core Functional MVP for older adults aged 60 and above on a Windows host running the Dockerized browser application. Guide the user with one accessible visual and spoken instruction at a time. Use deterministic multilingual goal matching, declarative workflows, navigation decisions, contextual conversation routing, a task state machine and manual evidence. Include browser speech and Wispr-first reviewed input, typed fallback, external dictation guidance, clarification, recovery, repeat, help, pause, resume, cancellation and basic preferences. REST connects the frontend to authoritative in-memory sessions. Automated checks and real-host tests are part of delivery.

- **UC-01 · Gmail.** The user opens actual Gmail, composes, enters or dictates the address and subject as appropriate, uses Wispr for the message, reviews the recipient and content, sends manually, and reports the sent notification. The user authenticates independently.
- **UC-02 · Google Maps.** The user opens actual Maps, enters or dictates a destination, selects the intended place, supplies an origin, selects public transport and reports seeing the available routes.
- **UC-03 · Assistance and recovery.** The assistant handles ambiguous input, known recovery, unsupported cases and user controls without unintended progression. Finalize exact Gmail/Maps sequences during eligible module design and validate against the real applications.

All external actions belong to the user. Vazhi may acknowledge a reported outcome. That acknowledgement is evidence of the user's report. Keep private email content in the external application as appropriate. See [approved use cases](../../requirements/use-cases.md) and [system constraints](../../requirements/system-constraints.md).

### Deferred

M12 Screen Observation, M13 Screen Understanding and M15 Learning & Performance remain deferred. This includes screen capture/sharing, OCR/computer vision, dynamic screen highlighting, automatic wrong-click detection or verification, multimodal and generalized LLM understanding, and hybrid AI navigation. PostgreSQL and other persistent or distributed state, authentication and durable accounts, native Windows/Android, Kubernetes and premature service extraction are also deferred. Future extensibility may inform approved interfaces when a real consumer justifies them.

## Architecture and ownership

- Preserve HLD-01–07 and LLD-01. One microservice-ready modular monolith sits behind REST, FastAPI, a private backend network and Nginx. Compose orchestrates frontend and backend containers. Use direct public module contracts and inward dependencies. Keep selective ports and adapters, type-safe acyclic contracts and business rules independent of frameworks. Add layers only where they provide value.
- Follow SOLID, Single Responsibility, Separation of Concerns, KISS and YAGNI. Prioritize controlled extensibility, reproducible tooling, maintainability, security, privacy, accessibility and evidence-based verification.
- Follow the [approved stack](../../architecture/technology-stack.md). React/TypeScript uses the established Vite stack and Zustand, i18next and react-i18next when applicable. Python 3.12/FastAPI uses Pydantic, declarative JSON, Unicode normalization, regex/aliases and a custom Python state machine. Use in-memory repositories, per-session asyncio locks, Browser SpeechSynthesis and host Wispr. Preserve approved Nginx, Compose, GitHub Actions, tooling and locks. New dependencies, providers and frameworks require informed approval.
- Session infrastructure owns session lifecycle and consistent writes. M04 owns conversation context, M06 the workflow catalogue, M08 task lifecycle and progress, and M14 preferences. M07 proposes navigation decisions, M09 evaluates evidence and M10 generates guidance. M08 alone authorizes transitions. The frontend owns temporary input, UI, local interaction and audio state and renders authoritative backend projections.
- Preserve opaque session IDs, expiry and isolation. Validate interaction IDs and expected versions, serialize writes per session, commit atomically and reject conflicting duplicates or stale updates. Use `public.py` and `index.ts` as published module boundaries. Workflow/task inputs and evidence contracts needed before the owning module implementation can be specified at the appropriate approved contract level. The schedule requires the contracts specified in the roadmap, without a reverse dependency on the implementation of a later module.

See [architecture overview](../../architecture/overview.md), [module dependencies](../../architecture/module-dependencies.md), [state ownership](../../architecture/state-ownership.md), [shared contracts](../../design/shared-contracts.md) and [requirements traceability](../../requirements/requirements-traceability.md).

## Implementation roadmap

Work is sequential by default across six phases, 12 functional modules and seven supporting items. Each of the 19 items is accepted individually. Use P0 first. Deliver P1 after related P0 behaviour is stable where feasible. P2 is deferred. The requirement references under supporting activities map verification scope to existing requirements.

### I1-A · Core Business Knowledge

| Item | Work item | Requirements | Required inputs and collaborators | Approved scope |
| --- | --- | --- | --- | --- |
| 01 | M06 · Workflow Definition | FR-06.01–FR-06.08 | Shared foundational types where needed. | Define and validate read-only JSON workflow definitions for both use cases. Cover workflows, steps, milestones, expected outcomes, permitted transitions, predefined recovery and completion conditions. Publish the read-only supported workflow catalogue. |
| 02 | M05 · Goal Understanding | FR-05.01–FR-05.07 | 01 / M06 public goal catalogue. | Normalize Unicode, preprocess input and match supported multilingual aliases. Return structured goals and supported parameters. Detect ambiguity or missing information and handle clarification or unsupported requests. |
| 03 | M14 · User Preferences | FR-14.01–FR-14.05 | Shared language types where needed. | Validate defaults and settings for language, speech speed, readable text size and contrast. Instruction verbosity follows its P1 priority. Preserve backend preference authority. |

**Phase exit.** Both declarative workflows load and validate, deterministic recognition resolves supported goals, and preferences validate independently. The three public contracts are established and all three work items are accepted.

### I1-B · Independent Business Capabilities

| Item | Work item | Requirements | Required inputs and collaborators | Approved scope |
| --- | --- | --- | --- | --- |
| 04 | M07 · Navigation Intelligence | FR-07.01–FR-07.06 | 01 / M06 workflow knowledge and approved task snapshot contracts. | Determine the deterministic next action, validate permitted transitions and known recovery, and propose clarification when needed. Reject invalid actions. Handle step skipping only when the approved priority and evidence allow it. |
| 05 | M09 · Step Verification | FR-09.01–FR-09.05 | Approved expected-outcome and evidence contracts. | Evaluate sufficient, insufficient, uncertain and failed user-reported evidence. Assess final completion and retain evidence provenance. |
| 06 | M11 · Dictation Assistance | FR-11.01–FR-11.07 | Approved dictation context contracts. | Identify field-entry steps and provide field-specific Wispr directions for Gmail recipient, subject and message and Maps origin and destination. Guide corrections and review before consequential actions. Minimize collection of external contents. |
| 07 | M10 · Guidance | FR-10.01–FR-10.07 | 04 / M07 decision contracts, 03 / M14 preference context, and 06 / M11. | Render multilingual instruction templates for navigation decisions, clarification, recovery, simplification, repeat and completion. Apply localization fallback. |

**Phase exit.** Navigation decisions and manual evidence checks work independently, field-specific dictation guidance is available, localized guidance works, and all four items are accepted.

### I1-C · Backend Coordination

| Item | Work item | Requirements | Required inputs and collaborators | Approved scope |
| --- | --- | --- | --- | --- |
| 08 | M08 · Task Orchestration | FR-08.01–FR-08.10 | 01 / M06, 04 / M07, 05 / M09 and 07 / M10. | Initialize tasks and allow one active task per session. Own the finite state machine, progress and guard checks. Coordinate navigation, verification, guidance, recovery, pause, resume, cancellation and completion. Prevent duplicate/stale progression and allow a new task after terminal states. |
| 09 | M04 · Conversation Management | FR-04.01–FR-04.07 | 02 / M05 and 08 / M08. | Own conversational context and pending clarification. Interpret goals, confirmations, multilingual control commands, ambiguity and unsupported inputs in the current context, and route each turn accordingly. |
| 10 | Session and REST API Integration | FR-16.01–FR-16.07 | 09 / M04, 08 / M08, 03 / M14 and approved session contracts. | Integrate in-memory sessions, lifecycle/expiry, opaque identifiers, isolation and per-session serialization. Verify interaction IDs, versions, stale and duplicate requests and consistent commits. Expose approved Pydantic/OpenAPI contracts for preferences and conversation, with safe errors and privacy-aware logs. |

**Phase exit.** Both workflows can be guided through REST. Conversation controls work. State consistency, isolation and concurrency are verified. Backend unit, contract and integration checks pass and all three items are accepted. This is the first complete functional backend milestone.

Work item 10 integrates new session behavior with the existing foundation configuration, logs and probes. Verify the existing FR-16.05–FR-16.07 behavior without creating duplicate infrastructure.

The owner-approved sequence deviation I1-DEV-04 allows Item 10 planning and separately approved implementation while M14 is in validation. Item 10 supplies evidence for FR-14.04. M14 requires independent retention verification and owner acceptance before Item 10 acceptance. See the [decision register](../../decisions/decision-register.md) and [Item 10 plan](work-item-plans/10-session-and-rest-api-integration.md).

### I1-D · Frontend Interaction Capabilities

| Item | Work item | Requirements | Required inputs and collaborators | Approved scope |
| --- | --- | --- | --- | --- |
| 11 | M02 · Voice Input | FR-02.01–FR-02.08 | Approved input contracts. | Receive host Wispr text in native browser inputs, support review and correction, and submit explicitly. Provide typed fallback and invalid-input handling. Browser recognition is optional. |
| 12 | M03 · Speech Synthesis | FR-03.01–FR-03.08 | Approved speech provider contract. | Use browser SpeechSynthesis for voice selection by language, speed, repeat, cancellation and interruption. Manage playback overlap and keep text available as a fallback. |
| 13 | Frontend Interaction Coordination | Relevant FR-02, FR-03, FR-14 and FR-16; NFR-02 and NFR-10 | 11 / M02, 12 / M03 and 10 / backend APIs. | Connect session client and preference operations, frontend state projections, input submission and audio/guidance lifecycle. Handle backend errors, network recovery and stale responses. |

**Phase exit.** Real user input reaches the backend and its guidance returns to the frontend. Available browser voices speak guidance. Audio/input coordination and typed/visual fallbacks work, and all three items are accepted.

### I1-E · Complete User Experience

| Item | Work item | Requirements | Required inputs and collaborators | Approved scope |
| --- | --- | --- | --- | --- |
| 14 | M01 · Presentation | FR-01.01–FR-01.08 | 13 / frontend interaction plus 11–12 voice capabilities. Hold a dedicated UI/UX discussion before implementation. | Design an accessible, responsive guidance interface with language selection, Wispr-compatible input, conversation and progress, current instruction, task controls and clear interaction/error states. Apply text-size and contrast preferences. Optional onboarding follows its priority. |
| 15 | System Integration | UC-01–UC-03, relevant FR-01–FR-16 and NFR-12 | 14 / presentation, 13 / interaction, voice and preference capabilities, and 10 / complete backend. | Connect the validated pieces and verify the complete conversation and guidance lifecycle. |
| 16 | Real Application Workflow Validation | UC-01–UC-03, NFR-12.04, NFR-12.09 and SC-01–SC-05 | 15 / integrated system, real Windows host and access to the actual applications. | Manually verify both real workflows, voice and correction, explicit review and confirmation, repeat, clarification, reported mistakes, recovery, cancellation and fallback. Use user-mediated actions. |

**Phase exit.** Both real workflows work end to end with usable presentation and actual voice behaviour. Users perform their own actions and report outcomes. All three items are accepted. This is the functional MVP milestone.

### I1-F · System Verification and Deployment

| Item | Work item | Requirements | Required inputs and collaborators | Approved scope |
| --- | --- | --- | --- | --- |
| 17 | System Testing | Applicable FR/NFR/SC, especially NFR-01, NFR-02, NFR-05, NFR-06 and NFR-12 | Accepted integrated MVP from I1-E. | Execute unit, contract, integration, end-to-end, regression, concurrency, performance, failure-recovery, security and privacy checks. |
| 18 | Accessibility and Voice Validation | NFR-03, NFR-04, NFR-11, NFR-12.08–NFR-12.09 | Integrated flows and representative Windows browsers/voice environments. | Verify applicable WCAG 2.2 AA, keyboard and focus, screen reader labels, size, contrast, zoom, reduced motion, real Wispr and TTS, pronunciation, multilingual interaction and manual usability. |
| 19 | Deployment Validation | NFR-05, NFR-12.10, NFR-13, SC-06 and SC-11 | Integrated release candidate and representative Docker and GitHub Actions environments. | Verify clean builds, key-free/no-.env startup, container readiness and frontend/backend connectivity, CI execution, dependency and image vulnerability scans, documentation and reproducibility. |

**Phase exit.** All mandatory acceptance criteria pass, blocking findings are resolved, independent system evidence and final docs exist, and the project owner explicitly accepts Iteration 1.

## Development ownership and planning gate

Architecture and acceptance are governed centrally. Responsible developers own module-level design within approved requirements, stack, HLD/LLD-01, boundaries, shared contracts, ownership, dependency order, safety, quality standards and acceptance criteria. They can propose internal file layout, signatures, algorithms, suitable patterns, implementation sequence, tests and optimizations. Codex, Antigravity and human teammates can implement or review eligible work. Independent review should use someone other than the implementer where practical. Parallel work is permitted for independent eligible items with accepted prerequisites, approved plans and nonconflicting scopes. IP-05 establishes no permanent assignments.

**Discuss → Document → Approve → Implement → Test → Integrate → Independently Verify → Accept.**

1. Confirm authorized scope in [AGENTS.md](../../../AGENTS.md), item eligibility in the [tracker](iteration-1-progress.md), and required predecessor acceptance. Load the task-specific skills and map FR/NFR/SC IDs, dependencies and contracts.
2. Discuss low-level design with the developer. Compare relevant alternatives and trade-offs. Create one dedicated Markdown plan linked in the tracker. Use the [module template](module-plan-template.md) or the lighter [supporting work-item template](work-item-plan-template.md).
3. Present the versioned plan and record explicit project-owner approval before implementation. Roadmap approval, a drafted plan, design discussion, unrelated approvals, self-approval and ambiguous requests to continue cannot authorize implementation.
4. Implement only the approved scope, verify at applicable levels, integrate through real public contracts, and record actual results with the [implementation](implementation-report-template.md) and [independent validation](validation-report-template.md) templates.
5. Resolve blocking findings. Synchronize the approved plan, reports, tracker, [project status](../project-status.md) and relevant requirements/decision references. Record explicit human acceptance before dependent work. A complex item may use smaller approved implementation steps under the same roadmap ID.

Plan each item when it becomes eligible and the owner requests that activity. Use [module plans](module-plans/README.md), [supporting plans](work-item-plans/README.md) and [reports](reports/README.md). The tracker tracks evidence and approvals across handoffs.

## Deviation detection and informed approval

Before acting, compare the request with the applicable platform rules, project scope and design, requirements, stack, dependency order and accepted prerequisites, public contracts, state ownership, written plan, safety/privacy, testing and acceptance.

| Class | Interpretation | Action |
| --- | --- | --- |
| A · Compliant action | Fits approved scope and plan | Proceed after applicable gates |
| B · Internal improvement | Improves correctness, clarity, performance or testing without changing approved behavior, requirements, dependencies, architecture or contracts | Proceed within authorization, test it and record meaningful changes |
| C · Material deviation | Changes scope/sequence, a dependency, a public boundary or role, architecture/state authority, requirements, privacy/security or approved tests/acceptance | Pause the conflicting work and get explicit informed approval |
| D · Prohibited or unsafe | Violates applicable platform safety, security or tool permissions | Decline the conflicting action, explain the boundary and suggest a safe alternative if possible |

For Class C, verify and cite the specific conflict. Explain necessity, expected effects, trade-offs and the compliant alternative. Present a deviation only when justified. Request explicit approval before taking the conflicting action. If the owner already approved that exact change with knowledge of the consequences, record the approval without repeating the request. Update the affected plan, decision register, requirements and ADR as applicable. Reassess dependencies, tests and acceptance, then implement only what was authorized. Ask for clarification when authoritative instructions are materially inconsistent. Continue unrelated compliant work where it can proceed independently.

Use the short format **Potential project-plan deviation**. Include the requested action, conflict and reference, concern and likely impact, compliant alternative, any justified proposed deviation and the approval required. For example, ask to agree a plan before M06 implementation, sequence M08 after its accepted prerequisites, use in-memory storage and manual evidence within the current baseline, and retain mandatory tests.

### Optimization and improvisation

Start with the actual requirement, measurement, demonstrated risk or clear engineering gain. Check whether the current solution is sufficient. Choose the simplest improvement and assess benefits, cost and governance impact. Class B can proceed and be verified within the approved task. Class C follows informed approval. Document significant decisions and observable evidence. Avoid speculative infrastructure, abstractions, dependencies, redesigns and rewriting stable code for unmeasured gains.

### Applicable skills

Use the [task mapping in AGENTS.md](../../../AGENTS.md#mandatory-task-to-skill-mapping) and [skill inventory](../agent-skills.md#installed-skills-18-total). The 18 approved skills comprise UI/frontend (`ui-ux-pro-max`, `web-design-guidelines`, `react-best-practices`), backend (`python-patterns`, `fastapi-patterns`, `api-design`), tests (`python-testing`, `tdd-workflow`, `verification-loop`, `e2e-testing`), security/deployment (`security-review`, `docker-patterns`) and the six `vazhi-*` skills. Load only the skills applicable to the current requirements, planning, design, implementation, verification or acceptance task. Read the files explicitly when automatic activation is unavailable and report actual use.

## Testing, integration and reliability

- Use Red–Green–Refactor where practical for deterministic business rules and behavior-oriented tests for frontend components. Cover unit, public contract, integration, end-to-end, manual Windows, regression, security/privacy, accessibility and performance.
- Integrate bottom up immediately after each item. Test through existing public contracts. Use representative fixtures or test doubles within test infrastructure for unimplemented dependencies or provider failures. Production implementations need real behavior. Run relevant regression before accepting each item, full available regression after each phase, and whole-system verification in I1-F.
- Use the [approved toolchain](../../architecture/technology-stack.md#ts-06--testing-and-quality) and [quality gates](../../testing/quality-gates.md). Backend uses pytest, pytest-asyncio, TestClient/HTTPX, unittest.mock, pytest-cov, Ruff and mypy. Frontend uses Vitest, Testing Library, user-event, MSW where necessary, V8 coverage, ESLint, Prettier and TypeScript. System tooling includes Playwright, axe-core, Gitleaks, npm audit, pip-audit, Trivy, Compose and GitHub Actions.
- Require at least 80% backend core application/domain line coverage and 70% frontend application/core line coverage where applicable. Cover all defined state-machine transitions and guards and critical business rules and APIs. Resolve blocking lint, types, architecture, security and privacy findings. Coverage supplements meaningful behavior. Tests must remain able to detect regressions and incorrect behavior.
- Exercise duplicates, stale versions, concurrent conflicting interactions, isolation and expiry, lost connections, restarts, invalid transitions, cancellation, terminal states, unavailable providers and guidance failures. Failed actions preserve the previous committed state and correct task progress.

| Measurement | Engineering target |
| --- | --- |
| Deterministic backend latency | p95 ≤ 500 ms |
| Initial local app load | ≤ 3 seconds |
| Visual response of local controls | ≤ 100 ms |
| Speech initiation with an appropriate voice available | ≤ 1 second |
| Warm Docker start with images available | ≤ 30 seconds |
| Initial concurrent-session test workload | 20 active sessions |

These are targets. Record reference hardware, browser, workload and methodology with measured results. See [NFR baseline](../../requirements/non-functional-requirements.md).

## Accessibility, language and safety

Meet applicable WCAG 2.2 AA criteria with automated and manual evidence. Primary controls are at least 56 × 56 CSS px and the primary voice target at least 80 × 80 CSS px. Default guidance text is at least 22 CSS px. Normal text contrast is at least 4.5:1. Test 200% zoom, keyboard, visible focus, screen reader labels, reduced motion and visual alternatives to speech. Target adjustable speech at 0.7×–1.2×. Prefer one simple actionable instruction at a time, approximately twelve words or fewer when practical.

Provide English, Tamil and Hindi localization with consistent UTF-8 language identifiers, separate language resources, and graceful fallback. Configure Tanglish and Hinglish input aliases and make the supported language boundary clear. Users operate Wispr on Windows, review native input and submit explicitly. Browser SpeechSynthesis is primary output and typed input is mandatory. Optional browser recognition relies on supported environments. Avoid undocumented Wispr APIs, claims of direct recording control and conflicting playback/input. Validate hardware and real voices, including regional pronunciation.

Keep external actions user-operated. Require review before consequential operations. Minimize collection of private email content and keep passwords, OTPs and sensitive inputs out of operational logs and fixtures. Raw audio is ephemeral by default. Use isolated, expiring sessions and accessible cancellation. Report unavailable capabilities accurately and preserve the distinction between reported and observed evidence. See [manual host protocols](../../testing/manual-testing-strategy.md).

## Acceptance and definition of done

**Every work item.** Record an approved written plan after design discussion. Demonstrate applicable P0 coverage, validated public contracts, relevant skills loaded, passing unit/integration/regression tests and target coverage. Preserve architectural, security/privacy and accessibility requirements. Synchronize documentation and reports, complete independent verification, resolve blocking findings and record explicit human acceptance. P1 is subsequent where feasible. P2 remains deferred. A dependent item waits for its predecessor's acceptance.

**Iteration 1.** Accept all twelve functional modules and seven supporting items. Verify real Gmail/Maps end to end, multilingual deterministic goal matching, Windows Wispr and browser TTS, preferences, manual progress and guidance controls/recovery. Verify backend authority, session consistency/isolation, approved boundaries/dependencies and coverage. Run the complete unit, contract, integration, E2E and regression suites, measure performance/concurrency, verify accessibility and privacy/security, and resolve blocking findings. Verify clean Docker build/start without keys or `.env`, remote GitHub Actions and licensing/redistribution concerns. Complete independent system verification, final implementation evidence, synchronized documentation and project-owner acceptance.

Use PASS, FAIL, NOT TESTED or NOT APPLICABLE with reasons for the last state. Track blocking findings and how they close. Planned scope, generated code and partial checks do not establish acceptance.

## Outstanding checks

The [prerequisite register](../../decisions/open-decisions-and-risks.md#iteration-1-prerequisite-findings) tracks live IDE discovery, React name compatibility, skill redistribution and repository licensing, remote CI, clean Docker rebuild, online scans and the reconciled Iteration 0 report. The high-priority redistribution concern is independent of eligibility to discuss and draft M06. Its resolution is required before relying on redistribution clearance or final acceptance.

## Iteration 1 decisions

| ID | Approved decision |
| --- | --- |
| I1-D01 | Core Functional MVP is the Iteration 1 outcome |
| I1-D02 | Six implementation phases |
| I1-D03 | Twelve functional modules |
| I1-D04 | Three deferred modules |
| I1-D05 | Nineteen individually accepted work items |
| I1-D06 | Dependency-driven implementation order |
| I1-D07 | Incremental module-wise implementation |
| I1-D08 | Module-specific LLD immediately before implementation |
| I1-D09 | Responsible developer owns module-level design |
| I1-D10 | Mandatory Markdown development plan before implementation |
| I1-D11 | Explicit approval of the documented plan |
| I1-D12 | Mandatory task-specific skill usage |
| I1-D13 | TDD where appropriate |
| I1-D14 | Continuous unit and integration testing |
| I1-D15 | Full regression testing after each phase |
| I1-D16 | Independent verification before acceptance |
| I1-D17 | Preserve the existing architecture and technology stack |
| I1-D18 | P0 first, P1 after corresponding P0 is stable, P2 deferred |
| I1-D19 | Real Gmail and Google Maps workflows |
| I1-D20 | Real Wispr and browser TTS validation |
| I1-D21 | Guide-only operation |
| I1-D22 | Backend-authoritative task state |
| I1-D23 | No fixed teammate or AI agent assignments |
| I1-D24 | Version-controlled plans, progress and reports |
| I1-D25 | Explicit human acceptance before progression |
| I1-D26 | Defer future capabilities until separately authorized |

See the [repository decision register](../../decisions/decision-register.md) and [source references](../../decisions/source-reference-index.md#iteration-1-planning-references).
