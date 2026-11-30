# Quality gates

Run from the named project folder. Each test command exits after the run.

## Backend

```sh
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy
uv run --locked pytest --cov
```

## Frontend

```sh
npm ci
npm run lint
npm run format:check
npm run typecheck
npm test
npm run test:coverage
npm run build
```

## System smoke

Start Compose at `http://localhost:3000`, or start the native FastAPI and Vite proxy and set `VAZHI_BASE_URL` to its frontend origin (for example `$env:VAZHI_BASE_URL = "http://127.0.0.1:5173"` in PowerShell). Then:

```sh
cd tests/e2e
npm ci
npx playwright install chromium
npm test
```

On Linux CI use `npx playwright install --with-deps chromium` when system browser libraries are needed. Automated accessibility checks cover the foundation, product guidance and settings at narrow width, and the guarded success state. Manual Windows assistive technology and voice evidence is tracked in WI16.

To run the live Session API frontend test, frontend coverage, and browser suite in one isolated run after installing frontend and E2E dependencies, run `uv run --locked python scripts/verify_live_frontend.py` from `backend/`. This binds temporary loopback services, waits for readiness and sets both frontend test origins. Set `PLAYWRIGHT_BROWSERS_PATH` if Chromium is installed outside the default cache. Set `VAZHI_PRODUCT_SCREENSHOTS` to save test-only desktop and mobile product captures.

## Local repository checks

Install pre-commit using the team's toolchain and run `pre-commit install` if you want the configured hook. `pre-commit run --all-files` runs it manually after files are tracked. Ensure npm packages and uv are available first. The hooks check merge conflict markers, document formats, line endings and selected application checks. Add import-boundary enforcement when modules introduce actual risk of cyclical or deep imports.

See [actual verification](../development/iteration-0-report.md) and [CI jobs](../deployment/ci-cd-strategy.md).
