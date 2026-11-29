# Vazhi

**Current development stage · Iteration 0 validated. The Iteration 1 roadmap is approved. Functional implementation has yet to start.**

Vazhi is a voice-first digital navigation assistant for older adults, initially Indian users aged 60 and above with limited digital literacy. Everyday tasks can be difficult when application interfaces, language and terminology are unfamiliar. Vazhi aims to help people learn by guiding them through actions they perform themselves in real applications.

The first functional workflows are planned for Gmail and Google Maps on a Windows host. Progress will rely on explicit user reports. Wispr Flow will remain host-operated. Voice interaction, session state and assistant guidance are outside the current foundation.

## Docker quick start

Prerequisites are Git and a Docker Engine with current Docker Compose and BuildKit. Run from the repository root.

```sh
docker compose up --build
```

- Application at [http://localhost:3000](http://localhost:3000)
- [Liveness](http://localhost:3000/api/v1/health) and [readiness](http://localhost:3000/api/v1/ready)

Default Compose startup needs no `.env`, provider credentials or host speech software. Nginx publishes one loopback port and forwards the technical API to the private FastAPI backend. Stop with `docker compose down`.

## Local development

Use Python 3.12, uv, Node.js 24 LTS and npm. Start the backend and frontend in separate terminals.

```sh
cd backend
uv sync --locked
uv run --locked uvicorn vazhi.main:app --host 127.0.0.1 --port 8000 --no-access-log
```

```sh
cd frontend
npm ci
npm run dev
```

Open [http://127.0.0.1:5173](http://127.0.0.1:5173). The Vite proxy forwards `/api` to the local backend. [Environment configuration](docs/deployment/environment-configuration.md) covers overrides, including development API docs.

## Verification

In `backend/` run `uv run --locked ruff check .`, `uv run --locked ruff format --check .`, `uv run --locked mypy` and `uv run --locked pytest --cov`.

In `frontend/` run `npm run lint`, `npm run format:check`, `npm run typecheck`, `npm test` and `npm run build`. See the [quality commands and Playwright setup](docs/testing/quality-gates.md) and the [actual validation report](docs/development/iteration-0-report.md).

## Structure and design

- `frontend/` contains React, TypeScript, Tailwind and Vite, with React Router, TanStack Query and Fetch. Nginx serves the compiled client.
- `backend/` contains an installable Python 3.12 package using FastAPI, Uvicorn, Pydantic Settings and structlog. Business capabilities will follow a module-first modular monolith.
- `tests/` contains system smoke tests and manual protocols. `docs/` contains architecture, requirements, decisions and handover. `.github/` contains automated validation and dependency update configuration.

Start at the [documentation index](docs/README.md), [architecture overview](docs/architecture/overview.md), [decision records](docs/architecture/adr/README.md) or [codebase structure](docs/design/codebase-structure.md).

Follow the [approved Iteration 1 plan](docs/development/iteration-1/iteration-1-plan.md) and [progress tracker](docs/development/iteration-1/iteration-1-progress.md). Each work item requires a discussed, documented and explicitly approved plan before implementation. See [contribution guidance](CONTRIBUTING.md) and [agent instructions](AGENTS.md). Repository license selection is pending.
