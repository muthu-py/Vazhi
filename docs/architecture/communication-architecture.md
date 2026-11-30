# Communication architecture

HLD-04 uses same-origin REST with JSON. Nginx serves the UI and preserves the `/api/` prefix on upstream requests. Browser code uses relative paths. Vite proxies local requests to the development backend. The backend validates and serializes API representations through Pydantic and exposes its development contract as OpenAPI.

Modules collaborate through explicit public contracts and direct in-process calls. Internal events may serve a demonstrated non-blocking lifecycle use case, such as consented metrics. A broker would add operational and delivery complexity to a synchronous local guidance loop. SSE or WebSocket remains an option if a real progress-streaming or real-time requirement appears.

Session interactions and preference updates carry explicit identifiers and expected versions. The Session service returns the original success for exact retries and rejects stale requests and conflicting interaction IDs. The API maps failures to safe typed responses. [API overview](../api/overview.md) · [Session endpoints](../api/session-endpoints.md)

Sources pp. 162–171, 185 and 337–340. See [ADR-0004](adr/0004-rest-first-communication.md).
