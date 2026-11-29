# Approved technology stack

Selection status describes when a component belongs in the codebase. Manifests and lockfiles contain resolved package versions. Future integrations require module-specific design.

## TS-01 · Frontend

React, TypeScript, Vite and Tailwind build the current browser client. React Router maps the current route and TanStack Query tracks the backend probe. Fetch remains the transport. Selective shadcn/ui and Lucide React support future accessible components and icons. Zustand serves client-owned local state when coordinating interactions becomes complex. React local state is sufficient for isolated concerns. Keeping server projections in Query avoids duplicating server state. SSR-oriented or fuller platform options add layers to a local static deployment.

## TS-02 · Backend

Python 3.12, FastAPI, Uvicorn, Pydantic v2 and Pydantic Settings are installed. FastAPI generates OpenAPI and exposes Swagger in development. Python typing/dataclasses fit inward business types, with Protocols or ABCs, constructor injection and FastAPI DI when justified. asyncio can serialize different sessions independently through bounded async operations. HTTPX is present for ASGI contract tests and selected for future external HTTP calls. FastAPI's validation and OpenAPI reduce manual plumbing compared with minimal web frameworks. A larger framework and built-in ORM are unnecessary for the approved startup model.

## TS-03 · Voice and interaction

Host Wispr uses normal browser input events and user submission, with manual text fallback. Browser SpeechSynthesis provides planned TTS. Web SpeechRecognition is conditional on browser and device availability. Browser voices and code-mixed transcript accuracy vary by device. UTF-8 JSON, BCP 47 and i18next/react-i18next support future localization. TypeScript coordinates audio and Zustand can maintain local interaction state. Bundled audio, Azure Speech and Whisper are conditional candidates with different voice coverage, operational or credential costs. All product voice integrations are future modules.

## TS-04 · Intelligence and navigation

The functional MVP uses deterministic Python with Unicode normalization, regex and configured aliases. JSON workflows validate with Pydantic and map to typed domain models. A small custom finite state machine and deterministic decisions preserve explainability and testability. JSON guidance templates keep wording outside rules. RapidFuzz can help with vetted approximate matching. LangGraph and workflow engines such as Temporal add complexity for this bounded loop. Future screen capture, Canvas, Pillow/OpenCV, OCR, multimodal/provider adapters and structured outputs remain contingent on evidence, consent and need.

## TS-05 · Database and storage

Planned temporary state uses in-memory repositories, dataclasses, per-session asyncio locks and JSON resources. PostgreSQL is required for durable evolution, using SQLAlchemy 2.x, psycopg 3, Alembic, repositories and selective Unit of Work. SQLAlchemy supports deliberate separation between persistence records and domain models. SQLite simplifies local storage but is less aligned with multi-user server evolution. MySQL, document storage and mixed model layers were considered. Redis/redis-py is optional for distributed transient state. S3-compatible storage is conditional. No database/provider dependencies are part of the foundation.

## TS-06 · Testing and quality

Vitest, React Testing Library, user-event, v8 coverage, Playwright and axe support current frontend testing. MSW can represent complex network boundaries when a test justifies it. ESLint, Prettier and strict TypeScript provide frontend checks. Backend uses pytest, pytest-asyncio, HTTPX, pytest-cov, Ruff and mypy. FastAPI TestClient and unittest.mock remain selected when useful. pre-commit is opt-in, and import-boundary checks can expand with the module graph. Selected security tooling includes Gitleaks, npm audit, pip-audit and Trivy. Testcontainers may support future DB integration tests. Source alternatives included Jest and Cypress. Vitest integrates with Vite and Playwright tests real browser behaviour across the stack.

## TS-07 · Infrastructure and DevOps

Docker/Compose, Nginx, Node 24 LTS/npm, Python 3.12/uv, Uvicorn, Python logging/structlog, GitHub Actions, BuildKit, Dependabot, Markdown, Mermaid and ADRs serve the foundation. Nginx combines static serving and a controlled proxy. Caddy and Traefik were considered, with different automation and dynamic routing strengths. uv manages a reproducible Python project environment and npm owns the JS package graph. GHCR, Kubernetes, Helm, OpenTelemetry, Prometheus and Grafana remain future choices as release, orchestration and observability needs grow.

Sources pp. 235–291. See [CI/CD strategy](../deployment/ci-cd-strategy.md) and the [decision register](../decisions/decision-register.md).
