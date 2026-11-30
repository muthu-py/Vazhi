"""M10 request and result contracts."""

from dataclasses import dataclass
from enum import StrEnum

from vazhi.modules.dictation_assistance.public import DictationAction, DictationField
from vazhi.modules.user_preferences.public import LanguageCode


class GuidanceRequestError(ValueError):
    """Raised when a guidance request has an invalid key combination."""


class GuidanceTemplateError(LookupError):
    """Raised when neither the requested nor English template is available."""


class GuidanceInstructionKind(StrEnum):
    ACTION = "action"
    RECOVERY = "recovery"
    CLARIFICATION = "clarification"
    COMPLETION = "completion"
    DICTATION = "dictation"
    DESTINATION_QUESTION = "destination_question"
    GOAL_CHOICE = "goal_choice"
    STEP_CONFIRMATION = "step_confirmation"
    UNSUPPORTED_TURN = "unsupported_turn"


class GuidanceVariant(StrEnum):
    STANDARD = "standard"
    SIMPLIFIED = "simplified"


class GuidanceAction(StrEnum):
    OPEN_GMAIL = "open_gmail"
    COMPOSE_EMAIL = "compose_email"
    ENTER_RECIPIENT = "enter_recipient"
    ENTER_SUBJECT = "enter_subject"
    ENTER_MESSAGE = "enter_message"
    REVIEW_EMAIL_DETAILS = "review_email_details"
    SEND_EMAIL_MANUALLY = "send_email_manually"
    CHECK_SENT_NOTIFICATION = "check_sent_notification"
    OPEN_MAPS = "open_maps"
    SEARCH_DESTINATION = "search_destination"
    SELECT_DESTINATION = "select_destination"
    OPEN_DIRECTIONS = "open_directions"
    ENTER_ORIGIN = "enter_origin"
    CHOOSE_PUBLIC_TRANSPORT = "choose_public_transport"


@dataclass(frozen=True, slots=True)
class GuidanceRequest:
    kind: GuidanceInstructionKind
    language: LanguageCode
    variant: GuidanceVariant = GuidanceVariant.STANDARD
    action_id: GuidanceAction | None = None
    dictation_field: DictationField | None = None
    dictation_action: DictationAction | None = None
    expected_response_id: str | None = None


@dataclass(frozen=True, slots=True)
class GuidanceInstruction:
    text: str
    language: LanguageCode
    expected_response_id: str | None
