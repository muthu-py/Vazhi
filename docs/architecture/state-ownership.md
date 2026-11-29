# State ownership

HLD-05 and LLD-D10–D12 establish hybrid ownership. Each module owns the meaning and validation of its state. The storage adapter persists a coordinated snapshot so one interaction can commit a coherent result.

| State | Logical owner | Planned physical representation |
| --- | --- | --- |
| Session lifecycle and interaction metadata | Session capability | Backend session repository |
| Conversation context | M04 | Backend session repository |
| Active task and current instruction | M08 | Backend session repository |
| Workflow definitions | M06 | Validated read-only catalogue |
| Verification result | M09 produces, M08 retains as needed | Backend session repository |
| Navigation decision | M07 produces, M08 retains as needed | Backend session repository |
| User preferences | M14 | Backend session repository |
| Temporary text | M02 | Frontend memory |
| Audio lifecycle | Audio Coordinator / M03 | Frontend memory |
| UI interaction state | M01 | React local state or Zustand |
| Authoritative state projection | Session Client | TanStack Query |

## Planned consistency model

```mermaid
flowchart LR
    Client["Frontend view and temporary input"] -->|Interaction identity and expected revision| Session["Session coordination"]
    Session -->|Serialize and commit| Repo["One in-memory snapshot per session"]
    Session -->|Authoritative projection| Client
    M04["M04 conversation policy"] --> Session
    M08["M08 task progression"] --> Session
    M14["M14 preferences policy"] --> Session
```

Use one active task per session. Acquire a per-session lock before loading state. Detect a retry with the same interaction ID and payload and return the recorded result. Reject conflicting reuse of the ID and stale expected versions. Validate contextual intent and evidence before proposing updates. Commit successful changes atomically, including their version and retry metadata, and release the lock reliably. A failure leaves prior committed state intact. The client ignores outdated responses and reconciles after reconnect when the session exists. Expire inactive sessions, bound retained metadata and explain restart-related loss.

In-memory startup keeps bootstrap lightweight. PostgreSQL adds durable state through owned repositories, transactions and migrations. Redis is conditional on a need for distributed transient state. Retention rules must distinguish preference/history data from sensitive activity.

## Planned storage evolution

```mermaid
flowchart LR
    Contracts["Application storage contracts"] --> Initial["MVP: in-memory session state"]
    Contracts --> Durable["Evolved product: durable PostgreSQL"]
    Contracts -.-> Shared["If needed: Redis for shared transient state"]
```

Sources pp. 171–185 and 339–347. See [ADR-0005](adr/0005-state-management.md) and [ADR-0011](adr/0011-coordinated-session-storage.md).
