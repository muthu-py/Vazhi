"""Immutable models for field-specific dictation guidance."""

from dataclasses import dataclass
from enum import StrEnum


class DictationContextError(ValueError):
    """Raised when the workflow step context is missing or ambiguous."""


class DictationField(StrEnum):
    RECIPIENT = "recipient"
    SUBJECT = "subject"
    MESSAGE = "message"
    DESTINATION = "destination"
    ORIGIN = "origin"


class DictationAction(StrEnum):
    FOCUS_FIELD = "focus_field"
    ACTIVATE_HOST_WISPR = "activate_host_wispr"
    DICTATE = "dictate"
    REVIEW_INSERTED_TEXT = "review_inserted_text"
    CORRECT_IF_NEEDED = "correct_if_needed"


@dataclass(frozen=True, slots=True)
class DictationGuidance:
    field: DictationField
    actions: tuple[DictationAction, ...]
