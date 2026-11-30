"""Join conversation and task outcomes into one coordinated mutation."""

from collections.abc import Callable
from dataclasses import dataclass, field, replace

from vazhi.modules.conversation.public import (
    ConfirmationAnswer,
    ConversationCollaborationError,
    ConversationContext,
    ConversationRoute,
    ConversationService,
    ConversationState,
    InteractionType,
    PendingQuestionKind,
)
from vazhi.modules.guidance.public import GuidanceInstructionKind, GuidanceRequest, render_guidance
from vazhi.modules.navigation.public import NavigationAction
from vazhi.modules.step_verification.public import EvidenceKind, EvidenceReport
from vazhi.modules.task_orchestration.public import (
    TaskOrchestrator,
    TaskResult,
    TaskSnapshot,
    TaskState,
    TaskStateError,
)
from vazhi.session.application.ports import SessionError, SessionErrorCode
from vazhi.session.application.session_service import SessionService
from vazhi.session.domain.session_snapshot import MutationResult, SessionSnapshot


@dataclass(frozen=True, slots=True)
class TaskContext:
    task_id: str
    step_id: str


@dataclass(frozen=True, slots=True)
class TextTurn:
    text: str = field(repr=False)
    context: TaskContext | None = None


@dataclass(frozen=True, slots=True)
class ReportTurn:
    context: TaskContext
    evidence: EvidenceReport


class InteractionService:
    def __init__(
        self, sessions: SessionService, conversation: ConversationService, tasks: TaskOrchestrator
    ) -> None:
        self._sessions = sessions
        self._conversation = conversation
        self._tasks = tasks

    async def submit(
        self,
        session_id: str,
        access_token: str,
        interaction_id: str,
        expected_state_version: int,
        turn: TextTurn | ReportTurn,
        validate_projection: Callable[[MutationResult], None] | None = None,
    ) -> MutationResult:
        context = turn.context
        fields: tuple[str | None, ...]
        if isinstance(turn, TextTurn):
            if not turn.text.strip() or len(turn.text) > 1000:
                raise SessionError(SessionErrorCode.INVALID_INTERACTION)
            fields = ("text", turn.text)
        else:
            fields = ("report", turn.evidence.kind.value, turn.evidence.identifier)

        def prepare(snapshot: SessionSnapshot) -> MutationResult:
            if context is not None:
                _require_task(snapshot, context)
            result = (
                self._apply_text(snapshot, turn)
                if isinstance(turn, TextTurn)
                else self._apply_report(snapshot, turn)
            )
            if validate_projection is not None:
                validate_projection(result)
            return result

        return await self._sessions.mutate(
            session_id,
            access_token,
            interaction_id,
            expected_state_version,
            (
                "POST interactions",
                context.task_id if context else None,
                context.step_id if context else None,
                *fields,
            ),
            prepare,
        )

    def _apply_text(self, snapshot: SessionSnapshot, turn: TextTurn) -> MutationResult:
        task = snapshot.task
        language = snapshot.preferences.language
        context = ConversationContext(task, task.state_version if task else None, language)
        try:
            result = self._conversation.handle_turn(snapshot.conversation, turn.text, context)
        except ConversationCollaborationError as exc:
            if isinstance(exc.__cause__, TaskStateError):
                raise SessionError(SessionErrorCode.INVALID_TASK_CONTEXT) from exc
            raise

        updated = replace(snapshot, conversation=result.state, feedback=None)
        if result.route is ConversationRoute.START_TASK and result.goal is not None:
            updated = self._project_task(
                updated, self._tasks.start_task(result.goal, task, language)
            )
        elif result.task_result is not None:
            _require_task(snapshot, turn.context)
            updated = self._project_task(updated, result.task_result)
        elif result.confirmation_answer is ConfirmationAnswer.AFFIRMATIVE:
            active = _require_task(snapshot, turn.context)
            pending = result.state.pending_question
            expected = active.last_guidance_request.expected_response_id
            if (
                active.state is not TaskState.ACTIVE
                or pending is None
                or pending.identifier != expected
            ):
                raise SessionError(SessionErrorCode.INVALID_TASK_CONTEXT)
            evidence = EvidenceReport(EvidenceKind.OUTCOME_REPORTED, pending.identifier)
            updated = self._apply_evidence(updated, active, evidence)
        else:
            updated = self._project_feedback(updated, result.route)
        return MutationResult(updated, result.interaction_type, result.route)

    def _apply_report(self, snapshot: SessionSnapshot, turn: ReportTurn) -> MutationResult:
        task = _require_task(snapshot, turn.context)
        if task.state is not TaskState.ACTIVE:
            raise SessionError(SessionErrorCode.INVALID_TASK_CONTEXT)
        updated = self._apply_evidence(snapshot, task, turn.evidence)
        return MutationResult(
            updated, InteractionType.TASK_RESPONSE, ConversationRoute.TASK_RESPONSE
        )

    def _apply_evidence(
        self, snapshot: SessionSnapshot, task: TaskSnapshot, evidence: EvidenceReport
    ) -> SessionSnapshot:
        result = self._tasks.handle_evidence(
            task, task.state_version, evidence, snapshot.preferences.language
        )
        return self._project_task(snapshot, result)

    def _project_task(self, snapshot: SessionSnapshot, result: TaskResult) -> SessionSnapshot:
        task = result.task
        expected = task.last_guidance_request.expected_response_id
        language = snapshot.preferences.language
        conversation = ConversationState()
        confirmation = None
        if task.state is TaskState.ACTIVE and expected is not None:
            conversation = self._conversation.expect_confirmation(expected)
            confirmation = render_guidance(
                GuidanceRequest(
                    GuidanceInstructionKind.STEP_CONFIRMATION,
                    language,
                    expected_response_id=expected,
                )
            )

        instruction = result.guidance
        feedback = None
        if (
            result.navigation_decision
            and result.navigation_decision.action is NavigationAction.CLARIFY
        ):
            feedback = result.guidance
            instruction = snapshot.instruction
        if task.state is TaskState.PAUSED:
            instruction = snapshot.instruction
        if task.state is TaskState.CANCELLED:
            instruction = None
            feedback = None
        verification = result.verification_result
        if (
            verification is None
            and snapshot.task
            and snapshot.task.task_id == task.task_id
            and snapshot.task.current_step_id == task.current_step_id
        ):
            verification = snapshot.verification
        return replace(
            snapshot,
            task=task,
            conversation=conversation,
            instruction=instruction,
            confirmation=confirmation,
            feedback=feedback,
            verification=verification,
            recovery_trigger_ids=self._tasks.recovery_trigger_ids(task),
            dictation_cues=self._tasks.dictation_cues(task, language),
            voice_commands=self._conversation.voice_commands(conversation, task.state),
            progress=self._tasks.progress(task),
        )

    @staticmethod
    def _project_feedback(snapshot: SessionSnapshot, route: ConversationRoute) -> SessionSnapshot:
        pending = snapshot.conversation.pending_question
        if pending is not None and pending.kind is PendingQuestionKind.GOAL_PARAMETER:
            kind = GuidanceInstructionKind.DESTINATION_QUESTION
        elif pending is not None and pending.kind is PendingQuestionKind.GOAL_AMBIGUITY:
            kind = GuidanceInstructionKind.GOAL_CHOICE
        elif route is ConversationRoute.UNSUPPORTED or route is ConversationRoute.QUESTION:
            kind = GuidanceInstructionKind.UNSUPPORTED_TURN
        else:
            return snapshot
        feedback = render_guidance(GuidanceRequest(kind, snapshot.preferences.language))
        return replace(snapshot, feedback=feedback)


def _require_task(snapshot: SessionSnapshot, context: TaskContext | None) -> TaskSnapshot:
    task = snapshot.task
    if (
        task is None
        or context is None
        or task.task_id != context.task_id
        or task.current_step_id != context.step_id
        or task.state not in (TaskState.ACTIVE, TaskState.PAUSED)
    ):
        raise SessionError(SessionErrorCode.INVALID_TASK_CONTEXT)
    return task
