from functools import partial
from uuid import uuid4

import pytest

from vazhi.modules.conversation.public import ConversationService
from vazhi.modules.goal_understanding.public import resolve_goal_parameter, understand_goal
from vazhi.modules.task_orchestration.public import TaskOrchestrator
from vazhi.modules.workflow_definition.public import load_workflow_catalogue
from vazhi.session.application.interaction_service import InteractionService, TaskContext, TextTurn
from vazhi.session.application.ports import SessionError
from vazhi.session.application.session_service import SessionService
from vazhi.session.infrastructure.in_memory_repository import InMemorySessionRepository


@pytest.mark.asyncio
async def test_confirmation_binding_and_failed_projection_leave_state_intact():
    repository = InMemorySessionRepository(
        idle_timeout_seconds=1800, max_sessions=2, max_mutations=20
    )
    sessions = SessionService(repository)
    catalogue = load_workflow_catalogue()
    tasks = TaskOrchestrator(catalogue)
    conversation = ConversationService(
        partial(understand_goal, catalogue=catalogue),
        tasks,
        partial(resolve_goal_parameter, catalogue=catalogue),
    )
    interactions = InteractionService(sessions, conversation, tasks)
    created = sessions.create()
    identity = (created.snapshot.session_id, created.access_token)
    result = await interactions.submit(*identity, str(uuid4()), 0, TextTurn("send an email"))
    started = result.snapshot
    assert started.task is not None
    assert started.confirmation is not None
    with pytest.raises(SessionError, match="invalid_task_context"):
        await interactions.submit(*identity, str(uuid4()), 1, TextTurn("yes"))
    assert await sessions.read(*identity) == started

    turn = TextTurn("yes", TaskContext(started.task.task_id, "open_gmail"))
    interaction_id = str(uuid4())

    def fail(_result):
        raise RuntimeError("projection failed")

    with pytest.raises(RuntimeError, match="projection failed"):
        await interactions.submit(*identity, interaction_id, 1, turn, fail)
    assert await sessions.read(*identity) == started
    confirmed = await interactions.submit(*identity, interaction_id, 1, turn)
    assert confirmed.snapshot.task.current_step_id == "compose_email"
    assert confirmed.snapshot.verification.provenance == "user_reported"
    assert await interactions.submit(*identity, interaction_id, 1, turn) == confirmed
