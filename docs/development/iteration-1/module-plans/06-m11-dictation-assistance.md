# M11 · Dictation Assistance — Module Plan

## Metadata

| Field | Value |
|---|---|
| Work item | 06 · Iteration 1 Phase I1-B |
| Module | M11 · Dictation Assistance |
| Revision | Draft 0.1 |
| Plan status | Approved Draft 0.1 |
| Objective | Identify Gmail/Maps text-entry fields and supply ordered, field-specific guidance keys for the user to operate Wispr Flow and review/correct inserted text. |
| Predecessors | M06 accepted (item 01), providing the workflow step/action identifiers. M09 does not supply M11 context and is not an M11 runtime dependency. |
| Implementation authorization | Granted by the project owner's explicit instruction “implement it” after review of Draft 0.1. |

## Requirements and scope

| Requirement | Priority | Planned behavior | Verification |
|---|---:|---|---|
| FR-11.01 | P0 | Identify steps that need external text entry. | Recognized M06 action IDs identify supported fields; non-entry steps return no dictation guidance. |
| FR-11.02 | P0 | Guide the user to focus the correct field before activating host Wispr. | Each supported field sequence starts with field focus, then host-operated Wispr activation. |
| FR-11.03 | P0 | Support Gmail recipient, subject, and message fields. | Tests cover all three field mappings. |
| FR-11.04 | P0 | Support Maps destination and origin fields. | Tests cover both field mappings. |
| FR-11.05 | P0 | Guide review before consequential actions. | Each field sequence includes review of inserted text; no send/submit action is emitted. |
| FR-11.06 | P0 | Guide user correction of misdictated text. | Each field sequence includes a correction action. |
| FR-11.07 | P0 | Minimize external content collection. | No raw text, transcript, destination, or message content appears in the M11 input/output contract, logs, or fixtures. |
| FR-11.08 | P2 | Screen-aware dictation verification remains deferred. | Not applicable to this work item. |

M11 supplies field context and ordered action keys; M10 owns localized user-facing wording and presents one actionable instruction at a time. The user focuses the real Gmail/Maps field, activates Wispr using their installed host method, reviews and edits inserted text, and performs all consequential actions manually. M11 does not call Wispr, control the host or external applications, infer focus from a screen, auto-submit, or store dictated content.

## Proposed low-level design

### Public context and guidance contract

The roadmap requires an approved dictation context contract but does not specify its fields. Draft 0.1 proposes:

- `get_dictation_guidance(workflow: WorkflowDefinition, step_id: str) -> DictationGuidance | None`.
- `DictationGuidance` contains a typed `DictationField` (`RECIPIENT`, `SUBJECT`, `MESSAGE`, `DESTINATION`, `ORIGIN`) and an ordered tuple of `DictationAction` keys (`FOCUS_FIELD`, `ACTIVATE_HOST_WISPR`, `DICTATE`, `REVIEW_INSERTED_TEXT`, `CORRECT_IF_NEEDED`).
- M11 maps the accepted M06 `WorkflowStep.action_id` values `enter_recipient`, `enter_subject`, `enter_message`, `search_destination`, and `enter_origin` to those fields. It returns `None` for other actions. Unknown step IDs raise a typed M11 context error.
- M11 returns action keys, not localized prose. M10 renders them as brief localized instructions, one at a time. No action key represents clicking, submission, sending, or other automation.

Using shared `action_id` values avoids binding M11 to one workflow ID while retaining an explicit supported field vocabulary. A free-form text prompt inside M11 was considered but rejected: it would duplicate M10 localization and create wording that cannot be centrally reviewed. Platform-specific Wispr shortcuts are not assumed; “activate Wispr” means the user uses their installed host method.

### Ownership and dependencies

M11 imports M06 types only through `workflow_definition.public`. It has no M10 import; M10 consumes the M11 public guidance contract. It is a pure policy with no session state, provider calls, storage, FastAPI, UI, or new dependencies. Evidence/data retention is zero: fields identify only the purpose of the external field, never its contents.

### Proposed file placement

```text
backend/src/vazhi/modules/dictation_assistance/
  __init__.py
  public.py
  models.py
  dictation_guidance.py
backend/tests/unit/modules/dictation_assistance/
  test_dictation_guidance.py
docs/design/modules/m11-dictation-assistance.md
```

## Implementation and quality plan

After explicit approval of Draft 0.1:

1. Add unit tests first for all five field mappings, non-field steps, unknown steps, action ordering, correction/review guidance, and the absence of external action/submit keys.
2. Implement minimal immutable M11-owned models and a pure field/action mapping; expose consumed types and function through `public.py`.
3. Add module design notes and update module catalogue/traceability only to reflect implementation status. Do not build M10 rendering or host Wispr integration here.
4. Run applicable backend quality gates from `docs/testing/quality-gates.md` (Ruff lint/format, mypy, pytest with coverage, backend regression) after final edits. Record actual results in the implementation report.
5. Obtain independent validation, resolve blocking findings, and record explicit owner acceptance before dependent M10 planning/implementation.

Acceptance requires P0 FR-11.01–11.07 coverage, supported Gmail/Maps field mappings, safe manual-user action keys, no content capture, public-boundary compliance, passing applicable gates, independent validation, and explicit owner acceptance. M10 localized phrasing and real Windows Wispr usability are verified in their owning later work items.

## Risks and open decisions

1. **Action identifier vocabulary:** Draft 0.1 maps the five existing M06 field-entry action IDs. Confirm that these IDs are the stable M11 integration vocabulary; new action IDs for new field types require a reviewed mapping.
2. **M10 handoff:** The action-key contract is designed for M10 localization, which is not implemented yet. M11 acceptance can verify structured output but cannot claim rendered multilingual directions.
3. **Host operation:** Wispr activation differs by user setup. M11 deliberately gives generic guidance and does not specify a shortcut or use an undocumented API.

## Human approval and revision history

| Version | Changes | Discussed with | Explicit owner approval and evidence | Date |
|---|---|---|---|---|
| Draft 0.1 | Initial M11 scope, field/action contract, safety boundaries, tests, and acceptance criteria. | Owner requested M11 planning; M06 is accepted. M09 and M11 have no direct dependency in the approved roadmap. | APPROVED · Owner instructed “implement it” after reviewing Draft 0.1. | 2026-11-30 |
