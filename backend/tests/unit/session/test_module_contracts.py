from functools import partial

import pytest

from vazhi.modules.conversation.public import (
    ConversationRoute,
    ConversationService,
    ConversationState,
)
from vazhi.modules.goal_understanding.public import resolve_goal_parameter, understand_goal
from vazhi.modules.guidance.public import (
    GuidanceInstructionKind,
    GuidanceRequest,
    LanguageCode,
    render_guidance,
)
from vazhi.modules.task_orchestration.public import TaskOrchestrator
from vazhi.modules.workflow_definition.public import load_workflow_catalogue


def test_maps_reply_resolves_only_a_single_destination():
    catalogue = load_workflow_catalogue()
    service = ConversationService(
        partial(understand_goal, catalogue=catalogue),
        TaskOrchestrator(catalogue),
        partial(resolve_goal_parameter, catalogue=catalogue),
    )
    for initial in ("bus route", "bus route to Pune or Mumbai"):
        question = service.handle_turn(ConversationState(), initial)
        assert question.state.pending_question.workflow_id == "maps.public_transport"
        for invalid in (
            "yes",
            "123456",
            "to -",
            "to 1",
            "Pune or Mumbai",
            "example@example.invalid",
        ):
            reply = service.handle_turn(question.state, invalid)
            assert reply.route is ConversationRoute.CLARIFICATION
            assert reply.state == question.state
        reply = service.handle_turn(question.state, "कोयंबटूर")
        assert reply.route is ConversationRoute.START_TASK
        assert reply.goal.parameters == (("destination", "कोयंबटूर"),)
        assert reply.state == ConversationState()
        changed_goal = service.handle_turn(question.state, "send email")
        assert changed_goal.route is ConversationRoute.START_TASK
        assert changed_goal.goal.workflow_id == "gmail.send_email"


@pytest.mark.parametrize("language", list(LanguageCode))
@pytest.mark.parametrize(
    "kind",
    [
        "destination_question",
        "goal_choice",
        "step_confirmation",
        "unsupported_turn",
    ],
)
def test_session_prompts_exist_in_every_locale(kind, language):
    result = render_guidance(GuidanceRequest(GuidanceInstructionKind(kind), language))
    assert result.language is language
    assert result.text
