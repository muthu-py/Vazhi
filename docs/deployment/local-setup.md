# Local setup

Use Node.js 24 LTS, its npm client, Python 3.12 and uv. Use an active Docker Engine and a current Compose installation for the container lane. Windows, PowerShell and a current Chromium-based browser are the initial target environment. Run `npm.cmd` and `npx.cmd` in PowerShell when script execution policy blocks the `.ps1` shims.

## Container lane

From the repository root, run `docker compose config`, then `docker compose up --build`. Visit [http://localhost:3000](http://localhost:3000) and check the API. Run `docker compose ps` and `docker compose logs` for troubleshooting. Stop the local stack with `docker compose down`.

For a port conflict on Windows, set `$env:VAZHI_HOST_PORT = "3001"` before starting and use port 3001. The [system test base URL](../testing/quality-gates.md) accepts an override too. Leave unrelated listeners running.

## Native lane

In one terminal:

```sh
cd backend
uv sync --locked
uv run --locked uvicorn vazhi.main:app --host 127.0.0.1 --port 8000 --no-access-log
```

In another terminal:

```sh
cd frontend
npm ci
npm run dev
```

The Vite app is available at [http://127.0.0.1:5173](http://127.0.0.1:5173). After `npm run build`, `npm run preview -- --host 127.0.0.1 --strictPort` serves the production bundle locally, normally on port 4173, with the configured proxy. For production-style API checks locally set `VAZHI_ENVIRONMENT=production` in the backend environment before starting it.

See the [environment reference](environment-configuration.md), [quality gates](../testing/quality-gates.md) and [Docker topology](docker-architecture.md).
