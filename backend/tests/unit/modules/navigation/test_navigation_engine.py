from dataclasses import replace
from typing import cast

import pytest

from vazhi.modules.navigation.public import (
    NavigationAction,
    NavigationContext,
    NavigationContextError,
    NavigationSignal,
    decide_navigation,
)
from vazhi.modules.workflow_definition.public import (
    RecoveryPath,
    WorkflowDefinition,
    WorkflowStep,
)


@pytest.fixture
def workflow() -> WorkflowDefinition:
    return WorkflowDefinition(
        id="gmail.send",
        workflow_version=1,
        supported_parameters=("recipient",),
        steps=(
            WorkflowStep("compose", "compose_email", "compose_opened", ()),
            WorkflowStep("enter_recipient", "enter_recipient", "recipient_entered", ()),
            WorkflowStep("send", "send_email", "sent_reported", (), completes_workflow=True),
        ),
        recovery_paths=(
            RecoveryPath(
                "retry_recipient", "enter_recipient", "recipient_incorrect", "enter_recipient"
            ),
        ),
    )


def test_confirmed_step_proposes_the_next_declared_step(workflow: WorkflowDefinition) -> None:
    decision = decide_navigation(
        NavigationContext(workflow, "compose", NavigationSignal.ADVANCE_CONFIRMED)
    )

    assert decision.action is NavigationAction.ADVANCE
    assert decision.target_step_id == "enter_recipient"


def test_uncertain_context_requests_clarification(workflow: WorkflowDefinition) -> None:
    decision = decide_navigation(
        NavigationContext(workflow, "compose", NavigationSignal.CLARIFICATION_REQUIRED)
    )

    assert decision.action is NavigationAction.CLARIFY
    assert decision.target_step_id is None


def test_confirmed_completion_does_not_authorize_task_completion(
    workflow: WorkflowDefinition,
) -> None:
    decision = decide_navigation(
        NavigationContext(workflow, "send", NavigationSignal.ADVANCE_CONFIRMED)
    )

    assert decision.action is NavigationAction.NO_ACTION
    assert decision.target_step_id is None


def test_known_recovery_proposes_only_its_declared_target(workflow: WorkflowDefinition) -> None:
    decision = decide_navigation(
        NavigationContext(
            workflow,
            "enter_recipient",
            NavigationSignal.RECOVERY_REPORTED,
            trigger_id="recipient_incorrect",
        )
    )

    assert decision.action is NavigationAction.RECOVER
    assert decision.target_step_id == "enter_recipient"
    assert decision.recovery_path_id == "retry_recipient"


@pytest.mark.parametrize(
    ("current_step_id", "trigger_id"),
    [
        ("compose", "recipient_incorrect"),
        ("enter_recipient", "unknown_trigger"),
        ("enter_recipient", None),
    ],
)
def test_unmatched_recovery_requests_clarification(
    workflow: WorkflowDefinition, current_step_id: str, trigger_id: str | None
) -> None:
    decision = decide_navigation(
        NavigationContext(
            workflow,
            current_step_id,
            NavigationSignal.RECOVERY_REPORTED,
            trigger_id=trigger_id,
        )
    )

    assert decision.action is NavigationAction.CLARIFY
    assert decision.target_step_id is None
    assert decision.recovery_path_id is None


def test_unknown_current_step_is_rejected(workflow: WorkflowDefinition) -> None:
    with pytest.raises(NavigationContextError, match="current step"):
        decide_navigation(
            NavigationContext(workflow, "unknown", NavigationSignal.ADVANCE_CONFIRMED)
        )


def test_trigger_is_rejected_for_non_recovery_signal(workflow: WorkflowDefinition) -> None:
    with pytest.raises(NavigationContextError, match="trigger"):
        decide_navigation(
            NavigationContext(
                workflow,
                "compose",
                NavigationSignal.ADVANCE_CONFIRMED,
                trigger_id="recipient_incorrect",
            )
        )


def test_non_enum_signal_is_rejected(workflow: WorkflowDefinition) -> None:
    context = NavigationContext(workflow, "compose", cast(NavigationSignal, "advance_confirmed"))

    with pytest.raises(NavigationContextError, match="signal"):
        decide_navigation(context)


def test_ambiguous_recovery_definition_is_rejected(workflow: WorkflowDefinition) -> None:
    duplicate_recovery = RecoveryPath(
        "retry_recipient_again",
        "enter_recipient",
        "recipient_incorrect",
        "compose",
    )
    invalid_workflow = replace(
        workflow,
        recovery_paths=(*workflow.recovery_paths, duplicate_recovery),
    )

    with pytest.raises(NavigationContextError, match="multiple workflow paths"):
        decide_navigation(
            NavigationContext(
                invalid_workflow,
                "enter_recipient",
                NavigationSignal.RECOVERY_REPORTED,
                trigger_id="recipient_incorrect",
            )
        )
