# Technical endpoints

The published Compose origin is `http://localhost:3000`. These endpoints use the default API prefix. API errors keep their HTTP/JSON semantics through the proxy.

| Method and path | Success | Failure or gating | Meaning |
| --- | --- | --- | --- |
| GET `/api/v1/health` | 200 `{"status":"ok"}` | Unreachable process or proxy failure | The API process can answer a request |
| GET `/api/v1/ready` | 200 `{"status":"ready"}` | 503 `{"status":"not_ready"}` before successful startup or after shutdown begins | The FastAPI lifespan has reached readiness |
| GET `/api/openapi.json` | 200 schema | 404 in production | Contract generated for current routes |
| GET `/api/docs` | 200 Swagger UI HTML | 404 in production | Development documentation |

Both probe responses use `Cache-Control: no-store`. Backend readiness tracks actual application lifespan. There are no database or provider checks. The frontend uses liveness to show connectivity, and Compose uses backend readiness to gate startup. Swagger HTML uses FastAPI's default CDN assets. The JSON schema is served locally in development without those assets.

```sh
curl -fsS http://localhost:3000/api/v1/health
curl -fsS http://localhost:3000/api/v1/ready
```

Use `curl.exe` on Windows PowerShell when `curl` is an alias. See [environment configuration](../deployment/environment-configuration.md) and [test strategy](../testing/test-strategy.md).
