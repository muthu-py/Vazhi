# Decision register

Accepted means governing design or scope. Technical implementation and verification are recorded separately in the [Iteration 0 report](../development/iteration-0-report.md). Page numbers refer to the physical PDF export.

| ID | Decision | Status | Rationale | Source | Reference |
| --- | --- | --- | --- | --- | --- |
| PROD-01 | Voice-first digital independence for older Indian adults | Accepted | Reduce friction with unfamiliar interfaces and support practice | pp. 1–19 | [Product](../product/product-overview.md) |
| PROD-02 | User-controlled actions in real external apps | Accepted | Preserve safety, consent and learning | pp. 29–45, 75–81 | [Scope](../product/mvp-scope.md) |
| PROD-03 | Dockerized browser app on Windows | Accepted | Real applications and simple evaluable local startup | pp. 32–46, 213–234 | [Deployment](../architecture/deployment-architecture.md) |
| MVP-01 | Gmail send and Maps public transit | Accepted scope | Demonstrate two focused real-app tasks | pp. 75–81, 301–302 | [Use cases](../requirements/use-cases.md) |
| MVP-02 | Deterministic workflows, manual reports and key-free startup | Accepted scope | Bound uncertainty, cost and provider dependence | pp. 75–81, 185–212 | [ADR-0006](../architecture/adr/0006-deterministic-mvp.md) |
| MOD-01 | 15 logical modules and nine cross-cutting concerns | Accepted | Preserve capability boundaries independent of deployment | pp. 81–96, 133–162 | [Catalogue](../architecture/module-catalogue.md) |
| HLD-01 | Client/server modular monolith ready for selective extraction | Accepted | Minimize initial operational overhead | pp. 96–116 | [Architecture](../architecture/overview.md) |
| HLD-02 | Module-first pragmatic Clean Architecture and selective ports | Accepted | Keep policy independent of frameworks | pp. 117–132, 145–156 | [Layers](../architecture/architectural-layers.md) |
| HLD-03 | Final module allocation and host Wispr-first input | Accepted | Device interaction on client and authoritative decisions on backend | pp. 133–162 | [Module catalogue](../architecture/module-catalogue.md) |
| HLD-04 | REST/JSON, direct internal calls and selective local events | Accepted | Fits explicit turns and simple operations | pp. 162–171, 185 | [Communication](../architecture/communication-architecture.md) |
| HLD-05 | Hybrid ownership and mandatory future durable persistence | Accepted | Protect consistent progression and enable retention where justified | pp. 171–185 | [State](../architecture/state-ownership.md) |
| HLD-06 | Deterministic loop and future evidence/adapters | Accepted | Extend the loop without replacing ownership | pp. 185–212 | [Data flows](../architecture/system-data-flow.md) |
| HLD-07 | Docker Compose, static Nginx and private backend | Accepted | One published ingress with key-free startup | pp. 213–234 | [Deployment](../architecture/deployment-architecture.md) |
| TS-01 | React/TypeScript/Vite frontend and selected ecosystem | Accepted | Build a static, typed client with suitable state boundaries | pp. 235–244 | [Stack](../architecture/technology-stack.md) |
| TS-02 | Python 3.12/FastAPI/Pydantic backend | Accepted | Typed validation and OpenAPI | pp. 241–245, 287 | [Stack](../architecture/technology-stack.md) |
| TS-03 | Host Wispr, browser TTS, optional browser recognition and localization | Accepted | Use host input and accessible output without mandatory APIs | pp. 246–257 | [Stack](../architecture/technology-stack.md) |
| TS-04 | Python deterministic engine and declarative workflows | Accepted | Predictable supported-task behaviour | pp. 257–271 | [Stack](../architecture/technology-stack.md) |
| TS-05 | In-memory first, PostgreSQL mandatory for durability | Accepted | Match state lifetimes and defer infrastructure | pp. 272–275 | [Stack](../architecture/technology-stack.md) |
| TS-06 | Testing, lint, typing and security toolchain | Accepted | Verify actual contracts and behaviour | pp. 276–281 | [Stack](../architecture/technology-stack.md) |
| TS-07 | Compose/Nginx, locked dependencies, GitHub Actions | Accepted | Reproduce builds and checks | pp. 281–291 | [Stack](../architecture/technology-stack.md) |
| REQ-01 | FR, NFR, constraints and two workflows plus recovery | Accepted baseline | Trace requirements to design and tests | pp. 292–313 | [Traceability](../requirements/requirements-traceability.md) |
| LLD-D01 | Repository organization. GitHub monorepo | Accepted baseline | Independent app projects share CI, deployment and architecture | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D02 | Backend source layout. backend/src/vazhi/ | Accepted baseline | Separate installable app code from tooling and tests | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D03 | Frontend source layout. frontend/src/ | Accepted baseline | Keep the independently built browser client cohesive | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D04 | Capability organization. Module-first | Accepted baseline | Group by reason to change | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D05 | Internal module layering. Selective Clean Architecture | Accepted baseline | Match layers to responsibility and actual dependencies | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D06 | Backend public boundary. public.py where needed | Accepted baseline | Expose supported Python module operations and types | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D07 | Frontend public boundary. index.ts where needed | Accepted baseline | Expose the supported TypeScript module surface | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D08 | Shared contracts. Minimal shared foundation and module-owned contracts | Accepted baseline | Preserve semantic ownership and limit global coupling | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D09 | API contract source. Pydantic and OpenAPI | Accepted baseline | Separate transport and domain across languages | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D10 | State ownership. Preserve approved logical owners | Accepted baseline | Keep behaviour with the module that owns its meaning | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D11 | MVP state storage. Coordinated in-memory session repository | Accepted baseline | Commit related updates together while preserving ownership | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D12 | State consistency. Per-session locks, interaction IDs and versions | Accepted baseline | Control concurrent, duplicate and stale writes | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D13 | Dependency management. Explicit contracts and acyclic dependencies | Accepted baseline | Keep module internals and reverse dependencies private | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D14 | Deferred modules. Documentation until implementation | Accepted baseline | Avoid placeholder code and speculative provider dependencies | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D15 | Testing structure. Module-aligned tests and system integration | Accepted baseline | Verify both independent rules and actual collaboration | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D16 | Documentation. Markdown, Mermaid and ADRs | Accepted baseline | Keep designs and rationale reviewable with source | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D17 | Future persistence. PostgreSQL through storage contracts | Accepted baseline | Add durability without changing module authority | p. 356 | [LLD-01](../design/module-development-process.md) |
| LLD-D18 | Development strategy. Incremental module-specific LLD, implementation and testing | Accepted baseline | Defer exact designs until the owning module and consumers are in scope | p. 356 | [LLD-01](../design/module-development-process.md) |
| ITER-00 | Restrict Iteration 0 to foundation and documentation | Validated | Establish runnable engineering baseline first | Iteration 0 brief, PDF pp. 355–357 and later validation evidence | [Iteration strategy](../development/iteration-strategy.md) |
| I0-D01 | Loopback-only host ingress, port 3000 by default | Implemented | Local scope and one endpoint with fewer LAN exposure risks | Iteration 0 | [Docker](../deployment/docker-architecture.md) |
| I0-D02 | Lifespan readiness, schema-checked health and manual retry | Implemented | Reflect real technical availability and recover from failures | Iteration 0 | [Technical API](../api/technical-endpoints.md) |
| I0-D03 | Swagger/OpenAPI limited to development mode | Implemented | Keep development inspection while minimizing default exposed routes | Iteration 0 | [Configuration](../deployment/environment-configuration.md) |
| I0-D04 | Playwright/axe as independent system test package | Implemented | Keep system checks reproducible without coupling to frontend dependencies | Iteration 0 | [Testing](../testing/test-strategy.md) |
| I0-D05 | Resolve Nginx upstream via Docker DNS on requests | Implemented in config | Recover from a recreated backend IP without reloading the frontend | Iteration 0 | [Docker](../deployment/docker-architecture.md) |
| PS-01 | Shared project skills and mandatory task mapping | Installed, with verification findings open | Apply consistent practices across developers and agents | Validation/planning PDF pp. 40–43 and local provenance manifest | [Agent skills](../development/agent-skills.md) |
| IP-01 | Iteration objective and scope | Approved | Deliver the scoped deterministic Core Functional MVP | Iteration 1 brief and master-plan PDF | [Master plan](../development/iteration-1/iteration-1-plan.md) |
| IP-02 | Module dependencies and order | Approved | Accept dependencies before their consumers | Validation/planning PDF pp. 58–67 and Iteration 1 brief | [Roadmap](../development/iteration-1/iteration-1-plan.md#implementation-roadmap) |
| IP-03 | Six phases and 19 work items | Approved | Define incremental milestones and individually accepted work | Validation/planning PDF pp. 68–85 and Iteration 1 brief | [Tracker](../development/iteration-1/iteration-1-progress.md) |
| IP-04 | Testing and integration strategy | Approved | Verify public contracts, incremental integration and final behavior | Validation/planning PDF pp. 85–102 and Iteration 1 brief | [Testing](../development/iteration-1/iteration-1-plan.md#testing-integration-and-reliability) |
| IP-05 | Fixed team or agent assignments | Intentionally skipped | Assign eligible work per item and preserve independent validation | Validation/planning PDF pp. 102–106 and Iteration 1 brief | [Development ownership](../development/iteration-1/iteration-1-plan.md#development-ownership-and-planning-gate) |
| IP-06 | Master roadmap, governance and acceptance criteria | Approved | Define implementation gates while preserving per-item approval | Project-owner approval in the current pasted brief | [I1-D01–26](../development/iteration-1/iteration-1-plan.md#iteration-1-decisions) |

See the [ADR index](../architecture/adr/README.md), [source reference index](source-reference-index.md) and [open decisions](open-decisions-and-risks.md).
