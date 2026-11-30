# API overview

HLD-04 defines versioned REST/JSON. Use relative browser paths via Nginx in Compose or the Vite development proxy. FastAPI validates and serializes HTTP DTOs. Pydantic-generated OpenAPI is the cross-language contract.

The API provides liveness, readiness, and local in-memory sessions. The session routes expose conversation, task progress, and preferences to REST clients. OpenAPI and Swagger UI are available in development. The health indicator checks the liveness JSON response with a finite request timeout.

See [session endpoints](session-endpoints.md), [technical endpoints](technical-endpoints.md), [communication](../architecture/communication-architecture.md), and the [approved Work Item 10 design](../development/iteration-1/work-item-plans/10-session-and-rest-api-integration.md).
