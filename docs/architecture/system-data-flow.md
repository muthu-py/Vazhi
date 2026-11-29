# System data flow

HLD-06 defines the interaction lifecycle. DF-01–09 describe the planned functional MVP. DF-10 is future work. DF-11 distinguishes initial temporary data from future durable storage. Iteration 0 demonstrates technical startup and probes only.

## Planned deterministic turn

```mermaid
sequenceDiagram
    actor User
    participant Client as Vazhi browser
    participant Session as Session coordination
    participant Conversation as M04 Conversation
    participant Task as M08 Task Orchestration
    participant Capabilities as Navigation, verification and guidance
    User->>Client: Review and submit a goal or step report
    Client->>Session: Input and expected version
    Session->>Conversation: Route in active context
    Conversation->>Task: Applicable task interaction
    Task->>Capabilities: Evaluate supplied context
    Capabilities-->>Task: Evidence assessment and next instruction
    Task-->>Session: Authorized update or clarification
    Session-->>Client: Committed authoritative projection
    Client-->>User: Present instruction and speak when available
```

## DF-01 · Application and session initialization

**Classification.** Planned MVP. **Trigger.** User opens the application and starts assistance. **Participants.** Browser, Session and M14. **Input.** Configuration and allowed default preferences.

**Sequence.** Load frontend and check technical readiness, create an isolated session and return its initial projection. **Output.** Session ID, version and initial preferences. **State and ownership.** Session owns lifecycle and metadata; M14 owns preferences.

**Failure handling.** Explain unavailable service or missing optional software; leave no half-created state. **Privacy.** Issue opaque IDs and collect no credentials. Source pp. 189.

## DF-02 · User input and conversation routing

**Classification.** Planned MVP. **Trigger.** User explicitly submits reviewed text or a control. **Participants.** M02, interaction coordinator, API, Session, M04 and M05. **Input.** Text/control, interaction ID, expected version, context.

**Sequence.** Validate consistency, classify the turn and match a supported goal or route the contextual command. **Output.** Supported goal, clarification, task interaction or unsupported response. **State and ownership.** M04 updates pending context through the coordinated session; M02 holds draft input locally.

**Failure handling.** Empty, ambiguous or invalid input does not advance a task. **Privacy.** Only submitted data crosses the API; exclude text from diagnostics. Source pp. 190–191.

## DF-03 · Task initialization

**Classification.** Planned MVP. **Trigger.** A supported goal is resolved. **Participants.** M04, M05, M06, M08 and Session. **Input.** Goal and current snapshot.

**Sequence.** Resolve workflow, validate task can start, prepare initial state and obtain first guidance. **Output.** Initial task projection and instruction. **State and ownership.** M08 authorizes initial task; Session commits snapshot.

**Failure handling.** When a task already exists or data is missing, prompt without creating a second task. **Privacy.** Keep only necessary contextual parameters. Source pp. 192.

## DF-04 · Navigation decision and guidance

**Classification.** Planned MVP. **Trigger.** Task starts or an accepted transition needs its next instruction. **Participants.** M06, M07, M08, M10, optionally M11, M01 and M03. **Input.** Workflow and current task state, locale, expected evidence.

**Sequence.** Evaluate next permitted action, render one instruction, commit coherent state and present text and speech. **Output.** Guidance, progress and expected response. **State and ownership.** M07 proposes, M10 formats, M08 owns current instruction and Session commits.

**Failure handling.** Rendering failure leaves the prior snapshot; TTS failure leaves visible instruction. **Privacy.** Do not invent UI observations or store unnecessary text. Source pp. 193.

## DF-05 · Manual step confirmation

**Classification.** Planned MVP. **Trigger.** User reports the requested step result. **Participants.** M02, Session, M04, M08 and M09. **Input.** Report, step context, interaction identity and expected version.

**Sequence.** Deduplicate, reject stale requests, validate the report against the expected result and authorize progression. **Output.** Decision, updated authoritative projection or clarification. **State and ownership.** M09 evaluates evidence, M08 authorizes and Session commits.

**Failure handling.** Insufficient, duplicate or stale confirmations cannot cause unintended advances. **Privacy.** Preserve evidence as user-reported. Source pp. 194–195.

## DF-06 · Wispr-assisted external dictation

**Classification.** Planned MVP. **Trigger.** Current guidance identifies an external text field. **Participants.** M08, M10, M11, user, host Wispr and real external app. **Input.** Field purpose and short guidance.

**Sequence.** Guide focus, user activates Wispr in the target app, reviews/corrects content, then returns to report the result. **Output.** Text in external field and a separate Vazhi confirmation. **State and ownership.** External application holds dictated content; Vazhi retains only needed task/report state.

**Failure handling.** Offer manual typing or re-dictation and require review before a consequential step. **Privacy.** Vazhi can receive none of the dictated external field contents. Source pp. 196–197.

## DF-07 · Clarification and recovery

**Classification.** Planned MVP. **Trigger.** Ambiguity, unsupported input or a user reports a mistake. **Participants.** Session, M04, M05, M07, M08 and M10. **Input.** Pending question, reported UI context or failure.

**Sequence.** Ask a focused question or select a known recovery path; keep current step until valid evidence. **Output.** Clarification, recovery guidance or safe stop. **State and ownership.** M04 owns pending context; M08 owns progress.

**Failure handling.** Communicate uncertainty plainly and retain recovery/cancel options. **Privacy.** Do not request credentials or infer a private screen state. Source pp. 198–199.

## DF-08 · Task completion

**Classification.** Planned MVP. **Trigger.** Final report satisfies the workflow completion condition. **Participants.** M08, M09, M10, Session, M01 and M03. **Input.** Current task and final evidence.

**Sequence.** Assess final report, authorize completion, record session result and deliver acknowledgement. **Output.** User-reported outcome and a path to start another task. **State and ownership.** M08 finalizes task through Session.

**Failure handling.** Uncertain report triggers clarification; failed update cannot silently complete. **Privacy.** Do not claim that Gmail/Maps was independently checked. Source pp. 200.

## DF-09 · Pause, resume, repeat and cancellation

**Classification.** Planned MVP. **Trigger.** User submits an applicable control. **Participants.** M04, M08, Session and frontend audio coordinator. **Input.** Control, task state and version.

**Sequence.** Route contextually; hold, restore or end task, or repeat current instruction without progression. **Output.** Updated projection or repeated instruction. **State and ownership.** M08 controls lifecycle; frontend controls active audio.

**Failure handling.** Reject inapplicable controls safely and explain current state. **Privacy.** Clear temporary inputs when appropriate; respect user stop. Source pp. 200–201, 302.

## DF-10 · Screen-aware hybrid intelligence

**Classification.** Future. **Trigger.** User consents and screen context is needed. **Participants.** M12, M13, M07, M09, M08 and provider adapters. **Input.** Permitted frames, structured workflow context and optional provider output.

**Sequence.** Validate consent and evidence, interpret minimal frames, combine deterministic and optional AI reasoning, validate decision before progression. **Output.** Structured evidence or uncertainty and validated guidance. **State and ownership.** M12 owns capture; M13 owns interpretation; M08 authorizes any progression.

**Failure handling.** Stop when sharing ends or fall back to manual guidance when unreliable. **Privacy.** Minimize retention, allow revocation and protect sensitive content. Source pp. 206–207.

## DF-11 · Temporary and persistent data management

**Classification.** Planned temporary MVP state and future durable state. **Trigger.** Session changes/expiry or approved durable preference or history event. **Participants.** Session, M14 and eventually PostgreSQL/M15. **Input.** Temporary snapshot and separately consented durable fields.

**Sequence.** Expire temporary data; write authorized durable records through explicit storage contracts and retention rules as product evolves. **Output.** Updated state, or managed durable preferences/history. **State and ownership.** Modules retain logical ownership; Session and adapters control physical persistence.

**Failure handling.** Roll back failed writes; make restart loss clear; verify durable restore. **Privacy.** Avoid retaining audio, transcripts, email or frames by default; never intentionally collect passwords/OTPs. Source pp. 208–209.

## Planned future screen-aware boundary

```mermaid
flowchart LR
    OptIn["User consents to capture"] --> M12["M12 Observe"]
    M12 --> M13["M13 Interpret permitted frames"]
    M13 --> Evidence["Structured evidence with uncertainty"]
    Evidence --> Rules["Navigation and verification policies"]
    Rules --> M08["M08 authorizes progression"]
    Evidence -->|Insufficient or revoked| Manual["Manual report or pause"]
```

See [state ownership](state-ownership.md), [MVP workflow](../product/product-workflow.md) and [constraints](../requirements/system-constraints.md).
