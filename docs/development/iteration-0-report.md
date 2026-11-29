# Iteration 0 engineering handover

Iteration 0 established the Vazhi repository foundation. The frontend reports real backend connectivity. FastAPI serves health, readiness and development API docs. Reproducible dependency locks, testing, linting, formatting, strict checks, containers, repository tooling and CI configuration support future module work.

## Status after owner and independent verification

Iteration 0 is validated. The project owner reported working Docker and confirmed the GitHub push. The independent validation summary reports PASS for Compose/Nginx and key-free startup, among other checks. That summary and the owner statements are recorded in `vazhi_ValidateIteration0-1plan.pdf` pp. 36–43. The historical local run below had no Docker Engine. Fresh Docker rebuilding, remote Actions and current online scans remain pending. See the [prerequisite register](../decisions/open-decisions-and-risks.md#iteration-1-prerequisite-findings).

## Deliverables

- React/TypeScript, Vite and Tailwind startup screen with semantic status text, accessibility checks and manual recheck. React Router and TanStack Query wire the screen to the same-origin Fetch health request.
- Python 3.12/FastAPI app factory, centralized Pydantic Settings, structured lifecycle logs, liveness/readiness responses and development OpenAPI.
- Separate locked images, Nginx static serving and API proxy, Compose health gating and one loopback host port.
- Independent frontend, backend and Playwright toolchains. GitHub Actions and Dependabot provide CI and update foundations. Local pre-commit configuration is opt-in.
- Product, architecture, requirements, LLD-01, technical API, testing, deployment and development documentation. The [source index](../decisions/source-reference-index.md) records superseded proposals, 100 feature IDs, 130 FRs, 134 NFRs and the PDF export limits. The [ADR index](../architecture/adr/README.md) lists 12 decisions. The [codebase structure](../design/codebase-structure.md) shows the actual and evolved trees.

## Original implementation-session verification

| Check | Command or method | Status | Evidence |
| --- | --- | --- | --- |
| Backend dependency lock | `uv sync --locked` | Passed | Genuine uv lock, using managed CPython 3.12.16 |
| Backend runtime package | `uv sync --locked --offline --no-dev --no-editable` and import | Passed | Installed and imported from a separate production-style virtual environment |
| Backend lint, format and types | `uv run --locked ruff check .`, `ruff format --check .`, `mypy` | Passed | Ruff checked the project and strict mypy checked six source files |
| Backend tests | `uv run --locked pytest --cov` | Passed | Five tests, with 97% combined statement/branch coverage on the foundation |
| npm dependency locks | `npm ci` in `frontend/` and `tests/e2e/` | Passed | Genuine npm locks installed under Node 24 |
| npm advisories | `npm audit --audit-level=high` in both npm projects | Passed | Both commands reported zero known vulnerabilities at run time |
| Frontend lint, format and types | `npm run lint`, `npm run format:check`, `npm run typecheck` | Passed | All three completed |
| Frontend tests and build | `npm test`, `npm run test:coverage`, `npm run build` | Passed | Five tests, 75% line coverage and production bundle built |
| Windows native browser integration | Playwright Chromium with production bundle served by Vite Preview and live Uvicorn | Passed | One system test checked both probes, the API 404 response, UI connectivity and axe |
| Development Swagger/OpenAPI | HTTP through Vite Preview to Uvicorn | Passed | Swagger HTML and schema reached at the same origin |
| Compose configuration | Official standalone Compose v5.8.1 `config -q` and rendered JSON assertions | Passed | One loopback binding, private backend with no host port, readiness gating and valid port/environment overrides |
| Dockerfile base images | Registry manifest requests for all four image tags | Passed | Node 24 Alpine, Python 3.12 slim, unprivileged Nginx 1.28 Alpine and uv 0.13.10 tags resolved |
| Container build, startup and Nginx smoke | Docker Compose runtime checks | Blocked | Docker CLI absent and Docker Engine named pipe unavailable |
| GitHub workflow syntax | `actionlint .github/workflows/ci.yml` | Passed | Validated locally with actionlint 1.7.12 |
| Documentation integrity | Relative links and catalogue-to-traceability ID checks | Passed | 268 relative links, 12 ADRs and all enumerated requirement IDs checked |
| GitHub-hosted CI | GitHub Actions runner | Not run | Existing repository remains uncommitted and unpushed |
| Key-free startup | Native FastAPI and frontend preview without a project `.env` | Passed | No provider credentials needed. Container startup remains unverified |
| Functional use cases and provider verification | Planned Windows and real-app protocols | Not applicable | Outside Iteration 0 scope |

The initial browser run surfaced an axe violation from assigning the status role to a definition element. Moving the live region to a nested span preserved the list semantics and passed the rerun. The native system test exercised the live transport via Vite. The corresponding Nginx route and Docker smoke are configured in CI and require a Docker-enabled runner.

## Minor implementation choices

The [decision register](../decisions/decision-register.md) records I0-D01–05. Compose binds to loopback and defaults to production API settings. Development docs live under `/api/` so the same proxy can serve them. Readiness tracks successful lifespan startup. The browser probe verifies the response schema, has a finite timeout and offers manual retry. The separate system-test package protects dependency isolation. The selected Nginx variant and backend numeric UID run with restricted permissions.

Physical source layout contains actual consumers. Bootstrap lifecycle is inline in the app factory. The frontend has a probe-specific Fetch file and a QueryClient singleton in `providers.ts`. Deferred modules, shared business DTOs, provider libraries, future storage and the pending license remain in documentation until approved. All current application and test dependencies resolved.

## Outstanding decisions and limits

- The PDF export omits content from some interactive widgets. The acceptance criteria use the printed HLD list and enumerated requirements. See the [source reference index](../decisions/source-reference-index.md).
- For release evidence, rerun a fresh Docker build and verify service health, Nginx routing and startup without credentials or a project `.env`.
- License, contract fields, future persistence, product speech viability, real application layouts, deployment and accessibility conformance remain open. See [risks and decisions](../decisions/open-decisions-and-risks.md).

## Startup and Git state

Run `docker compose up --build` from the root on a Docker-enabled host and open [http://localhost:3000](http://localhost:3000). The [local setup guide](../deployment/local-setup.md) also has the verified native development lane.

The original implementation session preserved `main` and the GitHub origin and ended with its new files untracked. The current workspace contains a foundation/skills commit. The owner reported the subsequent push. Executable functionality is limited to the technical foundation. The [Iteration 1 roadmap](iteration-1/iteration-1-plan.md) is approved and functional implementation has yet to start.
