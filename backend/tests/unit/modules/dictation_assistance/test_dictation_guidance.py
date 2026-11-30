from dataclasses import replace

import pytest

from vazhi.modules.dictation_assistance.public import (
    DictationAction,
    DictationContextError,
    DictationField,
    get_dictation_guidance,
)
from vazhi.modules.workflow_definition.public import WorkflowDefinition, WorkflowStep


@pytest.fixture
def workflow() -> WorkflowDefinition:
    return WorkflowDefinition(
        id="mvp.tasks",
        workflow_version=1,
        supported_parameters=("destination",),
        steps=(
            WorkflowStep("enter_recipient", "enter_recipient", "recipient_entered", ()),
            WorkflowStep("enter_subject", "enter_subject", "subject_entered", ()),
            WorkflowStep("enter_message", "enter_message", "message_entered", ()),
            WorkflowStep("search_destination", "search_destination", "results_shown", ()),
            WorkflowStep("enter_origin", "enter_origin", "origin_set", ()),
            WorkflowStep("open_maps", "open_maps", "maps_open", (), completes_workflow=True),
        ),
        recovery_paths=(),
    )


@pytest.mark.parametrize(
    ("step_id", "expected_field"),
    [
        ("enter_recipient", DictationField.RECIPIENT),
        ("enter_subject", DictationField.SUBJECT),
        ("enter_message", DictationField.MESSAGE),
        ("search_destination", DictationField.DESTINATION),
        ("enter_origin", DictationField.ORIGIN),
    ],
)
def test_field_entry_step_returns_field_specific_manual_guidance(
    workflow: WorkflowDefinition, step_id: str, expected_field: DictationField
) -> None:
    guidance = get_dictation_guidance(workflow, step_id)

    assert guidance is not None
    assert guidance.field is expected_field
    assert guidance.actions == (
        DictationAction.FOCUS_FIELD,
        DictationAction.ACTIVATE_HOST_WISPR,
        DictationAction.DICTATE,
        DictationAction.REVIEW_INSERTED_TEXT,
        DictationAction.CORRECT_IF_NEEDED,
    )


def test_non_field_entry_step_has_no_dictation_guidance(workflow: WorkflowDefinition) -> None:
    assert get_dictation_guidance(workflow, "open_maps") is None


def test_unknown_step_is_rejected(workflow: WorkflowDefinition) -> None:
    with pytest.raises(DictationContextError, match="step"):
        get_dictation_guidance(workflow, "unknown_step")


def test_ambiguous_step_is_rejected(workflow: WorkflowDefinition) -> None:
    duplicate_step = replace(workflow.steps[0], action_id="enter_subject")
    invalid_workflow = replace(workflow, steps=(*workflow.steps, duplicate_step))

    with pytest.raises(DictationContextError, match="exactly one"):
        get_dictation_guidance(invalid_workflow, "enter_recipient")
