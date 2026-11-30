"""Immutable task state and orchestration result contracts."""

from dataclasses import dataclass
from enum import StrEnum

from vazhi.modules.guidance.public import GuidanceInstruction, GuidanceRequest
from vazhi.modules.navigation.public import NavigationDecision
from vazhi.modules.step_verification.public import VerificationResult


class TaskError(ValueError):
    """Base error for invalid task operations."""


class TaskInitializationError(TaskError):
    """Raised when a supported task cannot be initialized."""


class ActiveTaskConflictError(TaskError):
    """Raised when a session already has a non-terminal task."""


class TaskStateError(TaskError):
    """Raised when a command is invalid for the task's current state."""


class StaleTaskStateError(TaskError):
    """Raised when a caller submits an outdated task revision."""


class InvalidTaskDecisionError(TaskError):
    """Raised when a collaborator proposes progression outside the workflow."""


class TaskCollaborationError(TaskError):
    """Raised when an approved collaborator contract rejects supplied context."""


class TaskState(StrEnum):
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class TaskControl(StrEnum):
    BACK = "back"
    PAUSE = "pause"
    RESUME = "resume"
    CANCEL = "cancel"
    REPEAT = "repeat"
    HELP = "help"


@dataclass(frozen=True, slots=True)
class TaskSnapshot:
    task_id: str
    workflow_id: str
    workflow_version: int
    state: TaskState
    current_step_id: str
    state_version: int
    last_guidance_request: GuidanceRequest


@dataclass(frozen=True, slots=True)
class TaskProgress:
    current_step: int
    completed_steps: int
    total_steps: int


@dataclass(frozen=True, slots=True)
class TaskResult:
    task: TaskSnapshot
    guidance: GuidanceInstruction | None = None
    navigation_decision: NavigationDecision | None = None
    verification_result: VerificationResult | None = None
