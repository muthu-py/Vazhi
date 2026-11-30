"""Classify submitted turns and route them without retaining their text."""

import unicodedata
from collections.abc import Callable

from vazhi.modules.conversation.models import (
    ConfirmationAnswer,
    ConversationCollaborationError,
    ConversationContext,
    ConversationInputError,
    ConversationResult,
    ConversationRoute,
    ConversationState,
    InteractionType,
    PendingQuestion,
    PendingQuestionKind,
)
from vazhi.modules.goal_understanding.public import GoalStatus, GoalUnderstanding
from vazhi.modules.task_orchestration.public import (
    TaskControl,
    TaskError,
    TaskOrchestrator,
    TaskResult,
    TaskState,
)


def _normalize(text: str) -> str:
    normalized = unicodedata.normalize("NFKC", text).casefold()
    characters = (
        character
        if character.isspace() or unicodedata.category(character)[0] in {"L", "M", "N"}
        else " "
        for character in normalized
    )
    return " ".join("".join(characters).split())


def _aliases(*values: str) -> frozenset[str]:
    return frozenset(_normalize(value) for value in values)


_CONTROLS = {
    TaskControl.BACK: ("back",),
    TaskControl.PAUSE: (
        "pause",
        "please pause",
        "stop for now",
        "stop",
        "நிறுத்து",
        "இடை நிறுத்து",
        "रुको",
        "ठहरो",
        "niruthu",
        "ruk jao",
    ),
    TaskControl.RESUME: (
        "resume",
        "continue",
        "please continue",
        "please resume",
        "தொடரவும்",
        "தொடருங்கள்",
        "जारी रखो",
        "आगे बढ़ो",
        "thodaravum",
        "jaari rakho",
    ),
    TaskControl.CANCEL: (
        "cancel",
        "cancel task",
        "please cancel",
        "ரத்து செய்",
        "ரத்து செய்யவும்",
        "रद्द करो",
        "रद्द करें",
        "rathu sei",
        "radd karo",
    ),
    TaskControl.REPEAT: (
        "repeat",
        "say again",
        "repeat please",
        "marubadiyum sollunga",
        "phir se bolo",
        "please repeat",
        "one more time",
        "மீண்டும் சொல்லுங்கள்",
        "மறுபடியும் சொல்லுங்கள்",
        "दोहराएं",
        "फिर से बोलो",
        "marupadi sollunga",
        "dobara bolo",
    ),
    TaskControl.HELP: (
        "help",
        "help me",
        "please help",
        "next step",
        "i do not understand",
        "i don't understand",
        "something went wrong",
        "புரியவில்லை",
        "puriyala",
        "समझ नहीं आया",
        "samajh nahi aaya",
        "உதவி",
        "உதவி செய்யுங்கள்",
        "मदद",
        "मदद करो",
        "udhavi",
        "madad karo",
    ),
}
_CONTROL_BY_ALIAS = {
    _normalize(alias): control for control, aliases in _CONTROLS.items() for alias in aliases
}
_AFFIRMATIONS = _aliases(
    "done",
    "i did it",
    "completed",
    "i completed this step",
    "yes i have finished",
    "முடிச்சிட்டேன்",
    "செய்து முடித்தேன்",
    "mudichiten",
    "mudinjiduchu",
    "aayiduchu",
    "हो गया",
    "कर लिया",
    "ho gaya",
    "kar diya",
    "maine kar liya",
    "yes",
    "yeah",
    "okay",
    "ok",
    "ஆம்",
    "ஆமாம்",
    "சரி",
    "हाँ",
    "हां",
    "जी हाँ",
    "ठीक है",
    "aam",
    "aama",
    "sari",
    "haan",
    "theek hai",
)
_NEGATIONS = _aliases(
    "no",
    "no thanks",
    "not yet",
    "இல்லை",
    "இல்ல",
    "नहीं",
    "नही",
    "ना",
    "illai",
    "vendaam",
    "nahi",
    "nahin",
)
_QUESTION_PREFIXES = tuple(
    _normalize(prefix)
    for prefix in (
        "what",
        "why",
        "how",
        "when",
        "where",
        "who",
        "which",
        "can you",
        "could you",
        "எப்படி",
        "என்ன",
        "ஏன்",
        "எங்கே",
        "எப்போது",
        "யார்",
        "क्या",
        "क्यों",
        "कैसे",
        "कहाँ",
        "कब",
        "कौन",
    )
)


class ConversationService:
    """Apply deterministic turn routing; the session layer owns persistence."""

    def __init__(
        self,
        understand_goal: Callable[[str], GoalUnderstanding],
        task_orchestrator: TaskOrchestrator,
        resolve_parameter: Callable[[str, str, str], GoalUnderstanding] | None = None,
    ) -> None:
        self._understand_goal = understand_goal
        self._task_orchestrator = task_orchestrator
        self._resolve_parameter = resolve_parameter

    def handle_turn(
        self,
        state: ConversationState,
        submitted_text: str,
        context: ConversationContext | None = None,
    ) -> ConversationResult:
        """Classify one explicit submission and return typed routing information."""
        if context is None:
            context = ConversationContext()
        if not isinstance(state, ConversationState) or not isinstance(context, ConversationContext):
            raise ConversationInputError("conversation context is invalid")
        if not isinstance(submitted_text, str) or not submitted_text.strip():
            raise ConversationInputError("submitted turn is empty or invalid")

        normalized = _normalize(submitted_text)
        control = _CONTROL_BY_ALIAS.get(normalized)
        if control is not None:
            return self._handle_control(state, context, control)
        if _is_question(submitted_text, normalized):
            return ConversationResult(state, InteractionType.QUESTION, ConversationRoute.QUESTION)

        pending = state.pending_question
        if pending is not None:
            if pending.kind is PendingQuestionKind.CONFIRMATION:
                visible_text = unicodedata.normalize("NFKC", submitted_text)
                if (
                    normalized in _AFFIRMATIONS
                    and not any(
                        character == '"' or unicodedata.category(character) in {"Pi", "Pf"}
                        for character in visible_text
                    )
                    and not visible_text.strip().startswith("'")
                ):
                    return ConversationResult(
                        state,
                        InteractionType.CONFIRMATION,
                        ConversationRoute.CONFIRMATION,
                        confirmation_answer=ConfirmationAnswer.AFFIRMATIVE,
                    )
                if normalized in _NEGATIONS:
                    return ConversationResult(
                        state,
                        InteractionType.CONFIRMATION,
                        ConversationRoute.CONFIRMATION,
                        confirmation_answer=ConfirmationAnswer.NEGATIVE,
                    )
                return ConversationResult(
                    state,
                    InteractionType.AMBIGUOUS,
                    ConversationRoute.CLARIFICATION,
                )
            return self._handle_goal_reply(state, pending, submitted_text, normalized)

        if _has_active_task(context):
            return ConversationResult(
                state,
                InteractionType.TASK_RESPONSE,
                ConversationRoute.TASK_RESPONSE,
            )
        if context.task is not None and context.task.state is TaskState.PAUSED:
            return ConversationResult(
                state,
                InteractionType.UNSUPPORTED,
                ConversationRoute.UNSUPPORTED,
            )

        return self._route_goal(state, self._understand_goal(submitted_text))

    def _route_goal(self, state: ConversationState, goal: GoalUnderstanding) -> ConversationResult:
        if goal.status is GoalStatus.MATCHED:
            return ConversationResult(
                ConversationState(),
                InteractionType.NEW_GOAL,
                ConversationRoute.START_TASK,
                goal=goal,
            )
        if goal.status is GoalStatus.CLARIFICATION_REQUIRED or (
            goal.status is GoalStatus.AMBIGUOUS
            and self._resolve_parameter is not None
            and goal.missing_parameters
        ):
            identifier = goal.missing_parameters[0] if goal.missing_parameters else "goal"
            workflow_id = goal.workflow_id if self._resolve_parameter is not None else None
            return ConversationResult(
                ConversationState(
                    PendingQuestion(PendingQuestionKind.GOAL_PARAMETER, identifier, workflow_id)
                ),
                InteractionType.CLARIFICATION_REQUIRED,
                ConversationRoute.CLARIFICATION,
                goal=goal,
            )
        if goal.status is GoalStatus.AMBIGUOUS:
            return ConversationResult(
                ConversationState(PendingQuestion(PendingQuestionKind.GOAL_AMBIGUITY, "goal")),
                InteractionType.AMBIGUOUS,
                ConversationRoute.CLARIFICATION,
                goal=goal,
            )
        return ConversationResult(
            state,
            InteractionType.UNSUPPORTED,
            ConversationRoute.UNSUPPORTED,
            goal,
        )

    def _handle_goal_reply(
        self, state: ConversationState, pending: PendingQuestion, text: str, normalized: str
    ) -> ConversationResult:
        resolver = self._resolve_parameter
        if resolver is None:
            return ConversationResult(
                state,
                InteractionType.CLARIFICATION_RESPONSE,
                ConversationRoute.CLARIFICATION_RESPONSE,
            )
        if normalized and normalized not in _AFFIRMATIONS and normalized not in _NEGATIONS:
            goal = self._understand_goal(text)
            if goal.status is not GoalStatus.UNSUPPORTED:
                return self._route_goal(state, goal)
            if pending.workflow_id is not None:
                goal = resolver(pending.workflow_id, pending.identifier, text)
                if goal.status is GoalStatus.MATCHED:
                    return ConversationResult(
                        self.resolve_pending_question(state, pending),
                        InteractionType.CLARIFICATION_RESPONSE,
                        ConversationRoute.START_TASK,
                        goal=goal,
                    )
        return ConversationResult(
            state, InteractionType.CLARIFICATION_RESPONSE, ConversationRoute.CLARIFICATION
        )

    @staticmethod
    def expect_confirmation(identifier: str) -> ConversationState:
        return ConversationState(PendingQuestion(PendingQuestionKind.CONFIRMATION, identifier))

    @staticmethod
    def voice_commands(state: ConversationState, task_state: TaskState) -> tuple[str, ...]:
        if task_state is TaskState.ACTIVE:
            controls = {TaskControl.PAUSE, TaskControl.CANCEL, TaskControl.REPEAT, TaskControl.HELP}
        elif task_state is TaskState.PAUSED:
            controls = {TaskControl.RESUME, TaskControl.CANCEL}
        else:
            return ()
        aliases = {alias for alias, control in _CONTROL_BY_ALIAS.items() if control in controls}
        pending = state.pending_question
        if (
            task_state is TaskState.ACTIVE
            and pending
            and pending.kind is PendingQuestionKind.CONFIRMATION
        ):
            aliases.update(_AFFIRMATIONS | _NEGATIONS)
        return tuple(sorted(aliases))

    @staticmethod
    def resolve_pending_question(
        state: ConversationState,
        resolved_question: PendingQuestion,
    ) -> ConversationState:
        """Clear a pending question only after its exact typed resolution succeeds."""
        if (
            not isinstance(state, ConversationState)
            or state.pending_question is None
            or state.pending_question != resolved_question
        ):
            raise ConversationInputError("pending question does not match")
        return ConversationState()

    def _handle_control(
        self,
        state: ConversationState,
        context: ConversationContext,
        control: TaskControl,
    ) -> ConversationResult:
        task = context.task
        if task is None or task.state not in (TaskState.ACTIVE, TaskState.PAUSED):
            if self._resolve_parameter is not None and control is TaskControl.CANCEL:
                state = ConversationState()
            return ConversationResult(state, InteractionType.CONTROL, ConversationRoute.UNSUPPORTED)
        revision = context.expected_task_state_version
        if isinstance(revision, bool) or not isinstance(revision, int) or revision < 0:
            raise ConversationInputError("expected task revision is required and must be valid")
        try:
            result: TaskResult = self._task_orchestrator.handle_control(
                task,
                revision,
                control,
                context.language,
            )
        except TaskError as exc:
            raise ConversationCollaborationError("task control could not be applied") from exc
        return ConversationResult(
            state,
            InteractionType.CONTROL,
            ConversationRoute.TASK_CONTROL,
            task_result=result,
        )


def _is_question(original: str, normalized: str) -> bool:
    if original.rstrip().endswith(("?", "？")):
        return True
    return any(
        normalized == prefix or normalized.startswith(f"{prefix} ") for prefix in _QUESTION_PREFIXES
    )


def _has_active_task(context: ConversationContext) -> bool:
    return context.task is not None and context.task.state is TaskState.ACTIVE
