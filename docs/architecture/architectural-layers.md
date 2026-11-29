# Architectural layers

HLD-02 adopts pragmatic Clean Architecture and selective Ports and Adapters. A dependency points toward stable policy or an inward-facing contract. Composition roots select concrete implementations.

| Backend layer | Responsibility | Example boundary |
| --- | --- | --- |
| Interface | FastAPI route, HTTP validation and API serialization | Translate API payloads into application inputs |
| Application | Use case coordination, authorization of operations and ports | Orchestration coordinates a validated progression decision |
| Domain | Pure policies, value objects and state transitions | Navigation evaluates supplied workflow context and returns a decision |
| Infrastructure | Storage, file and external provider adapters | Validated JSON workflow loading or a future PostgreSQL repository |

| Frontend layer | Responsibility | Example boundary |
| --- | --- | --- |
| Presentation | Accessible pages, controls and view state | Receive properties and emit a user action |
| Application | Interaction, audio and request coordination | Supply backend status to the foundation page |
| Core / Contracts | Provider, playback and API representations | Specify a speech provider boundary when there is a caller |
| Infrastructure | Fetch, browser APIs and device-facing adapter implementations | Convert SpeechSynthesis events into provider results |

```mermaid
flowchart LR
    Interface --> Application --> Domain
    Infrastructure -->|implements| Port["Inward-facing application/domain port"]
    Bootstrap["Composition root"] --> Interface
    Bootstrap --> Infrastructure
```

Navigation and verification can be mostly pure domain code. The workflow module needs resources and validation at its edge. Speech synthesis needs a browser provider only when implemented. Frameworks, persistence and provider SDKs stay out of business policy. Frontend core code is independent of browser APIs and React presentation.

Sources pp. 117–132 and 145–156. See [ADR-0002](adr/0002-clean-architecture.md) and [structure](../design/codebase-structure.md).
