"""Immutable session state and mutation results."""

from dataclasses import dataclass, field
from datetime import datetime

from vazhi.modules.conversation.public import ConversationRoute, ConversationState, InteractionType
from vazhi.modules.guidance.public import GuidanceInstruction
from vazhi.modules.step_verification.public import VerificationResult
from vazhi.modules.task_orchestration.public import TaskProgress, TaskSnapshot
from vazhi.modules.user_preferences.public import UserPreferences


@dataclass(frozen=True, slots=True)
class SessionSnapshot:
    session_id: str
    created_at: datetime
    idle_timeout_seconds: int
    preferences: UserPreferences
    state_version: int = 0
    conversation: ConversationState = field(default_factory=ConversationState)
    task: TaskSnapshot | None = None
    instruction: GuidanceInstruction | None = None
    confirmation: GuidanceInstruction | None = None
    feedback: GuidanceInstruction | None = None
    verification: VerificationResult | None = None
    recovery_trigger_ids: tuple[str, ...] = ()
    dictation_cues: tuple[GuidanceInstruction, ...] = ()
    voice_commands: tuple[str, ...] = ()
    progress: TaskProgress | None = None


@dataclass(frozen=True, slots=True)
class CreatedSession:
    snapshot: SessionSnapshot
    access_token: str = field(repr=False)


@dataclass(frozen=True, slots=True)
class MutationResult:
    snapshot: SessionSnapshot
    interaction_type: InteractionType | None = None
    route: ConversationRoute | None = None
