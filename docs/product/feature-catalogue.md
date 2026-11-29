# Product feature catalogue

This catalogue preserves all 100 F identifiers from PDF pp. 49–63. The product intent column records the original capability. Delivery classifications apply the later deterministic MVP decisions and the finalized FR baseline. F-labels are product features and FR labels are the acceptance baseline. Iteration 0 implements technical startup and connectivity only.

## Onboarding and session initialization

| ID | Capability | Product intent | Initial delivery | Source |
| --- | --- | --- | --- | --- |
| F01 | Simple home screen | Provide an accessible entry point to the assistant. | Planned MVP | p. 49 |
| F02 | Language selection | Allow Tamil, Hindi, English or automatic language selection. | Planned MVP | p. 50 |
| F03 | Screen sharing | Request permission to observe a real screen, window or browser tab. | Deferred | p. 50 |
| F04 | Microphone setup | Request microphone access and verify audio availability. | Simplified MVP. Manual Wispr activation. Mic permissions apply to the optional browser fallback. | p. 50 |
| F05 | Session controls | Start, pause, resume and end guidance sessions. | Planned MVP | p. 50 |
| F06 | Guided onboarding | Explain how the assistant works using voice. | Optional enhancement | p. 50 |
| F07 | Environment readiness check | Detect unavailable permissions, services or required configuration. | Planned MVP | p. 50 |

## Voice interaction

| ID | Capability | Product intent | Initial delivery | Source |
| --- | --- | --- | --- | --- |
| F08 | Tap-to-talk | Activate listening when the user presses a microphone button. | Optional enhancement | p. 50 |
| F09 | Speech recognition | Convert spoken audio into text. | Simplified MVP. Host Wispr converts speech to text. Vazhi consumes user-submitted text. | p. 50 |
| F10 | Multilingual recognition | Understand Tamil, Hindi and Indian English. | Simplified MVP. Configured input aliases and real-device validation. | p. 50 |
| F11 | Code-mixed language support | Understand Tanglish and Hinglish. | Simplified MVP. Configured Tanglish and Hinglish aliases. | p. 50 |
| F12 | Automatic language detection | Identify the spoken language without manual selection. | Deferred | p. 50 |
| F13 | Accent and speech variation handling | Accommodate pronunciation differences, fillers and hesitant speech. | Simplified MVP. Review and correct transcripts, ask for clarification and test with representative speakers. | p. 50 |
| F14 | Transcript feedback | Display what the assistant understood. | Planned MVP | p. 51 |
| F15 | Multi-turn voice conversation | Maintain conversational context across multiple utterances. | Simplified MVP. Bounded turn-taking with context and explicit submission. | p. 51 |
| F16 | Conversational interruption | Allow the user to interrupt or redirect guidance. | Simplified MVP. Explicit controls and playback interruption. | p. 51 |

## Goal understanding

| ID | Capability | Product intent | Initial delivery | Source |
| --- | --- | --- | --- | --- |
| F17 | Intent recognition | Identify the action the user wants to perform. | Planned MVP | p. 52 |
| F18 | Entity extraction | Identify contacts, locations, applications and content. | Simplified MVP. Extract supported parameters only. Private external field content stays in the target app. | p. 52 |
| F19 | Goal formation | Establish a clear objective that can be verified. | Planned MVP | p. 52 |
| F20 | Ambiguity detection | Identify missing or conflicting information. | Planned MVP | p. 52 |
| F21 | Conversational clarification | Ask follow-up questions through voice. | Planned MVP | p. 52 |
| F22 | Context-aware intent understanding | Combine the user’s speech with current screen context. | Deferred | p. 52 |
| F23 | Goal modification | Allow users to change objectives during a session. | Simplified MVP. Clarify within the current goal or cancel before starting another task. | p. 52 |
| F24 | Supported-task detection | Determine whether the requested task can be guided reliably. | Planned MVP | p. 52 |

## Screen understanding

| ID | Capability | Product intent | Initial delivery | Source |
| --- | --- | --- | --- | --- |
| F25 | Live screen observation | Observe the actual user-selected desktop or application window. | Deferred | p. 53 |
| F26 | Application identification | Recognize which application or website is visible. | Deferred | p. 53 |
| F27 | Screen text extraction | Read visible text from the captured screen. | Deferred | p. 53 |
| F28 | Visual UI element detection | Identify buttons, icons, menus and input fields. | Deferred | p. 53 |
| F29 | UI element localization | Determine where an element appears on the screen. | Deferred | p. 53 |
| F30 | Screen-state recognition | Understand the current page or application state. | Deferred | p. 53 |
| F31 | Screen-change detection | Detect meaningful changes after user actions. | Deferred | p. 53 |
| F32 | Context tracking | Retain relevant information across successive screens. | Simplified MVP. Retain conversation/task context only. Visual tracking is deferred. | p. 53 |
| F33 | Popup and dialog detection | Recognize unexpected prompts, errors or permission dialogs. | Deferred | p. 53 |
| F34 | Sensitive screen detection | Identify potentially private or restricted information and avoid unnecessary processing. | Deferred | p. 54 |
| F35 | Screen visibility validation | Determine whether the relevant interface is observable. | Deferred | p. 54 |

## Hybrid intelligent navigation

| ID | Capability | Product intent | Initial delivery | Source |
| --- | --- | --- | --- | --- |
| F36 | Goal decomposition | Break a complex goal into meaningful milestones. | Planned MVP | p. 55 |
| F37 | Dynamic next-action reasoning | Determine the next action based on the actual screen. | Simplified MVP. Choose next action using workflow and authoritative task state. | p. 55 |
| F38 | Task state awareness | Understand which milestones have already been completed. | Planned MVP | p. 55 |
| F39 | Completed-step skipping | Avoid repeating unnecessary instructions. | Optional enhancement | p. 55 |
| F40 | Dynamic replanning | Change the navigation path when circumstances change. | Simplified MVP. Follow predefined recovery paths after the user reports difficulty. | p. 55 |
| F41 | Action grounding | Ensure instructions refer to elements that are actually visible or otherwise verified. | Simplified MVP. Ground guidance in validated workflows and reported context. | p. 55 |
| F42 | Safety-aware decision-making | Reject unsafe or inappropriate recommendations. | Planned MVP | p. 55 |
| F43 | Confidence-aware reasoning | Request clarification when the next action is uncertain. | Simplified MVP. Clarify ambiguity using deterministic checks. | p. 55 |
| F44 | Alternative path discovery | Identify another valid route to the same milestone. | Simplified MVP. Only predefined alternatives. | p. 55 |
| F45 | Expected outcome prediction | Establish what should happen after each instructed action. | Planned MVP | p. 56 |
| F46 | Key-free fallback reasoning | Provide limited genuine guidance when external AI is unavailable. | Planned MVP | p. 56 |

## Guidance and user interaction

| ID | Capability | Product intent | Initial delivery | Source |
| --- | --- | --- | --- | --- |
| F47 | Text-to-speech | Convert navigation instructions into spoken audio. | Planned MVP | p. 56 |
| F48 | Multilingual voice output | Speak instructions in the user’s preferred language. | Planned MVP | p. 56 |
| F49 | One-step-at-a-time guidance | Deliver only the immediate action. | Planned MVP | p. 56 |
| F50 | Adaptive instruction simplification | Replace technical terms with simpler descriptions. | Planned MVP | p. 56 |
| F51 | Spatial guidance | Describe where an element is located. | Simplified MVP. Use approximate descriptions verified on target layouts. | p. 56 |
| F52 | Live instruction subtitles | Display spoken instructions in large readable text. | Planned MVP | p. 57 |
| F53 | Adjustable speech speed | Allow slower or faster voice guidance. | Planned MVP | p. 57 |
| F54 | Visual target highlighting | Mark the target element in the assistant’s shared-screen preview. | Deferred | p. 57 |
| F55 | Task progress indicator | Show the current milestone and remaining objective. | Planned MVP | p. 57 |
| F56 | Instruction explanation | Explain why a particular action is necessary when asked. | Optional enhancement | p. 57 |
| F57 | Compact assistant interface | Provide a small guidance view while the user works elsewhere. | Simplified MVP. Use the Vazhi browser UI as a companion alongside the real app. | p. 57 |
| F58 | User-controlled execution | Require the user to perform all clicks and consequential actions. | Planned MVP | p. 58 |

## Wispr Flow and text entry

| ID | Capability | Product intent | Initial delivery | Source |
| --- | --- | --- | --- | --- |
| F59 | Wispr Flow-assisted goal entry | Optionally allow Wispr to dictate the user’s request into the assistant’s input field. | Planned MVP | p. 58 |
| F60 | Cross-application voice dictation | Use Wispr Flow for entering text into real external applications. | Planned MVP | p. 58 |
| F61 | Context-aware dictation guidance | Tell the user when and where voice typing is required. | Simplified MVP. Determine dictation prompts from the workflow step. | p. 58 |
| F62 | Dictated-text verification | Inspect the resulting visible text when readable. | Simplified MVP. User reviews the actual field and confirms. | p. 58 |
| F63 | Message read-back | Read recognized or dictated content aloud before sending. | Optional enhancement | p. 58 |
| F64 | Voice-based correction | Allow users to correct misrecognized text through guided dictation. | Simplified MVP. User edits or re-dictates in the target field. | p. 58 |
| F65 | Consequential action confirmation | Ask the user to review important information before proceeding. | Planned MVP | p. 58 |
| F66 | Alternative input fallback | Provide another way to enter information if Wispr is unavailable. | Planned MVP | p. 58 |

## Progress verification and recovery

| ID | Capability | Product intent | Initial delivery | Source |
| --- | --- | --- | --- | --- |
| F67 | Automatic step verification | Determine whether the expected screen state has been reached. | Deferred | p. 60 |
| F68 | Incorrect action detection | Detect unexpected screen states. | Deferred | p. 60 |
| F69 | Dynamic corrective guidance | Provide instructions to recover from a mistake. | Simplified MVP. Known recovery paths only. | p. 60 |
| F70 | User inactivity detection | Detect prolonged absence of observable progress. | Optional enhancement | p. 60 |
| F71 | Gentle reminders | Repeat or simplify an instruction after inactivity. | Optional enhancement | p. 60 |
| F72 | Repeat instruction | Repeat the previous instruction on request. | Planned MVP | p. 60 |
| F73 | Stuck-mode assistance | Simplify instructions when users express confusion. | Planned MVP | p. 60 |
| F74 | Speech recognition recovery | Retry or clarify incorrectly understood speech. | Simplified MVP. Let users correct text or try again; host recognition internals remain external. | p. 61 |
| F75 | Noise and silence handling | Respond appropriately to unclear speech and extended silence. | Optional enhancement | p. 61 |
| F76 | Manual progress confirmation | Allow voice-based confirmation when automatic verification is uncertain. | Planned MVP | p. 61 |
| F77 | Network and service recovery | Handle unavailable AI, speech or other external services. | Planned MVP | p. 61 |
| F78 | Screen-sharing recovery | Detect interrupted screen sharing and guide reconnection. | Deferred | p. 61 |
| F79 | Session cancellation | Safely stop the active task. | Planned MVP | p. 61 |

## Completion and learning

| ID | Capability | Product intent | Initial delivery | Source |
| --- | --- | --- | --- | --- |
| F80 | Goal completion detection | Verify that the required final outcome is observable. | Simplified MVP. Use the final user-reported outcome. | p. 61 |
| F81 | Spoken completion confirmation | Inform the user that the task is complete. | Planned MVP | p. 61 |
| F82 | Positive reinforcement | Encourage the user after successful independent execution. | Planned MVP | p. 61 |
| F83 | Task summary | Explain what the user just accomplished. | Optional enhancement | p. 61 |
| F84 | Repeat-task assistance | Allow the user to perform another similar task. | Simplified MVP. Start a new supported task after the current one ends. | p. 61 |
| F85 | Learning mode | Gradually reduce assistance as the user becomes more familiar. | Deferred | p. 62 |
| F86 | User feedback | Capture whether the guidance was helpful or confusing. | Optional enhancement | p. 62 |

## Cross-cutting features

| ID | Capability | Product intent | Initial delivery | Source |
| --- | --- | --- | --- | --- |
| F87 | Elderly-friendly interface | Large buttons, readable text and minimal complexity. | Planned MVP | p. 62 |
| F88 | High-contrast mode | Improve visibility for users with reduced visual acuity. | Planned MVP | p. 62 |
| F89 | Configurable font size | Allow comfortable text reading. | Simplified MVP. Readable defaults and browser zoom first. | p. 62 |
| F90 | User preferences | Remember language and speech speed. | Planned MVP | p. 62 |
| F91 | Audio interaction coordination | Prevent speech playback from interfering with microphone recognition. | Simplified MVP. Coordinate app playback and explicit input with available host/browser signals. | p. 62 |
| F92 | Privacy-aware screen processing | Minimize unnecessary transmission of private screen content. | Deferred | p. 62 |
| F93 | Sensitive information protection | Avoid collecting passwords, OTPs and financial details. | Planned MVP | p. 62 |
| F94 | Data retention controls | Avoid saving raw audio and private conversations by default. | Simplified MVP. Temporary sessions with minimized collection; durable controls come with persistence. | p. 62 |
| F95 | Session privacy controls | Allow the user to immediately pause screen observation. | Deferred | p. 62 |
| F96 | Graceful degradation | Provide honest fallback behaviour when dependencies fail. | Planned MVP | p. 62 |
| F97 | Key-free application startup | Ensure the app opens without external service credentials. | Planned MVP | p. 62 |
| F98 | Session diagnostics | Identify failed speech, screen observation or reasoning operations for testing. | Simplified MVP. Minimal diagnostics without private contents. | p. 63 |
| F99 | Accessibility-friendly errors | Communicate errors through simple spoken messages. | Simplified MVP. Plain-language visual errors and speech when available. | p. 63 |
| F100 | User performance measurement | Measure task completion, errors, duration and independent repetition with consent. | Deferred | p. 63 |

## Candidate application families

| ID | Application family | Product candidates | Initial workflow |
| --- | --- | --- | --- |
| U01 | Gmail | Send, reply, search and attach | Send only, UC-01 |
| U02 | Google Maps | Search, directions, transit and route interpretation | Obtain public transport directions, UC-02 |
| U03 | WhatsApp | Find contacts, send/reply and initiate calls on supported clients | Deferred |
| U04 | Browser assistance | Search, open sites, navigate and find information | Deferred |
| U05 | Windows desktop | Open apps, locate files, navigate folders and basic settings | Deferred |
| U06 | YouTube | Find and play videos, adjust volume and enable captions | Deferred |

Source for candidate families pp. 63–64. See [MVP scope](mvp-scope.md), [functional requirements](../requirements/functional-requirements.md), and [use cases](../requirements/use-cases.md).
