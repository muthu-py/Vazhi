# Logical module catalogue

HLD-03 allocates 15 modules across five functional domains. M14 is counted once and spans both clients and servers. Screen Observation, Screen Understanding and Learning & Performance are deferred. API/bootstrap, session and audio coordination support these capabilities outside the module count.

```mermaid
flowchart LR
    subgraph Frontend
        M01["M01 Presentation"]
        M02["M02 Voice Input"]
        M03["M03 Speech Synthesis"]
        M12["M12 Screen Observation · deferred"]
    end
    subgraph Backend
        Intent["M04–M05 Conversation and goal"]
        Task["M06–M11 Task guidance"]
        Deferred["M13, M15 · deferred"]
    end
    M14["M14 User Preferences · backend authority"]
    M14 --- Frontend
    M14 --- Backend
```

## M01 · Presentation

**Allocation and domain.** Frontend, Interaction. **Location.** `modules/presentation/` under `frontend/src/`. **Requirement group.** FR-01. **Status.** Partially implemented, technical screen.

**Responsibility.** Render one instruction, progress and controls. Foundation renders the technical screen. **Boundary.** Excludes speech, HTTP transport and business progression.

**Inputs.** View projection, errors and user actions. **Outputs.** Accessible UI events and visible status or guidance. **Collaborators.** Interaction coordinator and M14. **Logical state.** UI interaction state.

**Evolution.** Screen preview and visual guidance.

## M02 · Voice Input

**Allocation and domain.** Frontend, Interaction. **Location.** `modules/voice_input/` under `frontend/src/`. **Requirement group.** FR-02. **Status.** Planned.

**Responsibility.** Track, edit and submit Wispr-inserted or typed text. **Boundary.** Excludes speech playback, intent interpretation or owning host transcription.

**Inputs.** Standard browser text events and user actions. **Outputs.** Reviewed text on explicit submission. **Collaborators.** Interaction coordinator and host Wispr. **Logical state.** Temporary input.

**Evolution.** Optional browser recognition and replaceable speech recognition providers.

## M03 · Speech Synthesis

**Allocation and domain.** Frontend, Interaction. **Location.** `modules/speech_synthesis/` under `frontend/src/`. **Requirement group.** FR-03. **Status.** Planned.

**Responsibility.** Select voice, play, repeat and cancel with textual fallback. **Boundary.** Excludes guidance wording, presentation and voice input.

**Inputs.** Guidance text, language, speed and playback requests. **Outputs.** Speech and playback lifecycle results. **Collaborators.** Audio coordinator and browser SpeechSynthesis. **Logical state.** Playback lifecycle with Audio Coordinator.

**Evolution.** Bundled audio or external TTS adapters.

## M04 · Conversation Management

**Allocation and domain.** Backend, Conversation and intent. **Location.** `modules/conversation/` under `backend/src/vazhi/`. **Requirement group.** FR-04. **Status.** P0 policy accepted. Item 10 verified Session/API wiring and Maps clarification.

**Responsibility.** Route goals, confirmations and controls according to the active turn. **Boundary.** Excludes direct task progression, workflow definition and storage implementation.

**Inputs.** Explicitly submitted input and current typed conversational/task context. **Outputs.** Typed interaction classification and coordination result. **Collaborators.** Session, M05 and M08 through public contracts. **Logical state.** Typed pending question only; no raw turn retention.

**Evolution.** Open-ended context-aware conversation.

## M05 · Goal Understanding

**Allocation and domain.** Backend, Conversation and intent. **Location.** `modules/goal_understanding/` under `backend/src/vazhi/`. **Requirement group.** FR-05. **Status.** Planned.

**Responsibility.** Match supported aliases and extract relevant parameters conservatively. **Boundary.** Excludes workflow execution and arbitrary interpretation of private external text.

**Inputs.** Goal text, configured locale and M06 goal metadata. **Outputs.** Structured Goal, clarification need or unsupported result. **Collaborators.** M04 and M06. **Logical state.** Goal interpretation policy; retains no session state.

**Evolution.** Safe approximate matching, AI-assisted broader intent.

## M06 · Workflow Definition

**Allocation and domain.** Backend, Task guidance. **Location.** `modules/workflow_definition/` under `backend/src/vazhi/`. **Requirement group.** FR-06. **Status.** Accepted. Real Gmail/Maps operation remains for integrated use-case validation.

**Responsibility.** Validate JSON definitions for Gmail and Maps and expose static workflow knowledge. **Boundary.** Excludes conversation execution, progression and guidance rendering.

**Inputs.** Declarative workflow resources. **Outputs.** Validated goals, steps, expected outcomes and permitted routes. **Collaborators.** M05 and M08. **Logical state.** Read-only workflow catalogue.

**Evolution.** Versioning and dynamic catalogue management.

## M07 · Navigation Intelligence

**Allocation and domain.** Backend, Task guidance. **Location.** `modules/navigation/` under `backend/src/vazhi/`. **Requirement group.** FR-07. **Status.** P0 policy implemented; independent validation and owner acceptance pending.

**Responsibility.** Use deterministic rules and predefined recovery routes. **Boundary.** Excludes task mutation, repository lookup or orchestration internals.

**Inputs.** Validated M06 workflow and caller-normalized current-step signal. **Outputs.** Next decision, clarification or recovery proposal. **Collaborators.** M08 and later M13. **Logical state.** Decision policy; M08 retains required results. **Status.** P0 policy implemented and accepted after independent validation.

**Evolution.** Screen-grounded/hybrid reasoning with verified policy boundaries.

## M08 · Task Orchestration

**Allocation and domain.** Backend, Task guidance. **Location.** `modules/task_orchestration/` under `backend/src/vazhi/`. **Requirement group.** FR-08. **Status.** P0 orchestration policy accepted. Item 10 verified coordination, task controls, and replay guards through REST.

**Responsibility.** Enforce one active task and authorize transitions or completion. **Boundary.** Excludes transcription, choosing verification evidence policy or physical session storage.

**Inputs.** M05 goal result, M06 workflow, M09 evidence report, and typed controls. **Outputs.** Candidate task snapshot, navigation/verification result, and M10 guidance. **Collaborators.** M04, M05, M06, M07, M09, M10. **Logical state.** Authoritative task lifecycle and progression policy; Session owns physical snapshot storage and commit.

**Evolution.** Restore permitted task progress across restarts.

## M09 · Step Verification

**Allocation and domain.** Backend, Task guidance. **Location.** `modules/step_verification/` under `backend/src/vazhi/`. **Requirement group.** FR-09. **Status.** P0 user-reported evidence policy implemented; independent validation and owner acceptance pending.

**Responsibility.** Assess user reports and reject invalid or insufficient confirmation. **Boundary.** Excludes task mutation and assertions of independent observation from user reports.

**Inputs.** Validated M06 workflow and canonical user-reported outcome/trigger identifier. **Outputs.** VerificationResult with user-reported provenance. **Collaborators.** M08 and later M13. **Logical state.** Evidence evaluation policy; M08 retains required results. **Status.** P0 user-reported evidence policy implemented and accepted after independent validation.

**Evolution.** Screen evidence and hybrid verification.

## M10 · Guidance

**Allocation and domain.** Backend, Task guidance. **Location.** `modules/guidance/` under `backend/src/vazhi/`. **Requirement group.** FR-10. **Status.** Planned.

**Responsibility.** Render one deterministic localized action, clarification, recovery, completion acknowledgement or M11 dictation cue from static English, Tamil and Hindi templates. **Boundary.** Excludes speech playback and control of external applications.

**Inputs.** Validated M06 action key, M11 field/action keys, M14 language, variant, and optional expected response identifier. **Outputs.** One localized GuidanceInstruction with resolved language and unchanged response identifier. **Collaborators.** M08, M11 and M14. **Logical state.** Stateless template rendering; M08 owns current instruction. **Status.** P0 static renderer implemented and accepted after independent code/contract validation and owner acceptance. P1 verbosity adaptation and P2 dynamic generation remain deferred.

**Evolution.** Preference-sensitive and context-aware generation.

## M11 · Dictation Assistance

**Allocation and domain.** Backend, Task guidance. **Location.** `modules/dictation_assistance/` under `backend/src/vazhi/`. **Requirement group.** FR-11. **Status.** The owner accepted the standalone P0 structured field and action guidance after [independent validation](../development/iteration-1/reports/06-m11-validation.md). Application delivery and real Windows Wispr validation remain pending.

**Responsibility.** Guide focus, dictation, review and corrections in Gmail or Maps. **Boundary.** Excludes wispr API calls, host control or collecting dictated content.

**Inputs.** Validated M06 workflow and current step. **Outputs.** Field-specific ordered action keys for M10 to localize. **Collaborators.** M10 and user-operated Wispr. **Logical state.** Stateless field/action policy, no message store.

**Evolution.** Optional screen-aware verification using approved evidence.

## M12 · Screen Observation

**Allocation and domain.** Frontend, Environmental context. **Location.** `modules/screen_observation/` under `frontend/src/`. **Requirement group.** FR-12. **Status.** Deferred.

**Responsibility.** Deferred throughout initial MVP. **Boundary.** Excludes interpreting frames or inferring user action.

**Inputs.** Explicit consent and selected tab or window. **Outputs.** Permitted screen frames and lifecycle events. **Collaborators.** Browser and future M13. **Logical state.** Capture permission and lifecycle.

**Evolution.** Consented acquisition, safe transmission and immediate stop.

## M13 · Screen Understanding

**Allocation and domain.** Backend, Environmental context. **Location.** `modules/screen_understanding/` under `backend/src/vazhi/`. **Requirement group.** FR-13. **Status.** Deferred.

**Responsibility.** Deferred throughout initial MVP. **Boundary.** Excludes capture, declaring task progression or autonomous action.

**Inputs.** Permitted frames and contextual references. **Outputs.** Structured screen context, evidence and uncertainty. **Collaborators.** M12, M07 and M09. **Logical state.** Screen interpretation and any approved transient context.

**Evolution.** OCR, visual cues and uncertainty-aware evidence.

## M14 · User Preferences

**Allocation and domain.** Shared (backend authority), User adaptation. **Location.** `modules/user_preferences/` under `frontend/src/` and `backend/src/vazhi/`. **Requirement group.** FR-14. **Status.** Defaults, validation and active-session retention are implemented and independently verified. Owner acceptance and frontend consumption remain pending.

**Responsibility.** Validate changes and synchronize client presentation and playback. **Boundary.** Excludes task rules, user authentication and client-owned business state.

**Inputs.** Validated language, speed and accessibility changes. **Outputs.** Effective preferences and client projection. **Collaborators.** Session, M01, M03 and M10. **Logical state.** Authoritative session preferences on backend.

**Evolution.** Durable preferences and individualized profiles.

## M15 · Learning & Performance

**Allocation and domain.** Backend, User adaptation. **Location.** `modules/learning_performance/` under `backend/src/vazhi/`. **Requirement group.** FR-15. **Status.** Deferred.

**Responsibility.** Deferred throughout initial MVP. **Boundary.** Excludes blocking the guidance turn or collecting unrelated private data.

**Inputs.** Consented events and independent task outcomes. **Outputs.** Allowed history and learning measures. **Collaborators.** Session, M08 and future persistence. **Logical state.** Approved learning and metrics data.

**Evolution.** Longitudinal evaluation and adaptive support.

Sources pp. 81–96, 133–162 and 321–334. See [functional requirements](../requirements/functional-requirements.md) and [allocation in the target tree](../design/codebase-structure.md).
