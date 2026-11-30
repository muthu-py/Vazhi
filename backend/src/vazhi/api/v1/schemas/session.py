"""Strict HTTP contracts and explicit mappings for the Session API."""

import re
from datetime import datetime
from typing import Annotated, Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
    field_validator,
    model_validator,
)

from vazhi.modules.conversation.public import (
    ConversationRoute,
    InteractionType,
    PendingQuestionKind,
)
from vazhi.modules.guidance.public import GuidanceInstruction
from vazhi.modules.step_verification.public import (
    EvidenceKind,
    EvidenceProvenance,
    EvidenceReport,
    VerificationStatus,
)
from vazhi.modules.task_orchestration.public import TaskControl, TaskState
from vazhi.modules.user_preferences.public import (
    LanguageCode,
    UserPreferences,
    validate_preferences,
)
from vazhi.session.public import MutationResult, ReportTurn, SessionSnapshot, TaskContext, TextTurn

# Disallow a final newline in both Python and ECMAScript OpenAPI consumers.
_END = r"$(?![\s\S])"
SessionId = Annotated[str, StringConstraints(pattern=re.compile(r"^[A-Za-z0-9_-]{22}" + _END))]
AccessToken = Annotated[str, StringConstraints(pattern=re.compile(r"^[A-Za-z0-9_-]{43}" + _END))]
TaskId = Annotated[
    str,
    StringConstraints(pattern=re.compile(r"^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}" + _END)),
]
InteractionId = Annotated[
    str,
    StringConstraints(
        pattern=re.compile(
            r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}" + _END
        )
    ),
]
Identifier = Annotated[
    str, StringConstraints(pattern=re.compile(r"^[a-z][a-z0-9_.-]{0,99}" + _END))
]
Version = Annotated[int, Field(ge=0)]


class StrictModel(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", allow_inf_nan=False)


class CreateSessionBody(StrictModel):
    pass


class PreferencesBody(StrictModel):
    language: Annotated[str, Field(max_length=5)]
    speech_speed: float
    text_size_px: int
    high_contrast: bool

    def to_domain(self) -> UserPreferences:
        return validate_preferences(
            language=self.language,
            speech_speed=self.speech_speed,
            text_size_px=self.text_size_px,
            high_contrast=self.high_contrast,
        )


class MutationBody(StrictModel):
    interaction_id: InteractionId
    expected_state_version: Version


class ReplacePreferencesBody(MutationBody):
    preferences: PreferencesBody


class TaskContextBody(StrictModel):
    task_id: TaskId
    step_id: Identifier

    def to_domain(self) -> TaskContext:
        return TaskContext(self.task_id, self.step_id)


class TextBody(StrictModel):
    kind: Literal["text"]
    text: Annotated[str, Field(min_length=1, max_length=1000)]
    context: TaskContextBody | None = None

    @field_validator("text")
    @classmethod
    def require_nonblank(cls, text: str) -> str:
        if not text.strip():
            raise ValueError("text must be nonblank")
        return text

    def to_domain(self) -> TextTurn:
        return TextTurn(self.text, self.context.to_domain() if self.context else None)


class ReportBody(StrictModel):
    kind: Literal["report"]
    context: TaskContextBody
    evidence_kind: Literal["outcome_reported", "recovery_trigger_reported", "uncertain"]
    identifier: Identifier | None = None

    @model_validator(mode="after")
    def require_identifier_for_report(self) -> Self:
        if (self.evidence_kind == "uncertain") != (self.identifier is None):
            raise ValueError("identifier is required for an outcome or recovery report")
        return self

    def to_domain(self) -> ReportTurn:
        return ReportTurn(
            self.context.to_domain(),
            EvidenceReport(EvidenceKind(self.evidence_kind), self.identifier),
        )


class InteractionBody(MutationBody):
    input: Annotated[TextBody | ReportBody, Field(discriminator="kind")]


class ErrorResponse(StrictModel):
    code: str
    message: str
    current_state_version: Version | None = None


class PreferencesView(StrictModel):
    language: LanguageCode
    speech_speed: float
    text_size_px: int
    high_contrast: bool


class PreferenceResponse(StrictModel):
    state_version: Version
    preferences: PreferencesView


class GuidanceView(StrictModel):
    text: str
    language: LanguageCode


class PendingQuestionView(StrictModel):
    kind: PendingQuestionKind
    identifier: Identifier


class VerificationView(StrictModel):
    status: VerificationStatus
    provenance: EvidenceProvenance
    matched_trigger_id: Identifier | None


class TaskProgressView(StrictModel):
    current_step: Annotated[int, Field(ge=1)]
    completed_steps: Annotated[int, Field(ge=0)]
    total_steps: Annotated[int, Field(ge=1)]


class TaskView(StrictModel):
    task_id: TaskId
    workflow_id: Identifier
    workflow_version: int
    state: TaskState
    current_step_id: Identifier
    instruction: GuidanceView | None
    confirmation_prompt: GuidanceView | None
    expected_response_id: Identifier | None
    available_actions: list[TaskControl]
    recovery_trigger_ids: list[Identifier]
    dictation_cues: list[GuidanceView]
    voice_commands: list[str]
    progress: TaskProgressView
    verification: VerificationView | None


class SessionResponse(PreferenceResponse):
    session_id: SessionId
    created_at: datetime
    idle_timeout_seconds: int
    pending_question: PendingQuestionView | None
    task: TaskView | None
    feedback: GuidanceView | None


class CreatedSessionResponse(StrictModel):
    access_token: AccessToken
    session: SessionResponse


class InteractionResponse(StrictModel):
    interaction_id: InteractionId
    interaction_type: InteractionType
    route: ConversationRoute
    session: SessionResponse


def preference_view(snapshot: SessionSnapshot) -> PreferenceResponse:
    prefs = snapshot.preferences
    return PreferenceResponse(
        state_version=snapshot.state_version,
        preferences=PreferencesView(
            language=prefs.language,
            speech_speed=prefs.speech_speed,
            text_size_px=prefs.text_size_px,
            high_contrast=prefs.high_contrast,
        ),
    )


def interaction_view(interaction_id: str, result: MutationResult) -> InteractionResponse:
    if result.route is None or result.interaction_type is None:
        raise ValueError("interaction result did not contain a conversation route")
    return InteractionResponse(
        interaction_id=interaction_id,
        interaction_type=result.interaction_type,
        route=result.route,
        session=session_view(result.snapshot),
    )


def session_view(snapshot: SessionSnapshot) -> SessionResponse:
    pending = snapshot.conversation.pending_question
    return SessionResponse(
        session_id=snapshot.session_id,
        created_at=snapshot.created_at,
        idle_timeout_seconds=snapshot.idle_timeout_seconds,
        state_version=snapshot.state_version,
        preferences=preference_view(snapshot).preferences,
        pending_question=(
            PendingQuestionView(kind=pending.kind, identifier=pending.identifier)
            if pending
            else None
        ),
        task=_task_view(snapshot),
        feedback=_guidance_view(snapshot.feedback),
    )


_CONTROLS = {
    TaskState.ACTIVE: (TaskControl.PAUSE, TaskControl.CANCEL, TaskControl.REPEAT, TaskControl.HELP),
    TaskState.PAUSED: (TaskControl.RESUME, TaskControl.CANCEL),
}


def _task_view(snapshot: SessionSnapshot) -> TaskView | None:
    task = snapshot.task
    if task is None:
        return None
    progress = snapshot.progress
    if progress is None:
        raise ValueError("task progress projection is missing")
    verification = snapshot.verification
    return TaskView(
        task_id=task.task_id,
        workflow_id=task.workflow_id,
        workflow_version=task.workflow_version,
        state=task.state,
        current_step_id=task.current_step_id,
        instruction=_guidance_view(snapshot.instruction),
        confirmation_prompt=_guidance_view(snapshot.confirmation),
        expected_response_id=snapshot.confirmation.expected_response_id
        if snapshot.confirmation
        else None,
        available_actions=list(_CONTROLS.get(task.state, ())),
        recovery_trigger_ids=list(snapshot.recovery_trigger_ids),
        voice_commands=list(snapshot.voice_commands),
        progress=TaskProgressView(
            current_step=progress.current_step,
            completed_steps=progress.completed_steps,
            total_steps=progress.total_steps,
        ),
        dictation_cues=[
            GuidanceView(text=cue.text, language=cue.language) for cue in snapshot.dictation_cues
        ],
        verification=(
            VerificationView(
                status=verification.status,
                provenance=verification.provenance,
                matched_trigger_id=verification.matched_trigger_id,
            )
            if verification
            else None
        ),
    )


def _guidance_view(guidance: GuidanceInstruction | None) -> GuidanceView | None:
    return GuidanceView(text=guidance.text, language=guidance.language) if guidance else None
