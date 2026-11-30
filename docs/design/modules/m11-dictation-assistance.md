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

P0 FR-11.01–11.07 are implemented as structured field/action guidance. Localized prose and real Windows Wispr usability remain for M10 and later system validation. P2 screen-aware dictation is excluded. Unit tests cover all five field mappings, non-field steps, unknown/ambiguous steps, ordering, and review/correction actions. See the [approved M11 plan](../../development/iteration-1/module-plans/06-m11-dictation-assistance.md) and [implementation report](../../development/iteration-1/reports/06-m11-implementation.md).
