"""Immutable M14 preference values."""

from dataclasses import dataclass
from enum import StrEnum


class LanguageCode(StrEnum):
    EN_IN = "en-IN"
    TA_IN = "ta-IN"
    HI_IN = "hi-IN"


@dataclass(frozen=True, slots=True)
class UserPreferences:
    language: LanguageCode
    speech_speed: float
    text_size_px: int
    high_contrast: bool


class PreferenceValidationError(ValueError):
    """Raised when a preference value is outside the supported contract."""
