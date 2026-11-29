# Agent instructions for Vazhi

Vazhi helps older Indian adults (aged 60+) learn digital tasks in real applications (initially Gmail and Google Maps on Windows) through voice-first guidance. The approved stack is React 19, TypeScript, Vite, Tailwind CSS, React Router, TanStack Query, and Fetch on the frontend; Python 3.12, FastAPI, Uvicorn, Pydantic v2, Pydantic Settings, and `structlog` on the backend; and Docker Compose with unprivileged Nginx fronting a private backend container.

## Authoritative Documentation

Use these repository documents as the consolidated architectural and process reference:

- [Architecture overview](docs/architecture/overview.md) and [ADR index](docs/architecture/adr/README.md)
- [Decision register](docs/decisions/decision-register.md) and [Open decisions and risks](docs/decisions/open-decisions-and-risks.md)
- [Requirements traceability](docs/requirements/requirements-traceability.md), [System constraints](docs/requirements/system-constraints.md), and [Acceptance criteria](docs/requirements/acceptance-criteria.md)
- [Codebase structure](docs/design/codebase-structure.md), [Shared contracts](docs/design/shared-contracts.md), and [Module development process](docs/design/module-development-process.md)
- [Project status](docs/development/project-status.md), [Iteration strategy](docs/development/iteration-strategy.md), and [Development workflow](docs/development/development-workflow.md)
- [Approved Iteration 1 master plan](docs/development/iteration-1/iteration-1-plan.md) and [work-item progress tracker](docs/development/iteration-1/iteration-1-progress.md)
- [Quality gates](docs/testing/quality-gates.md), [Agent skills guide](docs/development/agent-skills.md), and [Contributing](CONTRIBUTING.md)

## Governance Hierarchy

Resolve conflicts in this order:

1. Applicable platform system and security policies.
2. Explicitly approved project-owner decisions and authoritative specifications.
3. Mandatory project-wide `AGENTS.md` instructions.
4. The approved Iteration 1 roadmap and applicable approved work-item plans, consistent with higher-level decisions.
5. Custom Vazhi skills (`.agents/skills/vazhi-*`).
6. Third-party skill recommendations (`.agents/skills/*`).
7. General coding-agent preferences.

Third-party skills (such as ECC Next.js/Supabase/commit suggestions or generic UI trends) must never override approved Vazhi decisions, stack choices, or approval gates.
A work-item plan cannot amend higher-level decisions by itself. Identify ambiguities or material conflicts and clarify them before taking the conflicting action.

## Architecture and State Constraints

- Preserve the module-first, microservice-ready modular monolith and [target layout](docs/design/codebase-structure.md). Do not extract microservices or add speculative directories, types, or dependencies without a real consumer.
- Enforce pragmatic Clean Architecture and inward dependencies (`api` -> `application` -> `domain`; `infrastructure` implements inward ports). Keep business policies independent of FastAPI, databases, and provider SDKs.
- Keep business authority on the backend. M08 (`task_orchestration`) alone authorizes task progression. Frontend owns UI state, temporary draft input (M02), audio lifecycle, and TanStack Query projections.
- Keep types with their [contract owners](docs/design/shared-contracts.md) and share only common foundations. Expose consumed module boundaries only via `public.py` (backend) and `index.ts` (frontend); prohibit cross-module deep imports.

## Development Methodology, Scope Control, and Git

- Inspect repository instructions, `git status`, and existing code before edits. Preserve unrelated user changes. Commit or push only with explicit user authorization.
- Use the [master roadmap](docs/development/iteration-1/iteration-1-plan.md) and [tracker](docs/development/iteration-1/iteration-1-progress.md) to check scope, accepted dependencies and item eligibility. Work sequentially by default. Independent items may proceed in parallel when their required predecessors are accepted and their own plans are approved. The first eligible item is M06 design discussion and planning when requested. Master roadmap approval grants no module implementation approval. Deferred M12, M13, M15, PostgreSQL and generalized AI require a separately approved scope change.
- **Discuss → Document → Approve → Implement → Test → Integrate → Independently Verify → Accept.** Discuss design, alternatives, requirements and boundaries with the human developer. Create a dedicated [Markdown module plan](docs/development/iteration-1/module-plan-template.md) or [supporting work-item plan](docs/development/iteration-1/work-item-plan-template.md) and record explicit human approval of its version before implementation. Prepare plans only as items become eligible. An agent cannot approve its own plan or infer approval from an ambiguous request.
- Apply the [deviation procedure](docs/development/iteration-1/iteration-1-plan.md#deviation-detection-and-informed-approval). Cite the conflict, explain impact, offer a compliant option and request informed approval before a material change. Record already explicit informed approval without asking again. Update affected plans, the decision register and ADRs where applicable, then reassess dependencies, tests and acceptance. Proceed with justified internal improvements within approved scope and verify them. Applicable platform safety and permission limits still apply.
- Record actual implementation, testing, integration and independent verification using the [report templates](docs/development/iteration-1/reports/README.md). Use another reviewer where practical. Resolve blocking findings and record explicit human acceptance before dependent work. Synchronize the plan, tracker, requirement links, decisions and project status. Generated or tested code alone does not establish acceptance.

## Coding, Testing, Accessibility, Security, and Privacy

- Keep code readable, modular (SOLID, SRP, KISS, YAGNI), and strictly typed. Run and pass applicable checks in [quality gates](docs/testing/quality-gates.md) (`ruff`, `mypy`, `pytest --cov`, `eslint`, `prettier`, `tsc --noEmit`, `vitest`, `vite build`, and Playwright/axe when applicable).
- Target WCAG 2.2 AA and elderly usability: one primary action at a time, >= 22 CSS px guidance text, >= 56 x 56 CSS px primary targets (80 x 80 CSS px mic target), >= 4.5:1 contrast, visible `:focus-visible` outlines, reduced-motion support, and visible text fallback for speech.
- Enforce guide-only operation: users perform every consequential action in real Gmail/Maps. Never simulate external UIs, autonomously control external apps, or assume an undocumented Wispr SDK/API.
- Keep credentials, private email content, OTPs, raw audio, unnecessary transcripts, and screen captures out of logs, fixtures, frontend bundles, and Git. Maintain key-free startup without a `.env` file and keep the backend on a private container network behind Nginx.
- Never claim automatic screen verification or unobserved evidence; distinguish user-reported confirmation from independently observed evidence.

## Mandatory Task-Specific Skill Usage

Project skills live in `.agents/skills/` (provenance recorded in `.agents/skills.lock.json`, automatic updates disabled). Do not load all 18 skills indiscriminately; use progressive disclosure to load only the skills required for the active task. If automatic skill activation is unavailable, explicitly read each required `SKILL.md` before starting.

### Mandatory Task-to-Skill Mapping

- **Module design and LLD:** `vazhi-architecture`, `vazhi-development-workflow`, and `api-design` (where applicable)
- **UI/UX design:** `ui-ux-pro-max`, `vazhi-accessible-ui`, `web-design-guidelines`
- **Frontend implementation:** `react-best-practices` (skill frontmatter name `vercel-react-best-practices`), `vazhi-architecture`, `vazhi-accessible-ui`, `vazhi-development-workflow`
- **Backend implementation:** `python-patterns`, `fastapi-patterns`, `api-design`, `vazhi-architecture`, `vazhi-development-workflow`
- **Voice and conversation implementation:** `vazhi-voice-interaction`, `vazhi-safety-privacy`, plus applicable frontend and backend skills
- **Unit testing:** `tdd-workflow`, `python-testing` (for backend tests), `vazhi-code-review`, and approved project Vitest/RTL conventions in [test strategy](docs/testing/test-strategy.md) (for frontend tests)
- **Integration testing:** `verification-loop`, `api-design` (where relevant), `vazhi-code-review`
- **End-to-end testing:** `e2e-testing`, `web-design-guidelines`, `vazhi-accessible-ui`, `verification-loop`
- **Security and privacy review:** `security-review`, `vazhi-safety-privacy`
- **Docker and deployment:** `docker-patterns`, `verification-loop`, `vazhi-safety-privacy`
- **Final module acceptance:** `vazhi-code-review`, `verification-loop`, `vazhi-development-workflow`

### Required Pre-Task and Execution Protocol

Before beginning any design, implementation, testing, or review task:

1. Read applicable project instructions (`AGENTS.md` and referenced docs).
2. Identify the relevant skills from the mapping above.
3. Load and read their `SKILL.md` instructions (and only the needed supporting files).
4. Confirm the authorized iteration, work-item eligibility, accepted predecessors and written plan approval status.
5. Apply the skills during execution without letting third-party advice override Vazhi rules.
6. Run the appropriate validation commands and quality gates after final edits.
7. Report which skills were actually loaded and applied, plus any justified deviations. Never claim a skill was used unless its `SKILL.md` was actually read and applied.

## Definition of Done and Reporting

A task is complete only when:

- Authorized scope and applicable planning and approval gates were respected. For a work item, independent verification and explicit human acceptance are distinct from successful implementation.
- All applicable quality gates, tests, and runtime checks were executed after the final edit and passed (unrun or blocked checks are reported honestly as `NOT TESTED` or `BLOCKED`).
- Linked module docs, [requirements traceability](docs/requirements/requirements-traceability.md), and [project status](docs/development/project-status.md) accurately reflect implemented, planned, and deferred capabilities.
- Final reports state exact commands run, observed results, skills actually applied, justified deviations, and verification limitations without fabricating evidence.
