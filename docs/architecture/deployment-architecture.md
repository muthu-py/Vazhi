# Deployment architecture

HLD-07 uses Docker Compose to coordinate a static Nginx frontend and a private FastAPI/Uvicorn backend. The frontend listens on port 8080 inside its container and publishes host port 3000 on loopback. The backend listens on 8000 within the internal network. Nginx fronts the API and preserves API failures. The service starts after backend readiness. Both images use restricted runtime users.

For development, local processes use Vite as the same-origin proxy. The Compose default runs backend production settings. The development Swagger UI is available through the proxy with the documented environment override. Builds use lockfiles and multi-stage Dockerfiles. The initial workload fits one backend process and local host operations.

Wispr and browser capabilities belong on the host. Persistent deployment, public HTTPS hosting, image publishing, observability, scalable shared state and Kubernetes have design prerequisites and are future work. Compose makes the application easy to run locally while private networking limits access to the backend process.

Sources pp. 213–234 and 282–290. See [runtime topology](../deployment/docker-architecture.md), [CI](../deployment/ci-cd-strategy.md) and [ADR-0007](adr/0007-container-deployment.md).
