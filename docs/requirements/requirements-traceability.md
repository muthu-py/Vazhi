# Requirements traceability

The matrix maps all 130 FR entries, 134 NFR entries and 13 constraints to ownership, design and verification. The [decision register](../decisions/decision-register.md) and [ADR index](../architecture/adr/README.md) resolve the design IDs. Verification is the intended method. The [Iteration 0 report](../development/iteration-0-report.md) records what actually ran. NFR scope or targets use the source wording where supplied and have no invented P0/P1/P2 assignment.

The M01 floating-guidance port supports FR-01.04–07 using the existing M08 progress projection; its local checks and outstanding validation are recorded in the [PiP port report](../development/iteration-1/reports/18-pip-port-verification.md).

## FR-01 · Presentation and user interaction

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-01.01 | Provide an accessible assistant interface designed for elderly users. | M01 | P0 | HLD-02/03 | Playwright/axe foundation smoke and later representative-user testing | Presentation implemented and technically accepted. Chromium/axe evidence recorded in WI14. |
| FR-01.02 | Allow users to select their preferred language. | M01 | P0 | HLD-02/03 | Keyboard and screen reader checks on real UI | UI locale selection and document language verified in Chromium. |
| FR-01.03 | Provide a Wispr-compatible text input field. | M01 | P0 | HLD-02/03 | Keyboard and screen reader checks on real UI | Native input and user-activated focus verified in M01 and M02. Real Wispr remains WI16. |
| FR-01.04 | Display assistant instructions and user responses. | M01 | P0 | HLD-02/03 | Keyboard and screen reader checks on real UI | Current guidance and ephemeral latest user response verified. |
| FR-01.05 | Display current task status and progress. | M01 | P0 | HLD-02/03 | Keyboard and screen reader checks on real UI | CR-02 and CR-05 show a named progress bar, actual step count and percentage from M08. Both workflows reached 100% only after reported final confirmation in live browser tests. |
| FR-01.06 | Provide repeat, pause, resume, help and cancel controls. | M01 | P0 | HLD-02/03 | Keyboard and screen reader checks on real UI | Task controls use current backend capabilities. Integration verified in WI15. |
| FR-01.07 | Display processing, speaking and error states. | M01 | P0 | HLD-02/03 | Keyboard and screen reader checks on real UI | Status, errors, retry and focus recovery verified in WI14. |
| FR-01.08 | Provide onboarding instructions for first-time users. | M01 | P1 | HLD-02/03 | Keyboard and screen reader checks on real UI | Optional enhancement |
| FR-01.09 | Provide screen preview and visual guidance. | M01 | P2 | HLD-02/03 | Keyboard and screen reader checks on real UI | Deferred |

## FR-02 · Voice input

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-02.01 | Support Wispr Flow as the primary speech-to-text mechanism. | M02 | P0 | HLD-03/TS-03 | Windows dictation, text correction and submission tests | Native field implemented in WI11. Real Windows Wispr evidence is pending. |
| FR-02.02 | Receive text inserted through standard browser input behaviour. | M02 | P0 | HLD-03/TS-03 | Windows dictation, text correction and submission tests | Native browser input events verified in WI11. |
| FR-02.03 | Allow users to review and correct dictated text before submission. | M02 | P0 | HLD-03/TS-03 | Windows dictation, text correction and submission tests | Editing and review before submission verified in WI11. |
| FR-02.04 | Support explicit submission of completed input. | M02 | P0 | HLD-03/TS-03 | Windows dictation, text correction and submission tests | Explicit submission and IME guard verified in WI11. |
| FR-02.05 | Provide manual text input as a fallback. | M02 | P0 | HLD-03/TS-03 | Windows dictation, text correction and submission tests | Typed fallback verified in WI11. |
| FR-02.06 | Recognize configured Tamil, Hindi, English, Tanglish and Hinglish inputs. | M02 | P0 | HLD-03/TS-03 | Windows dictation, text correction and submission tests | Unicode transport through M02 verified. Real host recognition remains pending. |
| FR-02.07 | Handle empty, invalid and unsupported input gracefully. | M02 | P0 | HLD-03/TS-03 | Windows dictation, text correction and submission tests | Blank and length checks verified in WI11. Backend routes unsupported turns. |
| FR-02.08 | Provide browser-based speech recognition as an alternative. | M02 | P1 | HLD-03/TS-03 | Local provider tests, Session API and browser progression | User-initiated foreground commands implemented in CR-02. Recognition events simulated for browser tests. Windows microphone and language-pack recognition pending. |
| FR-02.09 | Support additional speech providers through replaceable implementations. | M02 | P2 | HLD-03/TS-03 | Windows dictation, text correction and submission tests | Deferred |

## FR-03 · Speech synthesis

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-03.01 | Convert assistant instructions into spoken guidance. | M03 | P0 | HLD-03/TS-03 | Browser voice selection, playback and fallback tests | Browser provider and controller verified in WI12. Device voice and integrated experience are downstream. |
| FR-03.02 | Select an appropriate available voice for the preferred language. | M03 | P0 | HLD-03/TS-03 | Browser voice selection, playback and fallback tests | Browser provider and controller verified in WI12. Device voice and integrated experience are downstream. |
| FR-03.03 | Allow users to adjust speaking speed. | M03 | P0 | HLD-03/TS-03 | Browser voice selection, playback and fallback tests | Browser provider and controller verified in WI12. Device voice and integrated experience are downstream. |
| FR-03.04 | Allow spoken instructions to be repeated. | M03 | P0 | HLD-03/TS-03 | Browser voice selection, playback and fallback tests | Browser provider and controller verified in WI12. Device voice and integrated experience are downstream. |
| FR-03.05 | Support playback cancellation and interruption. | M03 | P0 | HLD-03/TS-03 | Browser voice selection, playback and fallback tests | Browser provider and controller verified in WI12. Device voice and integrated experience are downstream. |
| FR-03.06 | Display text when speech synthesis fails or is unavailable. | M03 | P0 | HLD-03/TS-03 | Browser voice selection, playback and fallback tests | Browser provider and controller verified in WI12. Device voice and integrated experience are downstream. |
| FR-03.07 | Prevent overlapping assistant speech playback. | M03 | P0 | HLD-03/TS-03 | Browser voice selection, playback and fallback tests | Browser provider and controller verified in WI12. Device voice and integrated experience are downstream. |
| FR-03.08 | Provide bundled audio fallback where necessary. | M03 | P1 | HLD-03/TS-03 | Browser voice selection, playback and fallback tests | CR-03 plays bundled English, Tamil and Hindi clips using actual Chromium media events when browser voices are unavailable. Windows listening and pronunciation remain WI16 checks. |
| FR-03.09 | Support alternative TTS providers. | M03 | P2 | HLD-03/TS-03 | Browser voice selection, playback and fallback tests | Deferred |

## FR-04 · Conversation management

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-04.01 | Maintain context across conversational turns. | M04 | P0 | HLD-06 | Turn context and routing tests | M04 accepted. REST session context independently validated in Item 10. |
| FR-04.02 | Distinguish goals, confirmations, questions and control commands. | M04 | P0 | HLD-06 | Turn context and routing tests | M04 accepted. Contextual REST turns verified in Item 10. |
| FR-04.03 | Route inputs to the appropriate application capability. | M04 | P0 | HLD-06 | Turn context and routing tests | M04 accepted. Item 10 routes goal, control and report requests through the real policies. |
| FR-04.04 | Maintain pending clarification questions. | M04 | P0 | HLD-06 | Turn context and routing tests | Maps parameter continuation and goal ambiguity verified in Item 10. |
| FR-04.05 | Interpret confirmation according to the current conversational context. | M04 | P0 | HLD-06 | Turn context and routing tests | M04 accepted. Task and step binding and replay guards verified in Item 10. |
| FR-04.06 | Support multilingual aliases for conversational commands. | M04 | P0 | HLD-06 | Turn context and routing tests | Accepted in M04 for curated English, Tamil, Hindi and transliterated aliases |
| FR-04.07 | Handle unsupported or ambiguous responses without advancing incorrectly. | M04 | P0 | HLD-06 | Turn context and routing tests | M04 accepted. Non-progressing REST replies verified in Item 10. |
| FR-04.08 | Support open-ended, context-aware conversations. | M04 | P2 | HLD-06 | Turn context and routing tests | Deferred |

## FR-05 · Goal understanding

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-05.01 | Identify supported user goals using deterministic matching. | M05 | P0 | ADR-0006 | Multilingual aliases, ambiguous input and unsupported goal tests | Planned for functional MVP |
| FR-05.02 | Convert recognized goals into structured internal representations. | M05 | P0 | ADR-0006 | Multilingual aliases, ambiguous input and unsupported goal tests | Planned for functional MVP |
| FR-05.03 | Extract supported parameters when necessary. | M05 | P0 | ADR-0006 | Multilingual aliases, ambiguous input and unsupported goal tests | Planned for functional MVP |
| FR-05.04 | Identify missing or ambiguous information. | M05 | P0 | ADR-0006 | Multilingual aliases, ambiguous input and unsupported goal tests | Planned for functional MVP |
| FR-05.05 | Request clarification rather than guessing. | M05 | P0 | ADR-0006 | Multilingual aliases, ambiguous input and unsupported goal tests | Planned for functional MVP |
| FR-05.06 | Inform users when their requested goal is unsupported. | M05 | P0 | ADR-0006 | Multilingual aliases, ambiguous input and unsupported goal tests | Planned for functional MVP |
| FR-05.07 | Support approximate matching when safe and useful. | M05 | P1 | ADR-0006 | Multilingual aliases, ambiguous input and unsupported goal tests | Optional enhancement |
| FR-05.08 | Support AI-powered generalized goal understanding. | M05 | P2 | ADR-0006 | Multilingual aliases, ambiguous input and unsupported goal tests | Deferred |

## FR-06 · Workflow definition

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-06.01 | Maintain predefined Gmail and Google Maps workflows. | M06 | P0 | ADR-0006 | Catalogue/schema and real app tests | Accepted in M06 |
| FR-06.02 | Represent workflows using declarative JSON definitions. | M06 | P0 | ADR-0006 | Catalogue/schema and real app tests | Accepted in M06 |
| FR-06.03 | Define workflow steps, milestones and expected outcomes. | M06 | P0 | ADR-0006 | Catalogue/schema and real app tests | Accepted in M06 |
| FR-06.04 | Define permitted transitions and completion conditions. | M06 | P0 | ADR-0006 | Catalogue/schema and real app tests | Accepted in M06 |
| FR-06.05 | Support predefined recovery paths. | M06 | P0 | ADR-0006 | Catalogue/schema and real app tests | Accepted in M06 |
| FR-06.06 | Validate workflow definitions during initialization. | M06 | P0 | ADR-0006 | Catalogue/schema and real app tests | Accepted in M06 |
| FR-06.07 | Allow new workflows to be introduced without rewriting the core engine. | M06 | P0 | ADR-0006 | Catalogue/schema and real app tests | Accepted in M06 |
| FR-06.08 | Support workflow versioning and compatibility. | M06 | P1 | ADR-0006 | Catalogue/schema and real app tests | Accepted in M06 |
| FR-06.09 | Support a dynamically managed workflow catalogue. | M06 | P2 | ADR-0006 | Catalogue/schema and real app tests | Deferred |

## FR-07 · Navigation intelligence

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-07.01 | Determine the next valid action using the current workflow and task state. | M07 | P0 | ADR-0006 | Deterministic decision and recovery policy tests | Implemented and accepted after independent validation |
| FR-07.02 | Select actions using deterministic navigation policies. | M07 | P0 | ADR-0006 | Deterministic decision and recovery policy tests | Implemented and accepted after independent validation |
| FR-07.03 | Identify whether clarification or recovery is necessary. | M07 | P0 | ADR-0006 | Deterministic decision and recovery policy tests | Implemented and accepted after independent validation |
| FR-07.04 | Support known recovery paths when users report mistakes. | M07 | P0 | ADR-0006 | Deterministic decision and recovery policy tests | Implemented and accepted after independent validation |
| FR-07.05 | Allow permitted steps to be skipped based on sufficient user confirmation. | M07 | P1 | ADR-0006 | Deterministic decision and recovery policy tests | Optional enhancement |
| FR-07.06 | Avoid generating unsupported or invalid navigation actions. | M07 | P0 | ADR-0006 | Deterministic decision and recovery policy tests | Implemented and accepted after independent validation |
| FR-07.07 | Support screen-aware navigation decisions. | M07 | P2 | ADR-0006 | Deterministic decision and recovery policy tests | Deferred |
| FR-07.08 | Support hybrid deterministic and AI reasoning. | M07 | P2 | ADR-0006 | Deterministic decision and recovery policy tests | Deferred |

## FR-08 · Task orchestration

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-08.01 | Initialize tasks from supported user goals. | M08 | P0 | HLD-05/06 | Lifecycle, task guards and concurrency tests | Accepted · verified by M08 unit and backend regression tests |
| FR-08.02 | Maintain one active task per session. | M08 | P0 | HLD-05/06 | Lifecycle, task guards and concurrency tests | M08 guard accepted. Item 10 coordinates a single task snapshot. |
| FR-08.03 | Maintain authoritative task progress on the backend. | M08 | P0 | HLD-05/06 | Lifecycle, task guards and concurrency tests | M08 transition authority accepted and session commit integration verified in Item 10. |
| FR-08.04 | Enforce valid task lifecycle transitions through a state machine. | M08 | P0 | HLD-05/06 | Lifecycle, task guards and concurrency tests | Accepted · lifecycle tests and independent review passed |
| FR-08.05 | Coordinate navigation, verification and guidance modules. | M08 | P0 | HLD-05/06 | Lifecycle, task guards and concurrency tests | M08 accepted. Item 10 verifies live backend policy collaboration through REST. |
| FR-08.06 | Advance tasks only when progression requirements are satisfied. | M08 | P0 | HLD-05/06 | Lifecycle, task guards and concurrency tests | Accepted · evidence and route guards verified |
| FR-08.07 | Support task pause, resume and cancellation. | M08 | P0 | HLD-05/06 | Lifecycle, task guards and concurrency tests | Accepted · lifecycle controls verified |
| FR-08.08 | Prevent duplicate or stale interactions from advancing tasks incorrectly. | M08 | P0 | HLD-05/06 | Lifecycle, task guards and concurrency tests | M08 task revision guard accepted. Replay, stale requests and competing confirmations verified in Item 10. |
| FR-08.09 | Determine when a task is complete. | M08 | P0 | HLD-05/06 | Lifecycle, task guards and concurrency tests | Accepted · final evidence and navigation guards verified |
| FR-08.10 | Allow users to initiate another task after completing or cancelling the current task. | M08 | P0 | HLD-05/06 | Lifecycle, task guards and concurrency tests | Accepted · terminal-task start guard verified |
| FR-08.11 | Restore permitted task progress across application restarts. | M08 | P2 | HLD-05/06 | Lifecycle, task guards and concurrency tests | Deferred |

## FR-09 · Step verification

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-09.01 | Accept user-reported step completion. | M09 | P0 | HLD-06/ADR-0006 | Evidence cases, including weak or invalid confirmation | Implemented and accepted after independent validation |
| FR-09.02 | Evaluate confirmation against the current expected response. | M09 | P0 | HLD-06/ADR-0006 | Evidence cases, including weak or invalid confirmation | Implemented and accepted after independent validation |
| FR-09.03 | Reject invalid or insufficient confirmation. | M09 | P0 | HLD-06/ADR-0006 | Evidence cases, including weak or invalid confirmation | Implemented and accepted after independent validation |
| FR-09.04 | Distinguish user-reported evidence from independently observed evidence. | M09 | P0 | HLD-06/ADR-0006 | Evidence cases, including weak or invalid confirmation | User-reported provenance only; implemented and accepted after independent validation |
| FR-09.05 | Evaluate the final reported task outcome. | M09 | P0 | HLD-06/ADR-0006 | Evidence cases, including weak or invalid confirmation | Implemented and accepted after independent validation |
| FR-09.06 | Support automatic screen-based verification. | M09 | P2 | HLD-06/ADR-0006 | Evidence cases, including weak or invalid confirmation | Deferred |
| FR-09.07 | Support hybrid verification with manual fallback. | M09 | P2 | HLD-06/ADR-0006 | Evidence cases, including weak or invalid confirmation | Deferred |

## FR-10 · Guidance generation

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-10.01 | Convert navigation decisions into understandable user instructions. | M10 | P0 | HLD-06/TS-04 | Template, language and instruction checks | Implemented and accepted |
| FR-10.02 | Generate instructions using multilingual templates. | M10 | P0 | HLD-06/TS-04 | Template, language and instruction checks | Implemented and accepted; owner supplied revised Tamil/Hindi copy after offering native-speaker review |
| FR-10.03 | Provide one actionable instruction at a time. | M10 | P0 | HLD-06/TS-04 | Template, language and instruction checks | Implemented and accepted |
| FR-10.04 | Generate appropriate clarification and recovery instructions. | M10 | P0 | HLD-06/TS-04 | Template, language and instruction checks | Implemented and accepted |
| FR-10.05 | Simplify instructions when users report difficulty. | M10 | P0 | HLD-06/TS-04 | Template, language and instruction checks | Implemented and accepted; some colloquial simplified strings are longer than standard variants |
| FR-10.06 | Generate encouraging task-completion messages. | M10 | P0 | HLD-06/TS-04 | Template, language and instruction checks | Implemented and accepted as acknowledgement of user-reported completion |
| FR-10.07 | Adapt instruction detail based on user preferences. | M10 | P1 | HLD-06/TS-04 | Template, language and instruction checks | Deferred pending approved verbosity preference contract |
| FR-10.08 | Support dynamically generated, context-aware guidance. | M10 | P2 | HLD-06/TS-04 | Template, language and instruction checks | Deferred |

## FR-11 · Dictation assistance

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-11.01 | Identify workflow steps requiring external text entry. | M11 | P0 | ADR-0003 | Real-app dictation and privacy review | Standalone field detection independently validated against the packaged workflows and owner-accepted. |
| FR-11.02 | Guide users to activate Wispr Flow in the appropriate input field. | M11 | P0 | ADR-0003 | Real-app dictation and privacy review | Field-specific host activation cues reach the active workflow UI in WI15. Real Wispr verification remains WI16. |
| FR-11.03 | Support recipient, subject and message entry in real Gmail. | M11 | P0 | ADR-0003 | Real-app dictation and privacy review | Gmail field mappings independently validated. Real-app validation pending. |
| FR-11.04 | Support origin and destination entry in real Google Maps. | M11 | P0 | ADR-0003 | Real-app dictation and privacy review | Maps field mappings independently validated. Real-app validation pending. |
| FR-11.05 | Encourage users to review dictated content before consequential actions. | M11 | P0 | ADR-0003 | Real-app dictation and privacy review | Review cues verified through the integrated API. Real-app validation remains WI16. |
| FR-11.06 | Provide instructions for correcting incorrectly dictated content. | M11 | P0 | ADR-0003 | Real-app dictation and privacy review | Recovery and correction cues verified in browser workflows. Real host checks remain WI16. |
| FR-11.07 | Avoid collecting external application content unnecessarily. | M11 | P0 | ADR-0003 | Real-app dictation and privacy review | Independent review confirmed the M11 contract takes no external field content. System validation pending. |
| FR-11.08 | Support screen-aware dictation verification. | M11 | P2 | ADR-0003 | Real-app dictation and privacy review | Deferred |

## FR-12 · Screen observation

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-12.01 | Request explicit screen-sharing permission. | M12 | P2 | HLD-03/06 | Consent and capture lifecycle tests | Deferred |
| FR-12.02 | Capture permitted screens or windows. | M12 | P2 | HLD-03/06 | Consent and capture lifecycle tests | Deferred |
| FR-12.03 | Manage screen capture lifecycle. | M12 | P2 | HLD-03/06 | Consent and capture lifecycle tests | Deferred |
| FR-12.04 | Detect screen-sharing interruption. | M12 | P2 | HLD-03/06 | Consent and capture lifecycle tests | Deferred |
| FR-12.05 | Acquire and transmit necessary screen frames securely. | M12 | P2 | HLD-03/06 | Consent and capture lifecycle tests | Deferred |
| FR-12.06 | Allow users to stop screen observation at any time. | M12 | P2 | HLD-03/06 | Consent and capture lifecycle tests | Deferred |

## FR-13 · Screen understanding

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-13.01 | Identify the currently observed application and interface state. | M13 | P2 | HLD-03/06 | Representative screen evidence and uncertainty tests | Deferred |
| FR-13.02 | Recognize visible interface elements and text. | M13 | P2 | HLD-03/06 | Representative screen evidence and uncertainty tests | Deferred |
| FR-13.03 | Produce structured screen context. | M13 | P2 | HLD-03/06 | Representative screen evidence and uncertainty tests | Deferred |
| FR-13.04 | Identify uncertainty and inaccessible screen content. | M13 | P2 | HLD-03/06 | Representative screen evidence and uncertainty tests | Deferred |
| FR-13.05 | Supply screen evidence to navigation and verification capabilities. | M13 | P2 | HLD-03/06 | Representative screen evidence and uncertainty tests | Deferred |
| FR-13.06 | Detect screen changes relevant to the active task. | M13 | P2 | HLD-03/06 | Representative screen evidence and uncertainty tests | Deferred |

## FR-14 · User preferences

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-14.01 | Allow users to select their preferred language. | M14 | P0 | HLD-05 | Preference changes and projection tests | Backend values implemented; M14 acceptance pending |
| FR-14.02 | Allow users to configure speech playback speed. | M14 | P0 | HLD-05 | Preference changes and projection tests | Backend values implemented; M14 acceptance pending |
| FR-14.03 | Support readable text sizes and high-contrast presentation. | M14 | P0 | HLD-05 | Preference changes and projection tests | Backend values implemented; frontend rendering pending |
| FR-14.04 | Maintain preferences throughout the active session. | M14 | P0 | HLD-05 | Preference changes and projection tests | Implemented and independently verified through [Item 10](../development/iteration-1/reports/10-session-and-rest-api-validation.md). Owner accepted M14. |
| FR-14.05 | Support temporary changes to instruction verbosity. | M14 | P1 | HLD-05 | Preference changes and projection tests | Optional enhancement |
| FR-14.06 | Persist user preferences across sessions. | M14 | P2 | HLD-05 | Preference changes and projection tests | Deferred |
| FR-14.07 | Support individualized accessibility profiles. | M14 | P2 | HLD-05 | Preference changes and projection tests | Deferred |

## FR-15 · Learning and performance

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-15.01 | Record permitted task completion history. | M15 | P2 | HLD-03/TS-05 | Consent, retention and learning evaluation | Deferred |
| FR-15.02 | Measure task completion time. | M15 | P2 | HLD-03/TS-05 | Consent, retention and learning evaluation | Deferred |
| FR-15.03 | Measure assistance and instruction repetition frequency. | M15 | P2 | HLD-03/TS-05 | Consent, retention and learning evaluation | Deferred |
| FR-15.04 | Track digital learning progress. | M15 | P2 | HLD-03/TS-05 | Consent, retention and learning evaluation | Deferred |
| FR-15.05 | Adapt assistance according to demonstrated user ability. | M15 | P2 | HLD-03/TS-05 | Consent, retention and learning evaluation | Deferred |
| FR-15.06 | Evaluate independent task completion over time. | M15 | P2 | HLD-03/TS-05 | Consent, retention and learning evaluation | Deferred |
| FR-15.07 | Provide controls for consented learning data. | M15 | P2 | HLD-03/TS-05 | Consent, retention and learning evaluation | Deferred |

## FR-16 · Shared system capabilities

| ID | Requirement | Owner | Priority | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-16.01 | Create and maintain isolated user sessions. | Session / API | P0 | HLD-05/07 | API, configuration, logging and session integration tests | Implemented and independently validated in Item 10. |
| FR-16.02 | Expire inactive sessions and release associated resources. | Session / API | P0 | HLD-05/07 | API, configuration, logging and session integration tests | Implemented and independently validated in Item 10. |
| FR-16.03 | Maintain temporary state using in-memory repositories. | Session / API | P0 | HLD-05/07 | API, configuration, logging and session integration tests | Implemented and independently validated in Item 10. |
| FR-16.04 | Synchronize frontend state with authoritative backend responses. | Session / API | P0 | HLD-05/07 | API, configuration, logging and session integration tests | Item 10 verified versioned projections. CR-02 verified frontend voice-turn reconciliation and the M08-derived completion indicator in a browser backed by FastAPI. |
| FR-16.05 | Provide centralized application configuration. | Core | P0 | HLD-05/07 | pytest defaults and environment override cases | Foundation settings extended for session limits and expiry in Item 10. |
| FR-16.06 | Provide structured operational logging. | Core | P0 | HLD-05/07 | pytest JSON startup and shutdown events | Structured lifecycle and safe session error logging verified in Item 10. |
| FR-16.07 | Provide application health information. | API | P0 | HLD-05/07 | pytest technical response, readiness lifecycle and OpenAPI cases | Liveness and readiness regression and key-free startup verified in Item 10. |
| FR-16.08 | Support persistent PostgreSQL storage in the evolved product. | Session / API | P2 — Mandatory | HLD-05/07 | API, configuration, logging and session integration tests | Deferred |
| FR-16.09 | Support user accounts and durable user identification. | Session / API | P2 | HLD-05/07 | API, configuration, logging and session integration tests | Deferred |
| FR-16.10 | Support shared runtime state across multiple backend instances. | Session / API | P2 | HLD-05/07 | API, configuration, logging and session integration tests | Deferred |

## NFR-01 · Performance

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-01.01 | Deterministic backend response latency | M01 / M03 / API | p95 ≤ 500 ms | HLD-06 | Timed measurements in a defined environment | CR-07 native loopback probe measured p95 15.36 ms across 240 turns in 20 concurrent sessions. WI17 system acceptance remains open. |
| NFR-01.02 | Initial application load after containers are ready | M01 / M03 / API | ≤ 3 seconds locally | HLD-06 | Timed measurements in a defined environment | Pending validation |
| NFR-01.03 | Visual response to user interaction | M01 / M03 / API | ≤ 100 ms for local controls | HLD-06 | Timed measurements in a defined environment | Planned for functional MVP |
| NFR-01.04 | Assistant speech initiation after response | M01 / M03 / API | ≤ 1 second, when voice is available | HLD-06 | Timed measurements in a defined environment | Planned for functional MVP |
| NFR-01.05 | Warm application startup | M01 / M03 / API | ≤ 30 seconds with images available | HLD-06 | Timed measurements in a defined environment | Pending validation |
| NFR-01.06 | Avoid blocking the interface during requests | M01 / M03 / API | Mandatory | HLD-06 | Timed measurements in a defined environment | Planned for functional MVP |

## NFR-02 · Reliability and consistency

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-02.01 | Duplicate interaction submissions must not cause duplicate task progression. | Session / M08 | Baseline | HLD-05 | Failure, retry, stale and concurrency tests | Planned for functional MVP |
| NFR-02.02 | Invalid state transitions must be rejected. | Session / M08 | Baseline | HLD-05 | Failure, retry, stale and concurrency tests | Planned for functional MVP |
| NFR-02.03 | Cancelled or completed tasks must not advance. | Session / M08 | Baseline | HLD-05 | Failure, retry, stale and concurrency tests | Planned for functional MVP |
| NFR-02.04 | Failed requests must not silently corrupt session state. | Session / M08 | Baseline | HLD-05 | Failure, retry, stale and concurrency tests | Planned for functional MVP |
| NFR-02.05 | Concurrent state-changing requests within a session must be controlled. | Session / M08 | Baseline | HLD-05 | Failure, retry, stale and concurrency tests | Planned for functional MVP |
| NFR-02.06 | The frontend must recover authoritative state after reconnection when the session still exists. | Session / M08 | Baseline | HLD-05 | Failure, retry, stale and concurrency tests | Planned for functional MVP |
| NFR-02.07 | Backend restarts must communicate temporary session loss clearly. | Session / M08 | Baseline | HLD-05 | Failure, retry, stale and concurrency tests | Planned for functional MVP |
| NFR-02.08 | Optional provider failures must not prevent core application startup. | Session / M08 | Baseline | HLD-05 | Failure, retry, stale and concurrency tests | Implemented in foundation |

## NFR-03 · Accessibility

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-03.01 | Accessibility standard | M01 / M03 / M14 | WCAG 2.2 AA applicable criteria | CC05 | axe plus keyboard, zoom, screen reader and user checks | Pending validation |
| NFR-03.02 | Primary interaction target size | M01 / M03 / M14 | At least 56 × 56 CSS px | CC05 | axe plus keyboard, zoom, screen reader and user checks | Planned for functional MVP |
| NFR-03.03 | Primary microphone interaction target | M01 / M03 / M14 | 80 × 80 CSS px | CC05 | axe plus keyboard, zoom, screen reader and user checks | Planned for functional MVP |
| NFR-03.04 | Main guidance text | M01 / M03 / M14 | At least 22 CSS px by default | CC05 | axe plus keyboard, zoom, screen reader and user checks | Planned for functional MVP |
| NFR-03.05 | Normal text contrast | M01 / M03 / M14 | At least 4.5:1 | CC05 | axe plus keyboard, zoom, screen reader and user checks | Partially addressed by foundation |
| NFR-03.06 | Keyboard accessibility | M01 / M03 / M14 | All essential controls | CC05 | axe plus keyboard, zoom, screen reader and user checks | Partially addressed by foundation |
| NFR-03.07 | Browser zoom support | M01 / M03 / M14 | Up to 200% without loss of essential functionality | CC05 | axe plus keyboard, zoom, screen reader and user checks | Pending validation |
| NFR-03.08 | Screen reader labels | M01 / M03 / M14 | All meaningful controls | CC05 | axe plus keyboard, zoom, screen reader and user checks | Partially addressed by foundation |
| NFR-03.09 | Adjustable speech speed | M01 / M03 / M14 | Proposed 0.7×–1.2× | CC05 | axe plus keyboard, zoom, screen reader and user checks | Planned for functional MVP |
| NFR-03.10 | Visual alternative to speech | M01 / M03 / M14 | Always available | CC05 | axe plus keyboard, zoom, screen reader and user checks | Planned for functional MVP |
| NFR-03.11 | Reduced-motion support | M01 / M03 / M14 | Required | CC05 | axe plus keyboard, zoom, screen reader and user checks | Partially addressed by foundation |
| NFR-03.12 | Information conveyed by colour alone | M01 / M03 / M14 | Not permitted | CC05 | axe plus keyboard, zoom, screen reader and user checks | Partially addressed by foundation |

## NFR-04 · Usability

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-04.01 | Guide one action at a time. | M01 / M10 | Mandatory | CC05/HLD-06 | Observe representative users completing real tasks | Planned for functional MVP |
| NFR-04.02 | Prefer short, simple spoken instructions. | M01 / M10 | Approximately 12 words or fewer where practical | CC05/HLD-06 | Observe representative users completing real tasks | Planned for functional MVP |
| NFR-04.03 | Avoid unnecessary technical terminology. | M01 / M10 | Mandatory | CC05/HLD-06 | Observe representative users completing real tasks | Planned for functional MVP |
| NFR-04.04 | Allow instruction repetition without losing progress. | M01 / M10 | Mandatory | CC05/HLD-06 | Observe representative users completing real tasks | Planned for functional MVP |
| NFR-04.05 | Avoid unnecessary typing. | M01 / M10 | Voice-first interaction | CC05/HLD-06 | Observe representative users completing real tasks | Planned for functional MVP |
| NFR-04.06 | Provide understandable error messages. | M01 / M10 | Mandatory | CC05/HLD-06 | Observe representative users completing real tasks | Planned for functional MVP |
| NFR-04.07 | Avoid unnecessary time pressure. | M01 / M10 | No forced rapid confirmations | CC05/HLD-06 | Observe representative users completing real tasks | Planned for functional MVP |
| NFR-04.08 | Require confirmation for consequential steps. | M01 / M10 | Mandatory | CC05/HLD-06 | Observe representative users completing real tasks | Planned for functional MVP |
| NFR-04.09 | Measure usability with representative users. | M01 / M10 | When participants are available | CC05/HLD-06 | Observe representative users completing real tasks | Planned for functional MVP |

## NFR-05 · Security

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-05.01 | Validate all incoming backend request data. | API / deployment | Baseline | CC01 | Configuration, boundary and security review | Planned for functional MVP |
| NFR-05.02 | Use unpredictable session identifiers. | API / deployment | Baseline | CC01 | Configuration, boundary and security review | Planned for functional MVP |
| NFR-05.03 | Prevent unauthorized access to another user’s session. | API / deployment | Baseline | CC01 | Configuration, boundary and security review | Planned for functional MVP |
| NFR-05.04 | Keep the backend on a private container network. | API / deployment | Baseline | CC01 | Configuration, boundary and security review | Partially addressed by foundation |
| NFR-05.05 | Never expose provider secrets in frontend builds. | API / deployment | Baseline | CC01 | Configuration, boundary and security review | Implemented in foundation |
| NFR-05.06 | Never commit credentials to the repository. | API / deployment | Baseline | CC01 | Configuration, boundary and security review | Partially addressed by foundation |
| NFR-05.07 | Use HTTPS for public deployments. | API / deployment | Future | CC01 | Configuration, boundary and security review | Deferred |
| NFR-05.08 | Restrict input sizes and apply appropriate rate limits before public exposure. | API / deployment | Baseline | CC01 | Configuration, boundary and security review | Planned for functional MVP |
| NFR-05.09 | Scan dependencies and container images for security vulnerabilities. | API / deployment | Baseline | CC01 | Configuration, boundary and security review | Planned for functional MVP |
| NFR-05.10 | Run containers with restricted permissions wherever practical. | API / deployment | Baseline | CC01 | Configuration, boundary and security review | Partially addressed by foundation |

## NFR-06 · Privacy and safety

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-06.01 | Collect only information necessary for the current task. | Session / CC02 | Baseline | CC02 | Consent, data flow, log and retention review | Planned for functional MVP |
| NFR-06.02 | Do not persist raw voice recordings by default. | Session / CC02 | Baseline | CC02 | Consent, data flow, log and retention review | Planned for functional MVP |
| NFR-06.03 | Do not intentionally collect or retain passwords or OTPs. | Session / CC02 | Baseline | CC02 | Consent, data flow, log and retention review | Planned for functional MVP |
| NFR-06.04 | Avoid storing private email content. | Session / CC02 | Baseline | CC02 | Consent, data flow, log and retention review | Planned for functional MVP |
| NFR-06.05 | Exclude sensitive user input from operational logs. | Session / CC02 | Baseline | CC02 | Consent, data flow, log and retention review | Partially addressed by foundation |
| NFR-06.06 | Require explicit consent before future screen observation. | Session / CC02 | Future | CC02 | Consent, data flow, log and retention review | Deferred |
| NFR-06.07 | Allow users to terminate assistance at any time. | Session / CC02 | Baseline | CC02 | Consent, data flow, log and retention review | Planned for functional MVP |
| NFR-06.08 | Never autonomously perform external application actions. | Session / CC02 | Baseline | CC02 | Consent, data flow, log and retention review | Planned for functional MVP |
| NFR-06.09 | Clearly communicate uncertainty and unsupported capabilities. | Session / CC02 | Baseline | CC02 | Consent, data flow, log and retention review | Partially addressed by foundation |
| NFR-06.10 | Apply retention and deletion policies to future persistent storage. | Session / CC02 | Future | CC02 | Consent, data flow, log and retention review | Deferred |
| NFR-06.11 | Distinguish user-confirmed outcomes from system-observed outcomes. | Session / CC02 | Baseline | CC02 | Consent, data flow, log and retention review | Planned for functional MVP |

## NFR-07 · Maintainability

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-07.01 | Follow the approved module-first Clean Architecture. | All modules / CC06 | Baseline | HLD-02/TS-06 | Static tooling and architecture review | Partially addressed by foundation |
| NFR-07.02 | Maintain Single Responsibility Principle and Separation of Concerns. | All modules / CC06 | Baseline | HLD-02/TS-06 | Static tooling and architecture review | Partially addressed by foundation |
| NFR-07.03 | Prevent circular module dependencies. | All modules / CC06 | Baseline | HLD-02/TS-06 | Static tooling and architecture review | Planned for functional MVP |
| NFR-07.04 | Keep business logic independent of frameworks and providers. | All modules / CC06 | Baseline | HLD-02/TS-06 | Static tooling and architecture review | Planned for functional MVP |
| NFR-07.05 | Centralize application configuration. | All modules / CC06 | Baseline | HLD-02/TS-06 | Static tooling and architecture review | Implemented in foundation |
| NFR-07.06 | Maintain type-safe module contracts. | All modules / CC06 | Baseline | HLD-02/TS-06 | Static tooling and architecture review | Partially addressed by foundation |
| NFR-07.07 | Enforce consistent linting and formatting. | All modules / CC06 | Baseline | HLD-02/TS-06 | Ruff, ESLint and Prettier checks | Implemented in foundation |
| NFR-07.08 | Maintain version-controlled architectural documentation. | All modules / CC06 | Baseline | HLD-02/TS-06 | Static tooling and architecture review | Implemented in foundation |
| NFR-07.09 | Avoid duplicated workflow logic. | All modules / CC06 | Baseline | HLD-02/TS-06 | Static tooling and architecture review | Planned for functional MVP |
| NFR-07.10 | Keep dependencies reproducible using lockfiles. | All modules / CC06 | Baseline | HLD-02/TS-06 | uv sync --locked and npm ci | Implemented in foundation |
| NFR-07.11 | Apply KISS and YAGNI to implementation decisions. | All modules / CC06 | Baseline | HLD-02/TS-06 | Static tooling and architecture review | Partially addressed by foundation |

## NFR-08 · Extensibility

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-08.01 | Allow new workflows to be introduced through reusable workflow definitions. | Composition roots / module owners | Baseline | ADR-0002/0010 | Add a resource or replace an adapter without rewriting its consumer | Planned for functional MVP |
| NFR-08.02 | Allow deterministic goal understanding to evolve into AI-assisted understanding. | Composition roots / module owners | Future | ADR-0002/0010 | Add a resource or replace an adapter without rewriting its consumer | Deferred |
| NFR-08.03 | Allow alternative navigation reasoning implementations. | Composition roots / module owners | Future | ADR-0002/0010 | Add a resource or replace an adapter without rewriting its consumer | Deferred |
| NFR-08.04 | Allow manual verification to evolve into screen-based verification. | Composition roots / module owners | Future | ADR-0002/0010 | Add a resource or replace an adapter without rewriting its consumer | Deferred |
| NFR-08.05 | Allow speech provider replacement without restructuring the UI. | Composition roots / module owners | Baseline | ADR-0002/0010 | Add a resource or replace an adapter without rewriting its consumer | Planned for functional MVP |
| NFR-08.06 | Allow in-memory storage to evolve into persistent storage. | Composition roots / module owners | Future | ADR-0002/0010 | Add a resource or replace an adapter without rewriting its consumer | Deferred |
| NFR-08.07 | Allow selected modules to become independently deployed services. | Composition roots / module owners | Future | ADR-0002/0010 | Add a resource or replace an adapter without rewriting its consumer | Deferred |
| NFR-08.08 | Support additional languages through localization resources. | Composition roots / module owners | Baseline | ADR-0002/0010 | Add a resource or replace an adapter without rewriting its consumer | Planned for functional MVP |

## NFR-09 · Scalability

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-09.01 | Support multiple isolated user sessions. | Session / deployment | MVP | HLD-07/TS-05 | Isolated concurrent session workload | Planned for functional MVP |
| NFR-09.02 | Validate concurrent active sessions. | Session / deployment | Initial test target: 20 sessions | HLD-07/TS-05 | Isolated concurrent session workload | Planned for functional MVP |
| NFR-09.03 | Prevent unbounded session-memory growth. | Session / deployment | MVP | HLD-07/TS-05 | Isolated concurrent session workload | Planned for functional MVP |
| NFR-09.04 | Avoid unnecessary computational dependencies. | Session / deployment | MVP | HLD-07/TS-05 | Isolated concurrent session workload | Partially addressed by foundation |
| NFR-09.05 | Support horizontal backend scaling using shared state. | Session / deployment | Future | HLD-07/TS-05 | Isolated concurrent session workload | Deferred |
| NFR-09.06 | Support independent scaling of AI and screen intelligence services. | Session / deployment | Future | HLD-07/TS-05 | Isolated concurrent session workload | Deferred |
| NFR-09.07 | Support Kubernetes deployment. | Session / deployment | Future | HLD-07/TS-05 | Isolated concurrent session workload | Deferred |

## NFR-10 · Availability and resilience

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-10.01 | The application must start without optional API credentials. | Application coordinators | Baseline | CC08 | Start native app and confirm technical status without credentials | Implemented in foundation |
| NFR-10.02 | Missing Wispr installation must not prevent application usage. | Application coordinators | Baseline | CC08 | Inject failures and verify fallback and recovery | Partially addressed by foundation |
| NFR-10.03 | Missing speech synthesis voices must not prevent text guidance. | Application coordinators | Baseline | CC08 | Inject failures and verify fallback and recovery | Planned for functional MVP |
| NFR-10.04 | Network failures must produce recoverable error states. | Application coordinators | Baseline | CC08 | Inject failures and verify fallback and recovery | Partially addressed by foundation |
| NFR-10.05 | External application unavailability must be communicated clearly. | Application coordinators | Baseline | CC08 | Inject failures and verify fallback and recovery | Planned for functional MVP |
| NFR-10.06 | Failed guidance generation must not silently advance task progress. | Application coordinators | Baseline | CC08 | Inject failures and verify fallback and recovery | Planned for functional MVP |
| NFR-10.07 | Future persistent storage must support backup and recovery. | Application coordinators | Future | CC08 | Inject failures and verify fallback and recovery | Deferred |
| NFR-10.08 | Future external providers must support timeouts and appropriate fallback behaviour. | Application coordinators | Future | CC08 | Inject failures and verify fallback and recovery | Deferred |

## NFR-11 · Localization

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-11.01 | Support UTF-8 text throughout the system. | M01 / M02 / M10 / M14 | Baseline | CC04 | Unicode, resources and native-speaker review | Partially addressed by foundation |
| NFR-11.02 | Maintain English, Tamil and Hindi localization resources. | M01 / M02 / M10 / M14 | Baseline | CC04 | Unicode, resources and native-speaker review | M10 resources implemented; owner supplied revised Tamil/Hindi copy after offering review; remaining module coverage pending |
| NFR-11.03 | Support configured Tanglish and Hinglish input aliases. | M01 / M02 / M10 / M14 | Baseline | CC04 | Unicode, resources and native-speaker review | Planned for functional MVP |
| NFR-11.04 | Separate language resources from business logic. | M01 / M02 / M10 / M14 | Baseline | CC04 | Unicode, resources and native-speaker review | M10 resources separated from renderer; full system validation pending |
| NFR-11.05 | Maintain consistent internal language identifiers. | M01 / M02 / M10 / M14 | Baseline | CC04 | Unicode, resources and native-speaker review | Planned for functional MVP |
| NFR-11.06 | Handle unavailable translations gracefully. | M01 / M02 / M10 / M14 | Baseline | CC04 | Unicode, resources and native-speaker review | M10 falls back per key to English; full system validation pending |
| NFR-11.07 | Validate regional pronunciation and instruction clarity. | M01 / M02 / M10 / M14 | Baseline | CC04 | Unicode, resources and native-speaker review | Owner reviewed M10 Tamil/Hindi copy; spoken pronunciation and representative-user validation remain pending |
| NFR-11.08 | Avoid claiming unrestricted multilingual comprehension in the deterministic MVP. | M01 / M02 / M10 / M14 | Baseline | CC04 | Unicode, resources and native-speaker review | Implemented in foundation |

## NFR-12 · Testability and code quality

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-12.01 | Unit test critical business rules. | All module owners / CI | Mandatory | TS-06 | Coverage, CI and system smoke tests | Planned for functional MVP |
| NFR-12.02 | Test defined state machine transitions and guards. | All module owners / CI | All defined transitions | TS-06 | Coverage, CI and system smoke tests | Planned for functional MVP |
| NFR-12.03 | Validate backend API integration. | All module owners / CI | All critical endpoints | TS-06 | Coverage, CI and system smoke tests | Partially addressed by foundation |
| NFR-12.04 | Validate both end-to-end workflows. | All module owners / CI | Gmail and Maps | TS-06 | Coverage, CI and system smoke tests | CR-07 browser regression passed both Vazhi sessions through Compose. Actual Gmail and Maps actions await WI16 operator evidence. |
| NFR-12.05 | Core backend application/domain test coverage. | All module owners / CI | ≥ 80% line coverage | TS-06 | Coverage, CI and system smoke tests | CR-07 measured 95% combined coverage over the backend and passed 503 tests. |
| NFR-12.06 | Frontend application/core logic test coverage. | All module owners / CI | ≥ 70% line coverage | TS-06 | Coverage, CI and system smoke tests | CR-07 measured 76.43% across frontend lines and passed 34 tests including the live Session API case. |
| NFR-12.07 | Static typing and lint checks. | All module owners / CI | No unresolved blocking errors | TS-06 | Coverage, CI and system smoke tests | Implemented in foundation |
| NFR-12.08 | Accessibility testing. | All module owners / CI | Automated and manual | TS-06 | Coverage, CI and system smoke tests | Partially addressed by foundation |
| NFR-12.09 | Wispr and TTS host-level testing. | All module owners / CI | Real Windows environment | TS-06 | Coverage, CI and system smoke tests | Planned for functional MVP |
| NFR-12.10 | Docker clean-start testing. | All module owners / CI | Mandatory | TS-06 | Coverage, CI and system smoke tests | Pending validation |

## NFR-13 · Deployability and portability

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-13.01 | Support startup using docker compose up --build. | Deployment / CI | Baseline | HLD-07/TS-07 | Clean build and startup in supported environment | Pending validation |
| NFR-13.02 | Maintain separate frontend and backend container images. | Deployment / CI | Baseline | HLD-07/TS-07 | Clean build and startup in supported environment | Partially addressed by foundation |
| NFR-13.03 | Expose a single documented application port. | Deployment / CI | Baseline | HLD-07/TS-07 | Inspect Compose port bindings and connect through the frontend | Partially addressed by foundation |
| NFR-13.04 | Start without requiring an actual .env file. | Deployment / CI | Baseline | HLD-07/TS-07 | Clean build and startup in supported environment | Partially addressed by foundation |
| NFR-13.05 | Start without mandatory external API keys. | Deployment / CI | Baseline | HLD-07/TS-07 | Clean build and startup in supported environment | Implemented in foundation |
| NFR-13.06 | Provide container readiness and health checks. | Deployment / CI | Baseline | HLD-07/TS-07 | Check both services reach healthy under Compose | Partially addressed by foundation |
| NFR-13.07 | Support Windows host usage through Docker and a supported browser. | Deployment / CI | Baseline | HLD-07/TS-07 | Clean build and startup in supported environment | Pending validation |
| NFR-13.08 | Maintain a public GitHub repository and reproducible setup instructions. | Deployment / CI | Baseline | HLD-07/TS-07 | Clean build and startup in supported environment | Partially addressed by foundation |
| NFR-13.09 | Support automated builds and testing through CI. | Deployment / CI | Baseline | HLD-07/TS-07 | Clean build and startup in supported environment | Partially addressed by foundation |
| NFR-13.10 | Support future database-backed and Kubernetes deployments. | Deployment / CI | Future | HLD-07/TS-07 | Clean build and startup in supported environment | Deferred |

## NFR-14 · Observability

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-14.01 | Produce structured application logs. | API / CC07 | Baseline | CC07 | Assert JSON application events on stdout | Implemented in foundation |
| NFR-14.02 | Correlate requests using interaction and request identifiers. | API / CC07 | Baseline | CC07 | Inspect structured events and probe responses | Planned for functional MVP |
| NFR-14.03 | Record task lifecycle events without private content. | API / CC07 | Baseline | CC07 | Inspect structured events and probe responses | Planned for functional MVP |
| NFR-14.04 | Report application health and readiness. | API / CC07 | Baseline | CC07 | Verify liveness and readiness on the API and through the proxy | Implemented in foundation |
| NFR-14.05 | Distinguish domain errors from infrastructure failures. | API / CC07 | Baseline | CC07 | Inspect structured events and probe responses | Planned for functional MVP |
| NFR-14.06 | Support configurable logging levels. | API / CC07 | Baseline | CC07 | Test config override and confirm emitted events reflect the chosen level | Implemented in foundation |
| NFR-14.07 | Support future distributed tracing and monitoring. | API / CC07 | Future | CC07 | Inspect structured events and probe responses | Deferred |

## NFR-15 · Data management and persistence

| ID | Requirement | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-15.01 | Maintain explicit authoritative ownership for each state category. | Session / M14 / M15 | Baseline | HLD-05/TS-05 | Repository, migration and retention tests | Planned for functional MVP |
| NFR-15.02 | Access state through controlled storage contracts. | Session / M14 / M15 | Baseline | HLD-05/TS-05 | Repository, migration and retention tests | Planned for functional MVP |
| NFR-15.03 | Separate temporary session state from durable product data. | Session / M14 / M15 | Baseline | HLD-05/TS-05 | Repository, migration and retention tests | Planned for functional MVP |
| NFR-15.04 | Expire inactive sessions using configurable retention settings. | Session / M14 / M15 | Baseline | HLD-05/TS-05 | Repository, migration and retention tests | Planned for functional MVP |
| NFR-15.05 | Introduce PostgreSQL as the persistent database in the evolved product. | Session / M14 / M15 | Future | HLD-05/TS-05 | Repository, migration and retention tests | Deferred |
| NFR-15.06 | Maintain version-controlled database migrations. | Session / M14 / M15 | Future | HLD-05/TS-05 | Repository, migration and retention tests | Deferred |
| NFR-15.07 | Protect persistent data through access controls and appropriate encryption. | Session / M14 / M15 | Future | HLD-05/TS-05 | Repository, migration and retention tests | Deferred |
| NFR-15.08 | Support backup and restoration of durable data. | Session / M14 / M15 | Future | HLD-05/TS-05 | Repository, migration and retention tests | Deferred |
| NFR-15.09 | Support controlled deletion of retained personal data. | Session / M14 / M15 | Future | HLD-05/TS-05 | Repository, migration and retention tests | Deferred |

## System constraints

| ID | Constraint | Owner | Scope | Design | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- |
| SC-01 | Wispr Flow must be the primary voice input mechanism. | M02 / M11 | Baseline | ADR-0003 | Host dictation and explicit submission | Planned for functional MVP |
| SC-02 | No simulated Gmail or Google Maps interfaces in the actual product. | Project architecture | Baseline | HLD-06 | Real-app smoke | Applied within foundation scope |
| SC-03 | No autonomous external application execution. | Project architecture | Baseline | CC02 | Walkthrough of every consequential step | Applied within foundation scope |
| SC-04 | No mandatory LLM dependency in the initial MVP. | Project architecture | Baseline | ADR-0006 | Startup without providers | Applied within foundation scope |
| SC-05 | No screen capture or automatic screen verification in the initial iteration. | Project architecture | Baseline | HLD-03 | Inspect features and evidence labels | Applied within foundation scope |
| SC-06 | No mandatory database for initial MVP startup. | Deployment / Session | Baseline | ADR-0008 | Clean start with no storage service | Applied within foundation scope |
| SC-07 | Persistent database is mandatory as the product evolves. | Deployment / Session | Evolved product | ADR-0008 | Future integration and migration tests | Deferred, mandatory in evolved product |
| SC-08 | No assumed undocumented Wispr SDK or API. | M02 / M11 | Baseline | ADR-0003 | Inspect integration contract | Planned for functional MVP |
| SC-09 | No duplicated authoritative business state in the frontend. | Project architecture | Baseline | ADR-0005 | Review state model and client projection | Planned for functional MVP |
| SC-10 | No mandatory Kubernetes infrastructure for the hackathon. | Deployment / Session | Baseline | ADR-0007 | Inspect Compose and CI | Applied within foundation scope |
| SC-11 | No mandatory secret API keys for core functionality. | Deployment / Session | Baseline | HLD-07 | Credential-free startup | Applied within foundation scope |
| SC-12 | No fabricated implementation, performance or impact claims. | Project architecture | Baseline | CC02 | Review public claims against evidence | Applied within foundation scope |
| SC-13 | Maintain compatibility with approved HLD and technology decisions. | Project architecture | Baseline | LLD-D16 | Architecture and documentation review | Applied within foundation scope |
