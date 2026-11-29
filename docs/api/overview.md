# API overview

HLD-04 defines versioned REST/JSON. Use relative browser paths via Nginx in Compose or the Vite development proxy. FastAPI validates and serializes HTTP DTOs. Pydantic-generated OpenAPI is the cross-language contract.

The current API is read-only operational infrastructure. It provides liveness and readiness, with OpenAPI and Swagger UI in development. Applications should handle connection errors, non-success responses and invalid payloads. The health indicator checks the actual JSON response and a finite request timeout.

Session, interaction, task and preferences routes require their future module and API designs. See [technical endpoints](technical-endpoints.md), [communication](../architecture/communication-architecture.md) and [shared contracts](../design/shared-contracts.md).
