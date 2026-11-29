# Module dependencies

HLD-04, LLD-D06/07/13. These diagrams describe planned runtime invocation. An invocation does not specify a Python or TypeScript import.

## Planned backend collaboration

```mermaid
flowchart TD
    API --> S["Session coordination"]
    S --> C["M04 Conversation"]
    S --> P["M14 Preferences"]
    S --> Store["Session repository port"]
    C --> Goal["M05 Goal"]
    C --> Task["M08 Task Orchestration"]
    Goal --> W["M06 Workflow catalogue"]
    Task --> W
    Task --> N["M07 Navigation"]
    Task --> V["M09 Verification"]
    Task --> G["M10 Guidance"]
    G --> D["M11 Dictation Assistance"]
```

| Consumer | Depends on | Boundary |
| --- | --- | --- |
| API | Session coordination | Validate and map transport |
| Session | M04, M14, repository contract | Coordinate one consistent update |
| M04 | M05, M08 | Route based on context |
| M05 | M06 supported-goal catalogue | Read public goal knowledge |
| M06 | Minimal system identifiers | Own read-only workflow data |
| M07 | Supplied workflow and task context | Return a decision |
| M08 | M06, M07, M09, M10 | Authorize progression and compose result |
| M09 | Supplied outcome and evidence | Return assessment |
| M10 | Navigation, preference inputs, M11 when relevant | Generate localized guidance |
| M11 | Dictation context | Describe host dictation steps |
| M14 | Shared language types | Validate preference operations |

## Planned frontend collaboration

```mermaid
flowchart LR
    UI["M01 Presentation"] --> Interaction["Interaction Coordinator and projections"]
    Interaction --> Input["M02 Voice Input"]
    Interaction --> Audio["Audio Coordinator"]
    Audio --> Speech["M03 Speech Synthesis"]
    Speech --> Browser["Browser speech provider"]
    Interaction --> Session["Session Client"]
    Preferences["M14 UI"] --> Session
    Session --> API["API contracts and Fetch transport"]
```

Voice input and synthesis operate independently. The audio coordinator sequences playback and input lifecycle. Presentation receives view state and callbacks. The session client owns API projection and recovery, and preference changes reconcile with backend authority.

## Source imports

Use backend `public.py` and frontend `index.ts` when a module publishes a consumed boundary. Only the composition root wires implementations. Domain imports no FastAPI, persistence or external AI SDK. Navigation consumes supplied context without importing Task Orchestration internals. Verification never commits state. Workflow knowledge stays independent of conversation execution. Speech synthesis imports no presentation code. Presentation has no HTTP transport. Future signature-level DTO ownership, snapshots and port types require approval before imports are added.

Sources pp. 162–171 and 334–343. See [integration boundaries](../design/integration-boundaries.md) and [public module contracts ADR](adr/0010-public-module-contracts.md).
