"""Map known M06 field-entry actions to manual dictation guidance."""

from vazhi.modules.dictation_assistance.models import (
    DictationAction,
    DictationContextError,
    DictationField,
    DictationGuidance,
)
from vazhi.modules.workflow_definition.public import WorkflowDefinition

_FIELD_BY_ACTION_ID = {
    "enter_recipient": DictationField.RECIPIENT,
    "enter_subject": DictationField.SUBJECT,
    "enter_message": DictationField.MESSAGE,
    "search_destination": DictationField.DESTINATION,
    "enter_origin": DictationField.ORIGIN,
}

_FIELD_ENTRY_ACTIONS = (
    DictationAction.FOCUS_FIELD,
    DictationAction.ACTIVATE_HOST_WISPR,
    DictationAction.DICTATE,
    DictationAction.REVIEW_INSERTED_TEXT,
    DictationAction.CORRECT_IF_NEEDED,
)


def get_dictation_guidance(workflow: WorkflowDefinition, step_id: str) -> DictationGuidance | None:
    """Return ordered manual guidance for a supported field-entry step."""
    matching_steps = [step for step in workflow.steps if step.id == step_id]
    if len(matching_steps) != 1:
        raise DictationContextError("step must identify exactly one workflow step")

    field = _FIELD_BY_ACTION_ID.get(matching_steps[0].action_id)
    if field is None:
        return None

    return DictationGuidance(field=field, actions=_FIELD_ENTRY_ACTIONS)
