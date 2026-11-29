# Functional requirements

The 130 listed requirements form the product baseline across 16 groups. P0 is mandatory for the functional MVP, P1 is an enhancement and P2 is future work. PostgreSQL is mandatory for the evolved product. FR-16 describes supporting capabilities outside the 15 business modules.

Only the technical foundation entries in FR-16 and a small part of FR-01 are present in Iteration 0. See the [traceability matrix](requirements-traceability.md) for evidence and [source discrepancies](../decisions/source-reference-index.md) for the count.

## FR-01 · Presentation and user interaction

Owner M01.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-01.01 | Provide an accessible assistant interface designed for elderly users. | P0 | p. 292 |
| FR-01.02 | Allow users to select their preferred language. | P0 | p. 292 |
| FR-01.03 | Provide a Wispr-compatible text input field. | P0 | p. 292 |
| FR-01.04 | Display assistant instructions and user responses. | P0 | p. 292 |
| FR-01.05 | Display current task status and progress. | P0 | p. 292 |
| FR-01.06 | Provide repeat, pause, resume, help and cancel controls. | P0 | p. 292 |
| FR-01.07 | Display processing, speaking and error states. | P0 | p. 292 |
| FR-01.08 | Provide onboarding instructions for first-time users. | P1 | p. 292 |
| FR-01.09 | Provide screen preview and visual guidance. | P2 | p. 292 |

## FR-02 · Voice input

Owner M02.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-02.01 | Support Wispr Flow as the primary speech-to-text mechanism. | P0 | p. 293 |
| FR-02.02 | Receive text inserted through standard browser input behaviour. | P0 | p. 293 |
| FR-02.03 | Allow users to review and correct dictated text before submission. | P0 | p. 293 |
| FR-02.04 | Support explicit submission of completed input. | P0 | p. 293 |
| FR-02.05 | Provide manual text input as a fallback. | P0 | p. 293 |
| FR-02.06 | Recognize configured Tamil, Hindi, English, Tanglish and Hinglish inputs. | P0 | p. 293 |
| FR-02.07 | Handle empty, invalid and unsupported input gracefully. | P0 | p. 293 |
| FR-02.08 | Provide browser-based speech recognition as an alternative. | P1 | p. 293 |
| FR-02.09 | Support additional speech providers through replaceable implementations. | P2 | p. 293 |

## FR-03 · Speech synthesis

Owner M03.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-03.01 | Convert assistant instructions into spoken guidance. | P0 | p. 293 |
| FR-03.02 | Select an appropriate available voice for the preferred language. | P0 | p. 293 |
| FR-03.03 | Allow users to adjust speaking speed. | P0 | p. 293 |
| FR-03.04 | Allow spoken instructions to be repeated. | P0 | p. 293 |
| FR-03.05 | Support playback cancellation and interruption. | P0 | p. 294 |
| FR-03.06 | Display text when speech synthesis fails or is unavailable. | P0 | p. 294 |
| FR-03.07 | Prevent overlapping assistant speech playback. | P0 | p. 294 |
| FR-03.08 | Provide bundled audio fallback where necessary. | P1 | p. 294 |
| FR-03.09 | Support alternative TTS providers. | P2 | p. 294 |

## FR-04 · Conversation management

Owner M04.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-04.01 | Maintain context across conversational turns. | P0 | p. 294 |
| FR-04.02 | Distinguish goals, confirmations, questions and control commands. | P0 | p. 294 |
| FR-04.03 | Route inputs to the appropriate application capability. | P0 | p. 294 |
| FR-04.04 | Maintain pending clarification questions. | P0 | p. 294 |
| FR-04.05 | Interpret confirmation according to the current conversational context. | P0 | p. 294 |
| FR-04.06 | Support multilingual aliases for conversational commands. | P0 | p. 294 |
| FR-04.07 | Handle unsupported or ambiguous responses without advancing incorrectly. | P0 | p. 294 |
| FR-04.08 | Support open-ended, context-aware conversations. | P2 | p. 294 |

## FR-05 · Goal understanding

Owner M05.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-05.01 | Identify supported user goals using deterministic matching. | P0 | p. 295 |
| FR-05.02 | Convert recognized goals into structured internal representations. | P0 | p. 295 |
| FR-05.03 | Extract supported parameters when necessary. | P0 | p. 295 |
| FR-05.04 | Identify missing or ambiguous information. | P0 | p. 295 |
| FR-05.05 | Request clarification rather than guessing. | P0 | p. 295 |
| FR-05.06 | Inform users when their requested goal is unsupported. | P0 | p. 295 |
| FR-05.07 | Support approximate matching when safe and useful. | P1 | p. 295 |
| FR-05.08 | Support AI-powered generalized goal understanding. | P2 | p. 295 |

## FR-06 · Workflow definition

Owner M06.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-06.01 | Maintain predefined Gmail and Google Maps workflows. | P0 | p. 295 |
| FR-06.02 | Represent workflows using declarative JSON definitions. | P0 | p. 295 |
| FR-06.03 | Define workflow steps, milestones and expected outcomes. | P0 | p. 295 |
| FR-06.04 | Define permitted transitions and completion conditions. | P0 | p. 295 |
| FR-06.05 | Support predefined recovery paths. | P0 | p. 295 |
| FR-06.06 | Validate workflow definitions during initialization. | P0 | p. 295 |
| FR-06.07 | Allow new workflows to be introduced without rewriting the core engine. | P0 | p. 295 |
| FR-06.08 | Support workflow versioning and compatibility. | P1 | p. 295 |
| FR-06.09 | Support a dynamically managed workflow catalogue. | P2 | p. 296 |

## FR-07 · Navigation intelligence

Owner M07.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-07.01 | Determine the next valid action using the current workflow and task state. | P0 | p. 296 |
| FR-07.02 | Select actions using deterministic navigation policies. | P0 | p. 296 |
| FR-07.03 | Identify whether clarification or recovery is necessary. | P0 | p. 296 |
| FR-07.04 | Support known recovery paths when users report mistakes. | P0 | p. 296 |
| FR-07.05 | Allow permitted steps to be skipped based on sufficient user confirmation. | P1 | p. 296 |
| FR-07.06 | Avoid generating unsupported or invalid navigation actions. | P0 | p. 296 |
| FR-07.07 | Support screen-aware navigation decisions. | P2 | p. 296 |
| FR-07.08 | Support hybrid deterministic and AI reasoning. | P2 | p. 296 |

## FR-08 · Task orchestration

Owner M08.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-08.01 | Initialize tasks from supported user goals. | P0 | p. 296 |
| FR-08.02 | Maintain one active task per session. | P0 | p. 296 |
| FR-08.03 | Maintain authoritative task progress on the backend. | P0 | p. 296 |
| FR-08.04 | Enforce valid task lifecycle transitions through a state machine. | P0 | p. 296 |
| FR-08.05 | Coordinate navigation, verification and guidance modules. | P0 | p. 297 |
| FR-08.06 | Advance tasks only when progression requirements are satisfied. | P0 | p. 297 |
| FR-08.07 | Support task pause, resume and cancellation. | P0 | p. 297 |
| FR-08.08 | Prevent duplicate or stale interactions from advancing tasks incorrectly. | P0 | p. 297 |
| FR-08.09 | Determine when a task is complete. | P0 | p. 297 |
| FR-08.10 | Allow users to initiate another task after completing or cancelling the current task. | P0 | p. 297 |
| FR-08.11 | Restore permitted task progress across application restarts. | P2 | p. 297 |

## FR-09 · Step verification

Owner M09.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-09.01 | Accept user-reported step completion. | P0 | p. 297 |
| FR-09.02 | Evaluate confirmation against the current expected response. | P0 | p. 297 |
| FR-09.03 | Reject invalid or insufficient confirmation. | P0 | p. 297 |
| FR-09.04 | Distinguish user-reported evidence from independently observed evidence. | P0 | p. 297 |
| FR-09.05 | Evaluate the final reported task outcome. | P0 | p. 297 |
| FR-09.06 | Support automatic screen-based verification. | P2 | p. 297 |
| FR-09.07 | Support hybrid verification with manual fallback. | P2 | p. 297 |

## FR-10 · Guidance generation

Owner M10.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-10.01 | Convert navigation decisions into understandable user instructions. | P0 | p. 298 |
| FR-10.02 | Generate instructions using multilingual templates. | P0 | p. 298 |
| FR-10.03 | Provide one actionable instruction at a time. | P0 | p. 298 |
| FR-10.04 | Generate appropriate clarification and recovery instructions. | P0 | p. 298 |
| FR-10.05 | Simplify instructions when users report difficulty. | P0 | p. 298 |
| FR-10.06 | Generate encouraging task-completion messages. | P0 | p. 298 |
| FR-10.07 | Adapt instruction detail based on user preferences. | P1 | p. 298 |
| FR-10.08 | Support dynamically generated, context-aware guidance. | P2 | p. 298 |

## FR-11 · Dictation assistance

Owner M11.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-11.01 | Identify workflow steps requiring external text entry. | P0 | p. 298 |
| FR-11.02 | Guide users to activate Wispr Flow in the appropriate input field. | P0 | p. 298 |
| FR-11.03 | Support recipient, subject and message entry in real Gmail. | P0 | p. 298 |
| FR-11.04 | Support origin and destination entry in real Google Maps. | P0 | p. 298 |
| FR-11.05 | Encourage users to review dictated content before consequential actions. | P0 | p. 298 |
| FR-11.06 | Provide instructions for correcting incorrectly dictated content. | P0 | p. 298 |
| FR-11.07 | Avoid collecting external application content unnecessarily. | P0 | p. 298 |
| FR-11.08 | Support screen-aware dictation verification. | P2 | p. 299 |

## FR-12 · Screen observation

Owner M12.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-12.01 | Request explicit screen-sharing permission. | P2 | p. 299 |
| FR-12.02 | Capture permitted screens or windows. | P2 | p. 299 |
| FR-12.03 | Manage screen capture lifecycle. | P2 | p. 299 |
| FR-12.04 | Detect screen-sharing interruption. | P2 | p. 299 |
| FR-12.05 | Acquire and transmit necessary screen frames securely. | P2 | p. 299 |
| FR-12.06 | Allow users to stop screen observation at any time. | P2 | p. 299 |

## FR-13 · Screen understanding

Owner M13.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-13.01 | Identify the currently observed application and interface state. | P2 | p. 299 |
| FR-13.02 | Recognize visible interface elements and text. | P2 | p. 299 |
| FR-13.03 | Produce structured screen context. | P2 | p. 299 |
| FR-13.04 | Identify uncertainty and inaccessible screen content. | P2 | p. 299 |
| FR-13.05 | Supply screen evidence to navigation and verification capabilities. | P2 | p. 299 |
| FR-13.06 | Detect screen changes relevant to the active task. | P2 | p. 299 |

## FR-14 · User preferences

Owner M14.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-14.01 | Allow users to select their preferred language. | P0 | p. 300 |
| FR-14.02 | Allow users to configure speech playback speed. | P0 | p. 300 |
| FR-14.03 | Support readable text sizes and high-contrast presentation. | P0 | p. 300 |
| FR-14.04 | Maintain preferences throughout the active session. | P0 | p. 300 |
| FR-14.05 | Support temporary changes to instruction verbosity. | P1 | p. 300 |
| FR-14.06 | Persist user preferences across sessions. | P2 | p. 300 |
| FR-14.07 | Support individualized accessibility profiles. | P2 | p. 300 |

## FR-15 · Learning and performance

Owner M15.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-15.01 | Record permitted task completion history. | P2 | p. 300 |
| FR-15.02 | Measure task completion time. | P2 | p. 300 |
| FR-15.03 | Measure assistance and instruction repetition frequency. | P2 | p. 300 |
| FR-15.04 | Track digital learning progress. | P2 | p. 300 |
| FR-15.05 | Adapt assistance according to demonstrated user ability. | P2 | p. 300 |
| FR-15.06 | Evaluate independent task completion over time. | P2 | p. 300 |
| FR-15.07 | Provide controls for consented learning data. | P2 | p. 300 |

## FR-16 · Shared system capabilities

Owner Session, API and core infrastructure.

| ID | Requirement | Priority | Source |
| --- | --- | --- | --- |
| FR-16.01 | Create and maintain isolated user sessions. | P0 | p. 301 |
| FR-16.02 | Expire inactive sessions and release associated resources. | P0 | p. 301 |
| FR-16.03 | Maintain temporary state using in-memory repositories. | P0 | p. 301 |
| FR-16.04 | Synchronize frontend state with authoritative backend responses. | P0 | p. 301 |
| FR-16.05 | Provide centralized application configuration. | P0 | p. 301 |
| FR-16.06 | Provide structured operational logging. | P0 | p. 301 |
| FR-16.07 | Provide application health information. | P0 | p. 301 |
| FR-16.08 | Support persistent PostgreSQL storage in the evolved product. | P2 — Mandatory | p. 301 |
| FR-16.09 | Support user accounts and durable user identification. | P2 | p. 301 |
| FR-16.10 | Support shared runtime state across multiple backend instances. | P2 | p. 301 |
