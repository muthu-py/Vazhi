# Environment configuration

The foundation starts without a configuration file. Backend Python reads explicitly exported variables through Pydantic Settings. The root `.env.example` documents supported Compose overrides. Compose may use an optional root `.env` for interpolation. Native backend settings do not search for a dotenv file automatically.

| Key | Default | Consumer and usage |
| --- | --- | --- |
| `VAZHI_HOST_PORT` | `3000` | Compose maps this loopback host port to Nginx 8080 |
| `VAZHI_ENVIRONMENT` | Native `development`, Compose `production` | Backend allows development or production; Swagger/OpenAPI enabled in development |
| `VAZHI_LOG_LEVEL` | `INFO` | Backend application logs, accepts DEBUG, INFO, WARNING, ERROR or CRITICAL |
| `VAZHI_APP_NAME` | `Vazhi` | Backend API title when explicitly exported to the process |
| `VAZHI_VERSION` | Python package version | Backend API metadata and lifecycle log |
| `VAZHI_DEBUG` | `false` | Backend debug mode requires development |
| `VAZHI_API_PREFIX` | `/api/v1` | Backend route version prefix. Use the default with the current browser and Compose setup |
| `VAZHI_SESSION_IDLE_TIMEOUT_SECONDS` | `1800` | Time since the most recent successful read or new mutation. Allowed range 1–86,400 seconds |
| `VAZHI_SESSION_SWEEP_INTERVAL_SECONDS` | `30` | Interval for reclaiming idle entries. Allowed range 1–300 seconds |
| `VAZHI_SESSION_MAX_ACTIVE` | `128` | Maximum live sessions per process. Allowed range 1–256 |
| `VAZHI_SESSION_MAX_MUTATIONS` | `256` | Maximum accepted, replayable mutations per session. Allowed range 1–512 |
| `VAZHI_BACKEND_TARGET` | `http://127.0.0.1:8000` | Vite dev and preview proxy target, read server-side |
| `VAZHI_BASE_URL` | `http://localhost:3000` | Playwright test target |

Compose forwards the declared environment and log level explicitly. To override a session setting in Compose, add it to the backend service environment. For development Swagger through Nginx, set `VAZHI_ENVIRONMENT=development` before starting Compose and open `/api/docs` at the frontend origin. Nginx and Uvicorn access logs are disabled by default to avoid capturing URL content. Use no credentials in client-visible variables, URLs, fixtures or Git.

See [technical API](../api/technical-endpoints.md) and [local setup](local-setup.md).
