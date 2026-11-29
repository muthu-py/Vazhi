# Contributing to Vazhi

Use Node 24 LTS, Python 3.12, npm, uv and Git. Docker and Compose are required for container smoke checks. Install from lockfiles and follow [local setup](docs/deployment/local-setup.md) and [quality gates](docs/testing/quality-gates.md). Use a focused branch off the current baseline and small, descriptive commit subjects. Keep individual PRs limited to one coherent change with verification evidence.

## Design and implementation

- Start from the [approved architecture](docs/architecture/overview.md), [constraints](docs/requirements/system-constraints.md), [traceability](docs/requirements/requirements-traceability.md) and [Iteration 1 tracker](docs/development/iteration-1/iteration-1-progress.md). Verify item eligibility and accepted predecessors, discuss design and record explicit approval of the dedicated Markdown plan before implementation.
- Keep Python business rules independent of FastAPI, databases and provider SDKs. Use strict typing, Ruff and mypy. TypeScript UI consumes view state and dispatches actions, with browser APIs and transport at infrastructure boundaries. Use ESLint and Prettier.
- Follow module-first ownership. Publish consumed boundaries via `public.py` or `index.ts` and avoid deep imports. Use versioned Pydantic/OpenAPI contracts for cross-language transport.
- Test changed behaviour at the correct layer. Add contract and system coverage when crossing boundaries. Report actual test results, unverified environments and documented trade-offs.
- Never commit credentials, private transcripts, personal email content or screen captures. The user controls external actions and reviews consequential changes. Use synthetic or consented test data at appropriate boundaries.
- Update linked requirements, plan and ADRs when behaviour or decisions change. Use the [deviation procedure](docs/development/iteration-1/iteration-1-plan.md#deviation-detection-and-informed-approval) for material changes. Record independent evidence and explicit human acceptance before dependent work.

The [module design process](docs/design/module-development-process.md) and [development workflow](docs/development/development-workflow.md) describe when a design and code review are needed.
