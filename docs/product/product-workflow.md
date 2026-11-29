# Planned product workflow

The user requests a supported outcome in Vazhi. Host Wispr Flow can insert ordinary text into a focused field, and manual text entry is available. The user reviews and explicitly submits the text. Conversation Management uses pending context to distinguish a goal, confirmation, clarification or control command. If a supported goal is clear, Task Orchestration starts one task using the applicable predefined workflow.

Vazhi presents one instruction in text and speaks it when an appropriate browser voice is available. The user completes the action in the real external application, then reports what happened. Verification evaluates the report against the expected outcome. Task Orchestration decides whether to advance. Repeat, help, pause, resume and cancel are available according to state. Completion wording identifies it as the user's report.

```mermaid
flowchart LR
    A["User submits reviewed text"] --> B["Determine goal or contextual command"]
    B --> C["Show and speak one instruction"]
    C --> D["User acts in the real external app"]
    D --> E["User reports result"]
    E --> F{"Evidence sufficient?"}
    F -- Continue --> C
    F -- Unclear --> G["Clarify or guide known recovery"]
    G --> E
    F -- Final outcome --> H["Acknowledge user-reported completion"]
```

The diagram describes the planned MVP. During external dictation, the user focuses the Gmail or Maps field and activates Wispr Flow there. Dictated content can stay entirely outside Vazhi.

Sources pp. 75–81, 185–212 and 301–302. See [data flows](../architecture/system-data-flow.md) and [use cases](../requirements/use-cases.md).
