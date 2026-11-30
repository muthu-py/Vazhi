"""Session application boundary consumed by the API and composition root."""

from vazhi.session.application.interaction_service import (
    InteractionService,
    ReportTurn,
    TaskContext,
    TextTurn,
)
from vazhi.session.application.ports import SessionError, SessionErrorCode
from vazhi.session.application.session_service import SessionService
from vazhi.session.domain.session_snapshot import CreatedSession, MutationResult, SessionSnapshot

__all__ = [
    "CreatedSession",
    "InteractionService",
    "MutationResult",
    "ReportTurn",
    "SessionError",
    "SessionErrorCode",
    "SessionService",
    "SessionSnapshot",
    "TaskContext",
    "TextTurn",
]
