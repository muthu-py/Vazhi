"""Public result types for goal understanding."""

from dataclasses import dataclass
from enum import StrEnum


class GoalStatus(StrEnum):
    MATCHED = "matched"
    CLARIFICATION_REQUIRED = "clarification_required"
    AMBIGUOUS = "ambiguous"
    UNSUPPORTED = "unsupported"


@dataclass(frozen=True, slots=True)
class GoalUnderstanding:
    status: GoalStatus
    workflow_id: str | None = None
    parameters: tuple[tuple[str, str], ...] = ()
    missing_parameters: tuple[str, ...] = ()
