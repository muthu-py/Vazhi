# Docker runtime

```mermaid
flowchart LR
    Host["Host browser"] -->|127.0.0.1:3000| Frontend["Nginx :8080"]
    Frontend -->|Private Compose DNS and HTTP| Backend["FastAPI/Uvicorn :8000"]
    Backend --> Probe["Lifespan readiness health check"]
    Frontend --> Static["Static bundle and SPA routing"]
```

- `frontend/Dockerfile` builds with Node 24 and `npm ci`, then serves only dist from unprivileged Nginx. Static assets have direct lookup; SPA routes fall back to the application. The reverse-proxy location keeps API errors separate from SPA routing.
- `backend/Dockerfile` builds and installs the package from its uv lock using Python 3.12 slim. The final image includes production dependencies and runs one Uvicorn process as UID/GID 10001.
- The backend joins only the internal `backend` network. The frontend joins the internal network and ingress network. Only frontend port 8080 maps to a host listener. Nginx uses Docker DNS for backend service resolution.
- Backend health uses Python's standard library and requests readiness. Frontend health uses the Alpine `wget` available in its runtime image and checks static startup. Separate end-to-end tests verify same-origin API requests across both services.
- First build fetches images and locked dependencies. Startup has no required database, mounted volume or provider service. Image tags select runtime families and can move with upstream patches. Dependency locks pin npm and Python package resolutions.

To validate, run `docker compose config`, `docker compose build`, and `docker compose up -d --wait` or `docker compose up --build --wait`. Inspect `docker compose ps` for both services and only one published port. See [Iteration 0 report](../development/iteration-0-report.md) for actual runtime evidence.
