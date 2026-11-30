# M11 · Dictation Assistance

## Responsibility

M11 identifies supported external text-entry steps and returns field-specific, ordered action keys for manual Wispr use. The user focuses the real Gmail/Maps field, activates host-operated Wispr, dictates, reviews, and corrects inserted text. M11 performs no host/external-app control, auto-submission, screen inspection, or content retention. M10 owns localized wording and presents one instruction at a time.

## Public contract

`vazhi.modules.dictation_assistance.public` exposes:

- `get_dictation_guidance(workflow, step_id) -> DictationGuidance | None`.
- `DictationGuidance` with a field enum and action tuple.
- Supported M06 action IDs: `enter_recipient`, `enter_subject`, `enter_message`, `search_destination`, and `enter_origin`.
- Ordered actions: `FOCUS_FIELD`, `ACTIVATE_HOST_WISPR`, `DICTATE`, `REVIEW_INSERTED_TEXT`, and `CORRECT_IF_NEEDED`.

Non-field steps return `None`; unknown or ambiguous step IDs raise `DictationContextError`. The contract contains no dictated text or other external-app content. Wispr activation remains the user's choice of installed host method; no shortcut or SDK is assumed.

## Scope and verification

The owner accepted the standalone structured field and action guidance for P0 FR-11.01–11.07. Independent validation confirmed all five field mappings against the packaged workflows and exercised their compatibility with M10's localized renderer. WI15 delivers the cues through M10, the Session API and the active step UI under I1-DEV-06. Real Windows Wispr usability still needs manual verification. P2 screen-aware dictation remains deferred. [Standalone validation](../../development/iteration-1/reports/06-m11-validation.md) · [Integration plan](../../development/iteration-1/work-item-plans/15-system-integration.md)
