"""Immutable conversation state and public result types."""

import re
from dataclasses import dataclass
from enum import StrEnum

from vazhi.modules.goal_understanding.public import GoalUnderstanding
from vazhi.modules.task_orchestration.public import (
    LanguageCode,
    TaskResult,
    TaskSnapshot,
    TaskState,
)


class ConversationError(ValueError):
    """Base error for invalid conversation operations."""


class ConversationInputError(ConversationError):
    """Raised when a submitted turn or context is invalid."""


class ConversationCollaborationError(ConversationError):
    """Raised when a task control cannot be applied by M08."""


class InteractionType(StrEnum):
    NEW_GOAL = "new_goal"
    CLARIFICATION_REQUIRED = "clarification_required"
    CLARIFICATION_RESPONSE = "clarification_response"
    CONFIRMATION = "confirmation"
    QUESTION = "question"
    CONTROL = "control"
    TASK_RESPONSE = "task_response"
    AMBIGUOUS = "ambiguous"
    UNSUPPORTED = "unsupported"


class ConversationRoute(StrEnum):
    START_TASK = "start_task"
    TASK_CONTROL = "task_control"
    TASK_RESPONSE = "task_response"
    CLARIFICATION_RESPONSE = "clarification_response"
    CONFIRMATION = "confirmation"
    QUESTION = "question"
    CLARIFICATION = "clarification"
    UNSUPPORTED = "unsupported"


class ConfirmationAnswer(StrEnum):
    AFFIRMATIVE = "affirmative"
    NEGATIVE = "negative"


class PendingQuestionKind(StrEnum):
    GOAL_PARAMETER = "goal_parameter"
    GOAL_AMBIGUITY = "goal_ambiguity"
    CONFIRMATION = "confirmation"


@dataclass(frozen=True, slots=True)
class PendingQuestion:
    kind: PendingQuestionKind
    identifier: str
    workflow_id: str | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.kind, PendingQuestionKind) or not isinstance(self.identifier, str):
            raise ConversationInputError("pending question is invalid")
        if re.fullmatch(r"[a-z][a-z0-9_.-]{0,99}", self.identifier) is None:
            raise ConversationInputError("pending question identifier is invalid")
        if self.workflow_id is not None and (
            self.kind is not PendingQuestionKind.GOAL_PARAMETER
            or not isinstance(self.workflow_id, str)
            or re.fullmatch(r"[a-z][a-z0-9_.-]{0,99}", self.workflow_id) is None
        ):
            raise ConversationInputError("pending question workflow is invalid")


@dataclass(frozen=True, slots=True)
class ConversationState:
    pending_question: PendingQuestion | None = None

    def __post_init__(self) -> None:
        if self.pending_question is not None and not isinstance(
            self.pending_question, PendingQuestion
        ):
            raise ConversationInputError("pending question state is invalid")


@dataclass(frozen=True, slots=True)
class ConversationContext:
    task: TaskSnapshot | None = None
    expected_task_state_version: int | None = None
    language: LanguageCode = LanguageCode.EN_IN

    def __post_init__(self) -> None:
        if self.task is not None and not isinstance(self.task, TaskSnapshot):
            raise ConversationInputError("task context is invalid")
        if self.task is not None and not isinstance(self.task.state, TaskState):
            raise ConversationInputError("task lifecycle state is invalid")
        if self.expected_task_state_version is not None and (
            isinstance(self.expected_task_state_version, bool)
            or not isinstance(self.expected_task_state_version, int)
            or self.expected_task_state_version < 0
        ):
            raise ConversationInputError("expected task revision is invalid")
        if not isinstance(self.language, LanguageCode):
            raise ConversationInputError("conversation language is invalid")


@dataclass(frozen=True, slots=True)
class ConversationResult:
    state: ConversationState
    interaction_type: InteractionType
    route: ConversationRoute
    goal: GoalUnderstanding | None = None
    task_result: TaskResult | None = None
    confirmation_answer: ConfirmationAnswer | None = None
