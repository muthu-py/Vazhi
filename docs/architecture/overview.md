# Architecture overview

HLD-01 and HLD-07 define a browser client and a Python modular monolith. The client handles presentation and device-facing interaction. The backend owns product decisions and authoritative state. One Nginx entry point serves the browser bundle and proxies same-origin JSON API traffic. The backend is private.

## Current foundation

```mermaid
flowchart LR
    User["User on local host"] --> Browser["Browser · React"]
    Browser -->|Single published port 3000| Nginx["Frontend container · Nginx"]
    Nginx -->|Static bundle| Browser
    Nginx -->|Private /api proxy| FastAPI["Backend container · FastAPI on 8000"]
```

The startup page observes a technical health request. The FastAPI process exposes liveness and lifespan readiness. See [technical endpoints](../api/technical-endpoints.md).

## Planned MVP system context

```mermaid
flowchart LR
    Person["Older adult"] --> Vazhi["Vazhi browser companion"]
    Person --> Wispr["Host Wispr Flow"]
    Person --> External["Real Gmail or Google Maps"]
    Wispr -->|Text into the focused field| Vazhi
    Wispr -->|External field, when focused| External
    Vazhi -->|One instruction in text and speech| Person
    Vazhi <-->|Same-origin REST| Core["Python modular monolith"]
```

External apps and Wispr are operated on the host. Direct in-process module calls keep the initial deployment simple and avoid distributed failure modes. Public module contracts, replaceable adapters and a composition root preserve options for later extraction. Workloads such as screen/AI inference or analytics may need independent scaling, isolation or compute profiles. Such migrations require architectural review.

Sources pp. 96–116, 133–162 and 213–234. See [module allocation](module-catalogue.md), [dependencies](module-dependencies.md) and [ADR-0001](adr/0001-modular-monolith.md).
