from functools import partial

import pytest

from vazhi.modules.conversation.public import (
    ConfirmationAnswer,
    ConversationCollaborationError,
    ConversationContext,
    ConversationRoute,
    ConversationService,
    ConversationState,
    InteractionType,
    PendingQuestion,
    PendingQuestionKind,
)
from vazhi.modules.goal_understanding.public import understand_goal
from vazhi.modules.task_orchestration.public import (
    LanguageCode,
    TaskControl,
    TaskOrchestrator,
    TaskSnapshot,
    TaskState,
)
from vazhi.modules.workflow_definition.public import load_workflow_catalogue


@pytest.fixture
def task_orchestrator() -> TaskOrchestrator:
    workflows = load_workflow_catalogue()
    return TaskOrchestrator(workflows)


@pytest.fixture
def service(task_orchestrator: TaskOrchestrator) -> ConversationService:
    workflows = load_workflow_catalogue()
    return ConversationService(
        understand_goal=partial(understand_goal, catalogue=workflows),
        task_orchestrator=task_orchestrator,
    )


def _active_task(task_orchestrator: TaskOrchestrator, paused: bool = False) -> TaskSnapshot:
    workflows = load_workflow_catalogue()
    task = task_orchestrator.start_task(
        understand_goal("send email", workflows),
        None,
        LanguageCode.EN_IN,
    ).task
    if paused:
        task = task_orchestrator.handle_control(
            task,
            task.state_version,
            TaskControl.PAUSE,
            LanguageCode.EN_IN,
        ).task
    return task


def test_new_goal_is_understood_by_m05_without_becoming_conversation_state(
    service: ConversationService,
) -> None:
    result = service.handle_turn(
        ConversationState(),
        "Send email to a private recipient",
    )

    assert result.interaction_type is InteractionType.NEW_GOAL
    assert result.route is ConversationRoute.START_TASK
    assert result.goal is not None
    assert result.state == ConversationState()
    assert "private recipient" not in repr(result.state)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("please pause", TaskControl.PAUSE),
        ("நிறுத்து", TaskControl.PAUSE),
        ("ruk jao", TaskControl.PAUSE),
        ("जारी रखो", TaskControl.RESUME),
        ("thodaravum", TaskControl.RESUME),
        ("ரத்து செய்", TaskControl.CANCEL),
        ("radd karo", TaskControl.CANCEL),
        ("दोहराएं", TaskControl.REPEAT),
        ("marupadi sollunga", TaskControl.REPEAT),
        ("உதவி", TaskControl.HELP),
        ("madad karo", TaskControl.HELP),
    ],
)
def test_supported_control_aliases_are_sent_to_m08(
    service: ConversationService,
    task_orchestrator: TaskOrchestrator,
    text: str,
    expected: TaskControl,
) -> None:
    task = _active_task(task_orchestrator, paused=expected is TaskControl.RESUME)

    result = service.handle_turn(
        ConversationState(),
        text,
        ConversationContext(
            task=task,
            expected_task_state_version=task.state_version,
            language=LanguageCode.EN_IN,
        ),
    )

    assert result.interaction_type is InteractionType.CONTROL
    assert result.route is ConversationRoute.TASK_CONTROL
    assert result.task_result is not None
    if expected is TaskControl.PAUSE:
        assert result.task_result.task.state is TaskState.PAUSED
    elif expected is TaskControl.CANCEL:
        assert result.task_result.task.state is TaskState.CANCELLED
    elif expected is TaskControl.RESUME:
        assert result.task_result.task.state is TaskState.ACTIVE
        assert result.task_result.task.state_version == task.state_version + 1
    else:
        assert result.task_result.task == task


def test_confirmation_is_contextual_and_does_not_advance_task(
    service: ConversationService,
) -> None:
    state = ConversationState(
        pending_question=PendingQuestion(PendingQuestionKind.CONFIRMATION, "confirm-send")
    )

    result = service.handle_turn(state, "ஆம்")

    assert result.interaction_type is InteractionType.CONFIRMATION
    assert result.route is ConversationRoute.CONFIRMATION
    assert result.state == state
    assert result.task_result is None
    assert result.confirmation_answer is ConfirmationAnswer.AFFIRMATIVE


@pytest.mark.parametrize("text", ["yes", "ஆம்", "aama", "हाँ", "theek hai"])
def test_affirmations_are_contextual_across_supported_locales(
    service: ConversationService,
    text: str,
) -> None:
    state = ConversationState(
        pending_question=PendingQuestion(PendingQuestionKind.CONFIRMATION, "confirm-send")
    )

    result = service.handle_turn(state, text)

    assert result.interaction_type is InteractionType.CONFIRMATION
    assert result.route is ConversationRoute.CONFIRMATION
    assert result.confirmation_answer is ConfirmationAnswer.AFFIRMATIVE


@pytest.mark.parametrize("text", ["no", "இல்லை", "illai", "नहीं", "nahin"])
def test_negations_are_contextual_across_supported_locales(
    service: ConversationService,
    text: str,
) -> None:
    state = ConversationState(
        pending_question=PendingQuestion(PendingQuestionKind.CONFIRMATION, "confirm-send")
    )

    result = service.handle_turn(state, text)

    assert result.interaction_type is InteractionType.CONFIRMATION
    assert result.route is ConversationRoute.CONFIRMATION
    assert result.confirmation_answer is ConfirmationAnswer.NEGATIVE


def test_yes_without_confirmation_context_is_not_a_confirmation(
    service: ConversationService,
) -> None:
    result = service.handle_turn(ConversationState(), "yes")

    assert result.interaction_type is InteractionType.UNSUPPORTED
    assert result.goal is not None
    assert result.goal.status.value == "unsupported"


def test_pending_clarification_reply_routes_to_session_and_keeps_context(
    service: ConversationService,
) -> None:
    question = PendingQuestion(PendingQuestionKind.GOAL_PARAMETER, "destination")
    state = ConversationState(pending_question=question)
    text = "My home address is 123 Example Road"

    result = service.handle_turn(state, text)

    assert result.interaction_type is InteractionType.CLARIFICATION_RESPONSE
    assert result.route is ConversationRoute.CLARIFICATION_RESPONSE
    assert result.state == state
    assert text not in repr(result)


def test_pending_confirmation_rejects_unrecognized_answer_without_clearing_context(
    service: ConversationService,
) -> None:
    state = ConversationState(
        pending_question=PendingQuestion(PendingQuestionKind.CONFIRMATION, "confirm-send")
    )

    result = service.handle_turn(state, "maybe")

    assert result.interaction_type is InteractionType.AMBIGUOUS
    assert result.route is ConversationRoute.CLARIFICATION
    assert result.state == state
    assert result.goal is None


def test_m05_parameter_clarification_uses_typed_pending_state(service: ConversationService) -> None:
    result = service.handle_turn(ConversationState(), "bus route")

    assert result.interaction_type is InteractionType.CLARIFICATION_REQUIRED
    assert result.route is ConversationRoute.CLARIFICATION
    assert result.state.pending_question == PendingQuestion(
        PendingQuestionKind.GOAL_PARAMETER,
        "destination",
    )


def test_question_does_not_advance_or_clear_pending_question(
    service: ConversationService,
) -> None:
    state = ConversationState(
        pending_question=PendingQuestion(PendingQuestionKind.GOAL_PARAMETER, "destination")
    )

    result = service.handle_turn(state, "Could you explain that?")

    assert result.interaction_type is InteractionType.QUESTION
    assert result.route is ConversationRoute.QUESTION
    assert result.state == state


def test_active_task_free_response_is_routed_without_m08_progression(
    service: ConversationService,
    task_orchestrator: TaskOrchestrator,
) -> None:
    task = _active_task(task_orchestrator)

    result = service.handle_turn(
        ConversationState(),
        "I see the compose button",
        ConversationContext(task=task, expected_task_state_version=task.state_version),
    )

    assert result.interaction_type is InteractionType.TASK_RESPONSE
    assert result.route is ConversationRoute.TASK_RESPONSE
    assert result.task_result is None
    assert result.state == ConversationState()


def test_paused_task_free_response_is_not_routed_as_evidence(
    service: ConversationService,
    task_orchestrator: TaskOrchestrator,
) -> None:
    task = _active_task(task_orchestrator, paused=True)

    result = service.handle_turn(
        ConversationState(),
        "I see the compose button",
        ConversationContext(task=task, expected_task_state_version=task.state_version),
    )

    assert result.interaction_type is InteractionType.UNSUPPORTED
    assert result.route is ConversationRoute.UNSUPPORTED


def test_control_without_active_task_is_not_sent_to_m08(service: ConversationService) -> None:
    result = service.handle_turn(ConversationState(), "pause")

    assert result.interaction_type is InteractionType.CONTROL
    assert result.route is ConversationRoute.UNSUPPORTED
    assert result.task_result is None


def test_missing_expected_task_revision_fails_without_changing_input(
    service: ConversationService,
    task_orchestrator: TaskOrchestrator,
) -> None:
    task = _active_task(task_orchestrator)
    context = ConversationContext(task=task)

    with pytest.raises(ValueError, match="task revision"):
        service.handle_turn(ConversationState(), "pause", context)

    assert task.state_version == 0


def test_m08_rejection_is_wrapped_and_does_not_mutate_task(
    service: ConversationService,
    task_orchestrator: TaskOrchestrator,
) -> None:
    task = _active_task(task_orchestrator)

    with pytest.raises(ConversationCollaborationError, match="could not be applied"):
        service.handle_turn(
            ConversationState(),
            "resume",
            ConversationContext(task=task, expected_task_state_version=task.state_version),
        )

    assert task.state is TaskState.ACTIVE
    assert task.state_version == 0


def test_only_exact_pending_question_can_be_resolved(service: ConversationService) -> None:
    question = PendingQuestion(PendingQuestionKind.GOAL_PARAMETER, "destination")
    state = ConversationState(pending_question=question)

    resolved = service.resolve_pending_question(state, question)

    assert resolved == ConversationState()
    with pytest.raises(ValueError, match="pending question"):
        service.resolve_pending_question(
            state,
            PendingQuestion(PendingQuestionKind.GOAL_PARAMETER, "recipient"),
        )


def test_pending_question_rejects_free_form_identifier() -> None:
    with pytest.raises(ValueError, match="identifier"):
        PendingQuestion(PendingQuestionKind.GOAL_PARAMETER, "home address is private")


@pytest.mark.parametrize("text", ["", "   ", "\n\t"])
def test_empty_turn_is_rejected_without_exposing_input(
    service: ConversationService,
    text: str,
) -> None:
    with pytest.raises(ValueError, match="empty"):
        service.handle_turn(ConversationState(), text)


def test_ambiguous_goal_sets_typed_pending_question(service: ConversationService) -> None:
    result = service.handle_turn(ConversationState(), "send email and directions by bus")

    assert result.interaction_type is InteractionType.AMBIGUOUS
    assert result.route is ConversationRoute.CLARIFICATION
    assert result.state.pending_question == PendingQuestion(
        PendingQuestionKind.GOAL_AMBIGUITY,
        "goal",
    )
