"""M14 defaults and validation for backend-owned preferences."""

import math

from vazhi.modules.user_preferences.models import (
    LanguageCode,
    PreferenceValidationError,
    UserPreferences,
)

DEFAULT_PREFERENCES = UserPreferences(
    language=LanguageCode.EN_IN,
    speech_speed=1.0,
    text_size_px=22,
    high_contrast=False,
)
_TEXT_SIZES = frozenset({22, 26, 30})


def default_preferences() -> UserPreferences:
    return DEFAULT_PREFERENCES


def validate_preferences(
    *, language: object, speech_speed: object, text_size_px: object, high_contrast: object
) -> UserPreferences:
    if not isinstance(language, str):
        raise PreferenceValidationError("language must be en-IN, ta-IN, or hi-IN")
    try:
        language_code = LanguageCode(language)
    except ValueError as exc:
        raise PreferenceValidationError("language must be en-IN, ta-IN, or hi-IN") from exc

    if isinstance(speech_speed, bool) or not isinstance(speech_speed, (int, float)):
        raise PreferenceValidationError("speech_speed must be between 0.7 and 1.2")
    try:
        speed = float(speech_speed)
    except (OverflowError, ValueError) as exc:
        raise PreferenceValidationError("speech_speed must be between 0.7 and 1.2") from exc
    if not math.isfinite(speed) or not 0.7 <= speed <= 1.2:
        raise PreferenceValidationError("speech_speed must be between 0.7 and 1.2")

    if isinstance(text_size_px, bool) or not isinstance(text_size_px, int):
        raise PreferenceValidationError("text_size_px must be 22, 26, or 30")
    if text_size_px not in _TEXT_SIZES:
        raise PreferenceValidationError("text_size_px must be 22, 26, or 30")

    if not isinstance(high_contrast, bool):
        raise PreferenceValidationError("high_contrast must be a boolean")

    return UserPreferences(language_code, speed, text_size_px, high_contrast)
